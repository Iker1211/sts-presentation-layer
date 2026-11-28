// Atmospheric 2D Panoramic Arena Backdrops for Slay the Spire (Acts 1–4)
// Matches the dark-fantasy forged-iron & molten-crimson Ironclad card aesthetic.

let _backdropUid = 0;

function nextPrefix(tag) {
  _backdropUid += 1;
  return `bg_${tag}_${_backdropUid}`;
}

function renderExordium(p) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 540" preserveAspectRatio="xMidYMid slice" class="arena-backdrop backdrop-act1" role="img" aria-label="Act 1: Exordium Arena">
  <defs>
    <linearGradient id="${p}_sky" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#0b1214"/>
      <stop offset="48%" stop-color="#172526"/>
      <stop offset="100%" stop-color="#1e2a24"/>
    </linearGradient>
    <radialGradient id="${p}_mist" cx="50%" cy="62%" r="55%">
      <stop offset="0%" stop-color="#3a5948" stop-opacity="0.34"/>
      <stop offset="60%" stop-color="#182b24" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#0a1212" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="${p}_fire" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff4b8" stop-opacity="0.95"/>
      <stop offset="32%" stop-color="#ff8c24" stop-opacity="0.72"/>
      <stop offset="70%" stop-color="#c93610" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#3a0a06" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="${p}_stone" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#3c4647"/>
      <stop offset="50%" stop-color="#242c2e"/>
      <stop offset="100%" stop-color="#121719"/>
    </linearGradient>
    <linearGradient id="${p}_stone_dark" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#273032"/>
      <stop offset="100%" stop-color="#0f1415"/>
    </linearGradient>
    <linearGradient id="${p}_floor" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#2a3330"/>
      <stop offset="35%" stop-color="#1d2422"/>
      <stop offset="100%" stop-color="#0e1212"/>
    </linearGradient>
    <linearGradient id="${p}_moss" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#4e7d47"/>
      <stop offset="100%" stop-color="#1f3b22"/>
    </linearGradient>
  </defs>

  <!-- Deep Subterranean Crypt Sky -->
  <rect width="1200" height="540" fill="url(#${p}_sky)"/>
  <ellipse cx="600" cy="310" rx="620" ry="260" fill="url(#${p}_mist)"/>

  <!-- Distant Crypt Arches -->
  <g opacity="0.55">
    <path d="M 140 390 L 140 160 Q 260 60 380 160 L 380 390 Z" fill="#0d1517" stroke="#223030" stroke-width="3"/>
    <path d="M 460 390 L 460 130 Q 600 32 740 130 L 740 390 Z" fill="#0b1214" stroke="#263634" stroke-width="3"/>
    <path d="M 820 390 L 820 160 Q 940 60 1060 160 L 1060 390 Z" fill="#0d1517" stroke="#223030" stroke-width="3"/>
    <!-- Distant hanging stalactites -->
    <polygon points="220,104 234,158 246,104" fill="#182324"/>
    <polygon points="560,72 574,142 588,72" fill="#182324"/>
    <polygon points="618,74 628,124 640,76" fill="#162122"/>
    <polygon points="914,104 926,154 940,104" fill="#182324"/>
  </g>

  <!-- Cracked Midground Stone Wall Masonry -->
  <g stroke="#0c1112" stroke-width="2" opacity="0.5">
    <line x1="0" y1="260" x2="1200" y2="260"/>
    <line x1="0" y1="320" x2="1200" y2="320"/>
    <line x1="180" y1="260" x2="180" y2="320"/>
    <line x1="420" y1="260" x2="420" y2="320"/>
    <line x1="780" y1="260" x2="780" y2="320"/>
    <line x1="1020" y1="260" x2="1020" y2="320"/>
  </g>

  <!-- Ancient Fluted Stone Pillars -->
  <g>
    <!-- Far Left Pillar -->
    <rect x="46" y="34" width="96" height="366" fill="url(#${p}_stone)" stroke="#0d1213" stroke-width="2.5"/>
    <rect x="34" y="18" width="120" height="28" rx="4" fill="url(#${p}_stone_dark)" stroke="#0d1213" stroke-width="2"/>
    <rect x="36" y="378" width="116" height="28" rx="3" fill="url(#${p}_stone_dark)" stroke="#0d1213" stroke-width="2"/>
    <line x1="74" y1="48" x2="74" y2="376" stroke="#13191b" stroke-width="4"/>
    <line x1="108" y1="48" x2="108" y2="376" stroke="#13191b" stroke-width="4"/>
    <!-- Creeping Moss & Vines Left -->
    <path d="M 46 60 Q 74 96 64 148 Q 86 184 72 234 Q 58 260 52 296" fill="none" stroke="url(#${p}_moss)" stroke-width="7" stroke-linecap="round"/>
    <path d="M 118 46 Q 134 94 124 142 Q 108 176 120 218" fill="none" stroke="#3c6b3a" stroke-width="5" stroke-linecap="round"/>

    <!-- Mid-Left Broken Pillar -->
    <path d="M 380 44 L 448 44 L 448 386 L 380 386 Z" fill="url(#${p}_stone_dark)" stroke="#0d1213" stroke-width="2"/>
    <path d="M 382 140 Q 410 156 446 138 L 446 164 Q 408 174 382 158 Z" fill="url(#${p}_moss)" opacity="0.72"/>

    <!-- Mid-Right Pillar -->
    <path d="M 752 44 L 820 44 L 820 386 L 752 386 Z" fill="url(#${p}_stone_dark)" stroke="#0d1213" stroke-width="2"/>
    <path d="M 754 92 Q 788 122 818 104 L 818 134 Q 782 142 754 114 Z" fill="url(#${p}_moss)" opacity="0.72"/>

    <!-- Far Right Pillar -->
    <rect x="1058" y="34" width="96" height="366" fill="url(#${p}_stone)" stroke="#0d1213" stroke-width="2.5"/>
    <rect x="1046" y="18" width="120" height="28" rx="4" fill="url(#${p}_stone_dark)" stroke="#0d1213" stroke-width="2"/>
    <rect x="1048" y="378" width="116" height="28" rx="3" fill="url(#${p}_stone_dark)" stroke="#0d1213" stroke-width="2"/>
    <line x1="1088" y1="48" x2="1088" y2="376" stroke="#13191b" stroke-width="4"/>
    <line x1="1122" y1="48" x2="1122" y2="376" stroke="#13191b" stroke-width="4"/>
    <path d="M 1068 62 Q 1094 112 1082 170 Q 1110 218 1094 282" fill="none" stroke="url(#${p}_moss)" stroke-width="7" stroke-linecap="round"/>
  </g>

  <!-- Flickering Iron Wall Braziers -->
  <g class="bg-brazier">
    <!-- Left Brazier -->
    <circle cx="414" cy="240" r="88" fill="url(#${p}_fire)"/>
    <path d="M 392 252 L 436 252 L 428 274 L 400 274 Z" fill="#1c2026" stroke="#0c0e12" stroke-width="2"/>
    <path d="M 414 274 L 414 386" stroke="#1c2026" stroke-width="6"/>
    <path d="M 398 252 Q 402 222 414 206 Q 426 222 430 252 Z" fill="#ff6614"/>
    <path d="M 405 252 Q 409 230 414 218 Q 421 230 424 252 Z" fill="#ffe878"/>

    <!-- Right Brazier -->
    <circle cx="786" cy="240" r="88" fill="url(#${p}_fire)"/>
    <path d="M 764 252 L 808 252 L 800 274 L 772 274 Z" fill="#1c2026" stroke="#0c0e12" stroke-width="2"/>
    <path d="M 786 274 L 786 386" stroke="#1c2026" stroke-width="6"/>
    <path d="M 770 252 Q 774 222 786 206 Q 798 222 802 252 Z" fill="#ff6614"/>
    <path d="M 777 252 Q 781 230 786 218 Q 793 230 796 252 Z" fill="#ffe878"/>
  </g>

  <!-- Arena Flagstone Combat Floor -->
  <g>
    <rect x="0" y="384" width="1200" height="156" fill="url(#${p}_floor)"/>
    <line x1="0" y1="384" x2="1200" y2="384" stroke="#475951" stroke-width="3" stroke-opacity="0.6"/>
    <!-- Perspective Stone Slabs -->
    <g stroke="#0c1110" stroke-width="2" opacity="0.65">
      <line x1="0" y1="422" x2="1200" y2="422"/>
      <line x1="0" y1="472" x2="1200" y2="472"/>
      <line x1="200" y1="384" x2="110" y2="540"/>
      <line x1="400" y1="384" x2="340" y2="540"/>
      <line x1="600" y1="384" x2="600" y2="540"/>
      <line x1="800" y1="384" x2="860" y2="540"/>
      <line x1="1000" y1="384" x2="1090" y2="540"/>
    </g>
    <!-- Moss tufts in floor cracks -->
    <ellipse cx="268" cy="422" rx="22" ry="4" fill="#3a6337" opacity="0.65"/>
    <ellipse cx="920" cy="424" rx="28" ry="4" fill="#3a6337" opacity="0.6"/>
    <ellipse cx="598" cy="472" rx="34" ry="5" fill="#2e522d" opacity="0.55"/>
  </g>

  <!-- Floating Embers & Spores -->
  <g opacity="0.72">
    <circle cx="386" cy="192" r="2.2" fill="#ffd966"/>
    <circle cx="436" cy="176" r="1.8" fill="#ff7c24"/>
    <circle cx="766" cy="186" r="2.1" fill="#ffd966"/>
    <circle cx="808" cy="168" r="1.9" fill="#ff7c24"/>
    <circle cx="540" cy="240" r="2" fill="#7bd688" opacity="0.55"/>
    <circle cx="672" cy="212" r="2.2" fill="#7bd688" opacity="0.45"/>
  </g>
