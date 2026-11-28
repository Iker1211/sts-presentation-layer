# Slay the Spire 1 — 2D & HD-2D Presentation Layer

[![CI](https://github.com/Iker1211/sts-presentation-layer/actions/workflows/ci.yml/badge.svg)](https://github.com/Iker1211/sts-presentation-layer/actions/workflows/ci.yml)
[![License: Non-Commercial](https://img.shields.io/badge/License-PolyForm%20Noncommercial%201.0.0%20%2B%20CC%20BY--NC--ND%204.0-b91c1c?style=flat-square)](./LICENSE)
[![Upstream: sts_lightspeed](https://img.shields.io/badge/Upstream-gamerpuppy%2Fsts__lightspeed%20(C%2B%2B17%20%C2%B7%20MIT)-2563eb?style=flat-square)](https://github.com/gamerpuppy/sts_lightspeed)
[![Themes: Dual 2D & HD-2D](https://img.shields.io/badge/Themes-Ironclad%202D%20%E2%86%94%20Solarpunk%20HD--2D-d97706?style=flat-square)](./docs/ARCHITECTURE.md)
[![Cards: 75 Custom SVGs](https://img.shields.io/badge/Ironclad%20Deck-75%20Custom%20SVGs-059669?style=flat-square)](./ironclad-cards-svg/)

**A real-time 2D & Augmented 8-Bit HD-2D presentation layer built on top of [`gamerpuppy/sts_lightspeed`](https://github.com/gamerpuppy/sts_lightspeed)** — the ultra-fast open-source C++17 headless *Slay the Spire 1* simulator (MIT License).

While `sts_lightspeed` executes RNG-accurate Ironclad simulations at millions of playouts per minute with zero UI, this project instruments the live C++17 engine and streams complete, chronological run traces into a browser presentation studio. Step through AI runs (`SimpleAgent` heuristic or `MCTS` tree search across Ascension `0`–`20`) in human time, scrub across encounters, inspect every card/relic/potion decision, and hot-swap mid-combat between a gothic **2D SVG arena** and a **3D D3D12-rendered Solarpunk HD-2D diorama**.

![Solarpunk Title Cathedral HD-2D](./docs/screenshots/sp_01_launch.png)

> ### Strict Non-Commercial License & Attribution Notice
>
> **Copyright (c) 2026 Iker (`@Iker1211`). Strictly Non-Commercial — No Commercial Use or Monetization Permitted.**
>
> - **Original Source Code**: Licensed under the **PolyForm Noncommercial License 1.0.0** ([`LICENSE-CODE.txt`](./LICENSE-CODE.txt)).
> - **Original Artwork, 75 SVG Cards & 3D HD-2D Stage Renders**: Licensed under **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (`CC BY-NC-ND 4.0`)** ([`LICENSE-ASSETS.txt`](./LICENSE-ASSETS.txt)).
> - Commercial use, paid/ad-supported hosting, monetization, or commercial redistribution of this repository's code or creative assets is strictly prohibited without prior written permission from Iker (`@Iker1211`).
> - Upstream credits ([`gamerpuppy/sts_lightspeed`](https://github.com/gamerpuppy/sts_lightspeed) under MIT, [`nlohmann/json`](https://github.com/nlohmann/json) under MIT, `Press Start 2P` & `Silkscreen` under SIL OFL 1.1, Kenney CC0 SFX) and **Mega Crit Games, LLC** (*Slay the Spire*) trademark disclaimers are detailed in [`LICENSE`](./LICENSE) and [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md).

---

## Table of Contents

- [Key Features](#key-features)
- [Visual Gallery](#visual-gallery)
- [Quick Start](#quick-start)
- [Standalone 75-Card SVG Gallery](#standalone-75-card-svg-gallery)
- [Architecture Summary](#architecture-summary)
- [Automated QA & Continuous Integration](#automated-qa--continuous-integration)
- [Repository Layout](#repository-layout)
- [Licensing & Third-Party Notices](#licensing--third-party-notices)

---

## Key Features

- **Live C++17 Headless Engine Bridge ([`engine/`](./engine/), [`SCHEMA.md`](./SCHEMA.md))**
  - Links directly against `gamerpuppy/sts_lightspeed` (pinned commit `7476a81`) with zero modifications to upstream engine source.
  - Supports **Ascension `0`–`20`**, deterministic 64-bit / official base-35 seeds or fresh random seeds, and selectable **`SimpleAgent`** (fast heuristic) or **`MCTS`** (`ScumSearchAgent2` Monte Carlo search with configurable simulation budget).
  - Emits 17 structured chronological event types (`run_start`, `act_start`, `map_move`, `battle_start`, `turn_start`, `card_play`, `potion_use`, `monster_turn`, `battle_end`, `neow`, `event`, `campfire`, `shop`, `treasure`, `card_reward`, `boss_relic`, `run_end`).
- **Dual Live-Switchable Presentation Themes ([`web/themes/`](./web/themes/))**
  - **⚔ `Ironclad Spire` (Default 2D Dark-Fantasy Vector Theme)** — Gothic stone arena, procedural Ironclad & Act I–IV monster artwork, fanned 75-card vector hand, interactive DAG Spire map, relic shelf, and potion belt.
  - **☀ `Solarpunk Alquemy` (Augmented 8-Bit HD-2D Theme)** — 4 D3D12-rendered 3D diorama stages authored and spatially verified in Summer Engine / Godot 4.7.2 ([`summer-3d-stage/`](./summer-3d-stage/)), paired with a multi-plane Canvas2D volumetric compositor ([`web/themes/solarpunk_hd2d.js`](./web/themes/solarpunk_hd2d.js)), projected 3D `OmniLight3D` lantern halos (`stages_meta.json`), diagonal god-rays, act-specific particles, pointer parallax, 55 ms heavy-hit screen punch, grounded pixel Alchemist hero, 6 clockwork automata archetypes, 16 `crispEdges` pixel card emblems, and opt-in Web Audio BGM + SFX.
  - **Zero-Loss Live Switching** — Toggle `⚔ Spire` ↔ `☀ Solarpunk` at any moment (including mid-turn in combat) while preserving exact event index, HP, hand, seed, and playback state.
- **Complete 75-Card Ironclad SVG Deck ([`ironclad-cards-svg/`](./ironclad-cards-svg/))**
  - Every Basic (3), Common (20), Uncommon (36), and Rare (16) Ironclad card illustrated as standalone, XML-validated vector art mapped 1:1 to `sts_lightspeed` `CardId` enums (`STRIKE_RED` → `strike_red.svg`), backed by a 100% deterministic Python generator.
- **User-Paced Timeline Player & Inspector ([`web/app.js`](./web/app.js))**
  - Play/pause at `0.5×`–`8×` speed, step forward/backward one action at a time, scrub the timeline slider, inspect full Deck and Spire DAG Map overlays, and rest cleanly on the `VICTORY` / `DEFEAT` summary screen with zero forced auto-restarts.

---

## Visual Gallery

| Act I — Brass Citadel DAG Map (`Solarpunk HD-2D`) | Act I — Brass Citadel Combat (`Solarpunk HD-2D`) |
| :---: | :---: |
| ![Act I Brass Citadel Map](./docs/screenshots/sp_02_map_1440.png) | ![Act I Brass Citadel Combat](./docs/screenshots/sp_03_combat_1440.png) |
| *Interactive Spire node trail over sunlit Solarpunk vista* | *D3D12 Brass Citadel stage, pinned 3D lantern halos & pixel cards* |

| Act II — Cinder Caldera Combat (`Solarpunk HD-2D`) | Act III — Aether Zenith Combat (`Solarpunk HD-2D`) |
| :---: | :---: |
| ![Act II Cinder Caldera Combat](./docs/screenshots/sp_03b_act2_combat.png) | ![Act III Aether Zenith Combat](./docs/screenshots/sp_03c_act3_combat.png) |
| *Volcanicforge smelter pools, rising embers & clockwork automata* | *Twilight observatory arches, violet/jade crystal glow & ether motes* |

| Lossless Mid-Combat Switch (`Ironclad Spire` 2D) | Run-End Victory Summary (`1280×720`) |
| :---: | :---: |
| ![Live Switch Ironclad Spire](./docs/screenshots/sp_06_live_switch_ironclad.png) | ![Run-End Victory Summary](./docs/screenshots/sp_08_run_end_1280.png) |
| *Instant theme swap preserving exact turn, seed, HP & hand* | *Clean run completion summary waiting for manual replay or new seed* |

---

## Quick Start

### Prerequisites

- **Linux / macOS / WSL2** with `g++` (C++17 support), `git`, and `python3` (`3.9+`, zero `pip` packages required to run `server.py`).
- *Optional (QA suites)*: `python3-requests`, `firefox`, and `geckodriver`.
- *Optional (offline 3D stage re-rendering)*: Summer Engine / Godot 4.7.2 (`summer-3d-stage/`).

### 1. Clone & Compile the `sts_lightspeed` Trace Bridge

```bash
git clone https://github.com/Iker1211/sts-presentation-layer.git
cd sts-presentation-layer

# Clones gamerpuppy/sts_lightspeed (pinned commit 7476a81) + nlohmann/json
# into third_party/sts_lightspeed and builds engine/sts_trace_runner
./scripts/setup_engine.sh
```

> **Already have a local `sts_lightspeed` checkout?** Point `build.sh` directly at it without re-cloning:
> ```bash
> STS_DIR=/path/to/sts_lightspeed ./engine/build.sh
> ```

### 2. Launch the Presentation Server

```bash
python3 server.py
```

Open **`http://127.0.0.1:8765`** in your browser (or pass `--port <N>` / `PORT=<N>` for a custom port):
- Pick **Ascension (`0`–`20`)**, **AI Agent (`Simple` or `MCTS`)**, and an optional **Seed**, then click **New Run**.
- Toggle **`⚔ Spire`** and **`☀ Solarpunk`** in the top bar anytime—even mid-battle.

---

## Standalone 75-Card SVG Gallery

All 75 custom Ironclad cards can be browsed, searched, and filtered by rarity (`Basic`, `Common`, `Uncommon`, `Rare`) or card type (`Attack`, `Skill`, `Power`) in a self-contained collector gallery at [`ironclad-cards-svg/index.html`](./ironclad-cards-svg/index.html), backed by [`ironclad-cards-svg/manifest.json`](./ironclad-cards-svg/manifest.json).

```bash
# Serve the standalone 75-card gallery on http://127.0.0.1:8080
python3 -m http.server 8080 --directory ironclad-cards-svg
```

To deterministically regenerate and XML-validate all 75 `.svg` files and `manifest.json` from source:

```bash
python3 ironclad-cards-svg/scripts/generate_cards.py
```

---

## Architecture Summary

```text
+--------------------------------------+
|  gamerpuppy/sts_lightspeed (C++17)   |  Headless Ironclad simulator (MIT)
+------------------+-------------------+
                   | linked by engine/build.sh
                   v
+--------------------------------------+
|     engine/sts_trace_runner.cpp      |  Executes 1 full run (Simple / MCTS)
|     -> engine/sts_trace_runner       |  & emits chronological JSON trace
+------------------+-------------------+
                   | subprocess stdout
                   v
+--------------------------------------+
|              server.py               |  Stdlib ThreadingHTTPServer:
|  GET/POST /api/run · /api/manifest   |  serves web/, /cards/*.svg, & traces
+------------------+-------------------+
                   | HTTP JSON (SCHEMA.md)
                   v
+-------------------------------------------------------------------+
|                   Browser Presentation Layer                      |
|  web/app.js -> map_view.js | battle_view.js | fx.js               |
|             -> theme_manager.js (Ironclad 2D <-> Solarpunk HD-2D) |
+-------------------------------------------------------------------+
```

In **`Solarpunk Alquemy` HD-2D mode**, `#stage-container` composites six coordinated depth planes:
1. **Horizon Vista (`z: 0`)** — Nearest-neighbor pixel-art landscapes (`web/assets/solarpunk/landscapes/`).
2. **D3D12 3D Stage (`z: 1`)** — `1280×720` Filmic/SSAO/Bloom Godot 4.7.2 diorama renders (`title_cathedral`, `act1_brass_citadel`, `act2_cinder_caldera`, `act3_aether_zenith`) with pointer parallax.
3. **Tilt-Shift Vignette (`z: 2`)** — Miniature depth-of-field framing gradients.
4. **2D Pixel Cast (`z: 4`)** — Grounded Alchemist hero + 6 clockwork automata silhouettes with contact shadows.
5. **Atmospheric Canvas2D (`z: 6`)** — Volumetric god-rays, `object-fit: cover` UV-mapped 3D light halos from `stages_meta.json`, act particles, and hit-bursts.
6. **Combat FX & Scanlines (`z: 20` / `80`)** — Damage/block popups, slashes, card arcs, and subtle CRT scanlines.

For the full multi-plane rendering breakdown, Summer Engine spatial verification workflow, and JSON event contract, see [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md) and [`SCHEMA.md`](./SCHEMA.md).

---

## Automated QA & Continuous Integration

GitHub Actions CI ([`.github/workflows/ci.yml`](./.github/workflows/ci.yml)) runs automatically on every push and pull request to `main`, verifying Python syntax compilation, deterministic 75-card SVG generation, upstream `sts_lightspeed` C++17 build, 14 simulation runs (`A0`/`A20`, `simple`/`mcts`), and HTTP API security/traversal guards.

Run all three verification suites locally:

```bash
# 1. C++ trace runner (14 runs across A0/A20, simple/MCTS) + HTTP API & path traversal tests
python3 qa/verify_engine_api.py

# 2. Headless Firefox UI & layout verification (Ironclad Spire default 2D theme)
python3 qa/verify_browser_ui.py

# 3. Headless Firefox Solarpunk HD-2D stages, 3-Act transitions & live mid-combat switch tests
python3 qa/verify_themes.py
```

---

## Repository Layout

```text
├── .github/workflows/ci.yml       # Ubuntu CI: Python checks, deterministic SVGs, C++17 build & API QA
├── server.py                      # Zero-dependency ThreadingHTTPServer + /api/run trace endpoint
├── SCHEMA.md                      # Complete HTTP API & chronological JSON event specification
├── engine/
│   ├── sts_trace_runner.cpp       # C++17 instrumentation bridge over gamerpuppy/sts_lightspeed
│   └── build.sh                   # Parallel incremental C++17 build -> engine/sts_trace_runner
├── web/                           # Browser 2D & HD-2D presentation layer
│   ├── index.html & styles.css    # App shell & default Ironclad Spire dark-fantasy styling
│   ├── app.js                     # Timeline state machine, HUD, room views & replay controls
│   ├── battle_view.js             # Combat stage, fanned hand, enemy intents & HD-2D burst hooks
│   ├── map_view.js                # Interactive SVG Spire DAG map & visited floor trail
│   ├── fx.js                      # Damage/block popups, weapon slashes, card arcs & shake
│   ├── themes/
│   │   ├── theme_manager.js       # Lossless live theme switching (Ironclad <-> Solarpunk)
│   │   ├── solarpunk_hd2d.js      # Canvas2D god-rays, projected 3D light UVs, particles & bursts
│   │   ├── solarpunk_theme.js     # 75 pixel-art cards (16 emblems), Alchemist SVG & 6 automata
│   │   ├── solarpunk.css          # Strictly scoped :root[data-theme="solarpunk"] styling
│   │   └── audio.js               # Opt-in Web Audio BGM & SFX controller
│   └── assets/                    # Ironclad SVG, D3D12 HD-2D stages, stages_meta.json, vistas, fonts, audio
├── ironclad-cards-svg/            # 75 standalone Ironclad SVGs, manifest.json, gallery & generator scripts
├── summer-3d-stage/               # Godot 4.7.2 / Summer Engine 3D HD-2D project, scenes & art bible
├── tools/                         # Summer Engine spatial verification & D3D12 batch stage builder
├── qa/                            # Engine/API suite + headless Firefox browser & theme QA suites
├── scripts/                       # setup_engine.sh bootstrap & transcript sanitization utility
├── docs/                          # ARCHITECTURE.md & showcase screenshots/
├── context/                       # Sanitized chronological build archive & CONVERSATION_INDEX.md
├── .agents/AGENTS.md              # Workspace invariants for autonomous engineering agents
├── HANDOFF.md                     # Technical handoff brief & roadmap milestones
├── LICENSE                        # Dual Non-Commercial license summary
├── LICENSE-CODE.txt               # PolyForm Noncommercial License 1.0.0
├── LICENSE-ASSETS.txt             # Creative Commons BY-NC-ND 4.0
└── THIRD_PARTY_NOTICES.md         # Upstream MIT attributions, OFL fonts, CC0 SFX & trademark notices
```

---

## Licensing & Third-Party Notices

- **Original Code**: [PolyForm Noncommercial License 1.0.0](./LICENSE-CODE.txt) — Copyright (c) 2026 Iker (`@Iker1211`).
- **Original Visual Assets, 75 SVG Cards & 3D HD-2D Renders**: [CC BY-NC-ND 4.0](./LICENSE-ASSETS.txt) — Copyright (c) 2026 Iker (`@Iker1211`).
- **Upstream Simulator & Third-Party Credits**: [`gamerpuppy/sts_lightspeed`](https://github.com/gamerpuppy/sts_lightspeed) (MIT, cloned at build time via [`scripts/setup_engine.sh`](./scripts/setup_engine.sh)), [`nlohmann/json`](https://github.com/nlohmann/json) (MIT), `Press Start 2P` & `Silkscreen` (SIL OFL 1.1), and Kenney SFX (CC0 1.0) — see [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md).
- **Disclaimer**: *Slay the Spire* is copyright and a trademark of **Mega Crit Games, LLC**. This project is an unofficial, strictly non-commercial presentation and simulation study tool, not affiliated with or endorsed by Mega Crit Games.
