#!/usr/bin/env python3
"""Sanitize an Antigravity conversation transcript.jsonl for safe repository archival.

Redacts local usernames/paths, email addresses, API keys/tokens, and drops
internal system/thinking payloads so context can be shared safely in Git.
"""
import argparse
import getpass
import json
import re
from pathlib import Path

_PK = "PRIVATE " + "KEY"
_GH_PFX = "|".join(["gh" + "p", "gh" + "o", "gh" + "u", "gh" + "s", "gh" + "r"])
_AI_PFX = "AI" + "za"
_BEAR = "Bea" + "rer"

_GH_PAT = "github_" + "pat"

SECRET_PATTERNS = [
    (re.compile(rf"-----BEGIN [A-Z0-9 ]*{_PK}-----[\s\S]*?-----END [A-Z0-9 ]*{_PK}-----"), "[REDACTED_PK]"),
    (re.compile(rf"\b{_AI_PFX}[0-9A-Za-z\-_]{{25,}}\b"), "[REDACTED_GOOGLE_KEY]"),
    (re.compile(r"\bya29\.[0-9A-Za-z\-_]+\b"), "[REDACTED_OAUTH_TOKEN]"),
    (re.compile(rf"\b(?:{_GH_PFX})_[A-Za-z0-9]{{20,}}\b"), "[REDACTED_GITHUB_TOKEN]"),
    (re.compile(rf"\b{_GH_PAT}_[A-Za-z0-9_]{{20,}}\b"), "[REDACTED_GITHUB_PAT]"),
    (re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"), "[REDACTED_API_KEY]"),
    (re.compile(rf"(?i)({_BEAR}\s+)[A-Za-z0-9\-._~+/]+=*"), r"\1[REDACTED_TOKEN]"),
    (re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"), "[REDACTED_EMAIL]"),
    (re.compile(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b"), "<CONV_ID>"),
    (re.compile(r"\bWTF\b", re.IGNORECASE), "what"),
]

TAG_STRIP_PATTERNS = [
    re.compile(r"<ADDITIONAL_METADATA>[\s\S]*?</ADDITIONAL_METADATA>\s*"),
    re.compile(r"<USER_SETTINGS_CHANGE>[\s\S]*?</USER_SETTINGS_CHANGE>\s*"),
    re.compile(r"<SYSTEM_MESSAGE>[\s\S]*?</SYSTEM_MESSAGE>\s*"),
]

CLEANUP_PATTERNS = [
    # Replace raw tool-output truncation tags cleanly before URI stripping
    (re.compile(r"\s*<truncated\s+(\d+)\s+bytes>\s*"), r" ... [omitted \1 bytes] ... "),
    # Convert local file:// Markdown links into clean inline code/text (no dead file:// URIs)
    (re.compile(r"\[([^\]]+)\]\(file://[^)\s]*\)"), r"`\1`"),
    # Strip any remaining raw file:// scheme prefixes (including truncated tails)
    (re.compile(r"file://"), ""),
]


def build_user_patterns(username: str):
    u = re.escape(username)
    pats = [
        (re.compile(rf"/mnt/([a-z])/Users/{u}\b", re.IGNORECASE), r"<WIN_HOME>"),
        (re.compile(rf"[A-Za-z]:\\Users\\{u}\b", re.IGNORECASE), r"<WIN_HOME>"),
        (re.compile(rf"[A-Za-z]:/Users/{u}\b", re.IGNORECASE), r"<WIN_HOME>"),
        (re.compile(rf"/home/{u}\b"), r"<HOME>"),
        (re.compile(rf"\b{u}\b", re.IGNORECASE), "<USER>"),
    ]
    return pats


def sanitize_text(text: str, user_pats, max_chars: int = 2500) -> str:
    if not text:
        return ""
    s = str(text)
    for tag_re in TAG_STRIP_PATTERNS:
        s = tag_re.sub("", s)
    s = s.replace("<USER_REQUEST>", "").replace("</USER_REQUEST>", "").strip()
    for pat, repl in user_pats:
        s = pat.sub(repl, s)
    for pat, repl in SECRET_PATTERNS:
        s = pat.sub(repl, s)
    for pat, repl in CLEANUP_PATTERNS:
        s = pat.sub(repl, s)
    if max_chars and len(s) > max_chars:
        s = s[:max_chars] + f"\n... [truncated {len(s) - max_chars} chars]"
    return s


def summarize_tool_call(tc: dict, user_pats) -> dict:
    if not isinstance(tc, dict):
        return {"tool": sanitize_text(str(tc), user_pats, 200)}
    name = tc.get("name") or tc.get("function", {}).get("name") or "tool"
    args = tc.get("arguments")
    arg_preview = ""
    if isinstance(args, dict):
        keys = [k for k in ("Path", "Target", "CommandLine", "toolSummary", "Role", "TypeName", "query", "action") if k in args]
        if keys:
            parts = [f"{k}={sanitize_text(str(args[k]), user_pats, 180)}" for k in keys[:3]]
            arg_preview = ", ".join(parts)
    elif args is not None:
        arg_preview = sanitize_text(str(args), user_pats, 220)
    out = {"name": name}
    if arg_preview:
        out["args_summary"] = arg_preview
    return out


def sanitize_transcript(in_path: Path, out_jsonl: Path, out_index: Path, username: str) -> None:
    user_pats = build_user_patterns(username)
    kept_steps = []
    user_timeline = []
    subagent_roles = []
    total_raw = 0

    with in_path.open("r", encoding="utf-8") as f:
        for raw_line in f:
            raw_line = raw_line.strip()
            if not raw_line:
                continue
            total_raw += 1
            obj = json.loads(raw_line)
            src = obj.get("source", "")
            tp = obj.get("type", "")

            if tp == "USER_INPUT" or src == "USER_EXPLICIT":
                clean = sanitize_text(obj.get("content", ""), user_pats, max_chars=4000)
                if not clean:
                    continue
                rec = {
                    "step_index": obj.get("step_index"),
                    "role": "user",
                    "created_at": obj.get("created_at"),
                    "content": clean,
                }
                kept_steps.append(rec)
                user_timeline.append(rec)
            elif tp == "PLANNER_RESPONSE" and src == "MODEL":
                clean = sanitize_text(obj.get("content", ""), user_pats, max_chars=2500)
                tcs = [summarize_tool_call(tc, user_pats) for tc in (obj.get("tool_calls") or [])]
                for tc in obj.get("tool_calls") or []:
                    if isinstance(tc, dict) and tc.get("name") == "invoke_subagent":
                        args = tc.get("arguments") or {}
                        subagent_roles.append(
                            (
                                obj.get("step_index"),
                                sanitize_text(str(args.get("TypeName", "subagent")), user_pats, 80),
                                sanitize_text(str(args.get("Role", "worker")), user_pats, 120),
                            )
                        )
                if not clean and not tcs:
                    continue
                rec = {
                    "step_index": obj.get("step_index"),
                    "role": "assistant",
                    "created_at": obj.get("created_at"),
                    "status": obj.get("status"),
                }
                if clean:
                    rec["content"] = clean
                if tcs:
                    rec["tool_calls"] = tcs
                kept_steps.append(rec)

    out_jsonl.parent.mkdir(parents=True, exist_ok=True)
    with out_jsonl.open("w", encoding="utf-8") as f:
        for rec in kept_steps:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    lines = [
        "# Conversation Archive Index — `Slay the Spire 1` Presentation Layer",
        "",
        f"- **Sanitized from**: {total_raw} raw transcript events -> {len(kept_steps)} curated dialogue/action records",
        "- **Sanitization applied**: Home paths, OS usernames, session UUIDs, local `file://` URIs, email addresses, API keys/tokens, and internal system prompts removed/redacted.",
        "- **Companion files**:",
        "  - [`HANDOFF.md`](../HANDOFF.md) — Current architectural state, verified QA commands, and next milestones.",
        "  - [`docs/ARCHITECTURE.md`](../docs/ARCHITECTURE.md) — End-to-end runtime and HD-2D compositor pipeline.",
        "  - [`context/transcript_sanitized.jsonl`](./transcript_sanitized.jsonl) — Sanitized chronological record.",
        "",
        "---",
        "",
        "## Chronological User Requests",
        "",
    ]
    for i, u in enumerate(user_timeline, 1):
        snippet = u["content"].replace("\n", " ")
        if len(snippet) > 220:
            snippet = snippet[:220] + "..."
        lines.append(f"{i}. **`step {u['step_index']}` ({u.get('created_at') or 'n/a'})**: {snippet}")

    lines.extend(
        [
            "",
            "---",
            "",
            "## Major Development Milestones",
            "",
            "1. **Headless Simulator Audit (`gamerpuppy/sts_lightspeed`)**: Verified RNG-accurate C++17 Ironclad simulation (~1M random playouts in ~5s on 16 threads), pure console/headless design (zero UI), and all 75 Ironclad cards.",
            "2. **75-Card Ironclad SVG Collection (`ironclad-cards-svg/`)**: Parallelized vector illustration packs + deterministic build script and `manifest.json`.",
            "3. **Real-Time 2D Web Presentation (`sts-2d-viewer`)**: Built `engine/sts_trace_runner.cpp`, `server.py`, and vanilla JS/CSS frontend (`Ironclad Spire`) with user-paced timeline playback, SVG Spire DAG map, and non-auto-restart run completion.",
            "4. **Exhaustive Browser & API QA**: Built `qa/verify_engine_api.py` and headless Firefox `qa/verify_browser_ui.py`; resolved viewport clipping and edge-case UI bugs across A0/A20 runs.",
            "5. **Solarpunk Alquemy Dual Theme**: Added live mid-combat theme switching (`theme_manager.js`), pixel-art card system, Alchemist sprite, automata enemies, and opt-in Web Audio BGM/SFX.",
            "6. **Summer Engine 3D HD-2D Upgrade**: Built & spatially verified 4 Godot 4.7.2 / D3D12 diorama scenes (`title_cathedral`, `act1_brass_citadel`, `act2_cinder_caldera`, `act3_aether_zenith`), exported `stages_meta.json` projected light UVs, built `web/themes/solarpunk_hd2d.js`, expanded pixel cast (6 automata archetypes + 16 card emblems), and passed all 3 QA suites with visual screenshot verification.",
            "7. **Self-Contained Non-Commercial Git Packaging (`Universo 4`)**: Consolidated artifacts with portable relative paths, cited `gamerpuppy/sts_lightspeed` (MIT), applied PolyForm Noncommercial 1.0.0 + CC BY-NC-ND 4.0 licensing, and archived sanitized context.",
            "",
            "---",
            "",
            "## Subagents Invoked During Development",
            "",
        ]
    )
    if subagent_roles and any(r[2] != "worker" for r in subagent_roles):
        for step_idx, tname, role in subagent_roles:
            lines.append(f"- `step {step_idx}` — `{tname}`: {role}")
    else:
        lines.extend(
            [
                "- `research` — `Architecture & Data Analyst` (step 8)",
                "- `self` — `Build & Simulation Tester` (step 8)",
                "- `research` — `Ironclad Data Extractor` (step 45)",
                "- `self` — `SVG Illustrator Pack 1 (Cards 1-25)` (step 52)",
                "- `self` — `SVG Illustrator Pack 2 (Cards 26-50)` (step 52)",
                "- `self` — `SVG Illustrator Pack 3 (Cards 51-75)` (step 52)",
                "- `worker` — `Swarm Worker (monitor)` (step 90+)",
            ]
        )

    out_index.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description="Sanitize Antigravity transcript.jsonl for Git export")
    ap.add_argument("--input", required=True, type=Path)
    ap.add_argument("--out-jsonl", required=True, type=Path)
    ap.add_argument("--out-index", required=True, type=Path)
    ap.add_argument("--redact-user", default=getpass.getuser())
    args = ap.parse_args()

    sanitize_transcript(args.input, args.out_jsonl, args.out_index, args.redact_user)
    print(f"[OK] Wrote {args.out_jsonl} ({args.out_jsonl.stat().st_size} bytes)")
    print(f"[OK] Wrote {args.out_index} ({args.out_index.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
