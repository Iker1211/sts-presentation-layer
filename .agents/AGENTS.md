# Workspace Agent Guidelines — Slay the Spire 1 Presentation Layer (Universo 4)

1. **Licensing & Commercial Restriction Invariant**
   - This repository is strictly **Non-Commercial**: original source code is licensed under `PolyForm-Noncommercial-1.0.0` (`LICENSE-CODE.txt`) and original visual assets/renders under `CC-BY-NC-ND-4.0` (`LICENSE-ASSETS.txt`).
   - Always preserve root `LICENSE`, `LICENSE-CODE.txt`, `LICENSE-ASSETS.txt`, and `THIRD_PARTY_NOTICES.md` (including attribution to `gamerpuppy/sts_lightspeed` under MIT and Mega Crit Games trademark notices).

2. **Theme Isolation (`web/themes/solarpunk.css`)**
   - Scope all Solarpunk Alquemy styling overrides strictly under `:root[data-theme="solarpunk"]`.
   - Never break or alter default `Ironclad Spire` styling, SVGs (`ironclad-cards-svg/cards/`), or live mid-combat theme switching (`Ironclad <-> Solarpunk`).

3. **Temporary Soundtrack Preservation (`web/assets/solarpunk/audio/music/*.mp3`)**
   - Do **not** overwrite, delete, or re-encode the temporary soundtrack `.mp3` files unless explicitly requested by the author. (Planned milestone: human-curated OST adjustment.)

4. **Verification Contract Before Completion**
   - When modifying backend, trace bridge, or frontend files, rebuild `engine/sts_trace_runner` via `engine/build.sh` (if C++ changed) and run all three QA suites sequentially:
     - `python3 qa/verify_engine_api.py`
     - `python3 qa/verify_browser_ui.py`
     - `python3 qa/verify_themes.py`
   - Visually inspect captured screenshots in `qa/` when changing rendering or layout, and remove transient `qa/*.png`, `qa/server_qa.log`, `engine/.obj/`, and compiled binaries before committing.

5. **Context Continuity**
   - Read `HANDOFF.md` at the repo root first, and consult `docs/ARCHITECTURE.md`, `SCHEMA.md`, and `context/CONVERSATION_INDEX.md` before modifying simulation or HD-2D compositor contracts.
