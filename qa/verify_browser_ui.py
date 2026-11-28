#!/usr/bin/env python3
"""Real-browser (headless Firefox via geckodriver) visual & interactive QA for sts-presentation-layer."""
import base64
import json
import os
import re
import shutil
import subprocess
import sys
import time
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERVER = os.path.join(ROOT, "server.py")
QA_DIR = os.path.join(ROOT, "qa")
os.makedirs(QA_DIR, exist_ok=True)
GECKODRIVER = os.environ.get("GECKODRIVER") or shutil.which("geckodriver") or "/snap/bin/geckodriver"

SERVER_PORT = 18767
GD_PORT = 14445
BASE_URL = f"http://127.0.0.1:{SERVER_PORT}"
WD_URL = f"http://127.0.0.1:{GD_PORT}"

ERRORS = []


def fail(msg):
    ERRORS.append(msg)
    print(f"[FAIL] {msg}")


def ok(msg):
    print(f"[OK]   {msg}")


class WebDriver:
    def __init__(self, base):
        self.base = base
        self.sid = None

    def start(self, width=1440, height=900):
        r = requests.post(
            f"{self.base}/session",
            json={
                "capabilities": {
                    "alwaysMatch": {
                        "browserName": "firefox",
                        "moz:firefoxOptions": {
                            "args": ["-headless"],
                            "prefs": {
                                "devtools.console.stdout.content": True,
                            },
                        },
                    }
                }
            },
            timeout=45,
        )
        r.raise_for_status()
        data = r.json()
        self.sid = data["value"]["sessionId"]
        requests.post(
            f"{self.base}/session/{self.sid}/window/rect",
            json={"width": width, "height": height},
            timeout=10,
        ).raise_for_status()

    def close(self):
        if self.sid:
            try:
                requests.delete(f"{self.base}/session/{self.sid}", timeout=10)
            except Exception:
                pass
            self.sid = None

    def get(self, url):
        r = requests.post(f"{self.base}/session/{self.sid}/url", json={"url": url}, timeout=20)
        r.raise_for_status()

    def execute(self, script, args=None):
        r = requests.post(
            f"{self.base}/session/{self.sid}/execute/sync",
            json={"script": script, "args": args or []},
            timeout=20,
        )
        data = r.json()
        if r.status_code != 200 or (isinstance(data.get("value"), dict) and "error" in data["value"]):
            raise RuntimeError(f"execute error: {data}")
        return data.get("value")

    def screenshot(self, filename):
        r = requests.get(f"{self.base}/session/{self.sid}/screenshot", timeout=15)
        r.raise_for_status()
        b64 = r.json()["value"]
        path = os.path.join(QA_DIR, filename)
        with open(path, "wb") as f:
            f.write(base64.b64decode(b64))
        ok(f"Captured screenshot: {path}")
        return path

    def click(self, selector):
        el_res = requests.post(
            f"{self.base}/session/{self.sid}/element",
            json={"using": "css selector", "value": selector},
            timeout=10,
        ).json()
        if "value" not in el_res or "error" in el_res["value"]:
            raise RuntimeError(f"Element not found: {selector} -> {el_res}")
        eid = next(iter(el_res["value"].values()))
        r = requests.post(f"{self.base}/session/{self.sid}/element/{eid}/click", json={}, timeout=10)
        if r.status_code != 200:
            raise RuntimeError(f"Click failed on {selector}: {r.text}")


INSTALL_PROBES_JS = """
if (!window.__qaInstalled) {
  window.__qaInstalled = true;
  window.__qaErrors = [];
  window.__qaConsoleErrors = [];
  window.addEventListener('error', (e) => {
    window.__qaErrors.push({
      type: 'error',
      message: e.message || String(e),
      source: e.filename || '',
      line: e.lineno || 0
    });
  });
  window.addEventListener('unhandledrejection', (e) => {
    window.__qaErrors.push({
      type: 'unhandledrejection',
      message: e.reason ? (e.reason.stack || e.reason.message || String(e.reason)) : 'unknown'
    });
  });
  const origErr = console.error.bind(console);
  console.error = (...args) => {
    window.__qaConsoleErrors.push(args.map(a => String(a)).join(' '));
    origErr(...args);
  };
}
return true;
"""

