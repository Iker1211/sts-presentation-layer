# Third-Party Notices & Attributions

This project is an original, strictly non-commercial presentation & 3D HD-2D visualization layer built on top of the open-source headless *Slay the Spire 1* simulator **`gamerpuppy/sts_lightspeed`**, together with open-source libraries, fonts, and bundled assets credited below.

---

## 1. Upstream Headless Simulator (Core Engine Reference)

- **Project**: [`gamerpuppy/sts_lightspeed`](https://github.com/gamerpuppy/sts_lightspeed)
- **Pinned Upstream Commit**: `7476a81` (`Merge pull request #5 from daniel-ziegler/fixes`)
- **Copyright**: Copyright (c) 2021 `gamerpuppy`
- **License**: **MIT License**

> This repository does **not** redistribute `sts_lightspeed` source files directly in git history; instead, [`scripts/setup_engine.sh`](./scripts/setup_engine.sh) clones `gamerpuppy/sts_lightspeed` at commit `7476a81` and [`engine/build.sh`](./engine/build.sh) links the original C++17 presentation trace runner [`engine/sts_trace_runner.cpp`](./engine/sts_trace_runner.cpp) against it.

```text
MIT License

Copyright (c) 2021 gamerpuppy

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 2. JSON Library (`nlohmann/json`)

- **Project**: [`nlohmann/json`](https://github.com/nlohmann/json) (used via upstream `sts_lightspeed` submodule during compilation of `sts_trace_runner.cpp`)
- **License**: **MIT License**

---

## 3. Fonts (`web/assets/solarpunk/fonts/`)

- **Press Start 2P** (`PressStart2P-Regular.ttf`)
  - Designer: CodeMan38 (Cody "CodeMan38" Boisclair)
  - License: **SIL Open Font License 1.1 (OFL-1.1)**
- **Silkscreen** (`Silkscreen-Regular.ttf`, `Silkscreen-Bold.ttf`)
  - Designer: Jason Kottke
  - License: **SIL Open Font License 1.1 (OFL-1.1)**

---

## 4. Sound Effects (`web/assets/solarpunk/audio/sfx/`)

- **Assets**: `chop.ogg`, `confirmation_002.ogg`, `doorClose_1.ogg`, `doorClose_4.ogg`, `doorOpen_2.ogg`, `drop_002.ogg`, `error_006.ogg`, `impactWood_light_002.ogg`, `impactWood_light_003.ogg`
- **Source**: **Kenney Audio Assets** (bundled via Summer Library)
- **License**: **Creative Commons Zero v1.0 Universal (CC0 1.0 Public Domain)**

---

## 5. Temporary Music Tracks (`web/assets/solarpunk/audio/music/`)

- **Tracks**: `Apple Cider.mp3`, `Insect Factory.mp3`, `squashin_bugs_fixed.mp3`, `the_fun_run.mp3`
- **Provenance**: Temporary soundtrack files imported from the Summer Engine / OPAL HEART Solarpunk prototype asset library.
- **Note**: Retained temporarily at the author's explicit direction (*"OST is pure wood OPAL HEART. Later we will touch it a little to make it human tasteful"*), subject to original Summer Library terms and excluded from any commercial grant.

---

## 6. Intellectual Property & Trademark Disclaimer

*Slay the Spire* (cards, mechanics, enemies, relics, events, and terminology) is copyright and a trademark of **Mega Crit Games, LLC**.  
This project is an independent, strictly non-commercial technical & artistic presentation layer developed for simulation visualization, educational study, and personal portfolio display. It is not affiliated with, sponsored by, or endorsed by Mega Crit Games, LLC.
