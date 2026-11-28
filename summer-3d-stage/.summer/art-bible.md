# Art Bible — Solarpunk Alquemy HD-2D

**References:** Octopath Traveler (HD-2D miniature diorama, telephoto DOF/tilt-shift warmth, crisp nearest-filtered textures in volumetric lighting), Solarpunk Alquemy (existing `solar-punk-alquemy` 2D sanctuary & pixel-art palette)
**Technique:** Stylized HD-2D 3D Diorama (Forward+ D3D12, Nearest-filtered `64x64` pixel-art PBR textures, telephoto `fov = 36` camera, Filmic tonemapping, SSAO, warm bloom)
**Mood:** Sun-drenched, botanical-clockwork, reverent, warm-brass vs. deep-teal contrast, luminous lantern pools

## Locked Palette
| Hex | Role |
|---|---|
| `#070b10` | Ink / Deep void |
| `#122730` | Deep teal shadow base |
| `#1b3f45` | Teal dark masonry |
| `#2e6b67` | Verdigris / mid teal |
| `#4b9473` | Botanical jade |
| `#79c37c` | Sunlit moss |
| `#b9f2a6` | Aether / botanical glass glow |
| `#f6e7c6` | Parchment / sun-bleached ivory |
| `#4a3521` | Aged bronze shadow |
| `#a3753f` | Solarpunk brass primary |
| `#efbf4c` | Sun-gold highlight |
| `#ff9a3c` | Amber brazier / lantern glow |
| `#c26a48` | Terracotta / forged copper |
| `#7c3f33` | Cinder rust |
| `#7c5488` | Observatory plum |
| `#b57ad4` | Aether crystal violet |
| `#8fd3e8` | Celestial ice / sky accent |

## Lighting & Environment Plan
- **Act I — Brass Citadel:** Warm golden afternoon `DirectionalLight3D` (`#ffe6b3`, energy `1.45`, `shadow_enabled = true`, `shadow_blur = 1.6`), cool teal rim fill (`#63b0b8`), sunlit teal-gold procedural sky, warm golden `OmniLight3D` lantern pools (`#ffae4a`).
- **Act II — Cinder Caldera:** Dramatic amber-orange key sun (`#ffbe78`, energy `1.2`), cool volcanic slate fill (`#59859c`), fiery magma/furnace `OmniLight3D` pools (`#ff7326`).
- **Act III — Aether Zenith:** Moonlit twilight key (`#a4c4ff`, energy `1.05`), deep indigo-plum sky (`#0c162b` top to `#2b3859` horizon), dual violet (`#b57ad4`) & jade (`#79c37c`) crystal `OmniLight3D` pools + solar core gold.
- **Title Sanctuary:** Low heroic warm key (`#ffdfb0`) grazing an inlaid brass sunclock dais beneath stained glass & giant rose astrolabe arches.

## Post-Processing Contract
- `tonemap_mode = Environment.TONE_MAPPER_FILMIC`
- `ssao_enabled = true` (grounding crevices along pillar plinths, steps, and planters)
- `glow_enabled = true`, `glow_bloom = 0.25`, `glow_hdr_threshold = 0.92`
- `texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST` on every surface material
- **DON'T:** No pure `#ffffff` / `#000000` unshaded blocks; no soft blurry textures; never obstruct combat lanes at `x = -3.1` or `x = +1.8..+4.2`.
