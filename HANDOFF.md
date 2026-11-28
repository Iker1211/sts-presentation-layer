# Project Handoff Brief — Antigravity Cloud (`Universo 4`)

This document captures the verified technical state, architecture, licensing invariants, QA workflows, and next milestones so any developer or autonomous agent session in **Antigravity Cloud (`Universo 4`)** can pick up seamlessly.

---

## 1. Mission & Identity

- **Project**: Real-time 2D & Augmented 8-Bit HD-2D Presentation Layer built on top of the open-source headless *Slay the Spire 1* simulator [`gamerpuppy/sts_lightspeed`](https://github.com/gamerpuppy/sts_lightspeed) (pinned commit `7476a81`).
- **Author**: Iker (`@Iker1211`).
- **Strict Dual Non-Commercial Licensing Invariant**:
  - **Source Code**: **PolyForm Noncommercial License 1.0.0** ([`LICENSE-CODE.txt`](./LICENSE-CODE.txt)) — **strictly no commercial use or monetization**.
  - **Original Visual Assets** (75 SVG cards, HD-2D 3D dioramas & renders, pixel sprites, screenshots): **CC BY-NC-ND 4.0** ([`LICENSE-ASSETS.txt`](./LICENSE-ASSETS.txt)).
  - **Upstream & Third-Party Credits**: `gamerpuppy/sts_lightspeed` (MIT), `nlohmann/json` (MIT), SIL OFL 1.1 fonts, Kenney CC0 SFX, and Mega Crit Games trademark notices documented in [`LICENSE`](./LICENSE) and [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md).

---

## 2. What Is Built & Verified

1. **C++17 Instrumentation Bridge ([`engine/`](./engine/))**
   - [`engine/sts_trace_runner.cpp`](./engine/sts_trace_runner.cpp) + [`engine/build.sh`](./engine/build.sh) + [`scripts/setup_engine.sh`](./scripts/setup_engine.sh).
   - Executes real Ironclad simulations in `sts_lightspeed` (`SimpleAgent` heuristic or `MCTS` search, Ascension `0`–`20`, deterministic or random seed) and emits complete chronological JSON traces defined in [`SCHEMA.md`](./SCHEMA.md).
2. **Complete 75-Card Ironclad SVG Collection ([`ironclad-cards-svg/`](./ironclad-cards-svg/))**
   - Bespoke vector artwork for all 75 Ironclad Basic, Common, Uncommon, and Rare cards (`cards/*.svg`), deterministic XML-validated Python generator ([`ironclad-cards-svg/scripts/generate_cards.py`](./ironclad-cards-svg/scripts/generate_cards.py)), [`manifest.json`](./ironclad-cards-svg/manifest.json), and standalone collector gallery ([`index.html`](./ironclad-cards-svg/index.html)).
3. **Interactive 2D Web Presentation ([`server.py`](./server.py), [`web/`](./web/))**
   - Real-time playback (`0.5×`–`8×`, play/pause/step/scrub), interactive SVG Spire DAG map ([`web/map_view.js`](./web/map_view.js)), combat arena with intent previews, floating damage/block numbers, slashes, and card arcs ([`web/battle_view.js`](./web/battle_view.js), [`web/fx.js`](./web/fx.js)), non-combat room screens, Deck/Map modals, and strict pause on `run_end` (`VICTORY` / `DEFEAT`) with zero forced auto-restarts.
4. **Solarpunk Alquemy Augmented 8-Bit HD-2D Theme + Summer Engine Pipeline**
   - **Summer Engine 3D Stages ([`summer-3d-stage/`](./summer-3d-stage/))**: 4 D3D12 diorama scenes (`title_cathedral`, `act1_brass_citadel`, `act2_cinder_caldera`, `act3_aether_zenith`) spatially verified with `align-distribute-3d`, `snap-to-surface`, `test-placement` (`overlapCount=0, grounded=true, fits=true`), and `navigation-probe`.
   - **HD-2D Compositor ([`web/themes/solarpunk_hd2d.js`](./web/themes/solarpunk_hd2d.js))**: Loads projected 3D light UVs from [`web/assets/solarpunk/hd2d/stages_meta.json`](./web/assets/solarpunk/hd2d/stages_meta.json), maps them accurately across `object-fit: cover` viewports, and renders volumetric god-rays, act-specific particles, pointer parallax, combat bursts, and 55 ms heavy-hit punch.
   - **Pixel Cast & Emblems ([`web/themes/solarpunk_theme.js`](./web/themes/solarpunk_theme.js))**: Grounded Alchemist SVG hero, 6 automata silhouettes (`core`, `forge`, `wisp`, `crawler`, `obelisk`, `sentry` via `data-sp-machine`), and 16 `crispEdges` card emblems with holographic sheen.
5. **QA Suites & GitHub Actions CI ([`qa/`](./qa/), [`.github/workflows/ci.yml`](./.github/workflows/ci.yml))**
   - [`qa/verify_engine_api.py`](./qa/verify_engine_api.py), [`qa/verify_browser_ui.py`](./qa/verify_browser_ui.py), and [`qa/verify_themes.py`](./qa/verify_themes.py) verify C++ trace invariants, HTTP security, default `Ironclad Spire` UI, and `Solarpunk HD-2D` live switching.
   - Ubuntu CI ([`.github/workflows/ci.yml`](./.github/workflows/ci.yml)) compiles Python modules, verifies deterministic 75-card SVG generation, builds `sts_trace_runner` against `sts_lightspeed`, and runs `qa/verify_engine_api.py` on every push and PR.

---

## 3. Active Constraints & Author Preferences

1. **OST Soundtrack Note (Do NOT overwrite blindly)**:
   - Author quote: *"that OST is pure wood OPAL HEART. Later we Will touch it a little to make it human tasteful."*
   - Keep `web/assets/solarpunk/audio/music/*.mp3` byte-intact until the author explicitly directs soundtrack curation or replacement.
2. **Preserve `Ironclad Spire` Fidelity & Live Theme Switching**:
   - All Solarpunk CSS overrides must remain strictly scoped under `:root[data-theme="solarpunk"]` in [`web/themes/solarpunk.css`](./web/themes/solarpunk.css).
   - Switching `Ironclad <-> Solarpunk` mid-combat must always preserve `currentIdx`, seed, HP, deck, and playback pause state.
3. **Repository Hygiene**:
   - [`.gitignore`](./.gitignore) excludes `engine/.obj/`, `engine/sts_trace_runner`, `third_party/sts_lightspeed/`, `qa/*.png`, `qa/server_qa.log`, `summer-3d-stage/.godot/`, and `summer-3d-stage/.summer/local/`.
   - [`.gitattributes`](./.gitattributes) marks generated SVGs/Godot `.tscn` scenes with `linguist-generated=true` and binary media accordingly.

---

## 4. Essential Commands

```bash
# 1. Clone upstream gamerpuppy/sts_lightspeed (7476a81) into third_party/ & build trace runner
./scripts/setup_engine.sh

#    (Or compile against an existing local sts_lightspeed directory)
STS_DIR=/path/to/sts_lightspeed ./engine/build.sh

# 2. Launch web presentation layer on http://127.0.0.1:8765
python3 server.py

# 3. Preview standalone 75-card Ironclad SVG gallery on http://127.0.0.1:8080
python3 -m http.server 8080 --directory ironclad-cards-svg

# 4. Run full verification suites
python3 qa/verify_engine_api.py
python3 qa/verify_browser_ui.py
python3 qa/verify_themes.py
```

---

## 5. Natural Next Milestones for `Universo 4`

1. **Human-Tasteful Soundtrack Refinement**: Remix, replace, or master the temporary `.mp3` files in `web/assets/solarpunk/audio/music/` per the author's artistic direction.
2. **Dedicated Act IV / Heart Stage**: Act IV currently reuses `act3_aether_zenith_hd2d.jpg`; optionally author a bespoke `act4_solar_heart.tscn` diorama in `summer-3d-stage/`.
3. **Additional Characters / Interactive Play Mode**: Extend `sts_trace_runner.cpp` and SVG card decks beyond Ironclad, or layer interactive player turn choices atop `sts_lightspeed` state stepping.
4. **Sanitized Development Context**: Full chronological step index and sanitized transcript live in [`context/CONVERSATION_INDEX.md`](./context/CONVERSATION_INDEX.md) and [`context/transcript_sanitized.jsonl`](./context/transcript_sanitized.jsonl).