</svg>`;
}

function renderCity(p) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 540" preserveAspectRatio="xMidYMid slice" class="arena-backdrop backdrop-act2" role="img" aria-label="Act 2: The City Arena">
  <defs>
    <linearGradient id="${p}_sky" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#110c1c"/>
      <stop offset="48%" stop-color="#221730"/>
      <stop offset="100%" stop-color="#2d1924"/>
    </linearGradient>
    <radialGradient id="${p}_glass" cx="50%" cy="40%" r="60%">
      <stop offset="0%" stop-color="#ffaa42" stop-opacity="0.9"/>
      <stop offset="45%" stop-color="#b82424" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="#360912" stop-opacity="0.35"/>
    </radialGradient>
    <linearGradient id="${p}_ray" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ff8c38" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#ff4824" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="${p}_gothic" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#2e2a3b"/>
      <stop offset="50%" stop-color="#1b1824"/>
      <stop offset="100%" stop-color="#100d16"/>
    </linearGradient>
    <linearGradient id="${p}_floor" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#332833"/>
      <stop offset="42%" stop-color="#201924"/>
      <stop offset="100%" stop-color="#110d14"/>
    </linearGradient>
  </defs>

  <!-- Misty Gothic Twilight Sky -->
  <rect width="1200" height="540" fill="url(#${p}_sky)"/>

  <!-- Distant City Spire Skyline -->
  <g fill="#140f20" opacity="0.88">
    <polygon points="80,384 110,120 140,384"/>
    <polygon points="210,384 246,164 282,384"/>
    <polygon points="480,384 510,104 540,384"/>
    <polygon points="654,384 690,118 726,384"/>
    <polygon points="920,384 958,150 996,384"/>
    <polygon points="1060,384 1094,110 1128,384"/>
    <!-- Distant warm lit windows -->
    <rect x="242" y="218" width="8" height="16" fill="#ff9d3b" opacity="0.6"/>
    <rect x="506" y="182" width="8" height="18" fill="#ff8430" opacity="0.55"/>
    <rect x="686" y="196" width="8" height="18" fill="#ff9d3b" opacity="0.55"/>
    <rect x="954" y="214" width="8" height="16" fill="#ff8430" opacity="0.6"/>
  </g>

  <!-- Crimson Stained-Glass Cathedral Windows -->
  <g>
    <!-- Center Rose & Lancet Window -->
    <path d="M 526 384 L 526 154 Q 600 42 674 154 L 674 384 Z" fill="url(#${p}_glass)" stroke="#16111e" stroke-width="6"/>
    <circle cx="600" cy="146" r="42" fill="#ff9f3b" fill-opacity="0.32" stroke="#181222" stroke-width="4"/>
    <line x1="600" y1="74" x2="600" y2="384" stroke="#181222" stroke-width="5"/>
    <line x1="564" y1="150" x2="564" y2="384" stroke="#181222" stroke-width="3"/>
    <line x1="636" y1="150" x2="636" y2="384" stroke="#181222" stroke-width="3"/>
    <line x1="526" y1="226" x2="674" y2="226" stroke="#181222" stroke-width="4"/>
    <line x1="526" y1="306" x2="674" y2="306" stroke="#181222" stroke-width="4"/>

    <!-- Left Lancet Window -->
    <path d="M 270 384 L 270 184 Q 320 96 370 184 L 370 384 Z" fill="url(#${p}_glass)" opacity="0.72" stroke="#16111e" stroke-width="5"/>
    <line x1="320" y1="120" x2="320" y2="384" stroke="#181222" stroke-width="4"/>
    <line x1="270" y1="246" x2="370" y2="246" stroke="#181222" stroke-width="3"/>

    <!-- Right Lancet Window -->
    <path d="M 830 384 L 830 184 Q 880 96 930 184 L 930 384 Z" fill="url(#${p}_glass)" opacity="0.72" stroke="#16111e" stroke-width="5"/>
    <line x1="880" y1="120" x2="880" y2="384" stroke="#181222" stroke-width="4"/>
    <line x1="830" y1="246" x2="930" y2="246" stroke="#181222" stroke-width="3"/>
  </g>

  <!-- Diagonal Stained-Glass Light Shafts -->
  <polygon points="526,154 674,154 780,480 420,480" fill="url(#${p}_ray)"/>
  <polygon points="270,184 370,184 440,460 180,460" fill="url(#${p}_ray)" opacity="0.7"/>
  <polygon points="830,184 930,184 1020,460 760,460" fill="url(#${p}_ray)" opacity="0.7"/>

  <!-- Towering Gothic Buttresses & Pointed Ribbed Arches -->
  <g fill="url(#${p}_gothic)" stroke="#0b0811" stroke-width="2.5">
    <path d="M 0 0 L 146 0 L 146 392 L 0 392 Z"/>
    <path d="M 1054 0 L 1200 0 L 1200 392 L 1054 392 Z"/>
    <path d="M 146 92 Q 320 12 480 128 L 480 392 L 428 392 L 428 158 Q 312 68 146 150 Z"/>
    <path d="M 1054 92 Q 880 12 720 128 L 720 392 L 772 392 L 772 158 Q 888 68 1054 150 Z"/>
    <!-- Crimson Tattered City Banners -->
    <polygon points="434,162 474,162 474,296 454,274 434,304" fill="#7d141b" stroke="#1b0709" stroke-width="2"/>
    <polygon points="726,162 766,162 766,304 746,274 726,296" fill="#7d141b" stroke="#1b0709" stroke-width="2"/>
    <line x1="454" y1="176" x2="454" y2="254" stroke="#d9a441" stroke-width="2"/>
    <line x1="746" y1="176" x2="746" y2="254" stroke="#d9a441" stroke-width="2"/>
  </g>

  <!-- Gilded Gothic Arena Floor -->
  <g>
    <rect x="0" y="384" width="1200" height="156" fill="url(#${p}_floor)"/>
    <line x1="0" y1="384" x2="1200" y2="384" stroke="#8a5a3c" stroke-width="3" stroke-opacity="0.65"/>
    <g stroke="#110b14" stroke-width="2" opacity="0.72">
      <line x1="0" y1="424" x2="1200" y2="424"/>
      <line x1="0" y1="476" x2="1200" y2="476"/>
      <line x1="220" y1="384" x2="120" y2="540"/>
      <line x1="440" y1="384" x2="390" y2="540"/>
      <line x1="600" y1="384" x2="600" y2="540"/>
      <line x1="760" y1="384" x2="810" y2="540"/>
      <line x1="980" y1="384" x2="1080" y2="540"/>
    </g>
    <!-- Ornate Gold Floor Inlay Arc -->
    <ellipse cx="600" cy="458" rx="340" ry="38" fill="none" stroke="#c98e3b" stroke-width="2" stroke-opacity="0.28"/>
  </g>
</svg>`;
}

