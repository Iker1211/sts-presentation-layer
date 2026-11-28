# Third-Party Notices & Attributions

This project is an original, strictly non-commercial 2D & Augmented 8-Bit HD-2D presentation layer built on top of the open-source headless *Slay the Spire 1* simulator **[`gamerpuppy/sts_lightspeed`](https://github.com/gamerpuppy/sts_lightspeed)**, together with the open-source libraries, fonts, and audio assets credited below.

---

## 1. Upstream Headless Simulator (Core Engine Reference)

- **Project**: [`gamerpuppy/sts_lightspeed`](https://github.com/gamerpuppy/sts_lightspeed)
- **Pinned Upstream Commit**: `7476a81` (`Merge pull request #5 from daniel-ziegler/fixes`)
- **Copyright**: Copyright (c) 2021 `gamerpuppy`
- **License**: **MIT License**

> This repository does **not** vendor or redistribute `sts_lightspeed` source files in git history. Instead, [`scripts/setup_engine.sh`](./scripts/setup_engine.sh) clones `gamerpuppy/sts_lightspeed` at commit `7476a81` into `third_party/sts_lightspeed` (git-ignored), and [`engine/build.sh`](./engine/build.sh) compiles and links [`engine/sts_trace_runner.cpp`](./engine/sts_trace_runner.cpp) against it.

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

- **Project**: [`nlohmann/json`](https://github.com/nlohmann/json)
- **Copyright**: Copyright (c) 2013-2022 Niels Lohmann
- **License**: **MIT License**
- **Distribution Note**: Not vendored in this repository; fetched at build time via [`scripts/setup_engine.sh`](./scripts/setup_engine.sh) (shallow upstream submodule initialization) when compiling [`engine/sts_trace_runner.cpp`](./engine/sts_trace_runner.cpp).

---

## 3. Fonts (`web/assets/solarpunk/fonts/`)

- **Press Start 2P** (`PressStart2P-Regular.ttf`)
  - Designer: Cody "CodeMan38" Boisclair
  - Upstream Notice: `Copyright (c) 2012 The Press Start 2P Project Authors (cody@zone38.net), with Reserved Font Name "Press Start 2P".`
  - License: **SIL Open Font License, Version 1.1 (`OFL-1.1`)**
- **Silkscreen** (`Silkscreen-Regular.ttf`, `Silkscreen-Bold.ttf`)
  - Designer: Jason Kottke
  - Upstream Notice: `Copyright (c) 2001 The Silkscreen Project Authors (https://github.com/googlefonts/silkscreen)`
  - License: **SIL Open Font License, Version 1.1 (`OFL-1.1`)**

```text
-----------------------------------------------------------
SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007
-----------------------------------------------------------

PREAMBLE
The goals of the Open Font License (OFL) are to stimulate worldwide
development of collaborative font projects, to support the font creation
efforts of academic and linguistic communities, and to provide a free and
open framework in which fonts may be shared and improved in partnership
with others.

The OFL allows the licensed fonts to be used, studied, modified and
redistributed freely as long as they are not sold by themselves. The
fonts, including any derivative works, can be bundled, embedded,
redistributed and/or sold with any software provided that any reserved
names are not used by derivative works. The fonts and derivatives,
however, cannot be released under any other type of license. The
requirement for fonts to remain under this license does not apply
to any document created using the fonts or their derivatives.

DEFINITIONS
"Font Software" refers to the set of files released by the Copyright
Holder(s) under this license and clearly marked as such. This may
include source files, build scripts and documentation.

"Reserved Font Name" refers to any names specified as such after the
copyright statement(s).

"Original Version" refers to the collection of Font Software components as
distributed by the Copyright Holder(s).

"Modified Version" refers to any derivative made by adding to, deleting,
or substituting -- in part or in whole -- any of the components of the
Original Version, by changing formats or by porting the Font Software to a
new environment.

"Author" refers to any designer, engineer, programmer, technical
writer or other person who contributed to the Font Software.

PERMISSION & CONDITIONS
Permission is hereby granted, free of charge, to any person obtaining
a copy of the Font Software, to use, study, copy, merge, embed, modify,
redistribute, and sell modified and unmodified copies of the Font
Software, subject to the following conditions:

1) Neither the Font Software nor any of its individual components,
in Original or Modified Versions, may be sold by itself.

2) Original or Modified Versions of the Font Software may be bundled,
redistributed and/or sold with any software, provided that each copy
contains the above copyright notice and this license. These can be
included either as stand-alone text files, human-readable headers or
in the appropriate machine-readable metadata fields within text or
binary files as long as those fields can be easily viewed by the user.

3) No Modified Version of the Font Software may use the Reserved Font
Name(s) unless explicit written permission is granted by the corresponding
Copyright Holder. This restriction only applies to the primary font name as
presented to the users.

4) The name(s) of the Copyright Holder(s) or the Author(s) of the Font
Software shall not be used to promote, endorse or advertise any
Modified Version, except to acknowledge the contribution(s) of the
Copyright Holder(s) and the Author(s) or with their explicit written
permission.

5) The Font Software, modified or unmodified, in part or in whole,
must be distributed entirely under this license, and must not be
distributed under any other license. The requirement for fonts to
remain under this license does not apply to any document created
using the Font Software.

TERMINATION
This license becomes null and void if any of the above conditions are
not met.

DISCLAIMER
THE FONT SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO ANY WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT
OF COPYRIGHT, PATENT, TRADEMARK, OR OTHER RIGHT. IN NO EVENT SHALL THE
COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
INCLUDING ANY GENERAL, SPECIAL, INDIRECT, INCIDENTAL, OR CONSEQUENTIAL
DAMAGES, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF THE USE OR INABILITY TO USE THE FONT SOFTWARE OR FROM
OTHER DEALINGS IN THE FONT SOFTWARE.
```

---

## 4. Sound Effects (`web/assets/solarpunk/audio/sfx/`)

- **Assets**: `chop.ogg`, `confirmation_002.ogg`, `doorClose_1.ogg`, `doorClose_4.ogg`, `doorOpen_2.ogg`, `drop_002.ogg`, `error_006.ogg`, `impactWood_light_002.ogg`, `impactWood_light_003.ogg`
- **Source**: **Kenney Audio Assets** (bundled via Summer Library)
- **License**: **Creative Commons Zero v1.0 Universal (`CC0 1.0` Public Domain)**

---

## 5. Temporary Music Tracks (`web/assets/solarpunk/audio/music/`)

- **Tracks**: `Apple Cider.mp3` (*Ko-Fi 2023*), `Insect Factory.mp3` (*Another Bag of Chips*), `squashin_bugs_fixed.mp3`, `the_fun_run.mp3`
- **Composer / Artist Credit**: **Zane Little** (`https://ko-fi.com/zanelittle`) and the Summer Engine / OPAL HEART Solarpunk prototype asset library.
- **Note**: Retained temporarily byte-intact at the author's explicit direction (*"OST is pure wood OPAL HEART. Later we will touch it a little to make it human tasteful"*), governed by original composer and Summer Library terms, and excluded from any commercial grant.

---

## 6. Intellectual Property & Trademark Disclaimer

*Slay the Spire* (including its game mechanics, card names, relics, monsters, events, and associated terminology) is copyright and a trademark of **Mega Crit Games, LLC**.

This repository is an independent, strictly non-commercial technical and artistic presentation layer created for simulation visualization, educational study, and portfolio showcase. It is **not** affiliated with, sponsored by, or endorsed by Mega Crit Games, LLC.
