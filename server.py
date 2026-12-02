#!/usr/bin/env python3
"""
Local HTTP server for the Slay the Spire 2D Presentation Layer.

Endpoints:
  GET  /                    -> web/index.html (and static files from web/)
  GET  /cards/<file>        -> Ironclad SVG cards from ironclad-cards-svg/cards/
  GET  /api/manifest        -> ironclad-cards-svg/manifest.json
  GET  /api/health          -> {"ok": true}
  GET  /api/run?...         -> Run real sts_lightspeed AI trace & return JSON
  POST /api/run             -> Run real sts_lightspeed AI trace & return JSON
  POST /api/session/start   -> Start interactive playable sts_lightspeed session
  POST /api/session/action  -> Execute player action in interactive session
  POST /api/session/end     -> Close interactive session
"""

import argparse
import atexit
import json
import mimetypes
import os
import subprocess
import sys
import threading
import time
import uuid
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

BASE_DIR = Path(__file__).resolve().parent
WEB_DIR = BASE_DIR / "web"
ENGINE_BIN = BASE_DIR / "engine" / "sts_trace_runner"
CARDS_ROOT = Path(os.environ.get("CARDS_ROOT", str(BASE_DIR / "ironclad-cards-svg")))
CARDS_DIR = CARDS_ROOT / "cards"
MANIFEST_PATH = CARDS_ROOT / "manifest.json"

mimetypes.add_type("image/svg+xml", ".svg")
mimetypes.add_type("application/javascript; charset=utf-8", ".js")
mimetypes.add_type("application/javascript; charset=utf-8", ".mjs")
mimetypes.add_type("text/css; charset=utf-8", ".css")
mimetypes.add_type("application/json; charset=utf-8", ".json")
mimetypes.add_type("font/ttf", ".ttf")
mimetypes.add_type("image/png", ".png")
mimetypes.add_type("image/jpeg", ".jpg")
mimetypes.add_type("image/jpeg", ".jpeg")
mimetypes.add_type("audio/mpeg", ".mp3")
mimetypes.add_type("audio/ogg", ".ogg")


def safe_resolve(root: Path, rel_path: str) -> Path | None:
    """Resolve rel_path under root, preventing directory traversal."""
    cleaned = unquote(rel_path).lstrip("/")
    try:
        root_real = root.resolve(strict=False)
        target = (root_real / cleaned).resolve(strict=False)
        target.relative_to(root_real)
        return target
    except Exception:
        return None


def parse_run_params(params: dict) -> tuple[list[str], str | None]:
    """Validate run parameters and return CLI args for sts_trace_runner."""
    args: list[str] = []

    seed = params.get("seed")
    if isinstance(seed, bool):
        return [], "Invalid seed: must be alphanumeric or uint64"
    if seed is not None and str(seed).strip() != "":
        seed_str = str(seed).strip()
        if len(seed_str) > 32 or not all(c.isalnum() for c in seed_str):
            return [], "Invalid seed: must be alphanumeric or uint64"
        if seed_str.isdigit() and int(seed_str) > (1 << 64) - 1:
            return [], "Invalid seed: numeric seed exceeds 64-bit unsigned integer range"
        args.extend(["--seed", seed_str])

    asc_raw = params.get("ascension", 0)
    if isinstance(asc_raw, bool):
        return [], "Invalid ascension: must be integer 0-20"
    if asc_raw is not None and str(asc_raw).strip() != "":
        try:
            asc = int(asc_raw)
        except (TypeError, ValueError):
            return [], "Invalid ascension: must be integer 0-20"
        if asc < 0 or asc > 20:
            return [], "Invalid ascension: must be between 0 and 20"
        args.extend(["--ascension", str(asc)])

    agent_raw = params.get("agent", "simple")
    if agent_raw is not None and str(agent_raw).strip() != "":
        agent = str(agent_raw).strip().lower()
        if agent not in ("simple", "mcts"):
            return [], "Invalid agent: must be 'simple' or 'mcts'"
        args.extend(["--agent", agent])

    sims_raw = params.get("sims", 200)
    if isinstance(sims_raw, bool):
        return [], "Invalid sims: must be an integer"
    if sims_raw is not None and str(sims_raw).strip() != "":
        try:
            sims = int(sims_raw)
        except (TypeError, ValueError):
            return [], "Invalid sims: must be an integer"
        if sims < 10 or sims > 50000:
            return [], "Invalid sims: must be between 10 and 50000"
        args.extend(["--sims", str(sims)])

    return args, None