function renderBeyond(p) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 540" preserveAspectRatio="xMidYMid slice" class="arena-backdrop backdrop-act3" role="img" aria-label="Act 3: The Beyond Arena">
  <defs>
    <linearGradient id="${p}_void" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#0d071c"/>
      <stop offset="48%" stop-color="#1f1238"/>
      <stop offset="100%" stop-color="#2c1733"/>
    </linearGradient>
    <radialGradient id="${p}_nebula" cx="50%" cy="38%" r="54%">
      <stop offset="0%" stop-color="#d6782a" stop-opacity="0.34"/>
      <stop offset="45%" stop-color="#7c36b5" stop-opacity="0.26"/>
      <stop offset="100%" stop-color="#0f071f" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="${p}_monolith" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#3c2f59"/>
      <stop offset="52%" stop-color="#201836"/>
      <stop offset="100%" stop-color="#0d0919"/>
    </linearGradient>
    <linearGradient id="${p}_floor" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#2d2342"/>
      <stop offset="45%" stop-color="#1b142b"/>
      <stop offset="100%" stop-color="#0c0914"/>
    </linearGradient>
  </defs>

  <!-- Surreal Astral Void Sky -->
  <rect width="1200" height="540" fill="url(#${p}_void)"/>
  <ellipse cx="600" cy="210" rx="560" ry="230" fill="url(#${p}_nebula)"/>

  <!-- Giant Sacred Geometry Astral Rings -->
  <g fill="none" stroke-linecap="round">
    <circle cx="600" cy="196" r="168" stroke="#c87eff" stroke-width="2" stroke-opacity="0.28" stroke-dasharray="14 10"/>
    <circle cx="600" cy="196" r="130" stroke="#f5a742" stroke-width="1.8" stroke-opacity="0.38"/>
    <polygon points="600,44 732,272 468,272" stroke="#b96eff" stroke-width="1.6" stroke-opacity="0.26"/>
    <polygon points="600,348 732,120 468,120" stroke="#f5a742" stroke-width="1.4" stroke-opacity="0.22"/>
  </g>

  <!-- Floating Surreal Obsidian Monoliths & Pulsing Runes -->
  <g stroke="#090612" stroke-width="2.2">
    <!-- Far Left Floating Obelisk -->
    <polygon points="108,42 152,20 184,74 166,310 112,336 88,266" fill="url(#${p}_monolith)"/>
    <path d="M 134 94 L 148 118 L 134 142 L 120 118 Z M 134 156 L 134 234" fill="none" stroke="#ffba49" stroke-width="2.4" stroke-opacity="0.82"/>

    <!-- Mid-Left Tilted Monolith -->
    <polygon points="312,116 376,96 392,294 328,314" fill="url(#${p}_monolith)" opacity="0.86"/>
    <circle cx="352" cy="184" r="16" fill="none" stroke="#c47aff" stroke-width="2.4" stroke-opacity="0.8"/>
    <circle cx="352" cy="184" r="5" fill="#ffbe55"/>

    <!-- Mid-Right Tilted Monolith -->
    <polygon points="814,96 878,116 862,314 798,294" fill="url(#${p}_monolith)" opacity="0.86"/>
    <polygon points="838,156 854,186 838,216 822,186" fill="none" stroke="#c47aff" stroke-width="2.4" stroke-opacity="0.8"/>
    <circle cx="838" cy="186" r="5" fill="#ffbe55"/>

    <!-- Far Right Floating Obelisk -->
    <polygon points="1016,74 1048,20 1092,42 1112,266 1088,336 1034,310" fill="url(#${p}_monolith)"/>
    <path d="M 1064 94 L 1078 118 L 1064 142 L 1050 118 Z M 1064 156 L 1064 234" fill="none" stroke="#ffba49" stroke-width="2.4" stroke-opacity="0.82"/>

    <!-- Levitating Rock Shards -->
    <polygon points="240,180 264,162 272,196 248,206" fill="#2d2147"/>
    <polygon points="934,174 962,158 968,194 940,202" fill="#2d2147"/>
    <polygon points="584,170 600,144 616,170 600,204" fill="#3a285c" stroke="#f5a742" stroke-width="1.5"/>
  </g>

  <!-- Floating Astral Slate Arena Dais -->
  <g>
    <rect x="0" y="384" width="1200" height="156" fill="url(#${p}_floor)"/>
    <line x1="0" y1="384" x2="1200" y2="384" stroke="#b378f5" stroke-width="3" stroke-opacity="0.65"/>
    <g stroke="#0e0918" stroke-width="2" opacity="0.72">
      <line x1="0" y1="428" x2="1200" y2="428"/>
      <line x1="0" y1="480" x2="1200" y2="480"/>
      <line x1="200" y1="384" x2="100" y2="540"/>
      <line x1="420" y1="384" x2="360" y2="540"/>
      <line x1="600" y1="384" x2="600" y2="540"/>
      <line x1="780" y1="384" x2="840" y2="540"/>
      <line x1="1000" y1="384" x2="1100" y2="540"/>
    </g>
    <!-- Glowing Geometric Floor Sigils -->
    <polygon points="600,404 680,452 600,500 520,452" fill="none" stroke="#f5a742" stroke-width="1.8" stroke-opacity="0.38"/>
    <polygon points="600,418 654,452 600,486 546,452" fill="none" stroke="#c87eff" stroke-width="1.5" stroke-opacity="0.38"/>
  </g>

  <!-- Floating Astral Motes -->
  <g>
    <circle cx="212" cy="112" r="2.5" fill="#ffd166"/>
    <circle cx="468" cy="96" r="2" fill="#d396ff"/>
    <circle cx="728" cy="84" r="2.4" fill="#ffd166"/>
    <circle cx="984" cy="120" r="2.2" fill="#d396ff"/>
    <circle cx="540" cy="310" r="2" fill="#ffae42" opacity="0.8"/>
    <circle cx="672" cy="296" r="2.2" fill="#d396ff" opacity="0.8"/>
  </g>
