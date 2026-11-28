#!/usr/bin/env python3
"""
Local HTTP server for the Slay the Spire 2D Simulation Viewer.

Endpoints:
  GET  /                 -> web/index.html (and static files from web/)
  GET  /cards/<file>     -> Ironclad SVG cards from ironclad-cards-svg/cards/
  GET  /api/manifest     -> ironclad-cards-svg/manifest.json
  GET  /api/health       -> {"ok": true}
  GET  /api/run?...      -> Run real sts_lightspeed trace & return JSON
  POST /api/run          -> Run real sts_lightspeed trace & return JSON
"""

import argparse
import json
import mimetypes
import os
import subprocess
import sys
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

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path != "/api/run":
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

        self._handle_run(params)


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
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