def parse_session_params(params: dict) -> tuple[list[str], str | None]:
    """Validate interactive session parameters and return CLI args for sts_trace_runner --interactive."""
    args: list[str] = ["--interactive"]

    seed = params.get("seed")
    if isinstance(seed, bool):
        return [], "Invalid seed: must be alphanumeric or uint64"
    if seed is not None and str(seed).strip() != "":
        seed_str = str(seed).strip()
        if len(seed_str) > 32 or not all(c.isalnum() for c in seed_str):
            return [], "Invalid seed: must be alphanumeric or uint64"
        if seed_str.isdigit() and int(seed_str) > (1 << 64) - 1:
            return [], "Invalid seed: numeric seed exceeds 64-bit unsigned integer range"
        args.extend(["--seed", seed_str])

    asc_raw = params.get("ascension", 0)
    if isinstance(asc_raw, bool):
        return [], "Invalid ascension: must be integer 0-20"
    if asc_raw is not None and str(asc_raw).strip() != "":
        try:
            asc = int(asc_raw)
        except (TypeError, ValueError):
            return [], "Invalid ascension: must be integer 0-20"
        if asc < 0 or asc > 20:
            return [], "Invalid ascension: must be between 0 and 20"
        args.extend(["--ascension", str(asc)])

    return args, None


class InteractiveSession:
    """Manages one persistent sts_trace_runner --interactive subprocess."""

    def __init__(self, session_id: str, proc: subprocess.Popen):
        self.session_id = session_id
        self.proc = proc
        self.lock = threading.Lock()
        self.last_used = time.monotonic()

    def send_command(self, payload: dict) -> dict:
        with self.lock:
            self.last_used = time.monotonic()
            if self.proc.poll() is not None:
                raise RuntimeError("Interactive engine process has already exited")
            assert self.proc.stdin is not None and self.proc.stdout is not None
            line = json.dumps(payload, separators=(",", ":")) + "\n"
            self.proc.stdin.write(line)
            self.proc.stdin.flush()
            resp_line = self.proc.stdout.readline()
            if not resp_line:
                err_txt = ""
                if self.proc.stderr is not None:
                    try:
                        err_txt = self.proc.stderr.read().strip()
                    except Exception:
                        pass
                raise RuntimeError(f"Engine closed stream unexpectedly{': ' + err_txt if err_txt else ''}")
            data = json.loads(resp_line)
            data["session_id"] = self.session_id
            return data

    def close(self) -> None:
        with self.lock:
            if self.proc.poll() is None:
                try:
                    if self.proc.stdin is not None:
                        self.proc.stdin.write('{"cmd":"quit"}\n')
                        self.proc.stdin.flush()
                        self.proc.stdin.close()
                except Exception:
                    pass
                try:
                    self.proc.wait(timeout=1.5)
                except subprocess.TimeoutExpired:
                    self.proc.terminate()
                    try:
                        self.proc.wait(timeout=1.5)
                    except subprocess.TimeoutExpired:
                        self.proc.kill()
            for stream in (self.proc.stdin, self.proc.stdout, self.proc.stderr):
                if stream is not None:
                    try:
                        stream.close()
                    except Exception:
                        pass


