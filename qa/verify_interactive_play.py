#!/usr/bin/env python3
"""Zero-dependency QA verification for decoupled Interactive Play Mode + Watch Mode coexistence."""
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERVER = os.path.join(ROOT, "server.py")
PORT = 18771
BASE = f"http://127.0.0.1:{PORT}"


def http_json(method: str, path: str, body: dict | None = None, timeout: float = 20.0):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(
        f"{BASE}{path}",
        data=data,
        method=method,
        headers={"Content-Type": "application/json"} if data is not None else {},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            return exc.code, json.loads(raw)
        except Exception:
            return exc.code, {"raw": raw}


def assert_eq(actual, expected, label):
    if actual != expected:
        raise AssertionError(f"{label}: expected {expected!r}, got {actual!r}")


def main() -> int:
    proc = subprocess.Popen(
        [sys.executable, SERVER, "--port", str(PORT)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        # Wait for health
        ready = False
        for _ in range(40):
            try:
                code, body = http_json("GET", "/api/health", timeout=1.0)
                if code == 200 and body.get("ok") is True:
                    ready = True
                    break
            except Exception:
                time.sleep(0.1)
        if not ready:
            raise RuntimeError("server.py failed to start")
        print("[OK] server.py /api/health ready")

        # 1. Verify Watch Emulation (/api/run) still works identically
        code, trace = http_json("POST", "/api/run", {"seed": "101", "ascension": 0, "agent": "simple"})
        assert_eq(code, 200, "POST /api/run status")
        assert trace["events"][0]["type"] == "run_start"
        assert trace["events"][-1]["type"] == "run_end"
        print(f"[OK] Watch Emulation POST /api/run works ({len(trace['events'])} events, outcome={trace['meta']['outcome']})")

        # 2. Verify Interactive Play session start & multi-floor playthrough
        code, snap = http_json("POST", "/api/session/start", {"seed": "101", "ascension": 0})
        assert_eq(code, 200, "POST /api/session/start status")
        assert snap["ok"] is True
        sid = snap["session_id"]
        assert snap["screen"] == "EVENT_SCREEN" and snap["room_ui"]["is_neow"] is True
        print(f"[OK] Interactive session started (sid={sid[:8]}..., screen={snap['screen']})")

        # Error handling checks
        code_404, _ = http_json("POST", "/api/session/action", {"session_id": "nonexistent", "cmd": "state"})
        assert_eq(code_404, 404, "unknown session returns 404")
        code_400, _ = http_json("POST", "/api/session/action", {"session_id": sid, "cmd": "bogus_cmd"})
        assert_eq(code_400, 400, "unknown cmd returns 400")
        print("[OK] Session error handling (404/400) verified")

        # Play up to 120 player decisions across Neow, Map, Combat, Rewards, Events, Rest, Shop
        screens_seen = {snap["screen"]}
        cards_played = 0
        turns_ended = 0
        battles_won = 0
        floors_reached = 0

        for step in range(120):
            if snap["screen"] == "RUN_END":
                break
            screen = snap["screen"]
            screens_seen.add(screen)
            floors_reached = max(floors_reached, snap["state"]["floor"])

            if screen == "BATTLE":
                b = snap["battle"]
                if b["input_state"] == "CARD_SELECT":
                    cs = b["card_select"]
                    if cs["mode"] == "multi":
                        payload = {"cmd": "battle_multi_select", "indices": []}
                    else:
                        payload = {"cmd": "battle_action", "bits": cs["options"][0]["bits"]}
                else:
                    playable = [c for c in b["player"]["hand"] if c["playable"]]
                    if playable:
                        c = playable[0]
                        bits = c["valid_targets"][0]["bits"] if c["requires_target"] else c["action_bits"]
                        payload = {"cmd": "battle_action", "bits": bits}
                        cards_played += 1
                    else:
                        payload = {"cmd": "battle_action", "bits": b["end_turn_bits"]}
                        turns_ended += 1
            elif screen == "MAP_SCREEN":
                nodes = snap["room_ui"]["selectable_nodes"]
                assert len(nodes) > 0, "MAP_SCREEN had no selectable nodes"
                payload = {"cmd": "game_action", "bits": nodes[0]["bits"]}
            elif screen == "EVENT_SCREEN":
                if snap["room_ui"].get("is_match_keep"):
                    avail = [c["idx"] for c in snap["room_ui"]["grid"] if c["state"] != "matched"]
                    payload = {"cmd": "match_keep", "idx1": avail[0], "idx2": avail[1]}
                else:
                    opts = [o for o in snap["room_ui"]["options"] if o.get("valid", True)]
                    payload = {"cmd": "game_action", "bits": opts[0]["bits"]}
            elif screen in ("REST_ROOM", "TREASURE_ROOM"):
                payload = {"cmd": "game_action", "bits": snap["room_ui"]["options"][0]["bits"]}
            elif screen == "REWARDS":
                ru = snap["room_ui"]
                if ru["gold_rewards"]:
                    payload = {"cmd": "game_action", "bits": ru["gold_rewards"][0]["bits"]}
                elif ru["card_rewards"]:
                    payload = {"cmd": "game_action", "bits": ru["card_rewards"][0]["cards"][0]["bits"]}
                else:
                    payload = {"cmd": "game_action", "bits": ru["proceed_bits"]}
            elif screen == "BOSS_RELIC_REWARDS":
                payload = {"cmd": "game_action", "bits": snap["room_ui"]["relics"][0]["bits"]}
            elif screen == "SHOP_ROOM":
                payload = {"cmd": "game_action", "bits": snap["room_ui"]["leave_bits"]}
            elif screen == "CARD_SELECT":
                payload = {"cmd": "game_action", "bits": snap["room_ui"]["cards"][0]["bits"]}
            else:
                raise AssertionError(f"Unexpected screen: {screen}")

            code, snap = http_json("POST", "/api/session/action", {"session_id": sid, **payload})
            assert_eq(code, 200, f"step {step} ({screen}) status")
            assert snap["ok"] is True, f"step {step} not ok: {snap}"
            for ev in snap.get("delta_events", []):
                if ev.get("type") == "battle_end" and ev.get("outcome") == "VICTORY":
                    battles_won += 1

        assert cards_played > 5, f"Expected >5 cards played, got {cards_played}"
        assert turns_ended >= 1, f"Expected >=1 turns ended, got {turns_ended}"
        assert battles_won >= 1, f"Expected >=1 battle won, got {battles_won}"
        assert "MAP_SCREEN" in screens_seen and "BATTLE" in screens_seen and "REWARDS" in screens_seen
        print(
            f"[OK] Interactive Playthrough passed: floors={floors_reached}, battles_won={battles_won}, "
            f"cards_played={cards_played}, turns_ended={turns_ended}, screens={sorted(screens_seen)}"
        )

        # 3. Close session cleanly
        code, res = http_json("POST", "/api/session/end", {"session_id": sid})
        assert_eq(code, 200, "POST /api/session/end status")
        assert res.get("closed") is True
        code_after, _ = http_json("POST", "/api/session/action", {"session_id": sid, "cmd": "state"})
        assert_eq(code_after, 404, "closed session returns 404")
        print("[OK] Session cleanup verified")
        return 0
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()


if __name__ == "__main__":
    raise SystemExit(main())
