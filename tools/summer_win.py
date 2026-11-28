#!/usr/bin/env python3
"""WSL2 bridge for Windows Summer Engine CLI (`Summer.exe` 0.8.6 + CLI v4.8.0)."""
import json
import os
import re
import subprocess
import sys

WIN_NODE = os.environ.get("SUMMER_WIN_NODE", r"/mnt/c/Users/<USER>/.summer/runtime/node-v22.23.4/node.exe")
WIN_SUMMER = os.environ.get("SUMMER_WIN_CLI", r"C:\Users\<USER>\.summer\runtime\cli\node_modules\summer-engine\dist\bin\summer.js")
DEFAULT_WIN_CWD = os.environ.get("SUMMER_WIN_CWD", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEFAULT_PROJECT_WIN = os.environ.get("SUMMER_PROJECT_WIN", r"C:\path\to\summer-3d-stage")
DEFAULT_PROJECT_WSL = os.environ.get(
    "SUMMER_PROJECT_WSL",
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "summer-3d-stage"),
)


def win_to_wsl(path: str) -> str:
    """Convert a Windows drive path like C:\\foo\\bar.png to /mnt/c/foo/bar.png."""
    if not path:
        return path
    m = re.match(r"^([A-Za-z]):[\\/](.*)$", path.strip())
    if m:
        drive = m.group(1).lower()
        rest = m.group(2).replace("\\", "/")
        return f"/mnt/{drive}/{rest}"
    return path


def wsl_to_win(path: str) -> str:
    """Convert a WSL /mnt/c/foo/bar path to C:\\foo\\bar."""
    if not path:
        return path
    m = re.match(r"^/mnt/([a-zA-Z])/(.*)$", path.strip())
    if m:
        drive = m.group(1).upper()
        rest = m.group(2).replace("/", "\\")
        return f"{drive}:\\{rest}"
    return path


def run_summer(args, cwd=None, timeout=60, project_win=DEFAULT_PROJECT_WIN):
    """Run Windows summer-engine CLI safely from WSL2 with stdin closed."""
    if cwd is None:
        cwd = DEFAULT_PROJECT_WSL if os.path.isdir(DEFAULT_PROJECT_WSL) else DEFAULT_WIN_CWD
    env = os.environ.copy()
    if project_win and "SUMMER_ENGINE_PROJECT" not in env:
        env["SUMMER_ENGINE_PROJECT"] = project_win
    cmd = [WIN_NODE, WIN_SUMMER, *args]
    res = subprocess.run(
        cmd,
        cwd=cwd,
        env=env,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    return res


def run_summer_json(args, cwd=None, timeout=90, project_win=DEFAULT_PROJECT_WIN):
    """Run a Summer CLI command with `--json` and parse JSON stdout."""
    full_args = list(args)
    if "--json" not in full_args:
        full_args.append("--json")
    res = run_summer(full_args, cwd=cwd, timeout=timeout, project_win=project_win)
    raw = (res.stdout or "").strip()
    if not raw:
        return {
            "ok": False,
            "returncode": res.returncode,
            "stdout": res.stdout,
            "stderr": res.stderr,
        }
    try:
        # Handle leading non-JSON lines if any
        first_brace = raw.find("{")
        if first_brace > 0:
            raw = raw[first_brace:]
        parsed = json.loads(raw)
        if isinstance(parsed, dict):
            parsed["_returncode"] = res.returncode
            if res.stderr and not parsed.get("ok", True):
                parsed["_stderr"] = res.stderr.strip()
        return parsed
    except json.JSONDecodeError:
        return {
            "ok": False,
            "returncode": res.returncode,
            "stdout": res.stdout,
            "stderr": res.stderr,
        }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: summer_win.py <summer-args...>", file=sys.stderr)
        sys.exit(2)
    r = run_summer(sys.argv[1:])
    if r.stdout:
        sys.stdout.write(r.stdout)
    if r.stderr:
        sys.stderr.write(r.stderr)
    sys.exit(r.returncode)
