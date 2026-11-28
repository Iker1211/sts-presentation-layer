#!/usr/bin/env python3
"""Independent QA verification for engine/sts_trace_runner and server.py."""
import json
import os
import subprocess
import sys
import time
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNNER = os.path.join(ROOT, "engine", "sts_trace_runner")
SERVER = os.path.join(ROOT, "server.py")
CARDS_DIR = os.path.join(ROOT, "ironclad-cards-svg", "cards")
MANIFEST_PATH = os.path.join(ROOT, "ironclad-cards-svg", "manifest.json")

with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
    MANIFEST = json.load(f)
MANIFEST_IDS = {c["enum_id"] for c in MANIFEST["cards"]}
SVG_FILES = set(os.listdir(CARDS_DIR))

ERRORS = []


def fail(msg):
    ERRORS.append(msg)
    print(f"[FAIL] {msg}")


def ok(msg):
    print(f"[OK]   {msg}")


def check_card(card, ctx, stats):
    if not isinstance(card, dict):
        fail(f"{ctx}: card is not a dict: {card!r}")
        return
    for k in ("enum_id", "name", "upgraded", "cost", "type", "color"):
        if k not in card:
            fail(f"{ctx}: card missing field '{k}': {card}")
            return
    eid = card["enum_id"]
    color = card["color"]
    if color == "RED":
        stats["red_cards"] += 1
        fname = eid.lower() + ".svg"
        if fname not in SVG_FILES:
            fail(f"{ctx}: RED card enum_id={eid} -> missing SVG {fname}")
        if eid not in MANIFEST_IDS:
            fail(f"{ctx}: RED card enum_id={eid} not in manifest.json")
    else:
        stats["other_cards"].add((eid, color, card["type"]))


def validate_trace(trace, label, expected_asc=None, expected_agent=None, expected_seed=None):
    stats = {"red_cards": 0, "other_cards": set(), "event_types": set()}
    for k in ("meta", "maps", "events"):
        if k not in trace:
            fail(f"{label}: missing top-level key '{k}'")
            return stats

    meta = trace["meta"]
    for k in (
        "seed", "seed_str", "ascension", "agent", "character",
        "outcome", "final_floor", "final_act", "total_turns",
        "total_cards_played", "duration_ms"
    ):
        if k not in meta:
            fail(f"{label}: meta missing '{k}'")

    if meta.get("character") != "IRONCLAD":
        fail(f"{label}: unexpected character {meta.get('character')}")
    if meta.get("outcome") not in ("VICTORY", "DEFEAT"):
        fail(f"{label}: unexpected outcome {meta.get('outcome')}")
    if expected_asc is not None and meta.get("ascension") != expected_asc:
        fail(f"{label}: ascension mismatch {meta.get('ascension')} != {expected_asc}")
    if expected_agent is not None and meta.get("agent") != expected_agent:
        fail(f"{label}: agent mismatch {meta.get('agent')} != {expected_agent}")
    if expected_seed is not None and meta.get("seed") != expected_seed:
        fail(f"{label}: seed mismatch {meta.get('seed')} != {expected_seed}")

    maps = trace["maps"]
    if not isinstance(maps, list) or len(maps) == 0:
        fail(f"{label}: maps empty or not list")
    else:
        for m in maps:
            for k in ("act", "boss", "boss_name", "nodes", "edges"):
                if k not in m:
                    fail(f"{label}: map missing '{k}'")
            if not m.get("nodes"):
                fail(f"{label}: act {m.get('act')} has empty nodes")

    events = trace["events"]
    if not isinstance(events, list) or len(events) < 3:
        fail(f"{label}: events empty or too short ({len(events) if isinstance(events, list) else type(events)})")
        return stats

    if events[0].get("type") != "run_start":
        fail(f"{label}: first event is {events[0].get('type')}, expected run_start")
    if events[-1].get("type") != "run_end":
        fail(f"{label}: last event is {events[-1].get('type')}, expected run_end")

    battle_starts = 0
    battle_ends = 0
    card_plays = 0

    for i, ev in enumerate(events):
        if ev.get("seq") != i:
            fail(f"{label}: event[{i}] has seq={ev.get('seq')} (expected {i})")
            break
        t = ev.get("type")
        stats["event_types"].add(t)
        if t == "battle_start":
            battle_starts += 1
        elif t == "battle_end":
            battle_ends += 1
        elif t == "card_play":
            card_plays += 1
            if "card" in ev:
                check_card(ev["card"], f"{label} seq={i} card_play", stats)

        # Check deck / hand / offered_cards / picked_card
        for list_key in ("deck", "offered_cards"):
            if isinstance(ev.get(list_key), list):
                for c in ev[list_key]:
                    check_card(c, f"{label} seq={i} {t}.{list_key}", stats)
        if isinstance(ev.get("picked_card"), dict):
            check_card(ev["picked_card"], f"{label} seq={i} {t}.picked_card", stats)
        player = ev.get("player")
        if isinstance(player, dict) and isinstance(player.get("hand"), list):
            for c in player["hand"]:
                check_card(c, f"{label} seq={i} {t}.player.hand", stats)

        # Check monster idx consistency on monster_turn
        if t == "monster_turn":
            midx = ev.get("monster_idx")
            mids = {m.get("idx") for m in ev.get("monsters", [])}
            if midx not in mids:
                fail(f"{label} seq={i}: monster_turn monster_idx={midx} not in monsters {mids}")

    if battle_starts == 0:
        fail(f"{label}: zero battle_start events")
    if battle_starts != battle_ends:
        fail(f"{label}: battle_starts ({battle_starts}) != battle_ends ({battle_ends})")
    if card_plays == 0:
        fail(f"{label}: zero card_play events")

    # Meta consistency with run_end
    re = events[-1]
    if re.get("outcome") != meta.get("outcome"):
        fail(f"{label}: run_end outcome {re.get('outcome')} != meta outcome {meta.get('outcome')}")
    if re.get("final_floor") != meta.get("final_floor"):
        fail(f"{label}: run_end final_floor {re.get('final_floor')} != meta {meta.get('final_floor')}")

    return stats


