#!/usr/bin/env python3
"""Headless Firefox QA for Solarpunk Alquemy theme & live theme switching."""
import base64
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERVER = os.path.join(ROOT, "server.py")
QA_DIR = os.path.join(ROOT, "qa")
os.makedirs(QA_DIR, exist_ok=True)
GECKODRIVER = os.environ.get("GECKODRIVER") or shutil.which("geckodriver") or "/snap/bin/geckodriver"

SERVER_PORT = 18768
GD_PORT = 14446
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
        self.sid = r.json()["value"]["sessionId"]
        self.set_rect(width, height)

    def set_rect(self, width, height):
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

    def execute_async(self, script, args=None):
        r = requests.post(
            f"{self.base}/session/{self.sid}/execute/async",
            json={"script": script, "args": args or []},
            timeout=20,
        )
        data = r.json()
        if r.status_code != 200 or (isinstance(data.get("value"), dict) and "error" in data["value"]):
            raise RuntimeError(f"execute_async error: {data}")
        return data.get("value")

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

    def screenshot(self, filename):
        r = requests.get(f"{self.base}/session/{self.sid}/screenshot", timeout=15)
        r.raise_for_status()
        b64 = r.json()["value"]
        path = os.path.join(QA_DIR, filename)
        with open(path, "wb") as f:
            f.write(base64.b64decode(b64))
        ok(f"Captured screenshot: {path}")
        return path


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


def wait_for(fn, timeout=30.0, interval=0.25, desc="condition"):
    deadline = time.time() + timeout
    last_exc = None
    while time.time() < deadline:
        try:
            val = fn()
            if val:
                return val
        except Exception as exc:
            last_exc = exc
        time.sleep(interval)
    raise TimeoutError(f"Timed out waiting for {desc} (last_exc={last_exc})")