class InteractiveSessionManager:
    """Thread-safe registry of live interactive game sessions with idle reaping."""

    MAX_SESSIONS = 16
    IDLE_TTL_SECONDS = 1800.0

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._sessions: dict[str, InteractiveSession] = {}

    def _prune_locked(self) -> None:
        now = time.monotonic()
        stale = [
            sid
            for sid, sess in self._sessions.items()
            if sess.proc.poll() is not None or (now - sess.last_used) > self.IDLE_TTL_SECONDS
        ]
        for sid in stale:
            sess = self._sessions.pop(sid, None)
            if sess is not None:
                sess.close()
        while len(self._sessions) >= self.MAX_SESSIONS:
            oldest_sid = min(self._sessions, key=lambda k: self._sessions[k].last_used)
            sess = self._sessions.pop(oldest_sid, None)
            if sess is not None:
                sess.close()

    def start(self, cli_args: list[str]) -> dict:
        cmd = [str(ENGINE_BIN), *cli_args]
        proc = subprocess.Popen(
            cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            bufsize=1,
        )
        assert proc.stdout is not None
        first_line = proc.stdout.readline()
        if not first_line:
            err_txt = proc.stderr.read().strip() if proc.stderr else ""
            proc.terminate()
            raise RuntimeError(f"Interactive engine failed to start{': ' + err_txt if err_txt else ''}")
        initial = json.loads(first_line)
        sid = uuid.uuid4().hex
        sess = InteractiveSession(sid, proc)
        with self._lock:
            self._prune_locked()
            self._sessions[sid] = sess
        initial["session_id"] = sid
        return initial

    def action(self, session_id: str, payload: dict) -> dict | None:
        with self._lock:
            sess = self._sessions.get(session_id)
        if sess is None:
            return None
        return sess.send_command(payload)

    def end(self, session_id: str) -> bool:
        with self._lock:
            sess = self._sessions.pop(session_id, None)
        if sess is None:
            return False
        sess.close()
        return True

    def close_all(self) -> None:
        with self._lock:
            sessions = list(self._sessions.values())
            self._sessions.clear()
        for sess in sessions:
            sess.close()


SESSION_MANAGER = InteractiveSessionManager()
atexit.register(SESSION_MANAGER.close_all)


class STSViewerHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, format: str, *args) -> None:
        sys.stderr.write(f"[sts-viewer] {self.address_string()} - {format % args}\n")

    def _send_bytes(
        self,
        body: bytes,
        content_type: str,
        status: int = HTTPStatus.OK,
        cache_control: str | None = None,
    ) -> None:
        try:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type")
            if cache_control:
                self.send_header("Cache-Control", cache_control)
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _send_json(
        self,
        obj: dict,
        status: int = HTTPStatus.OK,
        cache_control: str = "no-store",
    ) -> None:
        body = json.dumps(obj, separators=(",", ":")).encode("utf-8")
        self._send_bytes(body, "application/json; charset=utf-8", status, cache_control)

    def _serve_file(self, path: Path, cache_control: str = "no-cache") -> None:
        if not path.is_file():
            self._send_json({"ok": False, "error": "Not found"}, HTTPStatus.NOT_FOUND)
            return
        ctype, _ = mimetypes.guess_type(str(path))
        if not ctype:
            ctype = "application/octet-stream"
        elif ctype.startswith("text/") and "charset" not in ctype:
            ctype = f"{ctype}; charset=utf-8"
        try:
            data = path.read_bytes()
        except OSError as exc:
            self._send_json(
                {"ok": False, "error": f"Failed to read file: {exc}"},
                HTTPStatus.INTERNAL_SERVER_ERROR,
            )
            return
        self._send_bytes(data, ctype, HTTPStatus.OK, cache_control)

    def _handle_run(self, params: dict) -> None:
        if not ENGINE_BIN.is_file() or not os.access(ENGINE_BIN, os.X_OK):
            self._send_json(
                {"ok": False, "error": f"Engine binary not found or not executable: {ENGINE_BIN}"},
                HTTPStatus.INTERNAL_SERVER_ERROR,
            )
            return

        cli_args, err = parse_run_params(params)
        if err:
            self._send_json({"ok": False, "error": err}, HTTPStatus.BAD_REQUEST)
            return

        cmd = [str(ENGINE_BIN), *cli_args]
        try:
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=False,
                timeout=60,
                check=False,
            )
        except subprocess.TimeoutExpired:
            self._send_json(
                {"ok": False, "error": "Simulation timed out after 60s"},
                HTTPStatus.GATEWAY_TIMEOUT,
            )
            return
        except OSError as exc:
            self._send_json(
                {"ok": False, "error": f"Failed to launch engine: {exc}"},
                HTTPStatus.INTERNAL_SERVER_ERROR,
            )
            return

        if proc.returncode != 0:
            err_msg = proc.stderr.decode("utf-8", errors="replace").strip() or f"Exit code {proc.returncode}"
            status = HTTPStatus.BAD_REQUEST if proc.returncode == 2 else HTTPStatus.INTERNAL_SERVER_ERROR
            self._send_json(
                {"ok": False, "error": f"Engine failed: {err_msg}"},
                status,
            )
            return

        out = proc.stdout.strip()
        if not out or not out.startswith(b"{"):
            self._send_json(
                {"ok": False, "error": "Engine returned invalid JSON output"},
                HTTPStatus.INTERNAL_SERVER_ERROR,
            )
            return

        self._send_bytes(out, "application/json; charset=utf-8", HTTPStatus.OK, "no-store")

    def do_OPTIONS(self) -> None:
        self._send_bytes(b"", "text/plain; charset=utf-8", HTTPStatus.NO_CONTENT)

    def do_HEAD(self) -> None:
        self.do_GET()

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/api/health":
            self._send_json({"ok": True}, HTTPStatus.OK, "no-store")
            return

        if path == "/api/manifest":
            self._serve_file(MANIFEST_PATH, cache_control="public, max-age=300")
            return

        if path == "/api/run":
            qs = parse_qs(parsed.query)
            params = {k: v[-1] for k, v in qs.items() if v}
            self._handle_run(params)
            return

        if path.startswith("/cards/"):
            rel = path[len("/cards/"):]
            target = safe_resolve(CARDS_DIR, rel)
            if target is None:
                self._send_json({"ok": False, "error": "Forbidden"}, HTTPStatus.FORBIDDEN)
                return
            self._serve_file(target, cache_control="public, max-age=3600")
            return

        # Serve frontend static files from web/
        rel_web = "index.html" if path in ("", "/") else path.lstrip("/")
        target = safe_resolve(WEB_DIR, rel_web)
        if target is None:
            self._send_json({"ok": False, "error": "Forbidden"}, HTTPStatus.FORBIDDEN)
            return
        if target.is_dir():
            target = target / "index.html"
        cache_ctrl = "public, max-age=3600" if rel_web.startswith("assets/solarpunk/") else "no-cache"
        self._serve_file(target, cache_control=cache_ctrl)

    def _handle_session_start(self, params: dict) -> None:
        if not ENGINE_BIN.is_file() or not os.access(ENGINE_BIN, os.X_OK):
            self._send_json(
                {"ok": False, "error": f"Engine binary not found or not executable: {ENGINE_BIN}"},
                HTTPStatus.INTERNAL_SERVER_ERROR,
            )
            return

        cli_args, err = parse_session_params(params)
        if err:
            self._send_json({"ok": False, "error": err}, HTTPStatus.BAD_REQUEST)
            return

        try:
            state = SESSION_MANAGER.start(cli_args)
        except Exception as exc:
            self._send_json(
                {"ok": False, "error": f"Failed to start interactive session: {exc}"},
                HTTPStatus.INTERNAL_SERVER_ERROR,
            )
            return

        self._send_json(state, HTTPStatus.OK, "no-store")

    def _handle_session_action(self, params: dict) -> None:
        sid = params.get("session_id")
        if not isinstance(sid, str) or not sid.strip():
            self._send_json({"ok": False, "error": "Missing or invalid session_id"}, HTTPStatus.BAD_REQUEST)
            return

        cmd = params.get("cmd")
        allowed_cmds = {
            "state",
            "game_action",
            "battle_action",
            "battle_multi_select",
            "drink_potion",
            "discard_potion",
            "match_keep",
        }
        if not isinstance(cmd, str) or cmd not in allowed_cmds:
            self._send_json({"ok": False, "error": f"Invalid cmd: {cmd!r}"}, HTTPStatus.BAD_REQUEST)
            return

        engine_payload: dict = {"cmd": cmd}
        for field in ("bits", "indices", "slot", "idx1", "idx2"):
            if field in params:
                engine_payload[field] = params[field]

        try:
            state = SESSION_MANAGER.action(sid, engine_payload)
        except Exception as exc:
            self._send_json(
                {"ok": False, "error": f"Session error: {exc}"},
                HTTPStatus.INTERNAL_SERVER_ERROR,
            )
            return

        if state is None:
            self._send_json(
                {"ok": False, "error": "Session not found or expired"},
                HTTPStatus.NOT_FOUND,
            )
            return

        status = HTTPStatus.OK if state.get("ok", True) else HTTPStatus.BAD_REQUEST
        self._send_json(state, status, "no-store")

    def _handle_session_end(self, params: dict) -> None:
        sid = params.get("session_id")
        if not isinstance(sid, str) or not sid.strip():
            self._send_json({"ok": False, "error": "Missing or invalid session_id"}, HTTPStatus.BAD_REQUEST)
            return
        closed = SESSION_MANAGER.end(sid)
        self._send_json({"ok": True, "closed": closed}, HTTPStatus.OK, "no-store")

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        valid_post_paths = {
            "/api/run",
            "/api/session/start",
            "/api/session/action",
            "/api/session/end",
        }
        if parsed.path not in valid_post_paths:
            self._send_json({"ok": False, "error": "Not found"}, HTTPStatus.NOT_FOUND)
            return

        length = 0
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self._send_json({"ok": False, "error": "Invalid Content-Length"}, HTTPStatus.BAD_REQUEST)
            return
        if length < 0:
            self._send_json({"ok": False, "error": "Invalid Content-Length"}, HTTPStatus.BAD_REQUEST)
            return

        params: dict = {}
        if length > 0:
            if length > 65536:
                self._send_json({"ok": False, "error": "Request body too large"}, HTTPStatus.REQUEST_ENTITY_TOO_LARGE)
                return
            raw = self.rfile.read(length)
            try:
                decoded = json.loads(raw.decode("utf-8"))
                if not isinstance(decoded, dict):
                    raise ValueError("JSON body must be an object")
                params = decoded
            except Exception as exc:
                self._send_json({"ok": False, "error": f"Invalid JSON body: {exc}"}, HTTPStatus.BAD_REQUEST)
                return

        if parsed.path == "/api/run":
            self._handle_run(params)
        elif parsed.path == "/api/session/start":
            self._handle_session_start(params)
        elif parsed.path == "/api/session/action":
            self._handle_session_action(params)
        elif parsed.path == "/api/session/end":
            self._handle_session_end(params)


class ReusableThreadingHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True


def main() -> int:
    env_port = os.environ.get("PORT", "8765")
    try:
        default_port = int(env_port)
    except ValueError:
        default_port = 8765

    parser = argparse.ArgumentParser(description="Slay the Spire 2D Viewer Server")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=default_port, help="Port to listen on (default: $PORT or 8765)")
    args = parser.parse_args()

    server = ReusableThreadingHTTPServer((args.host, args.port), STSViewerHandler)
    print(f"STS 2D Viewer server listening on http://{args.host}:{args.port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...", flush=True)
    finally:
        SESSION_MANAGER.close_all()
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
