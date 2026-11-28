# Slay the Spire 1 — 2D & HD-2D Presentation Layer (for `sts_lightspeed`)

> **I built a real-time 2D & HD-2D presentation layer on top of the open-source headless *Slay the Spire 1* simulator [`gamerpuppy/sts_lightspeed`](https://github.com/gamerpuppy/sts_lightspeed).**

[`sts_lightspeed`](https://github.com/gamerpuppy/sts_lightspeed) (by `@gamerpuppy`, MIT License) is a blazing-fast C++17 headless simulator for *Slay the Spire* (zero UI — console/tree-search only, focused on RNG-accurate Ironclad runs). This project bridges the live C++ simulator into a real-time web presentation layer with:

- **75 handcrafted Ironclad SVG cards** ([`ironclad-cards-svg/`](./ironclad-cards-svg/)) generated reproducibly alongside live runtime state playback.
- **Two live-switchable visual themes** (preserving exact event index, turn, seed, and playback position mid-combat):
  1. **Ironclad Spire** — Gothic dark-fantasy 2D SVG arena with procedural Ironclad & Act I–IV enemies, relic shelf, potions belt, DAG Spire map, and full SVG cards.
  2. **Solarpunk Alquemy (Augmented 8-Bit HD-2D)** — 4 D3D12-rendered 3D diorama stages authored & spatially verified in Summer Engine / Godot 4.7.2 ([`summer-3d-stage/`](./summer-3d-stage/)), multi-plane Canvas2D atmospheric compositor ([`web/themes/solarpunk_hd2d.js`](./web/themes/solarpunk_hd2d.js)), additive lantern halos pinned via projected 3D light UVs (`stages_meta.json`), volumetric god-rays, reactive combat burst VFX + 55 ms impact punch, upgraded pixel Alchemist hero, 6 automata enemy archetypes, 16 `crispEdges` card emblems, and opt-in Web Audio SFX + BGM.
- **User-paced run playback & manual replay control** — Inspect runs turn-by-turn (`0.5x`–`8x`, scrub timeline, jump between encounters, peek map/deck), stopping cleanly on `VICTORY` / `DEFEAT` until the user explicitly starts the next simulation.

---

> ### Strict Non-Commercial License & Attribution Notice
>
> **Copyright (c) 2026 Iker (`@Iker1211`). Strictly Non-Commercial — No Commercial Use or Monetization Permitted.**
>
> - **Source Code**: Licensed under the **PolyForm Noncommercial License 1.0.0** ([`LICENSE-CODE.txt`](./LICENSE-CODE.txt)).
> - **Original Artwork, 75 SVG Cards & 3D HD-2D Renders**: Licensed under **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0)** ([`LICENSE-ASSETS.txt`](./LICENSE-ASSETS.txt)).
> - Nobody may use, sell, distribute, host for commercial/ad revenue, or monetize the author's code or creative assets without prior written permission.
> - Upstream credits (`gamerpuppy/sts_lightspeed` MIT, `nlohmann/json` MIT, `Press Start 2P` & `Silkscreen` SIL OFL 1.1, Kenney CC0 SFX) and *Slay the Spire* trademark notices (**Mega Crit Games, LLC**) are documented in [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md). See root [`LICENSE`](./LICENSE).

---

## Visual Showcase

| Title Cathedral (HD-2D) | Act I — Brass Citadel Map |
| :---: | :---: |
| ![Solarpunk Title Cathedral HD-2D](./docs/screenshots/sp_01_launch.png) | ![Act I Brass Citadel Map](./docs/screenshots/sp_02_map_1440.png) |

| Act I — Brass Citadel Combat | Act II — Cinder Caldera Combat |
| :---: | :---: |
| ![Act I Brass Citadel Combat](./docs/screenshots/sp_03_combat_1440.png) | ![Act II Cinder Caldera Combat](./docs/screenshots/sp_03b_act2_combat.png) |

| Act III — Aether Zenith Combat | Live Mid-Combat Switch (`Ironclad Spire`) |
| :---: | :---: |
| ![Act III Aether Zenith Combat](./docs/screenshots/sp_03c_act3_combat.png) | ![Live Switch Ironclad Spire](./docs/screenshots/sp_06_live_switch_ironclad.png) |

| Run-End Victory Summary (`1280×720`) |
| :---: |
| ![Run-End Victory Summary](./docs/screenshots/sp_08_run_end_1280.png) |

---

## Quick Start

### Prerequisites
- Linux / WSL2 with `g++` (C++17), `git`, and `python3` (standard library only for the server).
- Optional (for headless browser QA): Firefox + `geckodriver` + Python `requests`.
- Optional (for re-rendering 3D HD-2D scenes): Summer Engine / Godot 4.7.2 (`summer-3d-stage/`).

### 1. Clone Upstream Simulator (`sts_lightspeed`) & Build Trace Bridge
```bash
git clone https://github.com/Iker1211/sts-presentation-layer.git
cd sts-presentation-layer

# Clones gamerpuppy/sts_lightspeed (commit 7476a81) + nlohmann/json
# and compiles engine/sts_trace_runner
./scripts/setup_engine.sh
```
*(Already have a local checkout of `sts_lightspeed`? Run `STS_DIR=/path/to/sts_lightspeed ./engine/build.sh` instead.)*

### 2. Run the Web Presentation Server
```bash
python3 server.py
```
Open **`http://127.0.0.1:8765`** in your browser and switch between **`⚔ Spire`** and **`☀ Solarpunk`** anytime—including mid-combat!

### 3. Inspect Standalone Card Gallery
All 75 custom SVG card illustrations live in [`ironclad-cards-svg/cards/`](./ironclad-cards-svg/cards/) with metadata in [`ironclad-cards-svg/manifest.json`](./ironclad-cards-svg/manifest.json) and a standalone viewer in [`ironclad-cards-svg/index.html`](./ironclad-cards-svg/index.html).

---

## Automated Verification & QA Suites

Three automated test suites verify C++ trace integrity, HTTP security/APIs, `Ironclad Spire` UI, `Solarpunk HD-2D` rendering across Act I/II/III + Title, and live theme switching:

```bash
# 1. C++ trace runner (14 runs A0/A20, simple/MCTS) & HTTP API + path traversal tests
python3 qa/verify_engine_api.py

# 2. Headless Firefox UI verification (Ironclad Spire default theme)
python3 qa/verify_browser_ui.py

# 3. Solarpunk Alquemy HD-2D, 3-Act transitions & live mid-combat theme switch tests
python3 qa/verify_themes.py
```

---

## Repository Layout

```text
├── server.py                      # Local HTTP API + static frontend server (zero pip deps for runtime)
├── SCHEMA.md                      # Exact JSON trace & HTTP API contract
├── engine/
│   ├── sts_trace_runner.cpp       # C++17 instrumentation bridge linking gamerpuppy/sts_lightspeed
│   └── build.sh                   # Parallel object build -> engine/sts_trace_runner
├── web/                           # Frontend 2D & HD-2D presentation layer
│   ├── app.js                     # Playback state machine, HUD, room views, theme orchestration
│   ├── battle_view.js             # Combat arena, fanned cards, reactive HD-2D burst hooks
│   ├── map_view.js                # Interactive SVG Spire DAG map
│   ├── fx.js                      # Floating damage/block numbers, slashes, screen shake
│   ├── themes/
│   │   ├── solarpunk_hd2d.js      # Canvas2D volumetric god-rays, pinned 3D lantern halos, bursts
│   │   ├── solarpunk_theme.js     # Pixel cards (16 emblems), Alchemist SVG, 6 automata archetypes
│   │   ├── solarpunk.css          # Scoped :root[data-theme="solarpunk"] styling + tiltshift
│   │   ├── audio.js               # Opt-in Web Audio music & SFX controller
│   │   └── theme_manager.js       # Persistent lossless live theme switching
│   └── assets/solarpunk/          # 1280x720 D3D12 stages, stages_meta.json, pixel vistas, fonts, audio
├── ironclad-cards-svg/            # Complete 75 Ironclad SVG deck + deterministic generator scripts
├── summer-3d-stage/               # Godot 4.7.2 / Summer Engine 3D HD-2D scene project & scripts
├── tools/                         # Spatial verification & D3D12 batch render pipeline
├── qa/                            # Engine/API + headless Firefox visual & layout QA scripts
├── scripts/                       # setup_engine.sh & transcript sanitization utility
├── docs/                          # ARCHITECTURE.md & curated screenshots/
├── context/                       # Sanitized development timeline & AI conversation archive
├── .agents/AGENTS.md              # Workspace rules for autonomous agents (Antigravity Cloud / Universo 4)
├── HANDOFF.md                     # Complete project handoff brief for continuing development
├── LICENSE                        # Dual Non-Commercial summary notice
├── LICENSE-CODE.txt               # PolyForm Noncommercial License 1.0.0
├── LICENSE-ASSETS.txt             # CC BY-NC-ND 4.0
└── THIRD_PARTY_NOTICES.md         # Upstream sts_lightspeed (MIT), fonts (OFL), SFX (CC0), IP notices
```