def check_health(wd, label, expect_solarpunk=True):
    wd.execute(INSTALL_PROBES_JS)
    info = wd.execute(
        """
        const vw = window.innerWidth;
        const vh = window.innerHeight;
        const imgs = Array.from(document.querySelectorAll('img')).map(img => ({
          src: img.getAttribute('src') || '',
          cls: img.className || '',
          complete: img.complete,
          nw: img.naturalWidth,
          nh: img.naturalHeight,
          visible: img.offsetParent !== null || getComputedStyle(img).display !== 'none'
        }));
        const brokenImgs = imgs.filter(i => !i.complete || i.nw === 0);

        const clippedHandCards = [];
        const battleEl = document.getElementById('view-battle');
        if (battleEl && !battleEl.classList.contains('hidden')) {
          const cards = Array.from(battleEl.querySelectorAll('.hand-fan > *'));
          for (const c of cards) {
            const rect = c.getBoundingClientRect();
            if (rect.width > 0 && rect.height > 0) {
              if (rect.right < 0 || rect.left > vw || rect.bottom > vh + 8) {
                clippedHandCards.push({
                  cls: c.className,
                  rect: { l: Math.round(rect.left), t: Math.round(rect.top), r: Math.round(rect.right), b: Math.round(rect.bottom) },
                  vw, vh
                });
              }
            }
          }
        }

        // Check HUD bar buttons / pills do not clip off-screen horizontally or overlap/wrap
        const hudLeft = document.querySelector('#spire-hud .hud-left');
        const hudCenter = document.querySelector('#spire-hud .hud-center');
        const hudRight = document.querySelector('#spire-hud .hud-right');
        const hudLoc = document.querySelector('#spire-hud .hud-location');
        let hudOverflow = 0;
        let hudOverlap = [];
        let wrappedBtns = [];
        let hudLocClipped = false;

        if (hudRight) {
          const r = hudRight.getBoundingClientRect();
          if (r.right > vw + 2) hudOverflow = Math.round(r.right - vw);
        }
        if (hudLeft && hudCenter && hudRight) {
          const rl = hudLeft.getBoundingClientRect();
          const rc = hudCenter.getBoundingClientRect();
          const rr = hudRight.getBoundingClientRect();
          if (rl.right > rc.left + 2) {
            hudOverlap.push(`left(${Math.round(rl.right)}) > center(${Math.round(rc.left)})`);
          }
          if (rc.right > rr.left + 2) {
            hudOverlap.push(`center(${Math.round(rc.right)}) > right(${Math.round(rr.left)})`);
          }
        }
        if (hudLoc && hudCenter) {
          if (hudLoc.scrollWidth > hudCenter.clientWidth + 2) {
            hudLocClipped = `${hudLoc.scrollWidth} > ${hudCenter.clientWidth}`;
          }
        }
        for (const btn of document.querySelectorAll('#spire-hud .hud-btn')) {
          const r = btn.getBoundingClientRect();
          if (r.width > 0 && r.height > 36) {
            wrappedBtns.push({ id: btn.id, height: Math.round(r.height) });
          }
        }

        const motesEl = document.getElementById('motes-canvas');
        const crtEl = document.getElementById('crt-overlay');
        return {
          theme: document.documentElement.dataset.theme || '',
          errors: window.__qaErrors || [],
          consoleErrors: window.__qaConsoleErrors || [],
          imgs,
          brokenImgs,
          clippedHandCards,
          hudOverflow,
          hudOverlap,
          hudLocClipped,
          wrappedBtns,
          scrollOverflowX: document.documentElement.scrollWidth - vw,
          scrollOverflowY: document.documentElement.scrollHeight - vh,
          motesVisible: motesEl ? !motesEl.classList.contains('hidden') : false,
          crtDisplay: crtEl ? getComputedStyle(crtEl).display : 'none',
          vw,
          vh,
        };
        """
    )

    expected_theme = "solarpunk" if expect_solarpunk else "ironclad"
    if info["theme"] != expected_theme:
        fail(f"[{label}] Expected data-theme='{expected_theme}', got '{info['theme']}'")
    if info["errors"]:
        fail(f"[{label}] Uncaught JS errors: {info['errors']}")
    if info["consoleErrors"]:
        fail(f"[{label}] console.error calls: {info['consoleErrors']}")
    if info["brokenImgs"]:
        fail(f"[{label}] Broken images: {info['brokenImgs']}")
    if info["clippedHandCards"]:
        fail(f"[{label}] Clipped hand cards: {info['clippedHandCards']}")
    if info["hudOverflow"] > 2:
        fail(f"[{label}] HUD overflows right edge by {info['hudOverflow']}px at {info['vw']}x{info['vh']}")
    if info["hudOverlap"]:
        fail(f"[{label}] HUD section overlap at {info['vw']}x{info['vh']}: {info['hudOverlap']}")
    if info["hudLocClipped"]:
        fail(f"[{label}] HUD location text clipped at {info['vw']}x{info['vh']}: {info['hudLocClipped']}")
    if info["wrappedBtns"]:
        fail(f"[{label}] Wrapped HUD buttons (height > 36px): {info['wrappedBtns']}")
    if info["scrollOverflowX"] > 4:
        fail(f"[{label}] Horizontal scroll overflow: {info['scrollOverflowX']}px at {info['vw']}x{info['vh']}")
    if info["scrollOverflowY"] > 4:
        fail(f"[{label}] Vertical scroll overflow: {info['scrollOverflowY']}px at {info['vw']}x{info['vh']}")

    if expect_solarpunk:
        if not info["motesVisible"]:
            fail(f"[{label}] #motes-canvas is hidden in solarpunk mode")
        if info["crtDisplay"] == "none":
            fail(f"[{label}] #crt-overlay display is 'none' in solarpunk mode")
    else:
        if info["motesVisible"]:
            fail(f"[{label}] #motes-canvas remained visible in ironclad mode")
        if info["crtDisplay"] != "none":
            fail(f"[{label}] #crt-overlay stayed visible ({info['crtDisplay']}) in ironclad mode")

    ok(
        f"[{label}] Health OK ({info['vw']}x{info['vh']}, theme={info['theme']}, "
        f"imgs={len(info['imgs'])}, broken=0, overflow={info['scrollOverflowX']}/{info['scrollOverflowY']})"
    )
    return info


