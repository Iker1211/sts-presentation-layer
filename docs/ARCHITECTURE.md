# System Architecture

## 1. End-to-End Runtime Dataflow

```text
+-----------------------------------+
|  gamerpuppy/sts_lightspeed (C++)  |   Upstream headless simulator (MIT)
|  include/ + src/ (Simple/MCTS AI) |
+-----------------+-----------------+
                  | linked via engine/build.sh
                  v
+-----------------------------------+
|   engine/sts_trace_runner.cpp     |   Plays one full seed + agent run,
|   -> compiled engine binary       |   emits ordered JSON event trace
+-----------------+-----------------+
                  | subprocess JSON stdout (POST / GET /api/run)
                  v
+-----------------------------------+
|             server.py             |   Zero-dep ThreadingHTTPServer:
|  - /api/run   (Cache: no-store)   |   runs trace CLI, serves web/ & SVG cards
|  - /api/manifest & /cards/*.svg   |   with safe_resolve traversal guard
+-----------------+-----------------+
                  | HTTP + JSON trace
                  v
+--------------------------------------------------------+
|              Browser Presentation Layer                |
|                                                        |
|  web/app.js (timeline player + derivedStates cache)    |
|   ├── web/map_view.js       (DAG map + visited trail)  |
|   ├── web/battle_view.js    (Arena, hand, enemy intents)|
|   ├── web/fx.js             (Slashes, popups, shake)   |
|   └── web/themes/                                      |
|        ├── theme_manager.js (Live Ironclad <-> Solarpunk)|
|        ├── solarpunk_theme.js (75 pixel cards, 6 bots) |
|        ├── solarpunk_hd2d.js  (God-rays, UVs, bursts)  |
|        └── audio.js           (Opt-in BGM + SFX)       |
+--------------------------------------------------------+
```

See [`SCHEMA.md`](../SCHEMA.md) for the exact HTTP API parameters and every trace event schema (`run_start`, `act_start`, `map_move`, `battle_start`, `turn_start`, `card_play`, `potion_use`, `monster_turn`, `battle_end`, `card_reward`, `campfire`, `shop`, `treasure`, `event`, `neow`, `boss_relic`, `run_end`).

---

## 2. Live Theme Architecture & Replay Preservation

Switching themes (`⚔ Spire` ↔ `☀ Solarpunk`) happens instantaneously without resetting the simulation trace:
1. `theme_manager.js` toggles `document.documentElement.dataset.theme` between `ironclad` and `solarpunk` and notifies listeners.
2. `app.js` preserves `this.trace` and `this.currentIdx`, re-renders the HUD, overlays, combat stage (`battleView.reset()` + `jumpToEvent(currentIdx, false)`), or Room/Map view in place.
3. All Solarpunk CSS rules in `web/themes/solarpunk.css` are strictly scoped under `:root[data-theme="solarpunk"]`, leaving `styles.css` (`Ironclad Spire`) untouched.

---

## 3. Summer Engine 3D → HD-2D Multi-Plane Pipeline

The 4 Solarpunk backdrop scenes (`title_cathedral`, `act1_brass_citadel`, `act2_cinder_caldera`, `act3_aether_zenith`) are procedural Godot 4.7.2 (`Forward+` / D3D12) dioramas built via `summer-3d-stage/scripts/stage_builder.gd` and `pixel_tex.gd` under the palette and lighting spec in `summer-3d-stage/.summer/art-bible.md`.

### Spatial Verification Workflow (`tools/build_hd2d_stages.py`)
For each stage, the offline pipeline drives Summer Engine CLI:
1. Builds geometry procedurally via `run-script`.
2. Aligns architectural colonnade pillars via `align-distribute-3d`.
3. Grounds courtyard props (`Props/*`) against `NavSources/TerraceFloorBody` via physics `snap-to-surface`.
4. Validates combat anchor clearance (`./Anchors/AlchemistAnchor`, `./Anchors/EnemySlot_0..2`) via `test-placement` (`grounded=true`, `overlapCount=0`, `fits=true`).
5. Verifies `TerraceNavRegion` navmesh reachability via `navigation-probe`.
6. Projects each 3D `OmniLight3D` (`LanternLight`, `BrazierLight`, `CrystalLight`, `SolarHubLight`, `SmelterGlow`, `AetherCoreLight`, `RoseSunLight`) through the camera into normalized UV space `(u, v)` and stores them in `web/assets/solarpunk/hd2d/stages_meta.json` alongside `1280×720` screenshots.

### Multi-Plane Web Compositor (`web/themes/solarpunk_hd2d.js`)
At runtime inside `#stage-container`:
- **Plane 0 (`z: 0`)**: `.sp-horizon-vista` — pixelated parallax vista image from `web/assets/solarpunk/landscapes/`.
- **Plane 1 (`z: 1`)**: `.sp-hd2d-stage-img` — D3D12 1280×720 HD-2D render with clamped pointer parallax (`--sp-px`, `--sp-py`).
- **Plane 2 (`z: 2`)**: `.sp-tiltshift-top` / `.sp-tiltshift-bottom` — subtle atmospheric depth vignette & stage floor gradient.
- **Plane 3 (`z: 4`)**: `.battle-stage` — 2D pixel sprites (Alchemist Hero + 6 automata archetypes with animated gears & grounding contact shadows).
- **Plane 4 (`z: 6`)**: `#motes-canvas` — Canvas2D compositor drawing diagonal volumetric god-rays, `object-fit: cover` coordinate-mapped 3D lantern halos, act-themed particles (pollen, embers, ether motes, cathedral dust), and reactive combat bursts + 55 ms `.sp-hit-punch`.
- **Plane 5 (`z: 20` / `80`)**: `#fx-layer` (combat numbers/slashes/card arc) & `#crt-overlay` (scanlines).