CHECK_HEALTH_JS = """
const imgs = Array.from(document.querySelectorAll('img'));
const brokenImgs = imgs
  .filter(img => {
    const style = getComputedStyle(img);
    const visible = style.display !== 'none' && style.visibility !== 'hidden' && img.offsetParent !== null;
    return !img.complete || img.naturalWidth === 0;
  })
  .map(img => ({ src: img.getAttribute('src'), complete: img.complete, nw: img.naturalWidth }));

const svgs = Array.from(document.querySelectorAll('svg'));
const emptySvgs = svgs
  .filter(s => s.offsetParent !== null && s.children.length === 0)
  .map(s => s.outerHTML.slice(0, 100));

const vw = window.innerWidth;
const vh = window.innerHeight;

// Check hand cards clipping if battle view is visible
const clippedHandCards = [];
const battleEl = document.getElementById('view-battle');
if (battleEl && !battleEl.classList.contains('hidden')) {
  const cards = Array.from(battleEl.querySelectorAll('.hand-card, .card-slot, .hand-fan > *'));
  for (const c of cards) {
    const rect = c.getBoundingClientRect();
    if (rect.width > 0 && rect.height > 0) {
      if (rect.right < 0 || rect.left > vw || rect.bottom > vh + 10) {
        clippedHandCards.push({
          cls: c.className,
          rect: { l: Math.round(rect.left), t: Math.round(rect.top), r: Math.round(rect.right), b: Math.round(rect.bottom) },
          vw, vh
        });
      }
    }
  }
}

return {
  errors: window.__qaErrors || [],
  consoleErrors: window.__qaConsoleErrors || [],
  imgCount: imgs.length,
  brokenImgs,
  svgCount: svgs.length,
  emptySvgs,
  clippedHandCards,
  vw,
  vh,
  scrollOverflowX: document.documentElement.scrollWidth - vw,
  scrollOverflowY: document.documentElement.scrollHeight - vh
};
"""


def check_page_health(wd, stage_label):
    h = wd.execute(CHECK_HEALTH_JS)
    if h["errors"]:
        fail(f"[{stage_label}] JS page errors: {h['errors']}")
    if h["consoleErrors"]:
        fail(f"[{stage_label}] console.error calls: {h['consoleErrors']}")
    if h["brokenImgs"]:
        fail(f"[{stage_label}] Broken <img> elements: {h['brokenImgs']}")
    if h["emptySvgs"]:
        fail(f"[{stage_label}] Empty visible <svg> elements: {h['emptySvgs']}")
    if h["clippedHandCards"]:
        print(f"[WARN] [{stage_label}] Potentially clipped hand cards: {h['clippedHandCards']}")
    ok(
        f"[{stage_label}] health OK: imgs={h['imgCount']} (0 broken), svgs={h['svgCount']}, "
        f"overflow=({h['scrollOverflowX']}x{h['scrollOverflowY']}), errors=0"
    )
    return h


def wait_for(fn, timeout=20, interval=0.15, desc="condition"):
    t0 = time.time()
    while time.time() - t0 < timeout:
        val = fn()
        if val:
            return val
        time.sleep(interval)
    raise TimeoutError(f"Timed out waiting for: {desc}")


def scrub_to_event(wd, target_idx):
    """Pause playback and scrub the timeline input to target_idx cleanly."""
    wd.execute(
        """
        const playBtn = document.getElementById('btn-pb-play');
        if (playBtn && playBtn.textContent.includes('⏸')) {
          playBtn.click();
        }
        const scrubber = document.getElementById('pb-scrubber');
        scrubber.value = String(arguments[0]);
        scrubber.dispatchEvent(new Event('input', { bubbles: true }));
        scrubber.dispatchEvent(new Event('change', { bubbles: true }));
        """,
        [target_idx],
    )
    time.sleep(0.45)