</svg>`;
}

function renderEnding(p) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 540" preserveAspectRatio="xMidYMid slice" class="arena-backdrop backdrop-act4" role="img" aria-label="Act 4: The Ending Arena">
  <defs>
    <linearGradient id="${p}_sky" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#0c0306"/>
      <stop offset="50%" stop-color="#24070e"/>
      <stop offset="100%" stop-color="#3d0b10"/>
    </linearGradient>
    <radialGradient id="${p}_inferno" cx="50%" cy="62%" r="58%">
      <stop offset="0%" stop-color="#ff3814" stop-opacity="0.52"/>
      <stop offset="48%" stop-color="#9e0e16" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#120205" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="${p}_obsidian" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2c1d24"/>
      <stop offset="50%" stop-color="#160d12"/>
      <stop offset="100%" stop-color="#080406"/>
    </linearGradient>
    <linearGradient id="${p}_vein" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ff6b2b"/>
      <stop offset="50%" stop-color="#d41620"/>
      <stop offset="100%" stop-color="#6b060d"/>
    </linearGradient>
    <linearGradient id="${p}_floor" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#291419"/>
      <stop offset="45%" stop-color="#170a0d"/>
      <stop offset="100%" stop-color="#0a0406"/>
    </linearGradient>
  </defs>

  <!-- Infernal Obsidian Citadel Void -->
  <rect width="1200" height="540" fill="url(#${p}_sky)"/>
  <ellipse cx="600" cy="300" rx="640" ry="260" fill="url(#${p}_inferno)"/>

  <!-- Giant Ribbed Citadel Arches & Heart-Vein Pillars -->
  <g stroke="#080204" stroke-width="2.5">
    <!-- Center Cathedral Rib Arch -->
    <path d="M 320 390 Q 320 80 600 24 Q 880 80 880 390 L 826 390 Q 826 120 600 72 Q 374 120 374 390 Z" fill="url(#${p}_obsidian)"/>
    <!-- Outer Citadel Pillars -->
    <polygon points="34,0 162,0 138,392 52,392" fill="url(#${p}_obsidian)"/>
    <polygon points="1038,0 1166,0 1148,392 1062,392" fill="url(#${p}_obsidian)"/>
    <!-- Jagged Obsidian Spires -->
    <polygon points="210,390 250,124 294,390" fill="#180a0f"/>
    <polygon points="906,390 950,124 990,390" fill="#180a0f"/>
  </g>

  <!-- Pulsing Crimson Heart-Veins Entwining Pillars -->
  <g fill="none" stroke-linecap="round">
    <path d="M 86 12 C 122 86 68 164 114 248 C 138 296 96 346 112 388" stroke="url(#${p}_vein)" stroke-width="9"/>
    <path d="M 86 12 C 122 86 68 164 114 248 C 138 296 96 346 112 388" stroke="#ffba66" stroke-width="2" stroke-opacity="0.7"/>

    <path d="M 1114 12 C 1078 86 1132 164 1086 248 C 1062 296 1104 346 1088 388" stroke="url(#${p}_vein)" stroke-width="9"/>
    <path d="M 1114 12 C 1078 86 1132 164 1086 248 C 1062 296 1104 346 1088 388" stroke="#ffba66" stroke-width="2" stroke-opacity="0.7"/>

    <path d="M 358 386 C 350 248 418 122 600 52 C 782 122 850 248 842 386" stroke="#d41620" stroke-width="5" stroke-opacity="0.82"/>
    <path d="M 358 386 C 350 248 418 122 600 52 C 782 122 850 248 842 386" stroke="#ff9e42" stroke-width="1.5" stroke-opacity="0.75"/>
  </g>

  <!-- Volcanic Obsidian Arena Floor with Magma Fissures -->
  <g>
    <rect x="0" y="384" width="1200" height="156" fill="url(#${p}_floor)"/>
    <line x1="0" y1="384" x2="1200" y2="384" stroke="#d62828" stroke-width="3" stroke-opacity="0.75"/>
    <!-- Glowing Magma Cracks -->
    <path d="M 110 386 L 176 436 L 148 538 M 176 436 L 266 462" fill="none" stroke="#ff4d1a" stroke-width="3.2" stroke-opacity="0.7"/>
    <path d="M 110 386 L 176 436 L 148 538" fill="none" stroke="#ffe178" stroke-width="1.1" stroke-opacity="0.8"/>
    <path d="M 1088 386 L 1014 438 L 1046 538 M 1014 438 L 932 464" fill="none" stroke="#ff4d1a" stroke-width="3.2" stroke-opacity="0.7"/>
    <path d="M 1088 386 L 1014 438 L 1046 538" fill="none" stroke="#ffe178" stroke-width="1.1" stroke-opacity="0.8"/>
    <path d="M 480 420 L 600 456 L 720 420 M 600 456 L 600 538" fill="none" stroke="#ff3814" stroke-width="2.6" stroke-opacity="0.55"/>
  </g>

  <!-- Rising Infernal Embers -->
  <g>
    <circle cx="240" cy="240" r="2.6" fill="#ffdc6b"/>
    <circle cx="420" cy="196" r="2.2" fill="#ff6e24"/>
    <circle cx="600" cy="152" r="2.8" fill="#ffe484"/>
    <circle cx="786" cy="204" r="2.2" fill="#ff6e24"/>
    <circle cx="964" cy="248" r="2.5" fill="#ffdc6b"/>
    <circle cx="510" cy="312" r="2.1" fill="#ff4814"/>
    <circle cx="696" cy="324" r="2.3" fill="#ff9e36"/>
  </g>
</svg>`;
}

/**
 * Returns a panoramic dark-fantasy 2D SVG arena backdrop (viewBox="0 0 1200 540")
 * for the given Slay the Spire act (1: Exordium, 2: The City, 3: The Beyond, 4: The Ending).
 * @param {number|string} act
 * @returns {string}
 */
export function getActBackdropSvg(act) {
  const num = Number(act) || 1;
  if (num === 2) return renderCity(nextPrefix('act2'));
  if (num === 3) return renderBeyond(nextPrefix('act3'));
  if (num >= 4) return renderEnding(nextPrefix('act4'));
  return renderExordium(nextPrefix('act1'));
}

if (typeof window !== 'undefined') {
  window.STSAssets = window.STSAssets || {};
  window.STSAssets.getActBackdropSvg = getActBackdropSvg;
}