def run_cli_tests():
    print("=== 1. CLI Engine Tests (14 runs: A0/A20, simple/mcts, random seeds) ===")
    cases = [
        ("A0-simple-101", ["--seed", "101", "--ascension", "0", "--agent", "simple"], 0, "simple", 101),
        ("A0-simple-202", ["--seed", "202", "--ascension", "0", "--agent", "simple"], 0, "simple", 202),
        ("A0-simple-303", ["--seed", "303", "--ascension", "0", "--agent", "simple"], 0, "simple", 303),
        ("A0-simple-1313", ["--seed", "1313", "--ascension", "0", "--agent", "simple"], 0, "simple", 1313),
        ("A20-simple-404", ["--seed", "404", "--ascension", "20", "--agent", "simple"], 20, "simple", 404),
        ("A20-simple-505", ["--seed", "505", "--ascension", "20", "--agent", "simple"], 20, "simple", 505),
        ("A20-simple-606", ["--seed", "606", "--ascension", "20", "--agent", "simple"], 20, "simple", 606),
        ("A0-mcts-707", ["--seed", "707", "--ascension", "0", "--agent", "mcts", "--sims", "150"], 0, "mcts", 707),
        ("A0-mcts-808", ["--seed", "808", "--ascension", "0", "--agent", "mcts", "--sims", "150"], 0, "mcts", 808),
        ("A0-mcts-909", ["--seed", "909", "--ascension", "0", "--agent", "mcts", "--sims", "200"], 0, "mcts", 909),
        ("A20-mcts-1010", ["--seed", "1010", "--ascension", "20", "--agent", "mcts", "--sims", "150"], 20, "mcts", 1010),
        ("A20-mcts-1111", ["--seed", "1111", "--ascension", "20", "--agent", "mcts", "--sims", "150"], 20, "mcts", 1111),
        ("Rand-1", [], 0, "simple", None),
        ("Rand-2", [], 0, "simple", None),
    ]

    all_event_types = set()
    total_red_cards = 0
    all_other_cards = set()
    rand_seeds = []

    for label, args, exp_asc, exp_agent, exp_seed in cases:
        t0 = time.time()
        proc = subprocess.run([RUNNER] + args, capture_output=True, text=True, timeout=60)
        elapsed = int((time.time() - t0) * 1000)
        if proc.returncode != 0:
            fail(f"{label}: non-zero exit {proc.returncode}: stderr={proc.stderr[:300]}")
            continue
        try:
            trace = json.loads(proc.stdout)
        except Exception as e:
            fail(f"{label}: invalid JSON: {e}")
            continue
        st = validate_trace(trace, label, exp_asc, exp_agent, exp_seed)
        all_event_types |= st["event_types"]
        total_red_cards += st["red_cards"]
        all_other_cards |= st["other_cards"]
        meta = trace["meta"]
        if label.startswith("Rand-"):
            rand_seeds.append(meta["seed"])
        ok(
            f"{label}: outcome={meta['outcome']} act={meta['final_act']} floor={meta['final_floor']} "
            f"events={len(trace['events'])} maps={len(trace['maps'])} turns={meta['total_turns']} "
            f"cards={meta['total_cards_played']} wall={elapsed}ms"
        )

    if len(rand_seeds) == 2 and rand_seeds[0] == rand_seeds[1]:
        fail(f"Two default random runs produced identical seed: {rand_seeds}")
    elif len(rand_seeds) == 2:
        ok(f"Default random seeds distinct: {rand_seeds[0]} vs {rand_seeds[1]}")

    print(f"Summary: total RED card checks={total_red_cards}, non-RED unique cards={len(all_other_cards)}, event types observed={sorted(all_event_types)}")