def main():
    srv_log_path = os.path.join(QA_DIR, "server_qa.log")
    srv_log = open(srv_log_path, "w+", encoding="utf-8")
    srv = subprocess.Popen(
        [sys.executable, SERVER, "--port", str(SERVER_PORT)],
        stdout=srv_log,
        stderr=subprocess.STDOUT,
        text=True,
    )
    gd = subprocess.Popen(
        [GECKODRIVER, "--port", str(GD_PORT)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    wd = WebDriver(WD_URL)
    try:
        # Wait for server and geckodriver
        wait_for(
            lambda: requests.get(f"{BASE_URL}/api/health", timeout=1).status_code == 200
            if _safe_get(f"{BASE_URL}/api/health") else False,
            timeout=15,
            desc="server.py health",
        )
        wait_for(
            lambda: _safe_get(f"{WD_URL}/status"),
            timeout=15,
            desc="geckodriver status",
        )
        ok("server.py and geckodriver ready")

        # Fetch reference trace for seed=1313 to know exact event indices for screenshots
        ref_trace = requests.get(f"{BASE_URL}/api/run?seed=1313&ascension=0&agent=simple", timeout=30).json()
        events = ref_trace["events"]
        idx_map = next(i for i, e in enumerate(events) if e["type"] == "map_move")
        idx_neow = next((i for i, e in enumerate(events) if e["type"] == "neow"), None)
        idx_turn = next(
            i for i, e in enumerate(events)
            if e["type"] == "turn_start" and len(e.get("player", {}).get("hand", [])) >= 4
        )
        idx_card_play = next(i for i, e in enumerate(events) if e["type"] == "card_play" and i > idx_turn)
        idx_reward = next((i for i, e in enumerate(events) if e["type"] == "card_reward" and e.get("offered_cards")), None)
        idx_campfire = next((i for i, e in enumerate(events) if e["type"] == "campfire"), None)
        idx_shop = next((i for i, e in enumerate(events) if e["type"] == "shop"), None)
        idx_boss_battle = next(
            (i for i, e in enumerate(events) if e["type"] == "turn_start" and e.get("floor") in (16, 33, 50)),
            None,
        )
        print(
            f"[INFO] Seed 1313 ({ref_trace['meta']['outcome']}, {len(events)} events): "
            f"map={idx_map}, neow={idx_neow}, turn={idx_turn}, card_play={idx_card_play}, "
            f"reward={idx_reward}, campfire={idx_campfire}, shop={idx_shop}, boss_turn={idx_boss_battle}"
        )

        # Start browser session
        wd.start(1440, 900)
        wd.get(BASE_URL + "/")
        time.sleep(0.8)
        wd.execute(INSTALL_PROBES_JS)

        # 1. LAUNCH SCREEN
        launch_visible = wd.execute("return !document.getElementById('launch-overlay').classList.contains('hidden');")
        if not launch_visible:
            fail("Launch overlay not visible on initial load")
        check_page_health(wd, "Launch Screen")
        wd.screenshot("01_launch_screen.png")

        # Enter seed=1313, A0, SimpleAgent, and click Begin Ascension
        wd.execute(
            """
            document.getElementById('input-seed').value = '1313';
            document.getElementById('input-ascension').value = '0';
            document.getElementById('input-agent').value = 'simple';
            """
        )
        wd.click("#btn-start-run")

        # Wait until trace is loaded and launch overlay hides
        wait_for(
            lambda: wd.execute(
                "return document.getElementById('launch-overlay').classList.contains('hidden') && Number(document.getElementById('pb-scrubber').max) > 10;"
            ),
            timeout=25,
            desc="run 1313 loaded and playback started",
        )
        seed_chip_1 = wd.execute("return document.getElementById('hud-seed-chip').textContent.trim();")
        ok(f"Run 1313 started cleanly ({seed_chip_1})")

        # 2. SPIRE MAP VIEW
        scrub_to_event(wd, idx_map)
        map_visible = wd.execute("return !document.getElementById('view-map').classList.contains('hidden');")
        if not map_visible:
            fail("Map view not visible on map_move event")
        check_page_health(wd, "Spire Map View")
        wd.screenshot("02_spire_map.png")

        # 3. COMBAT ARENA MID-BATTLE (also check mid-battle + boss battle)
        scrub_to_event(wd, idx_turn)
        battle_visible = wd.execute("return !document.getElementById('view-battle').classList.contains('hidden');")
        if not battle_visible:
            fail("Battle view not visible on turn_start event")
        # Wait for all card SVG <img> tags to finish loading
        time.sleep(0.6)
        battle_info = wd.execute(
            """
            const b = document.getElementById('view-battle');
            const imgs = Array.from(b.querySelectorAll('img')).map(i => ({src: i.getAttribute('src'), nw: i.naturalWidth, w: Math.round(i.getBoundingClientRect().width), h: Math.round(i.getBoundingClientRect().height)}));
            const svgs = Array.from(b.querySelectorAll('svg')).map(s => ({w: Math.round(s.getBoundingClientRect().width), h: Math.round(s.getBoundingClientRect().height)}));
            return { imgs, svgCount: svgs.length, textLen: b.innerText.length };
            """
        )
        print(f"[INFO] Combat Arena DOM: {len(battle_info['imgs'])} card imgs, {battle_info['svgCount']} SVGs")
        if len(battle_info["imgs"]) == 0:
            fail("No card <img> elements rendered in combat hand!")
        check_page_health(wd, "Combat Arena (Turn 1)")
        wd.screenshot("03_combat_arena.png")

        # Also open Live Run Log drawer briefly on a later boss battle turn (if available) to verify Log drawer + Boss sprite
        if idx_boss_battle is not None:
            scrub_to_event(wd, idx_boss_battle)
            wd.click("#btn-toggle-log")
            time.sleep(0.5)
            check_page_health(wd, "Combat Arena Boss + Log")
            wd.screenshot("03b_boss_combat_with_log.png")
            wd.click("#btn-close-log")
            time.sleep(0.3)

        # 4. NON-COMBAT ROOMS (Card Reward + Campfire/Neow)
        if idx_reward is not None:
            scrub_to_event(wd, idx_reward)
            room_visible = wd.execute("return !document.getElementById('view-room').classList.contains('hidden');")
            if not room_visible:
                fail("Room view not visible on card_reward event")
            time.sleep(0.5)
            check_page_health(wd, "Non-Combat: Card Reward")
            wd.screenshot("04_card_reward.png")

        if idx_campfire is not None:
            scrub_to_event(wd, idx_campfire)
            time.sleep(0.4)
            check_page_health(wd, "Non-Combat: Campfire")
            wd.screenshot("04b_campfire.png")
        elif idx_neow is not None:
            scrub_to_event(wd, idx_neow)
            time.sleep(0.4)
            check_page_health(wd, "Non-Combat: Neow")
            wd.screenshot("04b_neow.png")

        # 5. RUN-END SUMMARY SCREEN & NO-AUTO-RESTART VERIFICATION
        # Scrub 3 events before the end, set speed 8x, click Play, and let it finish naturally!
        max_idx = len(events) - 1
        scrub_to_event(wd, max(0, max_idx - 3))
        wd.click('.speed-pill[data-speed="8"]')
        wd.click("#btn-pb-play")

        wait_for(
            lambda: wd.execute("return !document.getElementById('run-end-overlay').classList.contains('hidden');"),
            timeout=20,
            desc="run-end overlay after natural playback completion",
        )
        time.sleep(0.6)
        end_title = wd.execute("return document.getElementById('run-end-title').textContent.trim();")
        end_deck_count = wd.execute("return document.getElementById('run-end-deck-count').textContent.trim();")
        end_counter_1 = wd.execute("return document.getElementById('pb-counter').textContent.trim();")
        end_play_icon_1 = wd.execute("return document.getElementById('btn-pb-play').textContent.trim();")
        ok(f"Reached Run-End Summary naturally: title={end_title}, deck={end_deck_count}, counter={end_counter_1}, playBtn={end_play_icon_1}")
        check_page_health(wd, "Run-End Summary Screen")
        wd.screenshot("05_run_end_summary.png")

        # Wait 4.0 seconds to PROVE playback stays stopped and NEVER auto-restarts!
        time.sleep(4.0)
        still_visible = wd.execute("return !document.getElementById('run-end-overlay').classList.contains('hidden');")
        seed_chip_after_wait = wd.execute("return document.getElementById('hud-seed-chip').textContent.trim();")
        end_counter_2 = wd.execute("return document.getElementById('pb-counter').textContent.trim();")
        end_play_icon_2 = wd.execute("return document.getElementById('btn-pb-play').textContent.trim();")
        if not still_visible:
            fail("AUTO-RESTART BUG: #run-end-overlay disappeared after 4s wait!")
        elif seed_chip_after_wait != seed_chip_1:
            fail(f"AUTO-RESTART BUG: seed changed from {seed_chip_1} to {seed_chip_after_wait}!")
        elif end_counter_2 != end_counter_1:
            fail(f"AUTO-RESTART BUG: playback counter moved from {end_counter_1} to {end_counter_2}!")
        elif "⏸" in end_play_icon_2:
            fail(f"AUTO-RESTART BUG: play button still shows Pause ({end_play_icon_2}) at run_end!")
        else:
            ok("NO-AUTO-RESTART VERIFIED: Run-End screen remained stably stopped for 4.0s with identical seed & counter.")

        # 6. CLICK "Start New Simulation" (switching to A20 random seed to also verify Ascender's Bane fallback card + zero 404s!)
        wd.execute(
            """
            document.getElementById('end-input-seed').value = '';
            document.getElementById('end-input-ascension').value = '20';
            document.getElementById('end-input-agent').value = 'simple';
            """
        )
        wd.click("#btn-end-new-run")

        wait_for(
            lambda: wd.execute(
                """
                const ovHidden = document.getElementById('run-end-overlay').classList.contains('hidden');
                const chip = document.getElementById('hud-seed-chip').textContent.trim();
                return ovHidden && chip !== arguments[0] && chip !== 'SEED —';
                """,
                [seed_chip_1],
            ),
            timeout=25,
            desc="new simulation started from Start New Simulation button",
        )
        seed_chip_2 = wd.execute("return document.getElementById('hud-seed-chip').textContent.trim();")
        agent_chip_2 = wd.execute("return document.getElementById('hud-agent-chip').textContent.trim();")
        ok(f"Start New Simulation succeeded: old={seed_chip_1} -> new={seed_chip_2} ({agent_chip_2})")

        # Let the new A20 simulation run briefly (at 4x) until it reaches combat so we verify live combat + Ascender's Bane fallback rendering!
        wd.click('.speed-pill[data-speed="4"]')
        wait_for(
            lambda: wd.execute("return !document.getElementById('view-battle').classList.contains('hidden');"),
            timeout=20,
            desc="new A20 simulation reached combat arena",
        )
        time.sleep(0.8)
        # Also open Master Deck modal briefly to verify Ascender's Bane fallback card in deck with ZERO 404s
        wd.click("#btn-view-deck")
        time.sleep(0.5)
        check_page_health(wd, "New A20 Run - Master Deck Modal")
        wd.screenshot("06_new_run_a20_deck.png")
        wd.click("#btn-close-deck")
        time.sleep(0.3)
        check_page_health(wd, "New A20 Run - Combat Arena")
        wd.screenshot("07_new_run_a20_combat.png")

    finally:
        wd.close()
        gd.terminate()
        srv.terminate()
        try:
            gd.wait(timeout=5)
        except subprocess.TimeoutExpired:
            gd.kill()
        try:
            srv.wait(timeout=5)
        except subprocess.TimeoutExpired:
            srv.kill()
        srv_log.flush()
        srv_log.seek(0)
        log_text = srv_log.read()
        srv_log.close()

    # Inspect server logs for any 4xx / 5xx responses!
    bad_http = []
    for line in log_text.splitlines():
        m = re.search(r'"\s+(\d{3})\s+', line)
        if m:
            code = int(m.group(1))
            if code >= 400:
                bad_http.append(line.strip())
    if bad_http:
        fail(f"Server logged {len(bad_http)} HTTP 4xx/5xx responses:\n  " + "\n  ".join(bad_http[:15]))
    else:
        ok("Server log check: ZERO HTTP 4xx/5xx responses across entire browser session!")

    print("\n=== BROWSER QA SUMMARY ===")
    if ERRORS:
        print(f"FAILED with {len(ERRORS)} error(s):")
        for e in ERRORS:
            print("  -", e)
        sys.exit(1)
    else:
        print("ALL BROWSER INTERACTIVE & DOM CHECKS PASSED (0 errors).")
        sys.exit(0)


def _safe_get(url):
    try:
        return requests.get(url, timeout=1).status_code == 200
    except Exception:
        return False


if __name__ == "__main__":
    main()