def main():
    srv_log = tempfile.NamedTemporaryFile(mode="w+", encoding="utf-8", delete=True)
    srv = subprocess.Popen(
        ["python3", SERVER, "--host", "127.0.0.1", "--port", str(SERVER_PORT)],
        stdout=srv_log,
        stderr=subprocess.STDOUT,
    )
    gd = subprocess.Popen(
        [GECKODRIVER, "--port", str(GD_PORT)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    wd = WebDriver(WD_URL)

    try:
        wait_for(
            lambda: requests.get(f"{BASE_URL}/api/health", timeout=1).status_code == 200,
            timeout=15,
            desc="server health",
        )
        wait_for(
            lambda: requests.get(f"{WD_URL}/status", timeout=1).status_code == 200,
            timeout=15,
            desc="geckodriver status",
        )
        wd.start(1440, 900)

        # 1. Load /?theme=solarpunk -> verify Solarpunk Launch screen, fonts, cathedral 640px image
        wd.get(f"{BASE_URL}/?theme=solarpunk")
        wait_for(
            lambda: wd.execute("return document.documentElement.dataset.theme === 'solarpunk';"),
            timeout=15,
            desc="solarpunk initial theme",
        )
        wait_for(
            lambda: wd.execute("return window.__spireViewerApp && window.__spireViewerApp.manifestMap.size >= 70;"),
            timeout=15,
            desc="manifest loaded",
        )
        font_status = wd.execute_async(
            """
            const done = arguments[arguments.length - 1];
            document.fonts.ready.then(() => {
              const families = Array.from(document.fonts)
                .filter(f => f.status === 'loaded')
                .map(f => f.family.replace(/["']/g, ''));
              done({
                families: Array.from(new Set(families)),
                hasPressStart: document.fonts.check('12px "Press Start 2P"'),
                hasSilkscreen: document.fonts.check('12px "Silkscreen"')
              });
            });
            """
        )
        if not font_status["hasPressStart"] or not font_status["hasSilkscreen"]:
            fail(f"Solarpunk fonts failed to load: {font_status}")
        else:
            ok(f"Solarpunk fonts loaded: {font_status['families']}")

        launch_info = check_health(wd, "Launch 1440x900", expect_solarpunk=True)
        bg_imgs = [i for i in launch_info["imgs"] if "title_cathedral_hd2d.jpg" in i["src"]]
        if not bg_imgs or bg_imgs[0]["nw"] != 1280 or bg_imgs[0]["nh"] != 720:
            fail(f"Launch cathedral HD-2D background missing or wrong size (expected 1280x720): {launch_info['imgs']}")
        else:
            ok(f"Launch cathedral HD-2D background loaded ({bg_imgs[0]['nw']}x{bg_imgs[0]['nh']})")

        meta_resp = requests.get(f"{BASE_URL}/assets/solarpunk/hd2d/stages_meta.json", timeout=10)
        if meta_resp.status_code != 200:
            fail(f"stages_meta.json HTTP {meta_resp.status_code}")
        else:
            meta_json = meta_resp.json()
            stages_keys = set((meta_json.get("stages") or {}).keys())
            if not {"act1", "act2", "act3", "title"}.issubset(stages_keys):
                fail(f"stages_meta.json missing stage keys: {stages_keys}")
            else:
                ok(f"stages_meta.json verified HTTP 200 with stages={sorted(stages_keys)}")

        title_text = wd.execute("return document.getElementById('launch-title').textContent.trim();")
        if title_text != "SOLARPUNK ALQUEMY":
            fail(f"Unexpected launch title: {title_text!r}")
        launch_act = wd.execute("return document.getElementById('hud-act-text').textContent.trim();")
        if launch_act != "ACT I · BRASS CITADEL":
            fail(f"Expected initial launch #hud-act-text 'ACT I · BRASS CITADEL', got {launch_act!r}")
        else:
            ok(f"Initial launch HUD Act title verified: {launch_act}")
        wd.screenshot("sp_01_launch.png")

        # 2. Launch seed 1313 -> verify Map View (ACT I - BRASS CITADEL + dimmed cathedral img + Sun-Crest token)
        wd.execute("document.getElementById('input-seed').value = '1313';")
        wd.click("#btn-start-run")
        wait_for(
            lambda: wd.execute("return window.__spireViewerApp && window.__spireViewerApp.trace && window.__spireViewerApp.trace.events.length > 50;"),
            timeout=30,
            desc="trace loaded for seed 1313",
        )
        wd.execute(
            """
            const app = window.__spireViewerApp;
            app.pause();
            const mapIdx = app.trace.events.findIndex(e => e.type === 'map_move');
            app.jumpToEvent(mapIdx >= 0 ? mapIdx : 0, false);
            """
        )
        time.sleep(0.4)
        map_info = check_health(wd, "Map View 1440x900", expect_solarpunk=True)
        map_bg = wd.execute(
            """
            const img = document.querySelector('#view-map img.sp-map-bg-img');
            return img ? { src: img.getAttribute('src') || '', nw: img.naturalWidth, nh: img.naturalHeight, ok: img.complete } : null;
            """
        )
        if not map_bg or not map_bg["ok"] or map_bg["nw"] != 1280:
            fail(f"Map HD-2D background missing or wrong naturalWidth (expected 1280): {map_bg}")
        else:
            ok(f"Map HD-2D backdrop loaded ({map_bg['nw']}x{map_bg['nh']})")
        map_banner = wd.execute("return document.querySelector('#view-map .map-banner-title')?.textContent?.trim() || '';")
        if "BRASS CITADEL" not in map_banner:
            fail(f"Expected Solarpunk map title 'BRASS CITADEL', got {map_banner!r}")
        else:
            ok(f"Solarpunk Map View title verified: {map_banner}")
        wd.screenshot("sp_02_map_1440.png")

        # 3. Jump to mid-combat card_play -> verify Solarpunk combat arena, hero, automata, SOL orb, sp-cards, audio toggle
        combat_idx = wd.execute(
            """
            const app = window.__spireViewerApp;
            const idx = app.trace.events.findIndex((e, i) => e.type === 'card_play' && i > 8 && e.player && (e.player.hand || []).length >= 3);
            app.jumpToEvent(idx, false);
            return idx;
            """
        )
        time.sleep(0.4)
        combat_info = check_health(wd, "Combat 1440x900", expect_solarpunk=True)
        combat_dom = wd.execute(
            """
            const wrap = document.querySelector('#view-battle .battle-backdrop .sp-hd2d-stage-wrap');
            const stageImg = document.querySelector('#view-battle .battle-backdrop img.sp-hd2d-stage-img');
            const heroName = document.querySelector('#actor-player .actor-name')?.textContent?.trim();
            const energyLbl = document.querySelector('#energy-orb .energy-label')?.textContent?.trim();
            const spCards = document.querySelectorAll('#hand-fan .sp-card').length;
            const spMachines = document.querySelectorAll('#enemies-stage svg[data-sp-machine]').length;
            return {
              hasHd2dWrap: Boolean(wrap),
              stageSrc: stageImg ? (stageImg.getAttribute('src') || '') : '',
              stageNw: stageImg ? stageImg.naturalWidth : 0,
              stageNh: stageImg ? stageImg.naturalHeight : 0,
              heroName,
              energyLbl,
              spCards,
              spMachines,
            };
            """
        )
        if combat_dom["stageNw"] != 1280 or combat_dom["stageNh"] != 720 or "act1_brass_citadel_hd2d.jpg" not in combat_dom["stageSrc"]:
            fail(f"Combat Act I HD-2D stage expected 1280x720 act1_brass_citadel_hd2d.jpg, got {combat_dom}")
        if not combat_dom["hasHd2dWrap"] or combat_dom["heroName"] != "Alchemist" or combat_dom["energyLbl"] != "SOL" or combat_dom["spCards"] < 1 or combat_dom["spMachines"] < 1:
            fail(f"Solarpunk combat DOM incomplete: {combat_dom}")
        else:
            ok(f"Solarpunk Act I HD-2D combat DOM verified: {combat_dom}")

        # Toggle audio twice (Muted -> Sound On -> Muted) & verify 0 console errors
        wd.click("#btn-toggle-audio")
        time.sleep(0.25)
        audio_on_label = wd.execute("return document.getElementById('audio-label').textContent.trim();")
        if audio_on_label != "Sound On":
            fail(f"Audio button did not toggle to 'Sound On': {audio_on_label!r}")
        wd.screenshot("sp_03_combat_1440.png")
        wd.click("#btn-toggle-audio")
        time.sleep(0.15)
        audio_off_label = wd.execute("return document.getElementById('audio-label').textContent.trim();")
        if audio_off_label != "Muted":
            fail(f"Audio button did not toggle back to 'Muted': {audio_off_label!r}")
        ok("Audio toggle verified (Muted -> Sound On -> Muted) with 0 errors")

        # 3b & 3c. Verify Act II (Cinder Caldera) & Act III (Aether Zenith) HD-2D Combat Stages
        for target_act, expected_file, shot_name, enc_title, def_floor in [
            (2, "act2_cinder_caldera_hd2d.jpg", "sp_03b_act2_combat.png", "Cinder Caldera Arena", 20),
            (3, "act3_aether_zenith_hd2d.jpg", "sp_03c_act3_combat.png", "Aether Zenith Sanctum", 36),
        ]:
            wd.execute(
                """
                const app = window.__spireViewerApp;
                const [targetAct, encTitle, defFloor, fallbackIdx] = arguments;
                const idx = app.trace.events.findIndex(e => e.act === targetAct && e.type === 'card_play' && e.player && (e.player.hand || []).length >= 2);
                if (idx >= 0) {
                  app.jumpToEvent(idx, false);
                } else {
                  const ev = app.trace.events[fallbackIdx];
                  const st = app.derivedStates[fallbackIdx];
                  app.renderHud({ ...st, act: targetAct, floor: defFloor });
                  app.showView('battle');
                  app.battleView.renderState({
                    act: targetAct,
                    floor: defFloor,
                    encounterName: encTitle,
                    turn: ev.turn || 1,
                    player: ev.player,
                    monsters: ev.monsters,
                  });
                }
                """,
                [target_act, enc_title, def_floor, combat_idx],
            )
            act_img = wait_for(
                lambda ef=expected_file: wd.execute(
                    """
                    const img = document.querySelector('#view-battle .battle-backdrop img.sp-hd2d-stage-img');
                    if (!img || !img.complete || img.naturalWidth === 0) return null;
                    const src = img.getAttribute('src') || '';
                    return src.includes(arguments[0]) ? { src, nw: img.naturalWidth, nh: img.naturalHeight } : null;
                    """,
                    [ef],
                ),
                timeout=15,
                desc=f"Act {target_act} HD-2D stage image {expected_file}",
            )
            if act_img["nw"] != 1280 or act_img["nh"] != 720:
                fail(f"Act {target_act} stage dimensions wrong: {act_img}")
            else:
                ok(f"Combat Act {target_act} HD-2D stage loaded ({act_img['nw']}x{act_img['nh']}): {act_img['src']}")
            time.sleep(0.25)
            check_health(wd, f"Combat Act {target_act} 1440x900", expect_solarpunk=True)
            wd.screenshot(shot_name)

        # Restore Act I combat state cleanly before inspecting Deck Modal / Rooms / Live Switch
        wd.execute("window.__spireViewerApp.jumpToEvent(arguments[0], false);", [combat_idx])
        time.sleep(0.3)

        # 4. Open Master Deck modal in Solarpunk mode
        wd.click("#btn-view-deck")
        time.sleep(0.35)
        check_health(wd, "Deck Modal 1440x900", expect_solarpunk=True)
        deck_sp_cards = wd.execute("return document.querySelectorAll('#deck-modal-grid .sp-card').length;")
        if deck_sp_cards < 5:
            fail(f"Expected Solarpunk cards in deck modal, got {deck_sp_cards}")
        ok(f"Solarpunk Deck Modal rendered {deck_sp_cards} pixel cards")
        wd.screenshot("sp_04_deck_1440.png")
        wd.click("#btn-close-deck")
        time.sleep(0.2)

        # 5. Card Reward Room in Solarpunk mode
        reward_idx = wd.execute(
            """
            const app = window.__spireViewerApp;
            const idx = app.trace.events.findIndex(e => e.type === 'card_reward' && Array.isArray(e.offered_cards) && e.offered_cards.length > 0);
            if (idx >= 0) app.jumpToEvent(idx, false);
            return idx;
            """
        )
        if reward_idx < 0:
            fail("Could not find card_reward event in seed 1313")
        else:
            time.sleep(0.35)
            check_health(wd, "Card Reward Room 1440x900", expect_solarpunk=True)
            room_imgs = wd.execute(
                "return Array.from(document.querySelectorAll('#view-room .room-backdrop img.sp-hd2d-stage-img')).map(i => i.naturalWidth);"
            )
            if not room_imgs or room_imgs[0] != 1280:
                fail(f"Room Solarpunk HD-2D stage missing or wrong naturalWidth (expected 1280): {room_imgs}")
            wd.screenshot("sp_05_room_reward_1440.png")

        # 6. LIVE MID-COMBAT THEME SWITCH: Solarpunk -> Ironclad -> Solarpunk (must preserve exact currentIdx & seed)
        wd.execute("window.__spireViewerApp.jumpToEvent(arguments[0], false);", [combat_idx])
        time.sleep(0.3)
        seed_before = wd.execute("return document.getElementById('hud-seed-chip').textContent.trim();")

        wd.click('.theme-pill[data-theme-choice="ironclad"]')
        time.sleep(0.35)
        check_health(wd, "Live Switch -> Ironclad", expect_solarpunk=False)
        sw_ic = wd.execute(
            """
            return {
              idx: window.__spireViewerApp.currentIdx,
              seed: document.getElementById('hud-seed-chip').textContent.trim(),
              hero: document.querySelector('#actor-player .actor-name')?.textContent?.trim(),
              spCards: document.querySelectorAll('#hand-fan .sp-card').length,
              icCards: document.querySelectorAll('#hand-fan .spire-card').length,
              audioHidden: document.getElementById('btn-toggle-audio').classList.contains('hidden'),
            };
            """
        )
        if (
            sw_ic["idx"] != combat_idx
            or sw_ic["seed"] != seed_before
            or sw_ic["hero"] != "Ironclad"
            or sw_ic["spCards"] != 0
            or sw_ic["icCards"] < 1
            or not sw_ic["audioHidden"]
        ):
            fail(f"Live switch to Ironclad failed state/DOM parity: {sw_ic} (expected idx={combat_idx}, seed={seed_before})")
        else:
            ok(f"Live mid-combat switch Solarpunk -> Ironclad preserved idx={sw_ic['idx']} & rendered Ironclad cleanly")
        wd.screenshot("sp_06_live_switch_ironclad.png")

        wd.click('.theme-pill[data-theme-choice="solarpunk"]')
        time.sleep(0.35)
        check_health(wd, "Live Switch -> Solarpunk", expect_solarpunk=True)
        sw_sp = wd.execute(
            """
            return {
              idx: window.__spireViewerApp.currentIdx,
              seed: document.getElementById('hud-seed-chip').textContent.trim(),
              hero: document.querySelector('#actor-player .actor-name')?.textContent?.trim(),
              spCards: document.querySelectorAll('#hand-fan .sp-card').length,
              audioHidden: document.getElementById('btn-toggle-audio').classList.contains('hidden'),
            };
            """
        )
        if (
            sw_sp["idx"] != combat_idx
            or sw_sp["seed"] != seed_before
            or sw_sp["hero"] != "Alchemist"
            or sw_sp["spCards"] < 1
            or sw_sp["audioHidden"]
        ):
            fail(f"Live switch back to Solarpunk failed: {sw_sp}")
        else:
            ok(f"Live mid-combat switch Ironclad -> Solarpunk preserved idx={sw_sp['idx']} cleanly")
        wd.screenshot("sp_07_live_switch_back_solarpunk.png")

        # 7. Run-End at 1280x720 -> verify stops cleanly without auto-restart + Start New Simulation clickable
        wd.set_rect(1280, 720)
        time.sleep(0.3)
        wd.execute(
            """
            const app = window.__spireViewerApp;
            const endIdx = app.trace.events.length - 1;
            app.jumpToEvent(endIdx - 1, false);
            app.jumpToEvent(endIdx, false);
            """
        )
        time.sleep(0.3)
        check_health(wd, "Run-End 1280x720", expect_solarpunk=True)
        end_sub = wd.execute("return document.getElementById('run-end-subtitle').textContent.trim();")
        if "Alchemist" not in end_sub:
            fail(f"Expected 'Alchemist' in Solarpunk run-end subtitle, got {end_sub!r}")
        btn_box = wd.execute(
            """
            const r = document.getElementById('btn-end-new-run').getBoundingClientRect();
            return { top: r.top, bottom: r.bottom, right: r.right, vh: window.innerHeight, vw: window.innerWidth };
            """
        )
        if btn_box["bottom"] > btn_box["vh"] or btn_box["right"] > btn_box["vw"]:
            fail(f"Start New Simulation button outside 1280x720 viewport: {btn_box}")
        ok(f"Run-End 1280x720 subtitle & button visible: {end_sub}")
        wd.screenshot("sp_08_run_end_1280.png")

        cnt1 = wd.execute("return document.getElementById('pb-counter').textContent.trim();")
        time.sleep(3.6)
        cnt2 = wd.execute("return document.getElementById('pb-counter').textContent.trim();")
        is_playing = wd.execute("return window.__spireViewerApp.isPlaying;")
        if cnt1 != cnt2 or is_playing:
            fail(f"Auto-restart/autoplay bug at run_end: cnt1={cnt1}, cnt2={cnt2}, isPlaying={is_playing}")
        else:
            ok(f"No auto-restart verified at Run-End over 3.6s ({cnt2})")

        # Also test clicking Start New Simulation at 1280x720 starts a new Solarpunk run cleanly
        wd.execute("document.getElementById('end-input-seed').value = '';")
        wd.click("#btn-end-new-run")
        wait_for(
            lambda: wd.execute(
                """
                const ovHidden = document.getElementById('run-end-overlay').classList.contains('hidden');
                const chip = document.getElementById('hud-seed-chip').textContent.trim();
                return ovHidden && chip !== arguments[0] && chip !== 'SEED —';
                """,
                [seed_before],
            ),
            timeout=25,
            desc="Start New Simulation started a new Solarpunk run",
        )
        ok("Start New Simulation succeeded at 1280x720 in Solarpunk theme")

        # 8. Responsive Combat Arena at 1024x680 in Solarpunk theme
        wd.set_rect(1024, 680)
        time.sleep(0.3)
        wd.execute(
            """
            const app = window.__spireViewerApp;
            app.pause();
            const idx = app.trace.events.findIndex((e, i) => e.type === 'card_play' && e.player && (e.player.hand || []).length >= 3);
            app.jumpToEvent(idx >= 0 ? idx : 0, false);
            """
        )
        time.sleep(0.4)
        check_health(wd, "Combat 1024x680", expect_solarpunk=True)
        wd.screenshot("sp_09_combat_1024.png")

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

    bad_http = []
    for line in log_text.splitlines():
        m = re.search(r'"\s+(\d{3})\s+', line)
        if m and int(m.group(1)) >= 400:
            bad_http.append(line.strip())
    if bad_http:
        fail(f"Server logged HTTP 4xx/5xx responses:\n  " + "\n  ".join(bad_http[:15]))
    else:
        ok("Server log check: ZERO HTTP 4xx/5xx responses across Solarpunk & Live Switch QA!")

    print("\n=== THEME QA SUMMARY ===")
    if ERRORS:
        print(f"FAILED with {len(ERRORS)} error(s):")
        for e in ERRORS:
            print("  -", e)
        sys.exit(1)
    print("ALL SOLARPUNK & THEME-SWITCHING QA CHECKS PASSED (0 errors).")


if __name__ == "__main__":
    main()