def run_server_tests():
    print("\n=== 2. HTTP API Tests (server.py on port 18766) ===")
    port = 18766
    base = f"http://127.0.0.1:{port}"
    proc = subprocess.Popen(
        [sys.executable, SERVER, "--port", str(port)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        # Wait for health
        ready = False
        for _ in range(40):
            try:
                r = requests.get(f"{base}/api/health", timeout=1)
                if r.status_code == 200 and r.json().get("ok") is True:
                    ready = True
                    break
            except Exception:
                time.sleep(0.1)
        if not ready:
            fail("server.py failed to start or /api/health did not return {ok: true}")
            return
        ok("GET /api/health -> 200 {'ok': true}")

        # /api/manifest
        r = requests.get(f"{base}/api/manifest", timeout=5)
        if r.status_code != 200:
            fail(f"GET /api/manifest -> {r.status_code}")
        else:
            m = r.json()
            if len(m.get("cards", [])) != 75:
                fail(f"GET /api/manifest expected 75 cards, got {len(m.get('cards', []))}")
            else:
                ok("GET /api/manifest -> 200 (75 cards)")

        # /cards/strike_red.svg
        r = requests.get(f"{base}/cards/strike_red.svg", timeout=5)
        if r.status_code != 200 or "<svg" not in r.text:
            fail(f"GET /cards/strike_red.svg -> {r.status_code}, len={len(r.text)}")
        else:
            ok(f"GET /cards/strike_red.svg -> 200 ({r.headers.get('Content-Type')}, {len(r.text)} bytes)")

        # Path traversal guard
        r = requests.get(f"{base}/cards/..%2F..%2Fetc%2Fpasswd", timeout=5)
        if r.status_code == 200:
            fail("Path traversal on /cards/ returned 200!")
        else:
            ok(f"Path traversal guard on /cards/ -> {r.status_code}")

        # POST /api/run x2 distinct seeds
        r1 = requests.post(f"{base}/api/run", json={}, timeout=30)
        r2 = requests.post(f"{base}/api/run", json={}, timeout=30)
        if r1.status_code != 200 or r2.status_code != 200:
            fail(f"POST /api/run failed: {r1.status_code}, {r2.status_code}")
        else:
            t1, t2 = r1.json(), r2.json()
            cc1 = r1.headers.get("Cache-Control", "")
            if "no-store" not in cc1.lower():
                fail(f"POST /api/run missing Cache-Control: no-store (got {cc1!r})")
            validate_trace(t1, "POST /api/run #1")
            validate_trace(t2, "POST /api/run #2")
            if t1["meta"]["seed"] == t2["meta"]["seed"]:
                fail(f"Two POST /api/run calls returned identical seed {t1['meta']['seed']}")
            else:
                ok(f"POST /api/run x2 -> distinct seeds ({t1['meta']['seed']} vs {t2['meta']['seed']}), Cache-Control={cc1}")

        # POST /api/run with explicit params (A20 mcts)
        r3 = requests.post(f"{base}/api/run", json={"seed": 777, "ascension": 20, "agent": "mcts", "sims": 100}, timeout=60)
        if r3.status_code != 200:
            fail(f"POST /api/run A20 mcts -> {r3.status_code}: {r3.text[:200]}")
        else:
            t3 = r3.json()
            validate_trace(t3, "POST /api/run A20 mcts", 20, "mcts", 777)
            ok(f"POST /api/run A20 mcts seed=777 -> 200 ({t3['meta']['outcome']} floor {t3['meta']['final_floor']})")

        # GET /api/run
        r4 = requests.get(f"{base}/api/run?seed=1313&ascension=0&agent=simple", timeout=30)
        if r4.status_code != 200:
            fail(f"GET /api/run -> {r4.status_code}")
        else:
            t4 = r4.json()
            validate_trace(t4, "GET /api/run seed=1313", 0, "simple", 1313)
            ok(f"GET /api/run seed=1313 -> 200 ({t4['meta']['outcome']} floor {t4['meta']['final_floor']})")

        # Invalid params
        r5 = requests.post(f"{base}/api/run", json={"ascension": 25}, timeout=5)
        if r5.status_code != 400:
            fail(f"POST /api/run invalid ascension expected 400, got {r5.status_code}")
        else:
            ok(f"POST /api/run invalid ascension -> 400 ({r5.text.strip()})")

        # GET / (note: web/index.html may not exist yet while frontend builds; report status)
        r_root = requests.get(f"{base}/", timeout=5)
        print(f"[INFO] GET / -> {r_root.status_code} ({len(r_root.text)} bytes)")

    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


def main():
    run_cli_tests()
    run_server_tests()
    print("\n=== SUMMARY ===")
    if ERRORS:
        print(f"FAILED with {len(ERRORS)} error(s):")
        for e in ERRORS:
            print("  -", e)
        sys.exit(1)
    else:
        print("ALL ENGINE & API CHECKS PASSED (0 errors).")
        sys.exit(0)


if __name__ == "__main__":
    main()
