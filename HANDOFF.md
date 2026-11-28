# Project Handoff Brief — Antigravity Cloud (`Universo 4`)

This document captures the full working context, verified state, architecture, constraints, and next milestones from the build conversation so a new agent or session in **Antigravity Cloud (`Universo 4`)** can resume seamlessly.

---

## 1. Mission & Identity

- **Project**: Real-time 2D & HD-2D Presentation Layer for the open-source headless *Slay the Spire 1* simulator [`gamerpuppy/sts_lightspeed`](https://github.com/gamerpuppy/sts_lightspeed) (commit `7476a81`).
- **Author**: Iker (`@Iker1211`).
- **Licensing Invariant (STRICT)**:
  - Code: **PolyForm Noncommercial License 1.0.0** (`LICENSE-CODE.txt`) — **no commercial use / no monetization**.
  - Original visual assets (75 SVG cards, HD-2D 3D dioramas & renders, pixel sprites): **CC BY-NC-ND 4.0** (`LICENSE-ASSETS.txt`).
  - Upstream simulator `gamerpuppy/sts_lightspeed` cited under MIT License (`THIRD_PARTY_NOTICES.md`).

---

## 2. What Is Built & Verified

1. **C++17 Instrumentation Bridge (`engine/`)**
   - `engine/sts_trace_runner.cpp` + `engine/build.sh` + `scripts/setup_engine.sh`.
   - Executes real Ironclad simulations in `sts_lightspeed` (`SimpleAgent` fast heuristic or `MCTS` search, A0–A20, deterministic or random seed) and outputs complete JSON traces documented in `SCHEMA.md`.
2. **Complete 75-Card Ironclad SVG Collection (`ironclad-cards-svg/`)**
   - Custom vector artwork for every Ironclad Basic, Common, Uncommon, and Rare card (`cards/*.svg`), deterministic Python generators (`scripts/`), `manifest.json`, and standalone `index.html` gallery.
3. **Interactive 2D Web Presentation (`server.py`, `web/`)**
   - Real-time playback (`0.5x`–`8x`, play/pause/step/scrub), full Spire DAG map with animated token (`map_view.js`), combat arena with intent previews, floating damage/block numbers, slashes, card arcs (`battle_view.js`, `fx.js`), non-combat room UIs, Deck/Map modals, and strict no-auto-restart pause on `run_end`.
4. **Solarpunk Alquemy Augmented 8-Bit HD-2D Theme + Summer Engine Pipeline**
   - **Summer Engine 3D Stages (`summer-3d-stage/`)**: 4 D3D12 diorama scenes (`title_cathedral`, `act1_brass_citadel`, `act2_cinder_caldera`, `act3_aether_zenith`) spatially verified with `align-distribute-3d`, `snap-to-surface`, `test-placement` (`overlapCount=0, grounded=true, fits=true`), and `navigation-probe`.
   - **HD-2D Compositor (`web/themes/solarpunk_hd2d.js`)**: Loads projected 3D light UVs from `web/assets/solarpunk/hd2d/stages_meta.json`, maps them across `object-fit: cover` viewports, renders volumetric god-rays, act-specific particles, pointer parallax, combat bursts, and 55 ms heavy-hit punch.
   - **Upgraded Pixel Art (`web/themes/solarpunk_theme.js`)**: Grounded Alchemist SVG hero, 6 automata silhouettes (`core`, `forge`, `wisp`, `crawler`, `obelisk`, `sentry` with `data-sp-machine`), and 16 `crispEdges` card emblems with holographic card sheen.
5. **QA Suites (`qa/`)**
   - `qa/verify_engine_api.py`, `qa/verify_browser_ui.py`, `qa/verify_themes.py`: all 3 passed with exit code `0` and `0` errors on this self-contained portable repository structure.

---

## 3. Active Constraints & Author Preferences

1. **OST Soundtrack Note (Do NOT overwrite blindly)**:
   - Author quote: *"that OST is pure wood OPAL HEART. Later we Will touch it a little to make it human tasteful."*
   - Keep `web/assets/solarpunk/audio/music/*.mp3` intact until the author explicitly asks to curate/edit the soundtrack.
2. **Preserve `Ironclad Spire` Fidelity**:
   - All Solarpunk styling must remain strictly isolated under `:root[data-theme="solarpunk"]` in `web/themes/solarpunk.css`.
   - Theme switches mid-combat (`Ironclad <-> Solarpunk`) must always preserve `currentIdx`, seed, HP, deck, and pause state.
3. **Never Commit Build Artifacts / Local Paths / Secrets**:
   - `.gitignore` excludes `engine/.obj/`, `engine/sts_trace_runner`, `third_party/sts_lightspeed/`, `qa/*.png`, `summer-3d-stage/.godot/`, and `.summer/local/`.

---

## 4. Essential Commands

```bash
# Build trace runner (clones gamerpuppy/sts_lightspeed commit 7476a81 into third_party/)
./scripts/setup_engine.sh

# Or build against an existing sts_lightspeed checkout
STS_DIR=/path/to/sts_lightspeed ./engine/build.sh

# Start web viewer on http://127.0.0.1:8765
python3 server.py

# Run full verification suite (requires built binary; UI tests require Firefox + geckodriver)
python3 qa/verify_engine_api.py
python3 qa/verify_browser_ui.py
python3 qa/verify_themes.py
```

---

## 5. Natural Next Milestones for `Universo 4`

1. **Human-Tasteful Soundtrack Refinement**: Remix, replace, or master the temporary `.mp3` files in `web/assets/solarpunk/audio/music/` per the author's artistic direction.
2. **Additional Act IV / Heart Unique Stage**: Currently Act IV reuses `act3_aether_zenith_hd2d.jpg`; optionally craft a dedicated `act4_solar_heart.tscn` stage in `summer-3d-stage/`.
3. **Additional Characters / Interactive Play Mode**: Extend `sts_trace_runner.cpp` and card art collections beyond Ironclad if desired, or add interactive user action selection on top of AI trace playback.
4. **Sanitized Development Context**: Full chronological step log and subagent inventory are preserved in `context/CONVERSATION_INDEX.md` and `context/transcript_sanitized.jsonl`.
