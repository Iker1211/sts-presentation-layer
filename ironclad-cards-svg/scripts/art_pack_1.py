"""Bespoke dark-fantasy Slay the Spire SVG artwork for Ironclad cards 1-25."""

from __future__ import annotations

ART_PACK: dict[str, tuple[str, str]] = {
    # 1. STRIKE_RED — Diagonal blazing iron greatsword slash across dark crimson battleground with ember sparks
    "STRIKE_RED": (
        """    <radialGradient id="a_strike_red_bg" cx="56%" cy="46%" r="68%">
      <stop offset="0%" stop-color="#6b1614"/>
      <stop offset="48%" stop-color="#2b0a0c"/>
      <stop offset="100%" stop-color="#0d0507"/>
    </radialGradient>
    <linearGradient id="a_strike_red_arc" x1="100%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#fff4b8" stop-opacity="0.95"/>
      <stop offset="32%" stop-color="#ff7b24" stop-opacity="0.9"/>
      <stop offset="72%" stop-color="#c91818" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="#4a0608" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="a_strike_red_blade" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#eef3f8"/>
      <stop offset="42%" stop-color="#8b96a6"/>
      <stop offset="78%" stop-color="#3b434f"/>
      <stop offset="100%" stop-color="#1b1f26"/>
    </linearGradient>
    <linearGradient id="a_strike_red_edge" x1="100%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#fff8d6"/>
      <stop offset="50%" stop-color="#ff9038"/>
      <stop offset="100%" stop-color="#d92218"/>
    </linearGradient>
    <linearGradient id="a_strike_red_hilt" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#d8a056"/>
      <stop offset="55%" stop-color="#6c4520"/>
      <stop offset="100%" stop-color="#24130b"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_strike_red_bg)"/>
    <!-- Smokey battleground clouds & distant haze -->
    <path d="M 24 180 Q 82 152 146 174 T 276 160 L 276 224 L 24 224 Z" fill="#180608" opacity="0.85"/>
    <path d="M 24 198 Q 108 176 176 196 T 276 184 L 276 224 L 24 224 Z" fill="#0d0305" opacity="0.9"/>
    <!-- Sweeping fiery slash trail -->
    <path d="M 252 60 C 206 66 132 104 68 184 C 122 144 188 112 246 94 Z" fill="url(#a_strike_red_arc)" opacity="0.88"/>
    <path d="M 250 70 C 192 84 128 122 76 188 C 122 138 186 106 244 86 Z" fill="#fff0b5" opacity="0.65"/>
    <path d="M 240 108 C 188 122 134 152 94 202 C 138 166 192 138 238 122 Z" fill="#b81b15" opacity="0.5"/>
    <!-- Motion speed streaks -->
    <line x1="234" y1="62" x2="148" y2="124" stroke="#ffae42" stroke-width="1.6" stroke-opacity="0.55"/>
    <line x1="256" y1="92" x2="178" y2="148" stroke="#ff5e24" stroke-width="1.4" stroke-opacity="0.5"/>
    <!-- Diagonal Iron Greatsword -->
    <g>
      <!-- Blade dark bevel & light bevel -->
      <polygon points="82,188 104,154 218,74 228,84 114,168" fill="url(#a_strike_red_blade)" stroke="#13090c" stroke-width="1.4" stroke-linejoin="round"/>
      <polygon points="82,188 108,162 222,78 228,84 114,168" fill="#292f38" opacity="0.72"/>
      <!-- Glowing heated cutting edge -->
      <path d="M 82 188 L 104 154 L 218 74" fill="none" stroke="url(#a_strike_red_edge)" stroke-width="3" stroke-linecap="round"/>
      <!-- Central blood fuller groove -->
      <line x1="114" y1="158" x2="206" y2="90" stroke="#151920" stroke-width="2.4" stroke-linecap="round"/>
      <line x1="116" y1="156" x2="204" y2="90" stroke="#ff8243" stroke-width="0.9" stroke-opacity="0.75"/>
      <!-- Horned iron crossguard -->
      <path d="M 198 62 L 214 78 L 226 68 L 236 80 L 222 92 L 238 108 L 226 112 L 210 92 L 192 74 Z" fill="url(#a_strike_red_hilt)" stroke="#160a08" stroke-width="1.4" stroke-linejoin="round"/>
      <!-- Grip & spiked pommel -->
      <polygon points="222,78 242,58 250,66 230,86" fill="#3a1914" stroke="#120706" stroke-width="1.2"/>
      <line x1="227" y1="73" x2="235" y2="81" stroke="#b8783c" stroke-width="1.4"/>
      <line x1="234" y1="66" x2="242" y2="74" stroke="#b8783c" stroke-width="1.4"/>
      <circle cx="248" cy="60" r="6" fill="url(#a_strike_red_hilt)" stroke="#160a08" stroke-width="1.3"/>
    </g>
    <!-- Impact starburst flash at blade tip -->
    <polygon points="84,186 98,176 92,164 106,172 118,162 112,178 128,184 110,190 112,204 98,194 82,202 88,188 70,182 86,178" fill="#fff3b0" opacity="0.92"/>
    <circle cx="96" cy="182" r="10" fill="#ff7324" opacity="0.55"/>
    <circle cx="96" cy="182" r="4.5" fill="#ffffff"/>
    <!-- Flying ember sparks -->
    <polygon points="62,158 76,168 68,172" fill="#ffb84d"/>
    <polygon points="122,196 142,188 134,200" fill="#ff6a1a"/>
    <polygon points="146,120 162,110 156,122" fill="#ffe18c"/>
    <circle cx="64" cy="196" r="2.6" fill="#ffcf66"/>
    <circle cx="136" cy="176" r="2.2" fill="#fff2b8"/>
    <circle cx="168" cy="146" r="2" fill="#ff7733"/>
    <circle cx="80" cy="136" r="1.8" fill="#ff9e42"/>
    <circle cx="192" cy="130" r="2.1" fill="#ffc95c"/>""",
    ),
    # 2. DEFEND_RED — Heavy forged iron kite shield angled forward with glowing steel rim, rivets, deflected blow
    "DEFEND_RED": (
        """    <radialGradient id="a_defend_red_bg" cx="68%" cy="38%" r="72%">
      <stop offset="0%" stop-color="#5c2818"/>
      <stop offset="44%" stop-color="#1e242e"/>
      <stop offset="100%" stop-color="#0b0d12"/>
    </radialGradient>
    <linearGradient id="a_defend_red_plate" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#6d7888"/>
      <stop offset="48%" stop-color="#3a424d"/>
      <stop offset="100%" stop-color="#191d24"/>
    </linearGradient>
    <linearGradient id="a_defend_red_rim" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#d4dee8"/>
      <stop offset="45%" stop-color="#7a8696"/>
      <stop offset="80%" stop-color="#ffaa55"/>
      <stop offset="100%" stop-color="#ff5e1a"/>
    </linearGradient>
    <linearGradient id="a_defend_red_crest" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#b52620"/>
      <stop offset="100%" stop-color="#4e0c0d"/>
    </linearGradient>
    <radialGradient id="a_defend_red_flash" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="38%" stop-color="#ffbb44" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#ff3b14" stop-opacity="0"/>
    </radialGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_defend_red_bg)"/>
    <!-- Cool defensive aura ward behind shield -->
    <path d="M 64 76 Q 134 52 204 82" fill="none" stroke="#8ec4f0" stroke-width="2" stroke-opacity="0.32"/>
    <path d="M 52 100 Q 130 68 214 102" fill="none" stroke="#8ec4f0" stroke-width="1.2" stroke-opacity="0.2"/>
    <!-- Shadow behind shield -->
    <path d="M 88 76 L 176 70 L 194 128 L 146 212 L 82 146 Z" fill="#07080b" opacity="0.65"/>
    <!-- Angled Forged Kite Shield -->
    <g>
      <!-- Thick side depth edge on left -->
      <path d="M 82 78 L 90 74 L 90 144 L 144 206 L 136 210 L 82 148 Z" fill="#1b2028" stroke="#0d1014" stroke-width="1.2"/>
      <!-- Main kite shield face -->
      <path d="M 90 74 Q 138 64 186 80 L 180 144 Q 166 184 142 208 Q 108 182 88 142 Z" fill="url(#a_defend_red_plate)" stroke="url(#a_defend_red_rim)" stroke-width="5" stroke-linejoin="round"/>
      <!-- Center vertical ridge shadow/highlight -->
      <path d="M 138 70 L 142 206 Q 109 180 90 141 L 92 75 Z" fill="#ffffff" opacity="0.09"/>
      <path d="M 138 70 L 184 81 L 178 143 Q 164 182 142 206 Z" fill="#0b0d12" opacity="0.28"/>
      <!-- Inner riveted iron frame -->
      <path d="M 101 85 Q 138 77 175 89 L 170 140 Q 158 172 141 193 Q 116 172 99 138 Z" fill="none" stroke="#222831" stroke-width="2"/>
      <!-- Crimson Ironclad emblem on shield face -->
      <polygon points="138,94 160,112 152,144 139,168 124,143 116,112" fill="url(#a_defend_red_crest)" stroke="#1a0909" stroke-width="1.5"/>
      <polygon points="138,104 149,116 144,136 138,148 132,136 127,116" fill="#e65532" opacity="0.68"/>
      <line x1="138" y1="95" x2="138" y2="167" stroke="#ffd8b5" stroke-width="1.2" stroke-opacity="0.5"/>
      <!-- Battle scratches on iron plate -->
      <line x1="106" y1="118" x2="124" y2="128" stroke="#bcc8d6" stroke-width="1.3" stroke-opacity="0.6"/>
      <line x1="112" y1="150" x2="128" y2="156" stroke="#11151b" stroke-width="1.5"/>
      <!-- Forged rivets around rim -->
      <circle cx="100" cy="84" r="2.4" fill="#c4ced9" stroke="#151920" stroke-width="0.9"/>
      <circle cx="138" cy="76" r="2.4" fill="#d8e2ec" stroke="#151920" stroke-width="0.9"/>
      <circle cx="174" cy="88" r="2.4" fill="#ffd199" stroke="#151920" stroke-width="0.9"/>
      <circle cx="98" cy="134" r="2.4" fill="#a8b4c2" stroke="#151920" stroke-width="0.9"/>
      <circle cx="170" cy="136" r="2.4" fill="#ffb870" stroke="#151920" stroke-width="0.9"/>
      <circle cx="141" cy="194" r="2.4" fill="#b4c0ce" stroke="#151920" stroke-width="0.9"/>
    </g>
    <!-- Deflected fiery incoming blow glancing off right rim -->
    <path d="M 262 72 Q 214 96 184 114" fill="none" stroke="#ff4818" stroke-width="6" stroke-linecap="round" opacity="0.72"/>
    <path d="M 262 72 Q 214 96 184 114" fill="none" stroke="#fff0b5" stroke-width="2.2" stroke-linecap="round"/>
    <!-- Ricochet spark fan bouncing away -->
    <circle cx="183" cy="113" r="22" fill="url(#a_defend_red_flash)"/>
    <path d="M 183 113 L 226 62 M 183 113 L 244 98 M 183 113 L 236 146 M 183 113 L 212 166" stroke="#ffae38" stroke-width="2.2" stroke-linecap="round"/>
    <path d="M 183 113 L 216 76 M 183 113 L 234 112 M 183 113 L 218 144" stroke="#fff7cc" stroke-width="1.3" stroke-linecap="round"/>
    <circle cx="234" cy="76" r="2.4" fill="#ffe184"/>
    <circle cx="246" cy="126" r="2.1" fill="#ff7c2b"/>
    <circle cx="206" cy="172" r="1.9" fill="#ffbc4d"/>""",
    ),
    # 3. BASH — Massive iron-bound warhammer/shield smashing forward into fractured armor plates with shockwaves
    "BASH": (
        """    <radialGradient id="a_bash_bg" cx="62%" cy="56%" r="72%">
      <stop offset="0%" stop-color="#852912"/>
      <stop offset="46%" stop-color="#35100c"/>
      <stop offset="100%" stop-color="#110708"/>
    </radialGradient>
    <linearGradient id="a_bash_head" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#8a93a0"/>
      <stop offset="45%" stop-color="#454c57"/>
      <stop offset="100%" stop-color="#1b1e24"/>
    </linearGradient>
    <linearGradient id="a_bash_wood" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#8a5632"/>
      <stop offset="100%" stop-color="#331a0d"/>
    </linearGradient>
    <linearGradient id="a_bash_armor" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#606875"/>
      <stop offset="100%" stop-color="#22262e"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_bash_bg)"/>
    <!-- Kinetic motion burst rays from impact point -->
    <polygon points="164,150 264,104 268,122" fill="#ff842b" opacity="0.28"/>
    <polygon points="164,150 266,164 256,184" fill="#ff5a1f" opacity="0.32"/>
    <polygon points="164,150 186,222 162,222" fill="#e03616" opacity="0.3"/>
    <!-- Concentric kinetic shockwave rings -->
    <ellipse cx="164" cy="148" rx="68" ry="52" transform="rotate(-24 164 148)" fill="none" stroke="#ff7c2b" stroke-width="2.2" stroke-opacity="0.45" stroke-dasharray="18 8"/>
    <ellipse cx="164" cy="148" rx="46" ry="34" transform="rotate(-24 164 148)" fill="none" stroke="#ffca58" stroke-width="2.6" stroke-opacity="0.72"/>
    <ellipse cx="164" cy="148" rx="26" ry="18" transform="rotate(-24 164 148)" fill="none" stroke="#fff3be" stroke-width="2.4" stroke-opacity="0.9"/>
    <!-- Fractured enemy armor plates on lower right -->
    <g>
      <polygon points="154,158 214,126 248,144 236,192 178,208" fill="url(#a_bash_armor)" stroke="#12141a" stroke-width="2"/>
      <!-- Shattered flying armor chunks -->
      <polygon points="218,118 242,106 248,124 226,130" fill="#59616e" stroke="#12141a" stroke-width="1.5"/>
      <polygon points="238,162 260,158 256,178 238,176" fill="#464d59" stroke="#12141a" stroke-width="1.5"/>
      <polygon points="184,204 206,198 214,216 190,218" fill="#3a404a" stroke="#12141a" stroke-width="1.5"/>
      <!-- Glowing vulnerable fissures across smashed plate -->
      <path d="M 164 152 L 194 148 L 216 134 M 186 150 L 204 170 L 232 176 M 176 164 L 184 196" fill="none" stroke="#ff6c1f" stroke-width="3.2" stroke-linecap="round"/>
      <path d="M 164 152 L 194 148 L 216 134 M 186 150 L 204 170 L 232 176 M 176 164 L 184 196" fill="none" stroke="#fff1a8" stroke-width="1.2" stroke-linecap="round"/>
    </g>
    <!-- Massive Iron-Bound Warhammer slamming down-right -->
    <g>
      <!-- Heavy oak & iron-banded haft -->
      <polygon points="48,194 128,110 140,122 60,206" fill="url(#a_bash_wood)" stroke="#160a06" stroke-width="1.6"/>
      <line x1="68" y1="176" x2="78" y2="186" stroke="#788290" stroke-width="4"/>
      <line x1="94" y1="148" x2="104" y2="158" stroke="#788290" stroke-width="4"/>
      <!-- Heavy forged iron hammer head -->
      <polygon points="94,74 138,56 176,120 144,160 112,134" fill="url(#a_bash_head)" stroke="#101218" stroke-width="2" stroke-linejoin="round"/>
      <!-- Beveled striking face & iron straps -->
      <polygon points="138,56 176,120 162,138 124,74" fill="#a2acb8" opacity="0.34"/>
      <polygon points="144,160 176,120 184,132 154,166" fill="#ff9e44" stroke="#170a08" stroke-width="1.4"/>
      <!-- Back spike & studs -->
      <polygon points="98,82 70,74 88,104" fill="#5e6775" stroke="#111318" stroke-width="1.5"/>
      <circle cx="128" cy="86" r="3" fill="#d0dae6" stroke="#181c22" stroke-width="1"/>
      <circle cx="144" cy="112" r="3" fill="#d0dae6" stroke="#181c22" stroke-width="1"/>
      <circle cx="158" cy="136" r="3" fill="#ffe0a8" stroke="#181c22" stroke-width="1"/>
    </g>
    <!-- Explosive impact star -->
    <polygon points="164,148 176,132 174,148 192,146 176,156 184,174 166,162 152,174 156,156 142,148 158,144" fill="#fff5ba"/>
    <circle cx="165" cy="150" r="6" fill="#ffffff"/>
    <!-- Flying debris sparks -->
    <circle cx="206" cy="106" r="2.6" fill="#ffca4d"/>
    <circle cx="242" cy="140" r="2.2" fill="#ff7324"/>
    <circle cx="136" cy="186" r="2.4" fill="#ffae38"/>""",
    ),
    # 4. ANGER — Roaring furious armored Ironclad visor/helm engulfed in jagged red-orange rage flames and glowing eyes
    "ANGER": (
        """    <radialGradient id="a_anger_bg" cx="50%" cy="54%" r="68%">
      <stop offset="0%" stop-color="#d42b14"/>
      <stop offset="46%" stop-color="#5e0c0b"/>
      <stop offset="100%" stop-color="#120305"/>
    </radialGradient>
    <linearGradient id="a_anger_fire" x1="50%" y1="100%" x2="50%" y2="0%">
      <stop offset="0%" stop-color="#fff5a8"/>
      <stop offset="35%" stop-color="#ff851b"/>
      <stop offset="72%" stop-color="#d61812"/>
      <stop offset="100%" stop-color="#520408" stop-opacity="0.2"/>
    </linearGradient>
    <linearGradient id="a_anger_helm" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#6b717d"/>
      <stop offset="45%" stop-color="#30333b"/>
      <stop offset="100%" stop-color="#151217"/>
    </linearGradient>
    <linearGradient id="a_anger_horn" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#2b2126"/>
      <stop offset="60%" stop-color="#875a4c"/>
      <stop offset="100%" stop-color="#ffbd6b"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_anger_bg)"/>
    <!-- Roaring jagged background rage flames -->
    <path d="M 46 218 L 62 140 L 82 162 L 96 86 L 122 126 L 150 58 L 178 122 L 206 82 L 220 158 L 242 132 L 254 218 Z" fill="url(#a_anger_fire)" opacity="0.92"/>
    <path d="M 74 220 L 92 146 L 116 164 L 150 78 L 184 162 L 208 142 L 226 220 Z" fill="#ffb830" opacity="0.58"/>
    <!-- Curved iron horns of Ironclad helm -->
    <path d="M 112 106 Q 76 92 68 58 Q 86 78 118 88 Z" fill="url(#a_anger_horn)" stroke="#160708" stroke-width="1.8" stroke-linejoin="round"/>
    <path d="M 188 106 Q 224 92 232 58 Q 214 78 182 88 Z" fill="url(#a_anger_horn)" stroke="#160708" stroke-width="1.8" stroke-linejoin="round"/>
    <!-- Furious Armored Helm -->
    <g>
      <!-- Outer dome & cheek plates -->
      <path d="M 102 108 Q 112 76 150 72 Q 188 76 198 108 L 206 164 L 182 204 L 150 212 L 118 204 L 94 164 Z" fill="url(#a_anger_helm)" stroke="#110608" stroke-width="2.2" stroke-linejoin="round"/>
      <!-- Firelit orange rim highlights along brow and cheeks -->
      <path d="M 104 110 Q 116 80 150 76 Q 184 80 196 110" fill="none" stroke="#ff8234" stroke-width="2.4" stroke-opacity="0.8"/>
      <path d="M 98 162 L 120 200 M 202 162 L 180 200" stroke="#ff5c1f" stroke-width="2" stroke-opacity="0.75"/>
      <!-- Central ridged crest -->
      <polygon points="145,73 155,73 158,128 150,142 142,128" fill="#525763" stroke="#14090c" stroke-width="1.4"/>
      <line x1="150" y1="75" x2="150" y2="138" stroke="#ffb066" stroke-width="1.4" stroke-opacity="0.65"/>
      <!-- Deep dark visor brow shadow -->
      <polygon points="104,118 148,132 196,118 192,146 150,152 108,146" fill="#0d0305"/>
      <!-- Blazing furious angled eye-slits -->
      <polygon points="112,124 142,136 136,143 114,135" fill="#fff7b0"/>
      <polygon points="188,124 158,136 164,143 186,135" fill="#fff7b0"/>
      <path d="M 110 124 L 143 137 M 190 124 L 157 137" stroke="#ff5e14" stroke-width="4" stroke-opacity="0.55"/>
      <!-- Roaring vented jaw grille glowing with furnace heat -->
      <polygon points="118,162 182,162 174,196 150,203 126,196" fill="#260606" stroke="#ff7c28" stroke-width="1.4"/>
      <polygon points="124,166 176,166 170,192 150,197 130,192" fill="#ff5418" opacity="0.85"/>
      <polygon points="134,170 166,170 162,188 150,192 138,188" fill="#fff099" opacity="0.9"/>
      <!-- Vertical iron jaw fangs/bars -->
      <line x1="134" y1="162" x2="136" y2="197" stroke="#1b181d" stroke-width="3.6"/>
      <line x1="150" y1="162" x2="150" y2="202" stroke="#1b181d" stroke-width="4"/>
      <line x1="166" y1="162" x2="164" y2="197" stroke="#1b181d" stroke-width="3.6"/>
    </g>
    <!-- Foreground leaping rage sparks & fire tongues -->
    <path d="M 96 134 Q 76 118 82 96 Q 94 114 102 126 Z" fill="#ffae2b" opacity="0.85"/>
    <path d="M 204 134 Q 224 118 218 96 Q 206 114 198 126 Z" fill="#ffae2b" opacity="0.85"/>
    <circle cx="72" cy="112" r="2.6" fill="#fff0a6"/>
    <circle cx="228" cy="108" r="2.6" fill="#fff0a6"/>
    <circle cx="150" cy="64" r="2.4" fill="#ffe17d"/>
    <circle cx="88" cy="176" r="2.2" fill="#ff8224"/>
    <circle cx="214" cy="178" r="2.2" fill="#ff8224"/>""",
    ),
    # 5. CLEAVE — Wide horizontal crimson sweeping crescent arc of heavy executioner blade slicing multiple silhouettes
    "CLEAVE": (
        """    <radialGradient id="a_cleave_bg" cx="50%" cy="48%" r="74%">
      <stop offset="0%" stop-color="#4e1620"/>
      <stop offset="52%" stop-color="#1f0c16"/>
      <stop offset="100%" stop-color="#0b060c"/>
    </radialGradient>
    <linearGradient id="a_cleave_arc" x1="100%" y1="50%" x2="0%" y2="50%">
      <stop offset="0%" stop-color="#5c080a" stop-opacity="0.15"/>
      <stop offset="35%" stop-color="#cc1818" stop-opacity="0.88"/>
      <stop offset="76%" stop-color="#ff6e24" stop-opacity="0.96"/>
      <stop offset="100%" stop-color="#fff8d6"/>
    </linearGradient>
    <linearGradient id="a_cleave_blade" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e4ebf2"/>
      <stop offset="55%" stop-color="#6d7684"/>
      <stop offset="100%" stop-color="#222730"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_cleave_bg)"/>
    <!-- Misty arena floor -->
    <path d="M 24 186 Q 150 172 276 186 L 276 224 L 24 224 Z" fill="#12060b"/>
    <!-- Three shadowy Spire enemy silhouettes being cleanly bisected -->
    <!-- Enemy 1 (Left) -->
    <g fill="#1c111a" stroke="#5c2832" stroke-width="1">
      <path d="M 74 134 L 84 96 L 98 92 L 106 106 L 100 132 Z"/>
      <path d="M 70 144 L 102 142 L 108 198 L 68 198 Z"/>
    </g>
    <!-- Enemy 2 (Center - tall horned foe) -->
    <g fill="#190e16" stroke="#752c36" stroke-width="1.1">
      <path d="M 134 132 L 138 86 L 128 70 L 146 82 L 160 82 L 176 70 L 168 88 L 172 130 Z"/>
      <path d="M 130 142 L 174 140 L 180 202 L 124 202 Z"/>
    </g>
    <!-- Enemy 3 (Right) -->
    <g fill="#1c111a" stroke="#5c2832" stroke-width="1">
      <path d="M 196 130 L 204 94 L 222 92 L 230 112 L 224 128 Z"/>
      <path d="M 192 140 L 228 138 L 234 196 L 190 196 Z"/>
    </g>
    <!-- Wide Horizontal Sweeping Crimson Crescent Slash -->
    <path d="M 268 112 C 204 128 112 134 32 118 C 94 156 194 156 268 134 Z" fill="url(#a_cleave_arc)"/>
    <path d="M 262 122 C 194 136 106 140 36 124 C 98 148 192 148 262 130 Z" fill="#fff3c4" opacity="0.88"/>
    <!-- Heavy Executioner Blade finishing on the left -->
    <g>
      <polygon points="36,118 82,126 78,144 42,144 30,130" fill="url(#a_cleave_blade)" stroke="#12090d" stroke-width="1.6" stroke-linejoin="round"/>
      <line x1="36" y1="126" x2="78" y2="132" stroke="#ffffff" stroke-width="1.6" stroke-opacity="0.8"/>
      <circle cx="52" cy="133" r="3" fill="#1b141a" stroke="#b8c4d0" stroke-width="0.9"/>
    </g>
    <!-- Bright orange-white cleave sparks at each enemy bisection -->
    <polygon points="88,136 96,126 94,136 104,138 94,142 94,152 88,142 78,144" fill="#fff4bd"/>
    <polygon points="152,136 164,122 160,136 174,138 160,144 162,158 150,144 136,146" fill="#fff8d6"/>
    <polygon points="212,133 220,124 218,134 228,136 218,140 218,148 212,140 202,141" fill="#ffd978"/>
    <!-- Flying crimson & ember droplets -->
    <circle cx="116" cy="116" r="2.4" fill="#ff5a24"/>
    <circle cx="182" cy="154" r="2.6" fill="#ff8432"/>
    <circle cx="122" cy="160" r="2" fill="#ffd266"/>
    <circle cx="242" cy="116" r="2.2" fill="#ff421c"/>""",
    ),
    # 6. WARCRY — Ironclad warrior silhouette head tilted back bellowing sonic shockwave rings into stormy sky
    "WARCRY": (
        """    <radialGradient id="a_warcry_bg" cx="50%" cy="32%" r="76%">
      <stop offset="0%" stop-color="#802220"/>
      <stop offset="48%" stop-color="#2b1224"/>
      <stop offset="100%" stop-color="#0c0712"/>
    </radialGradient>
    <radialGradient id="a_warcry_wave" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff4b8" stop-opacity="0.85"/>
      <stop offset="55%" stop-color="#ff6b24" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#a81418" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_warcry_armor" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#4e3d48"/>
      <stop offset="55%" stop-color="#21171f"/>
      <stop offset="100%" stop-color="#0d080d"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_warcry_bg)"/>
    <!-- Stormy cloudbanks & jagged Spire peaks -->
    <path d="M 24 108 Q 72 86 122 104 Q 178 80 232 100 L 276 90 L 276 50 L 24 50 Z" fill="#180a1a" opacity="0.65"/>
    <polygon points="24,188 64,142 98,176 140,148 184,174 226,136 276,184 276,224 24,224" fill="#140914" opacity="0.8"/>
    <!-- Expanding sonic roar aura & concentric shockwave rings -->
    <circle cx="150" cy="116" r="68" fill="url(#a_warcry_wave)"/>
    <ellipse cx="150" cy="108" rx="84" ry="44" fill="none" stroke="#ff7a2b" stroke-width="2.2" stroke-opacity="0.45"/>
    <ellipse cx="150" cy="112" rx="64" ry="33" fill="none" stroke="#ffad42" stroke-width="2.8" stroke-opacity="0.68"/>
    <ellipse cx="150" cy="116" rx="44" ry="22" fill="none" stroke="#ffe48c" stroke-width="3.2" stroke-opacity="0.88"/>
    <ellipse cx="150" cy="120" rx="24" ry="12" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-opacity="0.92"/>
    <!-- Vertical roar energy plumes shooting skyward -->
    <path d="M 142 120 L 122 56 L 136 62 L 148 118 Z" fill="#ffb84d" opacity="0.5"/>
    <path d="M 158 120 L 178 56 L 164 62 L 152 118 Z" fill="#ffb84d" opacity="0.5"/>
    <path d="M 148 120 L 150 52 L 156 120 Z" fill="#fff2b5" opacity="0.65"/>
    <!-- Ironclad Warrior Silhouette bellowing upward -->
    <g>
      <!-- Billowing tattered crimson cape -->
      <path d="M 110 160 Q 68 176 46 218 L 116 218 Z" fill="#5c1016" stroke="#180509" stroke-width="1.4"/>
      <path d="M 190 160 Q 232 176 254 218 L 184 218 Z" fill="#4a0c12" stroke="#180509" stroke-width="1.4"/>
      <!-- Heavy spiked pauldrons & armored torso -->
      <path d="M 88 218 L 96 168 Q 108 148 134 152 L 166 152 Q 192 148 204 168 L 212 218 Z" fill="url(#a_warcry_armor)" stroke="#ff823d" stroke-width="1.4"/>
      <!-- Pauldron spikes -->
      <polygon points="100,156 76,138 112,148" fill="#32232d" stroke="#ff964d" stroke-width="1.1"/>
      <polygon points="200,156 224,138 188,148" fill="#32232d" stroke="#ff964d" stroke-width="1.1"/>
      <!-- Head & horned visor tilted far back -->
      <path d="M 134 152 L 132 132 Q 134 114 150 112 Q 166 114 168 132 L 166 152 Z" fill="#1a1219" stroke="#ffb366" stroke-width="1.4"/>
      <path d="M 134 128 Q 114 114 116 98 Q 126 112 138 120 Z" fill="#3d2c36" stroke="#ff9e4a" stroke-width="1.1"/>
      <path d="M 166 128 Q 186 114 184 98 Q 174 112 162 120 Z" fill="#3d2c36" stroke="#ff9e4a" stroke-width="1.1"/>
      <!-- Glowing roaring maw light -->
      <ellipse cx="150" cy="126" rx="9" ry="5" fill="#fff5b8"/>
    </g>
    <!-- Rising embers & wind ash -->
    <circle cx="84" cy="96" r="2.2" fill="#ffcc5c"/>
    <circle cx="216" cy="88" r="2.5" fill="#ff7c2b"/>
    <circle cx="112" cy="72" r="1.9" fill="#ffe899"/>
    <circle cx="192" cy="70" r="2.1" fill="#ff9e38"/>
    <circle cx="72" cy="142" r="1.8" fill="#ff6622"/>
    <circle cx="232" cy="138" r="2" fill="#ffb84d"/>""",
    ),
    # 7. FLEX — Sculpted muscular armored arm/gauntlet flexing with radiating golden-red power surges and magma veins
    "FLEX": (
        """    <radialGradient id="a_flex_bg" cx="54%" cy="46%" r="72%">
      <stop offset="0%" stop-color="#9e3814"/>
      <stop offset="48%" stop-color="#451110"/>
      <stop offset="100%" stop-color="#140507"/>
    </radialGradient>
    <linearGradient id="a_flex_skin" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#d47d58"/>
      <stop offset="48%" stop-color="#8c3b28"/>
      <stop offset="100%" stop-color="#3b1411"/>
    </linearGradient>
    <linearGradient id="a_flex_iron" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#9ea8b6"/>
      <stop offset="50%" stop-color="#4d5460"/>
      <stop offset="100%" stop-color="#1c1f26"/>
    </linearGradient>
    <radialGradient id="a_flex_surge" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff4ad" stop-opacity="0.9"/>
      <stop offset="45%" stop-color="#ff7e1f" stop-opacity="0.52"/>
      <stop offset="100%" stop-color="#c41a14" stop-opacity="0"/>
    </radialGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_flex_bg)"/>
    <!-- Radiating golden-red power surge rays -->
    <g opacity="0.45">
      <polygon points="154,132 138,54 166,54" fill="#ffb838"/>
      <polygon points="154,132 224,62 246,84" fill="#ff7324"/>
      <polygon points="154,132 268,128 268,154" fill="#ff9e32"/>
      <polygon points="154,132 70,64 96,56" fill="#ff641f"/>
      <polygon points="154,132 42,118 46,96" fill="#e63a18"/>
    </g>
    <circle cx="152" cy="128" r="64" fill="url(#a_flex_surge)"/>
    <!-- Spiked iron shoulder pauldron on right -->
    <path d="M 186 142 Q 214 128 242 152 L 246 212 L 184 212 Z" fill="url(#a_flex_iron)" stroke="#14090a" stroke-width="2"/>
    <polygon points="216,138 238,112 234,148" fill="#7c8694" stroke="#14090a" stroke-width="1.6"/>
    <!-- Sculpted Muscular Flexing Arm -->
    <g>
      <!-- Massive bulging bicep & triceps -->
      <path d="M 102 184 Q 112 146 142 126 Q 174 106 200 138 Q 212 162 192 188 Q 162 204 114 198 Z" fill="url(#a_flex_skin)" stroke="#1c0908" stroke-width="2.2"/>
      <!-- Bicep specular highlight -->
      <path d="M 134 138 Q 158 122 182 136 Q 162 134 142 148 Z" fill="#ffb88c" opacity="0.52"/>
      <!-- Forearm bending up to fist -->
      <path d="M 114 196 Q 82 186 78 148 Q 76 118 96 98 L 126 112 Q 114 134 124 166 Z" fill="url(#a_flex_skin)" stroke="#1c0908" stroke-width="2.2"/>
      <!-- Glowing pulsing magma veins across bicep & forearm -->
      <path d="M 128 164 Q 148 140 170 144 M 150 146 Q 164 158 182 160 M 96 156 Q 104 138 114 124" fill="none" stroke="#ff661a" stroke-width="3.6" stroke-linecap="round" opacity="0.8"/>
      <path d="M 128 164 Q 148 140 170 144 M 150 146 Q 164 158 182 160 M 96 156 Q 104 138 114 124" fill="none" stroke="#fff3a8" stroke-width="1.4" stroke-linecap="round"/>
      <!-- Armored iron bracer & leather straps -->
      <path d="M 78 142 L 122 134 L 124 162 L 84 168 Z" fill="url(#a_flex_iron)" stroke="#12090a" stroke-width="1.8"/>
      <line x1="82" y1="150" x2="122" y2="144" stroke="#d99a4e" stroke-width="2"/>
      <circle cx="96" cy="158" r="2.3" fill="#ffe0a6"/>
      <circle cx="112" cy="154" r="2.3" fill="#ffe0a6"/>
      <!-- Clenched iron gauntlet fist -->
      <path d="M 84 102 Q 86 80 112 78 Q 134 80 136 100 L 128 118 L 92 118 Z" fill="url(#a_flex_iron)" stroke="#12090a" stroke-width="2"/>
      <!-- Knuckle ridges -->
      <line x1="98" y1="82" x2="98" y2="102" stroke="#181b22" stroke-width="1.8"/>
      <line x1="110" y1="80" x2="110" y2="102" stroke="#181b22" stroke-width="1.8"/>
      <line x1="122" y1="82" x2="122" y2="102" stroke="#181b22" stroke-width="1.8"/>
      <path d="M 94 102 L 126 102" stroke="#ffd27d" stroke-width="1.6" stroke-opacity="0.75"/>
    </g>
    <!-- Power flex shock-arcs & embers -->
    <path d="M 132 106 Q 158 88 188 106" fill="none" stroke="#ffe588" stroke-width="2.6" stroke-linecap="round"/>
    <path d="M 140 96 Q 160 82 182 96" fill="none" stroke="#ff7c24" stroke-width="1.8" stroke-linecap="round"/>
    <circle cx="158" cy="80" r="2.6" fill="#fff5b8"/>
    <circle cx="72" cy="96" r="2.2" fill="#ffae38"/>
    <circle cx="204" cy="100" r="2.4" fill="#ff7324"/>""",
    ),
    # 8. IRON_WAVE — Rolling tsunami wave of molten iron plates and jagged steel crests surging forward
    "IRON_WAVE": (
        """    <radialGradient id="a_iron_wave_bg" cx="62%" cy="42%" r="74%">
      <stop offset="0%" stop-color="#3c4f63"/>
      <stop offset="50%" stop-color="#1c222e"/>
      <stop offset="100%" stop-color="#0a0c12"/>
    </radialGradient>
    <linearGradient id="a_iron_wave_steel" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#dce8f5"/>
      <stop offset="38%" stop-color="#76879c"/>
      <stop offset="76%" stop-color="#353f4d"/>
      <stop offset="100%" stop-color="#171b22"/>
    </linearGradient>
    <linearGradient id="a_iron_wave_magma" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#b81c14"/>
      <stop offset="55%" stop-color="#ff7424"/>
      <stop offset="100%" stop-color="#fff2a8"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_iron_wave_bg)"/>
    <!-- Background molten horizon glow -->
    <ellipse cx="188" cy="186" rx="92" ry="44" fill="#ff5418" opacity="0.24"/>
    <!-- Rear secondary steel surge -->
    <path d="M 24 148 Q 72 106 128 118 Q 162 126 144 152 L 24 180 Z" fill="#2c3542" stroke="#6f8096" stroke-width="1.5"/>
    <!-- Main Rolling Tsunami Wave of Riveted Iron Plates -->
    <g>
      <!-- Molten under-glow inside wave curl -->
      <path d="M 122 184 Q 148 124 198 124 Q 222 124 222 146 Q 204 136 184 154 Q 168 168 176 196 Z" fill="url(#a_iron_wave_magma)" opacity="0.88"/>
      <!-- Primary surging metallic wave body -->
      <path d="M 24 218 L 24 166 C 58 148 92 98 148 80 C 194 66 238 82 246 118 C 230 100 202 96 182 110 C 156 128 158 166 196 188 L 258 206 L 258 224 L 24 224 Z" fill="url(#a_iron_wave_steel)" stroke="#10141a" stroke-width="2.2" stroke-linejoin="round"/>
      <!-- Segmented armor plate seams with molten orange glow -->
      <path d="M 66 196 C 84 146 114 106 158 84" fill="none" stroke="#ff7a24" stroke-width="2.4" stroke-opacity="0.85"/>
      <path d="M 102 204 C 118 154 144 114 192 86" fill="none" stroke="#ff9e38" stroke-width="2.2" stroke-opacity="0.85"/>
      <path d="M 138 206 C 144 162 164 118 220 96" fill="none" stroke="#ffbc52" stroke-width="1.8" stroke-opacity="0.85"/>
      <!-- Jagged razor steel wave crest teeth -->
      <polygon points="154,78 182,66 178,82" fill="#e6f0fa" stroke="#151a22" stroke-width="1.3"/>
      <polygon points="188,76 218,68 208,86" fill="#d4e4f4" stroke="#151a22" stroke-width="1.3"/>
      <polygon points="218,86 248,88 234,104" fill="#c8d8e8" stroke="#151a22" stroke-width="1.3"/>
      <!-- Bright defensive metallic sheen arc along crest -->
      <path d="M 66 146 C 102 104 146 82 194 78" fill="none" stroke="#ffffff" stroke-width="2.8" stroke-opacity="0.72" stroke-linecap="round"/>
      <!-- Forged rivets along iron wave plates -->
      <circle cx="88" cy="166" r="2.3" fill="#dce6f2" stroke="#181e26" stroke-width="0.9"/>
      <circle cx="118" cy="134" r="2.3" fill="#dce6f2" stroke="#181e26" stroke-width="0.9"/>
      <circle cx="152" cy="106" r="2.3" fill="#fff0cc" stroke="#181e26" stroke-width="0.9"/>
      <circle cx="132" cy="176" r="2.3" fill="#b4c4d6" stroke="#181e26" stroke-width="0.9"/>
    </g>
    <!-- Crashing iron spray & molten sparks at leading curl -->
    <polygon points="222,126 246,118 238,136" fill="#fff0b5"/>
    <polygon points="210,146 236,144 226,158" fill="#ff842b"/>
    <polygon points="236,162 258,158 250,174" fill="#b8d0e8"/>
    <circle cx="250" cy="108" r="2.6" fill="#ffe58c"/>
    <circle cx="204" cy="162" r="2.4" fill="#ff661c"/>
    <circle cx="254" cy="142" r="2.1" fill="#ffffff"/>""",
    ),
    # 9. BODY_SLAM — Charging spiked iron-armored juggernaut shoulder ramming forward with kinetic speed lines
    "BODY_SLAM": (
        """    <radialGradient id="a_body_slam_bg" cx="68%" cy="50%" r="74%">
      <stop offset="0%" stop-color="#7d2218"/>
      <stop offset="50%" stop-color="#2c0d10"/>
      <stop offset="100%" stop-color="#0d0608"/>
    </radialGradient>
    <linearGradient id="a_body_slam_steel" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#a8b2bf"/>
      <stop offset="42%" stop-color="#535c6b"/>
      <stop offset="100%" stop-color="#1a1d24"/>
    </linearGradient>
    <linearGradient id="a_body_slam_wave" x1="0%" y1="50%" x2="100%" y2="50%">
      <stop offset="0%" stop-color="#ff4818" stop-opacity="0"/>
      <stop offset="65%" stop-color="#ff8c2e" stop-opacity="0.82"/>
      <stop offset="100%" stop-color="#fff6c2"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_body_slam_bg)"/>
    <!-- High-velocity horizontal speed lines rushing right -->
    <g stroke-linecap="round">
      <line x1="28" y1="74" x2="138" y2="74" stroke="#ff7c32" stroke-width="2" stroke-opacity="0.48"/>
      <line x1="34" y1="98" x2="112" y2="98" stroke="#ffd278" stroke-width="1.6" stroke-opacity="0.52"/>
      <line x1="26" y1="148" x2="96" y2="148" stroke="#ff5e24" stroke-width="2.4" stroke-opacity="0.45"/>
      <line x1="36" y1="176" x2="124" y2="176" stroke="#ff9642" stroke-width="1.8" stroke-opacity="0.4"/>
      <line x1="28" y1="198" x2="162" y2="198" stroke="#c92418" stroke-width="2.2" stroke-opacity="0.5"/>
    </g>
    <!-- Kicked-up dust shockwave & debris floor -->
    <path d="M 32 212 Q 72 184 114 200 Q 152 178 196 204 L 254 222 L 24 222 Z" fill="#211214" opacity="0.85"/>
    <!-- Charging Juggernaut Armored Torso & Lowered Helm -->
    <g>
      <!-- Braced armored torso behind shoulder -->
      <path d="M 52 138 L 128 112 L 154 204 L 68 208 Z" fill="#2c313b" stroke="#11090c" stroke-width="2"/>
      <!-- Lowered horned helmet tucked behind pauldron -->
      <path d="M 88 90 Q 112 72 136 86 L 146 116 L 106 124 L 84 112 Z" fill="#3b414e" stroke="#12090c" stroke-width="1.8"/>
      <polygon points="104,82 78,66 96,94" fill="#707a8a" stroke="#12090c" stroke-width="1.4"/>
      <polygon points="132,96 144,100 138,108 128,104" fill="#ff5424"/>
      <!-- Massive Forefront Spiked Iron Pauldron Ramming Forward -->
      <path d="M 102 126 C 122 92 174 88 202 124 C 216 144 210 184 176 196 C 142 206 106 186 100 156 Z" fill="url(#a_body_slam_steel)" stroke="#111318" stroke-width="2.4"/>
      <!-- Layered riveted shoulder plates -->
      <path d="M 110 154 Q 154 134 204 150" fill="none" stroke="#171a22" stroke-width="3.2"/>
      <path d="M 114 174 Q 156 158 198 172" fill="none" stroke="#171a22" stroke-width="3"/>
      <path d="M 116 124 Q 154 98 192 122" fill="none" stroke="#e4eef8" stroke-width="2.2" stroke-opacity="0.65"/>
      <!-- Three brutal ramming iron spikes -->
      <polygon points="188,108 228,96 202,126" fill="#d4dee8" stroke="#14171e" stroke-width="1.8"/>
      <polygon points="204,134 246,138 204,158" fill="#ffe6b5" stroke="#14171e" stroke-width="1.8"/>
      <polygon points="194,166 232,182 184,186" fill="#c4d0dc" stroke="#14171e" stroke-width="1.8"/>
      <!-- Pauldron rivets -->
      <circle cx="136" cy="128" r="2.6" fill="#dce6f2" stroke="#14171e" stroke-width="0.9"/>
      <circle cx="164" cy="124" r="2.6" fill="#dce6f2" stroke="#14171e" stroke-width="0.9"/>
      <circle cx="152" cy="158" r="2.6" fill="#dce6f2" stroke="#14171e" stroke-width="0.9"/>
    </g>
    <!-- Curved Kinetic Bow-Wave ahead of impact -->
    <path d="M 218 76 Q 266 138 214 202 Q 252 138 206 84 Z" fill="url(#a_body_slam_wave)"/>
    <path d="M 232 88 Q 272 138 228 192" fill="none" stroke="#fff2b5" stroke-width="2.4" stroke-opacity="0.88"/>
    <!-- Shattered stone chunks & friction sparks -->
    <polygon points="242,102 256,96 254,110" fill="#ff9e38"/>
    <polygon points="244,174 260,180 248,190" fill="#707884" stroke="#12090c" stroke-width="1"/>
    <circle cx="252" cy="138" r="3" fill="#ffffff"/>
    <circle cx="234" cy="166" r="2.4" fill="#ffd266"/>""",
    ),
    # 10. TRUE_GRIT — Cracked iron gauntlet clenching fiercely amidst swirling ash and burnt cinders, unbroken shield barrier
    "TRUE_GRIT": (
        """    <radialGradient id="a_true_grit_bg" cx="50%" cy="54%" r="72%">
      <stop offset="0%" stop-color="#4d261a"/>
      <stop offset="52%" stop-color="#1e171a"/>
      <stop offset="100%" stop-color="#0b090c"/>
    </radialGradient>
    <linearGradient id="a_true_grit_ward" x1="50%" y1="0%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#fff4c4" stop-opacity="0.88"/>
      <stop offset="45%" stop-color="#d4a259" stop-opacity="0.42"/>
      <stop offset="100%" stop-color="#7c5632" stop-opacity="0.06"/>
    </linearGradient>
    <linearGradient id="a_true_grit_fist" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7a828f"/>
      <stop offset="50%" stop-color="#3c424c"/>
      <stop offset="100%" stop-color="#181b21"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_true_grit_bg)"/>
    <!-- Swirling ash vortex bands -->
    <path d="M 32 108 Q 92 78 152 94 T 268 86" fill="none" stroke="#85787c" stroke-width="2.2" stroke-opacity="0.28"/>
    <path d="M 28 148 Q 96 122 154 140 T 270 128" fill="none" stroke="#b86b42" stroke-width="1.8" stroke-opacity="0.32"/>
    <path d="M 42 184 Q 112 162 178 176 T 266 164" fill="none" stroke="#6c6268" stroke-width="2" stroke-opacity="0.3"/>
    <!-- Unbroken Golden-Steel Shield Barrier Dome -->
    <path d="M 60 156 C 62 84 102 64 150 64 C 198 64 238 84 240 156 C 216 122 184 108 150 108 C 116 108 84 122 60 156 Z" fill="url(#a_true_grit_ward)"/>
    <path d="M 62 154 C 66 86 104 66 150 66 C 196 66 234 86 238 154" fill="none" stroke="#ffe7a3" stroke-width="3.2" stroke-linecap="round"/>
    <path d="M 74 148 C 78 96 110 78 150 78 C 190 78 222 96 226 148" fill="none" stroke="#ff9642" stroke-width="1.4" stroke-opacity="0.65" stroke-dasharray="10 6"/>
    <!-- Cracked Clenched Iron Gauntlet Fist at center -->
    <g>
      <!-- Armored forearm rising from bottom -->
      <polygon points="122,222 126,172 174,172 180,222" fill="#2c3038" stroke="#111216" stroke-width="2"/>
      <!-- Wrist cuff -->
      <rect x="118" y="164" width="64" height="14" rx="3" fill="#525a66" stroke="#111216" stroke-width="1.8"/>
      <!-- Clenched iron fingers & knuckle plates -->
      <path d="M 110 130 Q 112 106 130 104 L 176 106 Q 192 108 192 128 L 186 166 L 116 166 Z" fill="url(#a_true_grit_fist)" stroke="#111318" stroke-width="2.2" stroke-linejoin="round"/>
      <!-- Segmented finger grooves -->
      <line x1="130" y1="106" x2="128" y2="144" stroke="#14171d" stroke-width="2.2"/>
      <line x1="150" y1="105" x2="150" y2="144" stroke="#14171d" stroke-width="2.2"/>
      <line x1="170" y1="106" x2="172" y2="144" stroke="#14171d" stroke-width="2.2"/>
      <!-- Heavy armored thumb wrapped across front -->
      <path d="M 112 138 L 154 136 Q 166 138 164 152 L 152 162 L 114 158 Z" fill="#596270" stroke="#111318" stroke-width="2"/>
      <!-- Glowing molten cracks running through the battered gauntlet -->
      <path d="M 136 112 L 144 126 L 138 136 M 162 114 L 156 128 L 166 138 M 132 146 L 146 156" fill="none" stroke="#ff661c" stroke-width="2.8" stroke-linecap="round"/>
      <path d="M 136 112 L 144 126 L 138 136 M 162 114 L 156 128 L 166 138 M 132 146 L 146 156" fill="none" stroke="#fff1a6" stroke-width="1.1" stroke-linecap="round"/>
    </g>
    <!-- Burnt cinders & glowing ash flakes deflecting off barrier -->
    <polygon points="74,84 84,78 82,90" fill="#ff7424"/>
    <polygon points="218,86 230,80 226,92" fill="#ff9e38"/>
    <polygon points="52,130 62,126 58,136" fill="#70666c"/>
    <polygon points="240,124 252,118 248,130" fill="#70666c"/>
    <circle cx="106" cy="70" r="2.6" fill="#fff2b5"/>
    <circle cx="196" cy="72" r="2.4" fill="#ffc95c"/>
    <circle cx="88" cy="186" r="2.2" fill="#ff7324"/>
    <circle cx="212" cy="184" r="2.2" fill="#ff7324"/>""",
    ),
    # 11. SHRUG_IT_OFF — Broad-shouldered Ironclad pauldrons deflecting incoming arrows/blades in bright metallic sparks
    "SHRUG_IT_OFF": (
        """    <radialGradient id="a_shrug_it_off_bg" cx="50%" cy="40%" r="74%">
      <stop offset="0%" stop-color="#3c4352"/>
      <stop offset="52%" stop-color="#1e1c26"/>
      <stop offset="100%" stop-color="#0b0a0f"/>
    </radialGradient>
    <linearGradient id="a_shrug_it_off_armor" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#96a3b5"/>
      <stop offset="36%" stop-color="#4e5868"/>
      <stop offset="100%" stop-color="#1c2028"/>
    </linearGradient>
    <linearGradient id="a_shrug_it_off_cape" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#7c191c"/>
      <stop offset="100%" stop-color="#2c070b"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_shrug_it_off_bg)"/>
    <!-- Subtle steel defensive halo behind shoulders -->
    <ellipse cx="150" cy="144" rx="92" ry="56" fill="#7da4c8" opacity="0.1"/>
    <!-- Broad-shouldered Ironclad Upper Torso -->
    <g>
      <!-- Crimson battle cloak drape -->
      <path d="M 68 176 L 54 222 L 246 222 L 232 176 Z" fill="url(#a_shrug_it_off_cape)"/>
      <!-- Heavy chestplate -->
      <path d="M 94 146 L 206 146 L 196 222 L 104 222 Z" fill="#2e3440" stroke="#11141a" stroke-width="2"/>
      <polygon points="150,154 176,174 168,216 150,222 132,216 124,174" fill="#3f4756" stroke="#11141a" stroke-width="1.5"/>
      <!-- Massive Left Pauldron -->
      <path d="M 62 184 Q 58 134 94 122 Q 124 114 134 148 Q 112 162 96 188 Z" fill="url(#a_shrug_it_off_armor)" stroke="#11141a" stroke-width="2.2"/>
      <path d="M 68 152 Q 94 134 128 140" fill="none" stroke="#dce8f5" stroke-width="2" stroke-opacity="0.72"/>
      <!-- Massive Right Pauldron -->
      <path d="M 238 184 Q 242 134 206 122 Q 176 114 166 148 Q 188 162 204 188 Z" fill="url(#a_shrug_it_off_armor)" stroke="#11141a" stroke-width="2.2"/>
      <path d="M 232 152 Q 206 134 172 140" fill="none" stroke="#dce8f5" stroke-width="2" stroke-opacity="0.72"/>
      <!-- Defiant slightly tilted horned Ironclad helm -->
      <path d="M 128 136 L 128 102 Q 134 82 152 82 Q 170 84 174 104 L 172 138 L 150 148 Z" fill="url(#a_shrug_it_off_armor)" stroke="#11141a" stroke-width="2"/>
      <path d="M 130 98 Q 112 86 110 68 Q 122 80 134 90 Z" fill="#6b7585" stroke="#11141a" stroke-width="1.4"/>
      <path d="M 172 98 Q 190 86 192 68 Q 180 80 168 90 Z" fill="#6b7585" stroke="#11141a" stroke-width="1.4"/>
      <polygon points="134,110 168,112 164,120 136,118" fill="#100b10"/>
      <line x1="140" y1="114" x2="148" y2="115" stroke="#ff7a38" stroke-width="2.2" stroke-linecap="round"/>
      <line x1="156" y1="115" x2="164" y2="115" stroke="#ff7a38" stroke-width="2.2" stroke-linecap="round"/>
    </g>
    <!-- Incoming Arrow #1 bouncing off Left Pauldron -->
    <line x1="36" y1="88" x2="90" y2="124" stroke="#8592a6" stroke-width="1.8" stroke-dasharray="5 3" stroke-opacity="0.65"/>
    <g transform="translate(88, 122) rotate(-42)">
      <line x1="0" y1="0" x2="0" y2="-48" stroke="#c49a6c" stroke-width="2.4"/>
      <polygon points="0,4 -4,-6 4,-6" fill="#dce6f2"/>
      <polygon points="0,-46 -6,-56 0,-52 6,-56" fill="#b82424"/>
    </g>
    <!-- Incoming Throwing Blade bouncing off Right Pauldron -->
    <line x1="264" y1="84" x2="210" y2="122" stroke="#8592a6" stroke-width="1.8" stroke-dasharray="5 3" stroke-opacity="0.65"/>
    <g transform="translate(212, 120) rotate(36)">
      <polygon points="0,0 -5,-26 0,-36 5,-26" fill="#d8e4f2" stroke="#151922" stroke-width="1.2"/>
      <rect x="-7" y="-26" width="14" height="3.5" fill="#705038"/>
      <rect x="-2.2" y="-38" width="4.4" height="12" fill="#3a221a"/>
    </g>
    <!-- Crisp metallic clang starbursts & bouncing sparks -->
    <polygon points="90,124 98,112 96,124 108,124 96,130 98,140 88,130 76,132 86,124 78,114" fill="#fff8d0"/>
    <polygon points="210,122 218,110 216,122 228,122 216,128 218,138 208,128 196,130 206,122 198,112" fill="#fff8d0"/>
    <circle cx="64" cy="108" r="2.2" fill="#ffe18c"/>
    <circle cx="104" cy="102" r="2" fill="#ffae38"/>
    <circle cx="236" cy="106" r="2.2" fill="#ffe18c"/>
    <circle cx="196" cy="100" r="2" fill="#ffae38"/>""",
    ),
    # 12. CLASH — Two massive broadswords crossing and colliding violently at center with blinding white-gold spark burst
    "CLASH": (
        """    <radialGradient id="a_clash_bg" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#853014"/>
      <stop offset="46%" stop-color="#321114"/>
      <stop offset="100%" stop-color="#0e060a"/>
    </radialGradient>
    <linearGradient id="a_clash_blade1" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#454d59"/>
      <stop offset="50%" stop-color="#dce6f2"/>
      <stop offset="100%" stop-color="#ffbb78"/>
    </linearGradient>
    <linearGradient id="a_clash_blade2" x1="100%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#353d4a"/>
      <stop offset="50%" stop-color="#c4d4e6"/>
      <stop offset="100%" stop-color="#708096"/>
    </linearGradient>
    <radialGradient id="a_clash_flash" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="30%" stop-color="#fff099" stop-opacity="0.92"/>
      <stop offset="68%" stop-color="#ff6e1c" stop-opacity="0.48"/>
      <stop offset="100%" stop-color="#a81414" stop-opacity="0"/>
    </radialGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_clash_bg)"/>
    <!-- Concentric metallic clang shock rings -->
    <circle cx="150" cy="134" r="64" fill="none" stroke="#ff8c32" stroke-width="1.8" stroke-opacity="0.42"/>
    <circle cx="150" cy="134" r="44" fill="none" stroke="#ffd878" stroke-width="2.2" stroke-opacity="0.65"/>
    <!-- Broadsword #2 (bottom-right to top-left) -->
    <g>
      <polygon points="72,66 94,74 218,176 206,188 82,86" fill="url(#a_clash_blade2)" stroke="#12141a" stroke-width="1.6" stroke-linejoin="round"/>
      <line x1="92" y1="84" x2="206" y2="176" stroke="#1c222b" stroke-width="2.2"/>
      <!-- Crossguard & hilt bottom-right -->
      <polygon points="194,198 226,164 234,172 202,206" fill="#5e6878" stroke="#12141a" stroke-width="1.5"/>
      <polygon points="214,186 238,206 230,214 206,194" fill="#3a2018" stroke="#120908" stroke-width="1.3"/>
      <circle cx="236" cy="212" r="5.5" fill="#7c8696" stroke="#12141a" stroke-width="1.3"/>
    </g>
    <!-- Broadsword #1 (bottom-left to top-right) -->
    <g>
      <polygon points="228,66 218,86 94,188 82,176 206,74" fill="url(#a_clash_blade1)" stroke="#12141a" stroke-width="1.6" stroke-linejoin="round"/>
      <line x1="208" y1="84" x2="94" y2="176" stroke="#45241c" stroke-width="2.2"/>
      <!-- Crossguard & hilt bottom-left -->
      <polygon points="106,198 74,164 66,172 98,206" fill="#c88d42" stroke="#160a08" stroke-width="1.5"/>
      <polygon points="86,186 62,206 70,214 94,194" fill="#4f1c14" stroke="#120908" stroke-width="1.3"/>
      <circle cx="64" cy="212" r="5.5" fill="#d49b4e" stroke="#160a08" stroke-width="1.3"/>
    </g>
    <!-- Blinding White-Gold Collision Flash at Center -->
    <circle cx="150" cy="132" r="46" fill="url(#a_clash_flash)"/>
    <polygon points="150,76 158,122 204,132 158,142 150,188 142,142 96,132 142,122" fill="#fff7cc" opacity="0.95"/>
    <polygon points="150,100 154,126 180,104 158,132 182,158 154,138 150,164 146,138 118,158 142,132 120,104 146,126" fill="#ffffff"/>
    <!-- Needle-sharp flying collision sparks -->
    <line x1="150" y1="132" x2="122" y2="74" stroke="#ffe17d" stroke-width="1.8" stroke-linecap="round"/>
    <line x1="150" y1="132" x2="184" y2="76" stroke="#ff9632" stroke-width="1.8" stroke-linecap="round"/>
    <line x1="150" y1="132" x2="216" y2="120" stroke="#ffe17d" stroke-width="1.6" stroke-linecap="round"/>
    <line x1="150" y1="132" x2="84" y2="122" stroke="#ff9632" stroke-width="1.6" stroke-linecap="round"/>
    <circle cx="116" cy="96" r="2.2" fill="#fff2b8"/>
    <circle cx="188" cy="102" r="2.4" fill="#ffbc42"/>
    <circle cx="148" cy="196" r="2.2" fill="#ff7c24"/>""",
    ),
    # 13. THUNDERCLAP — Armored gauntlets slamming together generating jagged electric golden-blue thunderbolts
    "THUNDERCLAP": (
        """    <radialGradient id="a_thunderclap_bg" cx="50%" cy="50%" r="72%">
      <stop offset="0%" stop-color="#3c4678"/>
      <stop offset="48%" stop-color="#191a36"/>
      <stop offset="100%" stop-color="#090814"/>
    </radialGradient>
    <radialGradient id="a_thunderclap_core" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="32%" stop-color="#a8ecff" stop-opacity="0.92"/>
      <stop offset="68%" stop-color="#ffbe38" stop-opacity="0.48"/>
      <stop offset="100%" stop-color="#3852c4" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_thunderclap_iron" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#9cb4cc"/>
      <stop offset="48%" stop-color="#485366"/>
      <stop offset="100%" stop-color="#1a1e29"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_thunderclap_bg)"/>
    <!-- Electric storm shockwave rings -->
    <circle cx="150" cy="136" r="72" fill="none" stroke="#6ec8ff" stroke-width="2" stroke-opacity="0.4" stroke-dasharray="14 6"/>
    <circle cx="150" cy="136" r="48" fill="none" stroke="#ffe078" stroke-width="2.4" stroke-opacity="0.62"/>
    <!-- Central blinding thunderclap energy core -->
    <circle cx="150" cy="136" r="46" fill="url(#a_thunderclap_core)"/>
    <!-- Jagged Golden-Blue Thunderbolts branching wildly across frame -->
    <g fill="none" stroke-linecap="round" stroke-linejoin="round">
      <!-- Outer blue-gold glow strokes -->
      <polyline points="150,136 134,102 152,88 124,56" stroke="#48b4ff" stroke-width="5" stroke-opacity="0.7"/>
      <polyline points="150,136 172,100 156,82 184,56" stroke="#ffbf38" stroke-width="4.5" stroke-opacity="0.72"/>
      <polyline points="150,136 124,166 142,182 116,216" stroke="#ffbf38" stroke-width="4.5" stroke-opacity="0.72"/>
      <polyline points="150,136 176,164 162,184 192,216" stroke="#48b4ff" stroke-width="5" stroke-opacity="0.7"/>
      <polyline points="150,136 102,94 74,100 44,74" stroke="#66ccff" stroke-width="3.6" stroke-opacity="0.65"/>
      <polyline points="150,136 198,94 226,102 256,74" stroke="#ffd258" stroke-width="3.6" stroke-opacity="0.65"/>
      <!-- Crisp white-hot lightning cores -->
      <polyline points="150,136 134,102 152,88 124,56" stroke="#ffffff" stroke-width="1.8"/>
      <polyline points="150,136 172,100 156,82 184,56" stroke="#fff8cc" stroke-width="1.8"/>
      <polyline points="150,136 124,166 142,182 116,216" stroke="#fff8cc" stroke-width="1.8"/>
      <polyline points="150,136 176,164 162,184 192,216" stroke="#ffffff" stroke-width="1.8"/>
      <polyline points="150,136 102,94 74,100 44,74" stroke="#e6faff" stroke-width="1.3"/>
      <polyline points="150,136 198,94 226,102 256,74" stroke="#fff6c8" stroke-width="1.3"/>
    </g>
    <!-- Left Armored Gauntlet slamming inward -->
    <g>
      <polygon points="24,122 86,118 92,158 24,162" fill="#2e3545" stroke="#10121c" stroke-width="2"/>
      <path d="M 84 114 L 136 108 Q 146 112 146 136 Q 146 160 134 164 L 84 160 Z" fill="url(#a_thunderclap_iron)" stroke="#10121c" stroke-width="2"/>
      <line x1="112" y1="112" x2="112" y2="162" stroke="#181c28" stroke-width="2"/>
      <path d="M 136 112 Q 144 136 134 160" fill="none" stroke="#dff8ff" stroke-width="2.4"/>
    </g>
    <!-- Right Armored Gauntlet slamming inward -->
    <g>
      <polygon points="276,122 214,118 208,158 276,162" fill="#2e3545" stroke="#10121c" stroke-width="2"/>
      <path d="M 216 114 L 164 108 Q 154 112 154 136 Q 154 160 166 164 L 216 160 Z" fill="url(#a_thunderclap_iron)" stroke="#10121c" stroke-width="2"/>
      <line x1="188" y1="112" x2="188" y2="162" stroke="#181c28" stroke-width="2"/>
      <path d="M 164 112 Q 156 136 166 160" fill="none" stroke="#fff4b8" stroke-width="2.4"/>
    </g>
    <!-- Vertical blinding clap slit & sparks -->
    <ellipse cx="150" cy="136" rx="6" ry="26" fill="#ffffff"/>
    <circle cx="88" cy="76" r="2.4" fill="#99e6ff"/>
    <circle cx="212" cy="78" r="2.4" fill="#ffe078"/>
    <circle cx="92" cy="196" r="2.2" fill="#ffe078"/>
    <circle cx="210" cy="194" r="2.2" fill="#99e6ff"/>""",
    ),
    # 14. POMMEL_STRIKE — Close-up dynamic thrust of ornate spiked iron sword pommel smashing forward
    "POMMEL_STRIKE": (
        """    <radialGradient id="a_pommel_strike_bg" cx="56%" cy="54%" r="72%">
      <stop offset="0%" stop-color="#802216"/>
      <stop offset="48%" stop-color="#2e0c10"/>
      <stop offset="100%" stop-color="#0d0508"/>
    </radialGradient>
    <radialGradient id="a_pommel_strike_orb" cx="38%" cy="34%" r="65%">
      <stop offset="0%" stop-color="#e8eff7"/>
      <stop offset="42%" stop-color="#7c8796"/>
      <stop offset="82%" stop-color="#313742"/>
      <stop offset="100%" stop-color="#14171d"/>
    </radialGradient>
    <linearGradient id="a_pommel_strike_brass" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffe099"/>
      <stop offset="50%" stop-color="#b87c34"/>
      <stop offset="100%" stop-color="#452710"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_pommel_strike_bg)"/>
    <!-- Perspective zoom convergence lines -->
    <g stroke="#ff8232" stroke-opacity="0.34" stroke-width="1.6">
      <line x1="162" y1="146" x2="36" y2="62"/>
      <line x1="162" y1="146" x2="262" y2="64"/>
      <line x1="162" y1="146" x2="268" y2="150"/>
      <line x1="162" y1="146" x2="254" y2="218"/>
      <line x1="162" y1="146" x2="46" y2="212"/>
    </g>
    <!-- Receding Sword Blade & Crossguard in dramatic foreshortening (upper-left) -->
    <g>
      <polygon points="38,54 68,54 114,98 96,112" fill="#636d7c" stroke="#13161c" stroke-width="1.6"/>
      <line x1="52" y1="54" x2="104" y2="104" stroke="#dce6f2" stroke-width="1.6" stroke-opacity="0.65"/>
      <!-- Horned crossguard receding -->
      <path d="M 68 122 L 122 72 L 134 82 L 80 132 Z" fill="url(#a_pommel_strike_brass)" stroke="#180c08" stroke-width="1.8"/>
      <!-- Leather-wrapped grip thickening toward viewer -->
      <polygon points="94,108 118,86 154,122 126,148" fill="#421b14" stroke="#140908" stroke-width="2"/>
      <line x1="102" y1="116" x2="126" y2="94" stroke="#a66b32" stroke-width="2.4"/>
      <line x1="112" y1="126" x2="136" y2="104" stroke="#a66b32" stroke-width="2.4"/>
      <line x1="122" y1="136" x2="146" y2="114" stroke="#a66b32" stroke-width="2.4"/>
    </g>
    <!-- Concentric Impact Shockwave Rings around Pommel Head -->
    <circle cx="164" cy="148" r="56" fill="none" stroke="#ff7c24" stroke-width="2.2" stroke-opacity="0.52"/>
    <circle cx="164" cy="148" r="40" fill="none" stroke="#ffd266" stroke-width="2.6" stroke-opacity="0.78"/>
    <!-- Massive Ornate Spiked Iron Pommel smashing forward -->
    <g>
      <!-- Outer radiating iron spikes -->
      <polygon points="158,108 168,84 178,108" fill="#c8d4e2" stroke="#14171e" stroke-width="1.5"/>
      <polygon points="196,134 222,138 198,154" fill="#ffe6b0" stroke="#14171e" stroke-width="1.5"/>
      <polygon points="184,174 202,196 168,184" fill="#9ea8b8" stroke="#14171e" stroke-width="1.5"/>
      <polygon points="134,166 116,188 148,180" fill="#7c8696" stroke="#14171e" stroke-width="1.5"/>
      <polygon points="188,118 212,102 198,132" fill="#dce6f2" stroke="#14171e" stroke-width="1.5"/>
      <!-- Faceted iron pommel sphere -->
      <circle cx="162" cy="146" r="34" fill="url(#a_pommel_strike_orb)" stroke="#14171e" stroke-width="2.4"/>
      <!-- Engraved brass collar ring -->
      <circle cx="162" cy="146" r="24" fill="none" stroke="url(#a_pommel_strike_brass)" stroke-width="4.2"/>
      <!-- Central ruby/iron faceted boss -->
      <polygon points="162,126 178,146 162,166 146,146" fill="#c4221c" stroke="#ffe099" stroke-width="1.6"/>
      <polygon points="162,133 171,146 162,159 153,146" fill="#ff7c32" opacity="0.85"/>
    </g>
    <!-- Starburst impact flash right at pommel front -->
    <polygon points="178,154 190,140 186,154 204,156 188,162 194,178 178,164 166,174 172,160 158,154 174,150" fill="#fff7cc"/>
    <circle cx="180" cy="156" r="5" fill="#ffffff"/>
    <circle cx="224" cy="116" r="2.4" fill="#ffcf5c"/>
    <circle cx="220" cy="176" r="2.2" fill="#ff7324"/>""",
    ),
    # 15. TWIN_STRIKE — Parallel twin crimson-gold X-slash arcs cutting diagonally across dark smoky arena
    "TWIN_STRIKE": (
        """    <radialGradient id="a_twin_strike_bg" cx="50%" cy="50%" r="74%">
      <stop offset="0%" stop-color="#5c1518"/>
      <stop offset="50%" stop-color="#22090e"/>
      <stop offset="100%" stop-color="#0b0408"/>
    </radialGradient>
    <linearGradient id="a_twin_strike_arc1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#8c0e12" stop-opacity="0.25"/>
      <stop offset="45%" stop-color="#e82a1a"/>
      <stop offset="82%" stop-color="#ffb838"/>
      <stop offset="100%" stop-color="#fff8d6"/>
    </linearGradient>
    <linearGradient id="a_twin_strike_arc2" x1="100%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#8c0e12" stop-opacity="0.25"/>
      <stop offset="45%" stop-color="#e82a1a"/>
      <stop offset="82%" stop-color="#ffaa30"/>
      <stop offset="100%" stop-color="#fff8d6"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_twin_strike_bg)"/>
    <!-- Dark smoky arena haze -->
    <path d="M 24 176 Q 94 150 154 174 T 276 164 L 276 224 L 24 224 Z" fill="#13050a" opacity="0.88"/>
    <!-- First Twin Parallel Slash Pair (Top-Left to Bottom-Right) -->
    <g>
      <path d="M 48 76 C 102 96 164 134 228 196 C 174 156 116 122 58 96 Z" fill="url(#a_twin_strike_arc1)"/>
      <path d="M 52 82 C 106 104 166 140 222 192 C 174 150 116 116 60 92 Z" fill="#fff3be" opacity="0.82"/>
      <!-- Parallel twin companion blade wake -->
      <path d="M 74 64 C 128 84 186 120 244 178 C 192 140 138 106 84 82 Z" fill="url(#a_twin_strike_arc1)" opacity="0.85"/>
      <path d="M 78 69 C 132 90 186 124 238 174 C 192 134 140 102 86 78 Z" fill="#ffe699" opacity="0.72"/>
    </g>
    <!-- Second Crossing Twin Parallel Slash Pair (Top-Right to Bottom-Left) -->
    <g>
      <path d="M 252 76 C 198 96 136 134 72 196 C 126 156 184 122 242 96 Z" fill="url(#a_twin_strike_arc2)"/>
      <path d="M 248 82 C 194 104 134 140 78 192 C 126 150 184 116 240 92 Z" fill="#fff3be" opacity="0.88"/>
      <!-- Parallel twin companion blade wake -->
      <path d="M 226 64 C 172 84 114 120 56 178 C 108 140 162 106 216 82 Z" fill="url(#a_twin_strike_arc2)" opacity="0.85"/>
      <path d="M 222 69 C 168 90 114 124 62 174 C 108 134 160 102 214 78 Z" fill="#ffe699" opacity="0.75"/>
    </g>
    <!-- Twin Glowing X-Intersection Flash Cores -->
    <polygon points="150,112 156,128 172,132 156,138 150,154 144,138 128,132 144,128" fill="#ffffff"/>
    <circle cx="150" cy="132" r="14" fill="#ff9e2c" opacity="0.48"/>
    <polygon points="150,96 154,106 164,110 154,114 150,124 146,114 136,110 146,106" fill="#fff5ba" opacity="0.85"/>
    <!-- Razor motion streaks & flying embers -->
    <line x1="88" y1="188" x2="112" y2="170" stroke="#ffe184" stroke-width="1.6"/>
    <line x1="212" y1="188" x2="188" y2="170" stroke="#ffe184" stroke-width="1.6"/>
    <circle cx="64" cy="126" r="2.4" fill="#ff9632"/>
    <circle cx="236" cy="126" r="2.4" fill="#ff9632"/>
    <circle cx="116" cy="196" r="2.2" fill="#ffe184"/>
    <circle cx="184" cy="196" r="2.2" fill="#ffe184"/>
    <circle cx="150" cy="74" r="2.4" fill="#ffb842"/>""",
    ),
    # 16. CLOTHESLINE — Heavy armored forearm lariat sweeping horizontally with blazing red motion blur & impact debris
    "CLOTHESLINE": (
        """    <radialGradient id="a_clothesline_bg" cx="42%" cy="50%" r="74%">
      <stop offset="0%" stop-color="#802216"/>
      <stop offset="50%" stop-color="#2e0d0e"/>
      <stop offset="100%" stop-color="#0f0608"/>
    </radialGradient>
    <linearGradient id="a_clothesline_blur" x1="100%" y1="50%" x2="0%" y2="50%">
      <stop offset="0%" stop-color="#7a0e10" stop-opacity="0"/>
      <stop offset="55%" stop-color="#e63018" stop-opacity="0.82"/>
      <stop offset="100%" stop-color="#fff0a6" stop-opacity="0.95"/>
    </linearGradient>
    <linearGradient id="a_clothesline_steel" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#b8c4d4"/>
      <stop offset="48%" stop-color="#586170"/>
      <stop offset="100%" stop-color="#1c2028"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_clothesline_bg)"/>
    <!-- Horizontal motion blur speed ribbons sweeping right-to-left -->
    <path d="M 272 104 L 96 108 L 88 158 L 272 162 Z" fill="url(#a_clothesline_blur)" opacity="0.62"/>
    <line x1="268" y1="92" x2="112" y2="96" stroke="#ff9638" stroke-width="2.2" stroke-opacity="0.65"/>
    <line x1="272" y1="172" x2="104" y2="168" stroke="#ff5e1c" stroke-width="2.4" stroke-opacity="0.6"/>
    <!-- Impact cone & shattered enemy armor debris on left -->
    <path d="M 94 134 L 42 82 L 54 134 L 38 188 Z" fill="#ff7c24" opacity="0.34"/>
    <ellipse cx="94" cy="134" rx="22" ry="48" fill="none" stroke="#ffd878" stroke-width="2.6" stroke-opacity="0.8"/>
    <ellipse cx="94" cy="134" rx="36" ry="64" fill="none" stroke="#ff661f" stroke-width="1.8" stroke-opacity="0.48"/>
    <!-- Shattered dark armor splinters flying left -->
    <polygon points="58,92 78,100 68,112 52,104" fill="#464d59" stroke="#12090c" stroke-width="1.4"/>
    <polygon points="40,128 60,124 58,142 42,138" fill="#5e6775" stroke="#12090c" stroke-width="1.4"/>
    <polygon points="56,164 76,158 72,176 52,174" fill="#3a404c" stroke="#12090c" stroke-width="1.4"/>
    <!-- Heavy Iron-Plated Forearm & Spiked Elbow Lariat -->
    <g>
      <!-- Upper bicep & shoulder trailing on right -->
      <path d="M 218 112 L 276 102 L 276 164 L 220 158 Z" fill="#6e2e24" stroke="#180909" stroke-width="2"/>
      <!-- Massive spiked elbow guard -->
      <path d="M 212 108 L 244 128 L 216 166 L 194 158 L 196 114 Z" fill="url(#a_clothesline_steel)" stroke="#12141a" stroke-width="2"/>
      <polygon points="234,122 262,134 232,146" fill="#dce6f2" stroke="#12141a" stroke-width="1.6"/>
      <!-- Heavy horizontal armored bracer sweeping forward -->
      <path d="M 104 114 L 204 112 L 202 158 L 106 154 Z" fill="url(#a_clothesline_steel)" stroke="#12141a" stroke-width="2.2"/>
      <!-- Leading glowing heated strike ridge along forearm -->
      <line x1="108" y1="120" x2="198" y2="118" stroke="#fff0b5" stroke-width="3" stroke-linecap="round"/>
      <line x1="142" y1="113" x2="142" y2="156" stroke="#1a1e26" stroke-width="2.6"/>
      <line x1="174" y1="113" x2="174" y2="157" stroke="#1a1e26" stroke-width="2.6"/>
      <!-- Clenched iron gauntlet fist leading the sweep -->
      <path d="M 78 116 Q 82 106 106 110 L 112 156 Q 86 160 78 148 Z" fill="#8c98a8" stroke="#12141a" stroke-width="2.2"/>
      <line x1="88" y1="114" x2="88" y2="152" stroke="#1a1e26" stroke-width="1.8"/>
      <circle cx="126" cy="136" r="2.5" fill="#ffe099"/>
      <circle cx="158" cy="136" r="2.5" fill="#ffe099"/>
    </g>
    <!-- Blazing Impact Flash at Fist/Forearm Edge -->
    <polygon points="94,134 104,114 102,130 120,134 102,138 104,154 92,140 72,146 86,134 74,120" fill="#fff7cc"/>
    <circle cx="94" cy="134" r="5" fill="#ffffff"/>
    <circle cx="64" cy="148" r="2.4" fill="#ffbe42"/>
    <circle cx="82" cy="86" r="2.2" fill="#ff7c24"/>""",
    ),
    # 17. ARMAMENTS — Glowing blacksmith anvil with fiery hammer forging a white-hot sword and shield, sparks flying
    "ARMAMENTS": (
        """    <radialGradient id="a_armaments_bg" cx="50%" cy="76%" r="76%">
      <stop offset="0%" stop-color="#d45614"/>
      <stop offset="44%" stop-color="#4e180c"/>
      <stop offset="100%" stop-color="#12090c"/>
    </radialGradient>
    <linearGradient id="a_armaments_anvil" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#6e7684"/>
      <stop offset="40%" stop-color="#353b45"/>
      <stop offset="100%" stop-color="#14171c"/>
    </linearGradient>
    <linearGradient id="a_armaments_hot" x1="0%" y1="50%" x2="100%" y2="50%">
      <stop offset="0%" stop-color="#ff5e14"/>
      <stop offset="45%" stop-color="#fff4b5"/>
      <stop offset="68%" stop-color="#ffffff"/>
      <stop offset="100%" stop-color="#ff8c28"/>
    </linearGradient>
    <linearGradient id="a_armaments_shield" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#9ca8b8"/>
      <stop offset="55%" stop-color="#464f5e"/>
      <stop offset="100%" stop-color="#1b2028"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_armaments_bg)"/>
    <!-- Forge hearth embers glow & soot rafters -->
    <ellipse cx="144" cy="158" rx="88" ry="48" fill="#ff8424" opacity="0.28"/>
    <path d="M 24 198 L 276 198 L 276 224 L 24 224 Z" fill="#180a08"/>
    <!-- Leaning Forged Heater Shield on the right -->
    <g>
      <path d="M 192 126 L 244 120 L 246 168 Q 238 196 218 208 Q 198 196 192 168 Z" fill="url(#a_armaments_shield)" stroke="#14171e" stroke-width="2"/>
      <path d="M 200 134 L 236 130 L 238 164 Q 232 186 218 196 Q 204 186 200 164 Z" fill="none" stroke="#ff9e42" stroke-width="1.6" stroke-opacity="0.72"/>
      <polygon points="218,144 228,158 218,176 208,158" fill="#b8241c" stroke="#ffe099" stroke-width="1.1"/>
    </g>
    <!-- Heavy Dark-Iron Blacksmith Anvil -->
    <g>
      <!-- Horn & top face -->
      <path d="M 52 158 L 92 146 L 194 146 L 194 166 L 170 174 L 178 202 L 192 212 L 88 212 L 102 202 L 110 174 L 84 168 Z" fill="url(#a_armaments_anvil)" stroke="#0f1116" stroke-width="2.2" stroke-linejoin="round"/>
      <line x1="94" y1="150" x2="190" y2="150" stroke="#ffd28c" stroke-width="2" stroke-opacity="0.65"/>
      <rect x="116" y="172" width="48" height="28" fill="#1f232b" opacity="0.6"/>
    </g>
    <!-- White-Hot Glowing Broadsword being forged atop anvil -->
    <g>
      <polygon points="74,142 184,140 198,146 184,150 74,148" fill="url(#a_armaments_hot)" stroke="#a82a10" stroke-width="1.2"/>
      <rect x="64" y="136" width="8" height="18" rx="1.5" fill="#464d59" stroke="#111318" stroke-width="1.2"/>
      <rect x="46" y="142" width="18" height="6" fill="#4f2216" stroke="#120806" stroke-width="1.2"/>
    </g>
    <!-- Fiery Blacksmith Hammer striking down onto glowing steel -->
    <g>
      <!-- Wooden hammer handle angled upper-left -->
      <polygon points="56,66 68,58 134,114 124,124" fill="#7a4626" stroke="#160a06" stroke-width="1.6"/>
      <!-- Glowing forged hammer head -->
      <polygon points="108,108 138,88 158,118 128,138" fill="#525a68" stroke="#111318" stroke-width="2"/>
      <polygon points="128,138 158,118 162,126 134,144" fill="#ffad42" stroke="#140908" stroke-width="1.2"/>
    </g>
    <!-- Explosive Forge Spark Fountain flying upward -->
    <circle cx="144" cy="142" r="14" fill="#fff3b5" opacity="0.88"/>
    <circle cx="144" cy="142" r="6" fill="#ffffff"/>
    <g stroke-linecap="round">
      <line x1="144" y1="140" x2="118" y2="72" stroke="#ffe17d" stroke-width="2"/>
      <line x1="144" y1="140" x2="158" y2="62" stroke="#ff962c" stroke-width="2.2"/>
      <line x1="144" y1="140" x2="196" y2="74" stroke="#fff0a8" stroke-width="1.8"/>
      <line x1="144" y1="140" x2="214" y2="104" stroke="#ff7324" stroke-width="1.8"/>
      <line x1="144" y1="140" x2="94" y2="96" stroke="#ffae38" stroke-width="1.8"/>
    </g>
    <circle cx="114" cy="66" r="2.6" fill="#fff5b8"/>
    <circle cx="164" cy="58" r="2.4" fill="#ffc95c"/>
    <circle cx="204" cy="68" r="2.2" fill="#ffe899"/>
    <circle cx="180" cy="96" r="2.4" fill="#ff842b"/>
    <circle cx="88" cy="112" r="2.2" fill="#ffad38"/>""",
    ),
    # 18. HAVOC — Chaotic vortex of burning cards, swirling dark fire, and jagged demonic energy erupting from cracked deck
    "HAVOC": (
        """    <radialGradient id="a_havoc_bg" cx="50%" cy="54%" r="72%">
      <stop offset="0%" stop-color="#8c1836"/>
      <stop offset="46%" stop-color="#2e0b24"/>
      <stop offset="100%" stop-color="#0b040e"/>
    </radialGradient>
    <linearGradient id="a_havoc_fire" x1="50%" y1="100%" x2="50%" y2="0%">
      <stop offset="0%" stop-color="#fff099"/>
      <stop offset="38%" stop-color="#ff5a1c"/>
      <stop offset="76%" stop-color="#b81038"/>
      <stop offset="100%" stop-color="#300626" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="a_havoc_card" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#5c1a24"/>
      <stop offset="100%" stop-color="#1a0912"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_havoc_bg)"/>
    <!-- Swirling Abyssal Vortex Rings -->
    <ellipse cx="150" cy="126" rx="86" ry="52" fill="none" stroke="#c41e4e" stroke-width="2.4" stroke-opacity="0.45" stroke-dasharray="20 8"/>
    <ellipse cx="150" cy="134" rx="64" ry="38" fill="none" stroke="#ff6624" stroke-width="2.6" stroke-opacity="0.62" stroke-dasharray="14 7"/>
    <ellipse cx="150" cy="142" rx="42" ry="24" fill="none" stroke="#ffe17d" stroke-width="2" stroke-opacity="0.72"/>
    <!-- Dark Hellfire Tornado Plume erupting from deck -->
    <path d="M 118 202 C 98 156 76 110 106 66 C 122 104 142 84 156 58 C 176 92 204 78 206 116 C 208 152 186 178 182 202 Z" fill="url(#a_havoc_fire)" opacity="0.82"/>
    <!-- Cracked Smoldering Deck / Box at lower center -->
    <g>
      <polygon points="108,186 150,174 192,186 184,212 150,220 116,212" fill="#26141e" stroke="#ff7c32" stroke-width="1.6"/>
      <polygon points="116,186 150,178 184,186 150,196" fill="#ff5418"/>
      <polygon points="128,186 150,181 172,186 150,192" fill="#fff2a8"/>
      <!-- Glowing cracks on deck side -->
      <polyline points="134,194 142,206 138,216" fill="none" stroke="#ff9638" stroke-width="2"/>
      <polyline points="168,194 160,206 166,216" fill="none" stroke="#ff9638" stroke-width="2"/>
    </g>
    <!-- Chaotic Tumbling Burning Cards caught in the vortex -->
    <g transform="translate(86, 118) rotate(-28)">
      <rect x="-14" y="-20" width="28" height="40" rx="3" fill="url(#a_havoc_card)" stroke="#ff8c2c" stroke-width="2"/>
      <polygon points="0,-10 7,0 0,10 -7,0" fill="#ff5424"/>
    </g>
    <g transform="translate(152, 92) rotate(12)">
      <rect x="-15" y="-21" width="30" height="42" rx="3" fill="url(#a_havoc_card)" stroke="#ffe17d" stroke-width="2.2"/>
      <circle cx="0" cy="-4" r="6" fill="#ff7324"/>
      <line x1="-8" y1="8" x2="8" y2="8" stroke="#ffd278" stroke-width="1.6"/>
    </g>
    <g transform="translate(212, 122) rotate(32)">
      <rect x="-14" y="-20" width="28" height="40" rx="3" fill="url(#a_havoc_card)" stroke="#ff5e2c" stroke-width="2"/>
      <polygon points="0,-10 8,6 -8,6" fill="#ff9e32"/>
    </g>
    <g transform="translate(116, 152) rotate(-14)">
      <rect x="-12" y="-17" width="24" height="34" rx="2.5" fill="url(#a_havoc_card)" stroke="#ffad42" stroke-width="1.8"/>
      <line x1="-6" y1="-6" x2="6" y2="6" stroke="#fff0a8" stroke-width="1.6"/>
      <line x1="6" y1="-6" x2="-6" y2="6" stroke="#fff0a8" stroke-width="1.6"/>
    </g>
    <!-- Jagged Demonic Crimson-Magenta Lightning Tendrils -->
    <polyline points="150,184 128,154 140,136 108,82" fill="none" stroke="#ff4286" stroke-width="2.2" stroke-linecap="round"/>
    <polyline points="150,184 176,150 164,132 198,78" fill="none" stroke="#ff9638" stroke-width="2.2" stroke-linecap="round"/>
    <circle cx="68" cy="86" r="2.4" fill="#ff7324"/>
    <circle cx="234" cy="88" r="2.4" fill="#ffe17d"/>
    <circle cx="150" cy="58" r="2.2" fill="#fff0a8"/>""",
    ),
    # 19. HEADBUTT — Horned steel Ironclad helmet lunging forward into a massive radial crack impact burst
    "HEADBUTT": (
        """    <radialGradient id="a_headbutt_bg" cx="68%" cy="54%" r="72%">
      <stop offset="0%" stop-color="#8c2614"/>
      <stop offset="48%" stop-color="#2e1014"/>
      <stop offset="100%" stop-color="#0d0609"/>
    </radialGradient>
    <linearGradient id="a_headbutt_helm" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#aab4c4"/>
      <stop offset="45%" stop-color="#525b6a"/>
      <stop offset="100%" stop-color="#1b1f27"/>
    </linearGradient>
    <linearGradient id="a_headbutt_horn" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#2c2428"/>
      <stop offset="65%" stop-color="#8f827c"/>
      <stop offset="100%" stop-color="#f2e6d8"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_headbutt_bg)"/>
    <!-- Massive Radial Shattered Impact Fracture Network on right -->
    <g stroke-linecap="round">
      <polyline points="188,144 218,110 256,82" fill="none" stroke="#ff842b" stroke-width="2.6"/>
      <polyline points="188,144 234,132 268,128" fill="none" stroke="#ffd878" stroke-width="2.4"/>
      <polyline points="188,144 228,166 264,186" fill="none" stroke="#ff661f" stroke-width="2.6"/>
      <polyline points="188,144 202,188 214,218" fill="none" stroke="#e83a18" stroke-width="2.2"/>
      <polyline points="188,144 198,98 206,60" fill="none" stroke="#ffad42" stroke-width="2.2"/>
      <!-- Cross-spiderweb crack rings -->
      <polyline points="204,108 228,134 222,164 200,182" fill="none" stroke="#fff0b5" stroke-width="1.5" stroke-opacity="0.78"/>
      <polyline points="224,92 252,130 246,178" fill="none" stroke="#ff7c24" stroke-width="1.4" stroke-opacity="0.62"/>
    </g>
    <!-- Kinetic motion speed lines behind lunging helmet -->
    <line x1="34" y1="92" x2="96" y2="110" stroke="#ff9642" stroke-width="2" stroke-opacity="0.55"/>
    <line x1="28" y1="126" x2="82" y2="136" stroke="#ffd878" stroke-width="1.8" stroke-opacity="0.52"/>
    <line x1="38" y1="168" x2="92" y2="174" stroke="#ff5e24" stroke-width="2" stroke-opacity="0.48"/>
    <!-- Lunging Horned Steel Ironclad Helmet -->
    <g>
      <!-- Back swept iron horn -->
      <path d="M 106 106 Q 74 74 52 72 Q 74 92 92 120 Z" fill="url(#a_headbutt_horn)" stroke="#13151c" stroke-width="1.8"/>
      <!-- Armored neck & shoulders lunging forward -->
      <path d="M 46 178 L 106 148 L 132 204 L 54 214 Z" fill="#2b303a" stroke="#111318" stroke-width="2"/>
      <!-- Heavy angled steel helmet dome -->
      <path d="M 88 124 C 98 86 148 76 184 106 C 198 118 200 146 186 168 L 146 186 L 100 166 Z" fill="url(#a_headbutt_helm)" stroke="#111318" stroke-width="2.4" stroke-linejoin="round"/>
      <!-- Reinforced brow crest & impact sheen -->
      <path d="M 122 88 Q 162 86 190 122 L 182 140 Q 152 108 118 104 Z" fill="#dce6f2" opacity="0.34"/>
      <line x1="112" y1="104" x2="188" y2="138" stroke="#ffcf78" stroke-width="2.4"/>
      <!-- Glowing crimson eye-slit & jaw grille -->
      <polygon points="134,132 174,148 168,158 130,142" fill="#120609"/>
      <polygon points="142,138 168,149 164,154 140,143" fill="#ff5424"/>
      <line x1="126" y1="162" x2="156" y2="174" stroke="#12141a" stroke-width="2.4"/>
      <!-- Foreground swept iron horn -->
      <path d="M 122 122 Q 86 106 62 118 Q 92 126 116 142 Z" fill="url(#a_headbutt_horn)" stroke="#13151c" stroke-width="1.8"/>
    </g>
    <!-- Impact Flash Burst at Helm Brow + Flying Impact Stars -->
    <polygon points="188,144 200,122 198,140 220,142 200,150 208,170 190,156 174,166 180,148 168,136 184,138" fill="#fff7cc"/>
    <circle cx="190" cy="144" r="6" fill="#ffffff"/>
    <!-- Spinning comic/fantasy impact stars -->
    <polygon points="226,96 229,103 236,104 230,108 232,115 226,111 220,115 222,108 216,104 223,103" fill="#ffe166"/>
    <polygon points="242,152 244,157 250,158 245,161 247,166 242,163 237,166 239,161 234,158 240,157" fill="#ff9e32"/>
    <polygon points="178,76 180,81 186,82 181,85 183,90 178,87 173,90 175,85 170,82 176,81" fill="#fff0a8"/>""",
    ),
    # 20. WILD_STRIKE — Frenzied jagged crimson blade slashing wildly while dripping blood/red jagged Wound shards
    "WILD_STRIKE": (
        """    <radialGradient id="a_wild_strike_bg" cx="48%" cy="48%" r="74%">
      <stop offset="0%" stop-color="#6e0e14"/>
      <stop offset="48%" stop-color="#26060b"/>
      <stop offset="100%" stop-color="#0b0306"/>
    </radialGradient>
    <linearGradient id="a_wild_strike_blade" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#d8dee8"/>
      <stop offset="45%" stop-color="#5e6573"/>
      <stop offset="85%" stop-color="#262830"/>
      <stop offset="100%" stop-color="#140b0e"/>
    </linearGradient>
    <linearGradient id="a_wild_strike_slash" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ff2424"/>
      <stop offset="55%" stop-color="#ff6624"/>
      <stop offset="100%" stop-color="#fff0a8"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_wild_strike_bg)"/>
    <!-- Frantic wild scratch arcs across background -->
    <path d="M 38 78 Q 134 94 246 70" fill="none" stroke="#c4141c" stroke-width="2.4" stroke-opacity="0.52"/>
    <path d="M 34 114 Q 148 160 258 106" fill="none" stroke="#ff3824" stroke-width="3.6" stroke-opacity="0.62"/>
    <path d="M 48 186 Q 146 138 256 178" fill="none" stroke="#9e0e18" stroke-width="2.8" stroke-opacity="0.58"/>
    <!-- Wild S-curve crimson slash wake -->
    <path d="M 46 190 C 86 114 148 76 238 84 C 176 110 124 146 84 202 Z" fill="url(#a_wild_strike_slash)" opacity="0.82"/>
    <path d="M 58 184 C 96 122 152 88 232 88 C 174 112 126 144 90 194 Z" fill="#fff2b5" opacity="0.56"/>
    <!-- Serrated Jagged Crimson-Iron Blade slashing wildly -->
    <g>
      <path d="M 240 84 L 204 102 L 194 94 L 166 118 L 154 112 L 126 138 L 116 134 L 94 162 L 114 176 L 146 146 L 154 152 L 184 126 L 194 132 L 222 106 Z" fill="url(#a_wild_strike_blade)" stroke="#140609" stroke-width="2" stroke-linejoin="round"/>
      <!-- Glowing scarlet notched cutting edge -->
      <polyline points="240,84 204,102 194,94 166,118 154,112 126,138 116,134 94,162" fill="none" stroke="#ff3b24" stroke-width="3" stroke-linejoin="round"/>
      <polyline points="240,84 204,102 194,94 166,118 154,112 126,138 116,134 94,162" fill="none" stroke="#ffd899" stroke-width="1" stroke-linejoin="round"/>
      <!-- Jagged hooked crossguard & hilt -->
      <path d="M 78 152 L 106 164 L 124 190 L 108 192 L 94 174 L 74 164 Z" fill="#6b1a1c" stroke="#140609" stroke-width="1.6"/>
      <polygon points="88,168 62,194 72,204 98,178" fill="#361414" stroke="#120608" stroke-width="1.4"/>
    </g>
    <!-- Jagged Crimson 'Wound' Shards & Dripping Blood Droplets trailing in its wake -->
    <g>
      <polygon points="186,152 204,140 210,164 192,172" fill="#d91822" stroke="#ff8266" stroke-width="1.2"/>
      <polygon points="154,174 170,166 172,190 156,194" fill="#b8101c" stroke="#ff6654" stroke-width="1.1"/>
      <polygon points="222,126 240,120 242,140 226,144" fill="#e62028" stroke="#ff9678" stroke-width="1.2"/>
      <polygon points="118,84 134,74 132,96 116,98" fill="#c91420" stroke="#ff7a66" stroke-width="1.1"/>
      <!-- Blood drops -->
      <path d="M 198 178 Q 204 190 198 196 Q 192 190 198 178 Z" fill="#e61c24"/>
      <path d="M 140 162 Q 145 174 140 179 Q 135 174 140 162 Z" fill="#ff3b32"/>
      <path d="M 234 152 Q 239 162 234 167 Q 229 162 234 152 Z" fill="#d41420"/>
    </g>
    <circle cx="84" cy="112" r="2.4" fill="#ff5432"/>
    <circle cx="246" cy="96" r="2.6" fill="#ffe18c"/>""",
    ),
    # 21. HEAVY_BLADE — Colossal monumental buster greatsword plunging downward, cracked stone & burning runes
    "HEAVY_BLADE": (
        """    <radialGradient id="a_heavy_blade_bg" cx="50%" cy="62%" r="74%">
      <stop offset="0%" stop-color="#6b2514"/>
      <stop offset="48%" stop-color="#251014"/>
      <stop offset="100%" stop-color="#0c070a"/>
    </radialGradient>
    <linearGradient id="a_heavy_blade_steel" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#8c97a8"/>
      <stop offset="22%" stop-color="#dce6f2"/>
      <stop offset="50%" stop-color="#48505e"/>
      <stop offset="78%" stop-color="#687282"/>
      <stop offset="100%" stop-color="#22262e"/>
    </linearGradient>
    <linearGradient id="a_heavy_blade_rune" x1="50%" y1="0%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#fff6bd"/>
      <stop offset="50%" stop-color="#ff8c24"/>
      <stop offset="100%" stop-color="#e02a14"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_heavy_blade_bg)"/>
    <!-- Vertical amber cavern light shafts -->
    <polygon points="104,50 132,50 120,214 82,214" fill="#ff9e38" opacity="0.1"/>
    <polygon points="168,50 196,50 218,214 180,214" fill="#ff9e38" opacity="0.1"/>
    <!-- Cracked Stone Ground & Glowing Impact Fissures at bottom -->
    <path d="M 24 184 L 96 178 L 150 186 L 204 178 L 276 184 L 276 224 L 24 224 Z" fill="#241c22" stroke="#110b0e" stroke-width="1.8"/>
    <!-- Flying shattered stone chunks -->
    <polygon points="84,168 102,162 108,176 90,180" fill="#463c44" stroke="#110b0e" stroke-width="1.3"/>
    <polygon points="196,164 214,160 212,176 194,174" fill="#463c44" stroke="#110b0e" stroke-width="1.3"/>
    <polygon points="62,180 76,174 78,186 64,188" fill="#3a3038" stroke="#110b0e" stroke-width="1.2"/>
    <!-- Glowing magma/kinetic cracks radiating from embedded sword tip -->
    <g fill="none" stroke-linecap="round">
      <polyline points="150,192 114,196 74,212" stroke="#ff6e1c" stroke-width="3.2"/>
      <polyline points="150,192 186,196 226,212" stroke="#ff6e1c" stroke-width="3.2"/>
      <polyline points="150,192 126,184 98,186" stroke="#ffd266" stroke-width="1.8"/>
      <polyline points="150,192 174,184 202,186" stroke="#ffd266" stroke-width="1.8"/>
      <polyline points="150,192 114,196 74,212" stroke="#fff3b5" stroke-width="1.1"/>
      <polyline points="150,192 186,196 226,212" stroke="#fff3b5" stroke-width="1.1"/>
    </g>
    <!-- Colossal Monumental Buster Greatsword plunging vertically -->
    <g>
      <!-- Massive Hilt & Iron Pommel at top -->
      <rect x="142" y="54" width="16" height="24" fill="#471d16" stroke="#120808" stroke-width="1.6"/>
      <line x1="142" y1="62" x2="158" y2="62" stroke="#b87c38" stroke-width="2"/>
      <line x1="142" y1="70" x2="158" y2="70" stroke="#b87c38" stroke-width="2"/>
      <!-- Heavy Riveted Crossguard -->
      <polygon points="96,74 204,74 196,92 104,92" fill="#525a68" stroke="#111318" stroke-width="2" stroke-linejoin="round"/>
      <circle cx="114" cy="83" r="3" fill="#d8e2ec" stroke="#14171e" stroke-width="1"/>
      <circle cx="150" cy="83" r="4" fill="#ff8c24" stroke="#14171e" stroke-width="1.2"/>
      <circle cx="186" cy="83" r="3" fill="#d8e2ec" stroke="#14171e" stroke-width="1"/>
      <!-- Ultra-wide Colossal Blade plunging into stone -->
      <polygon points="118,92 182,92 176,186 150,204 124,186" fill="url(#a_heavy_blade_steel)" stroke="#111318" stroke-width="2.4" stroke-linejoin="round"/>
      <!-- Chamfered edge bevel highlights -->
      <line x1="126" y1="94" x2="132" y2="184" stroke="#ffffff" stroke-width="1.8" stroke-opacity="0.62"/>
      <line x1="174" y1="94" x2="168" y2="184" stroke="#161920" stroke-width="2"/>
      <!-- Deep Central Fuller Channel -->
      <rect x="142" y="96" width="16" height="84" rx="2" fill="#1c2028" stroke="#0d0f14" stroke-width="1.2"/>
      <!-- Incandescent Strength Runes glowing down the fuller -->
      <g fill="none" stroke="url(#a_heavy_blade_rune)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
        <polyline points="146,104 154,110 146,116 154,122"/>
        <polygon points="150,128 155,136 150,144 145,136"/>
        <polyline points="146,152 150,162 154,152 M 150,152 150,172"/>
      </g>
    </g>
    <!-- Rising dust plumes & embers -->
    <circle cx="112" cy="148" r="2.2" fill="#ffad38"/>
    <circle cx="188" cy="144" r="2.2" fill="#ffad38"/>
    <circle cx="132" cy="186" r="2.6" fill="#fff2b5"/>
    <circle cx="168" cy="186" r="2.6" fill="#fff2b5"/>""",
    ),
    # 22. PERFECTED_STRIKE — Radiant precision crimson-gold masterwork sword surrounded by orbital halo of Strike blades
    "PERFECTED_STRIKE": (
        """    <radialGradient id="a_perfected_strike_bg" cx="50%" cy="48%" r="70%">
      <stop offset="0%" stop-color="#9e3a16"/>
      <stop offset="46%" stop-color="#421014"/>
      <stop offset="100%" stop-color="#120508"/>
    </radialGradient>
    <linearGradient id="a_perfected_strike_gold" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#fff8cc"/>
      <stop offset="45%" stop-color="#f2b842"/>
      <stop offset="100%" stop-color="#8c4e12"/>
    </linearGradient>
    <linearGradient id="a_perfected_strike_blade" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fff5e0"/>
      <stop offset="48%" stop-color="#e8c488"/>
      <stop offset="52%" stop-color="#8c3224"/>
      <stop offset="100%" stop-color="#451210"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_perfected_strike_bg)"/>
    <!-- Regal Geometric Sunburst Rays -->
    <g opacity="0.28" fill="#ffcf66">
      <polygon points="150,136 142,50 158,50"/>
      <polygon points="150,136 226,50 244,64"/>
      <polygon points="150,136 276,126 276,146"/>
      <polygon points="150,136 242,214 224,224"/>
      <polygon points="150,136 56,64 74,50"/>
      <polygon points="150,136 24,146 24,126"/>
      <polygon points="150,136 76,224 58,214"/>
    </g>
    <!-- Golden Arcane Orbital Ring -->
    <circle cx="150" cy="136" r="56" fill="none" stroke="#ffd878" stroke-width="2" stroke-opacity="0.72"/>
    <circle cx="150" cy="136" r="46" fill="none" stroke="#ff7c2c" stroke-width="1.2" stroke-opacity="0.5" stroke-dasharray="8 6"/>
    <!-- Orbital Halo of 6 Smaller Ethereal Glowing Strike Blades -->
    <g fill="#ffe9a6" stroke="#b82418" stroke-width="1">
      <g transform="translate(150,136) rotate(-52) translate(0,-56)">
        <polygon points="0,-16 4,6 0,10 -4,6"/>
        <rect x="-7" y="6" width="14" height="2.6" fill="#f2b842"/>
      </g>
      <g transform="translate(150,136) rotate(52) translate(0,-56)">
        <polygon points="0,-16 4,6 0,10 -4,6"/>
        <rect x="-7" y="6" width="14" height="2.6" fill="#f2b842"/>
      </g>
      <g transform="translate(150,136) rotate(-102) translate(0,-56)">
        <polygon points="0,-16 4,6 0,10 -4,6"/>
        <rect x="-7" y="6" width="14" height="2.6" fill="#f2b842"/>
      </g>
      <g transform="translate(150,136) rotate(102) translate(0,-56)">
        <polygon points="0,-16 4,6 0,10 -4,6"/>
        <rect x="-7" y="6" width="14" height="2.6" fill="#f2b842"/>
      </g>
      <g transform="translate(150,136) rotate(-146) translate(0,-56)">
        <polygon points="0,-16 4,6 0,10 -4,6"/>
        <rect x="-7" y="6" width="14" height="2.6" fill="#f2b842"/>
      </g>
      <g transform="translate(150,136) rotate(146) translate(0,-56)">
        <polygon points="0,-16 4,6 0,10 -4,6"/>
        <rect x="-7" y="6" width="14" height="2.6" fill="#f2b842"/>
      </g>
    </g>
    <!-- Central Masterwork Crimson-Gold Sword -->
    <g>
      <!-- Gleaming precision blade -->
      <polygon points="150,58 161,80 159,166 141,166 139,80" fill="url(#a_perfected_strike_blade)" stroke="#240a08" stroke-width="1.6" stroke-linejoin="round"/>
      <line x1="150" y1="62" x2="150" y2="164" stroke="#ffffff" stroke-width="1.6" stroke-opacity="0.85"/>
      <!-- Gilded winged crossguard -->
      <path d="M 116 164 L 136 156 L 150 162 L 164 156 L 184 164 L 166 174 L 150 170 L 134 174 Z" fill="url(#a_perfected_strike_gold)" stroke="#2b1208" stroke-width="1.5" stroke-linejoin="round"/>
      <polygon points="150,159 156,166 150,173 144,166" fill="#e61c24" stroke="#fff4b8" stroke-width="1"/>
      <!-- Crimson velvet grip & ruby pommel -->
      <rect x="145" y="172" width="10" height="24" fill="#6b1014" stroke="#220808" stroke-width="1.3"/>
      <line x1="145" y1="180" x2="155" y2="180" stroke="#f5c547" stroke-width="1.6"/>
      <line x1="145" y1="188" x2="155" y2="188" stroke="#f5c547" stroke-width="1.6"/>
      <polygon points="150,194 158,202 150,210 142,202" fill="url(#a_perfected_strike_gold)" stroke="#261008" stroke-width="1.3"/>
    </g>
    <!-- Crisp masterwork star glints -->
    <polygon points="150,62 153,72 163,75 153,78 150,88 147,78 137,75 147,72" fill="#ffffff"/>
    <circle cx="96" cy="98" r="2.2" fill="#fff5b8"/>
    <circle cx="204" cy="98" r="2.2" fill="#fff5b8"/>""",
    ),
    # 23. SWORD_BOOMERANG — Spinning whirling broadsword tracing curved glowing spiral trajectory with afterimages
    "SWORD_BOOMERANG": (
        """    <radialGradient id="a_sword_boomerang_bg" cx="54%" cy="46%" r="74%">
      <stop offset="0%" stop-color="#5c1b2c"/>
      <stop offset="52%" stop-color="#220c1c"/>
      <stop offset="100%" stop-color="#0b060e"/>
    </radialGradient>
    <linearGradient id="a_sword_boomerang_trail" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#a81822" stop-opacity="0.1"/>
      <stop offset="48%" stop-color="#ff6624" stop-opacity="0.82"/>
      <stop offset="100%" stop-color="#fff5b8"/>
    </linearGradient>
    <linearGradient id="a_sword_boomerang_steel" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#eef5fc"/>
      <stop offset="50%" stop-color="#7c8798"/>
      <stop offset="100%" stop-color="#252a34"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_sword_boomerang_bg)"/>
    <!-- Sweeping Glowing Boomerang Spiral Trajectory -->
    <path d="M 48 196 C 42 124 94 74 166 78 C 224 82 246 124 218 164 C 194 198 132 194 128 156 C 126 130 156 112 184 122" fill="none" stroke="url(#a_sword_boomerang_trail)" stroke-width="14" stroke-linecap="round" opacity="0.55"/>
    <path d="M 48 196 C 42 124 94 74 166 78 C 224 82 246 124 218 164 C 194 198 132 194 128 156 C 126 130 156 112 184 122" fill="none" stroke="#ffe699" stroke-width="3.2" stroke-linecap="round"/>
    <!-- Ghostly Spinning Sword Afterimage #1 (lower-left) -->
    <g transform="translate(82, 134) rotate(-38)" opacity="0.32">
      <polygon points="0,-34 6,10 -6,10" fill="#ff9e42"/>
      <rect x="-12" y="10" width="24" height="4" fill="#ff7c24"/>
      <rect x="-3" y="14" width="6" height="12" fill="#c4301c"/>
    </g>
    <!-- Ghostly Spinning Sword Afterimage #2 (lower-center) -->
    <g transform="translate(148, 178) rotate(126)" opacity="0.46">
      <polygon points="0,-36 6,12 -6,12" fill="#ffd278"/>
      <rect x="-13" y="12" width="26" height="4.5" fill="#ff9e38"/>
      <rect x="-3" y="16" width="6" height="12" fill="#d4421c"/>
    </g>
    <!-- Whirling Motion Spin Blur Ring around Active Sword -->
    <circle cx="188" cy="118" r="44" fill="none" stroke="#ff8c2c" stroke-width="5" stroke-opacity="0.42" stroke-dasharray="26 14"/>
    <circle cx="188" cy="118" r="36" fill="none" stroke="#fff3b5" stroke-width="2.2" stroke-opacity="0.82" stroke-dasharray="34 18"/>
    <!-- Hero Whirling Broadsword Mid-Flight -->
    <g transform="translate(188, 118) rotate(42)">
      <polygon points="0,-46 9,-28 7,16 -7,16 -9,-28" fill="url(#a_sword_boomerang_steel)" stroke="#12141a" stroke-width="1.8" stroke-linejoin="round"/>
      <line x1="0" y1="-42" x2="0" y2="14" stroke="#ffffff" stroke-width="1.6" stroke-opacity="0.8"/>
      <path d="M -18 14 L 18 14 L 14 21 L -14 21 Z" fill="#d49844" stroke="#160a08" stroke-width="1.5"/>
      <rect x="-4" y="21" width="8" height="16" fill="#4f1c16" stroke="#140808" stroke-width="1.3"/>
      <circle cx="0" cy="40" r="5" fill="#e6b058" stroke="#160a08" stroke-width="1.3"/>
    </g>
    <!-- Trailing Flight Sparks -->
    <polygon points="228,94 238,88 234,100" fill="#fff4b8"/>
    <polygon points="150,82 162,74 158,86" fill="#ff9632"/>
    <circle cx="114" cy="96" r="2.4" fill="#ffcf5c"/>
    <circle cx="62" cy="164" r="2.2" fill="#ff6624"/>
    <circle cx="222" cy="154" r="2.4" fill="#ffe17d"/>
    <circle cx="176" cy="186" r="2" fill="#ff842b"/>""",
    ),
    # 24. EVOLVE — Power (oval medallion cx=150, cy=138, rx=108, ry=82): Dark silhouette shedding iron chrysalis plates as luminous golden-crimson wings/horns emerge
    "EVOLVE": (
        """    <radialGradient id="a_evolve_bg" cx="50%" cy="48%" r="64%">
      <stop offset="0%" stop-color="#9e3818"/>
      <stop offset="48%" stop-color="#3c1018"/>
      <stop offset="100%" stop-color="#11050c"/>
    </radialGradient>
    <linearGradient id="a_evolve_wing" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#d41e18"/>
      <stop offset="52%" stop-color="#ff8c24"/>
      <stop offset="100%" stop-color="#fff7bd"/>
    </linearGradient>
    <linearGradient id="a_evolve_plate" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#6e7888"/>
      <stop offset="100%" stop-color="#1b1f27"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_evolve_bg)"/>
    <!-- Sacred Medallion Halo Rings framed cleanly inside Power oval -->
    <circle cx="150" cy="136" r="62" fill="none" stroke="#ffd878" stroke-width="1.6" stroke-opacity="0.45" stroke-dasharray="10 6"/>
    <circle cx="150" cy="136" r="46" fill="#ff7324" opacity="0.22"/>
    <!-- Luminous Golden-Crimson Spectral Wings unfurling symmetrically -->
    <g>
      <!-- Left Wing -->
      <path d="M 142 134 C 118 96 86 78 66 94 C 84 102 86 112 72 118 C 92 122 94 134 80 144 C 102 146 118 148 140 152 Z" fill="url(#a_evolve_wing)" opacity="0.92"/>
      <path d="M 140 136 C 116 108 94 96 76 100" fill="none" stroke="#fff9d6" stroke-width="1.8" stroke-opacity="0.8"/>
      <!-- Right Wing -->
      <path d="M 158 134 C 182 96 214 78 234 94 C 216 102 214 112 228 118 C 208 122 206 134 220 144 C 198 146 182 148 160 152 Z" fill="url(#a_evolve_wing)" opacity="0.92"/>
      <path d="M 160 136 C 184 108 206 96 224 100" fill="none" stroke="#fff9d6" stroke-width="1.8" stroke-opacity="0.8"/>
    </g>
    <!-- Shedding / Peeling Dark Iron Chrysalis Armor Plates breaking outward -->
    <g fill="url(#a_evolve_plate)" stroke="#11090c" stroke-width="1.6">
      <polygon points="88,158 114,148 110,184 82,188"/>
      <polygon points="212,158 186,148 190,184 218,188"/>
      <polygon points="104,186 128,176 124,202 98,200"/>
      <polygon points="196,186 172,176 176,202 202,200"/>
      <polygon points="94,126 112,118 106,138 88,138"/>
      <polygon points="206,126 188,118 194,138 212,138"/>
    </g>
    <!-- Central Ascending Dark Warrior Silhouette -->
    <g>
      <!-- Radiant emerging demonic crown-horns -->
      <path d="M 142 98 Q 124 82 126 66 Q 138 78 146 92 Z" fill="#ffe48c"/>
      <path d="M 158 98 Q 176 82 174 66 Q 162 78 154 92 Z" fill="#ffe48c"/>
      <!-- Silhouette head, torso, outstretched arms -->
      <circle cx="150" cy="100" r="11" fill="#1a0910" stroke="#ffb84d" stroke-width="1.4"/>
      <path d="M 134 118 L 166 118 L 160 176 L 150 198 L 140 176 Z" fill="#1a0910" stroke="#ff9638" stroke-width="1.4"/>
      <!-- Glowing eyes & evolving core heart sigil -->
      <circle cx="146" cy="99" r="2" fill="#fff6bd"/>
      <circle cx="154" cy="99" r="2" fill="#fff6bd"/>
      <polygon points="150,124 158,138 150,152 142,138" fill="#fff4b5"/>
      <polygon points="150,129 154,138 150,147 146,138" fill="#ffffff"/>
    </g>
    <!-- Rising Golden Evolution Motes -->
    <circle cx="118" cy="78" r="2.4" fill="#fff4b8"/>
    <circle cx="182" cy="78" r="2.4" fill="#fff4b8"/>
    <circle cx="150" cy="68" r="2.6" fill="#ffffff"/>
    <circle cx="128" cy="166" r="2" fill="#ffae38"/>
    <circle cx="172" cy="166" r="2" fill="#ffae38"/>""",
    ),
    # 25. UPPERCUT — Powerful rising iron-plated gauntlet punching vertically upward in a blazing arc with shockwave rings
    "UPPERCUT": (
        """    <radialGradient id="a_uppercut_bg" cx="54%" cy="34%" r="74%">
      <stop offset="0%" stop-color="#a83414"/>
      <stop offset="48%" stop-color="#3c1012"/>
      <stop offset="100%" stop-color="#110508"/>
    </radialGradient>
    <linearGradient id="a_uppercut_arc" x1="50%" y1="100%" x2="50%" y2="0%">
      <stop offset="0%" stop-color="#a81414" stop-opacity="0.25"/>
      <stop offset="48%" stop-color="#ff661c" stop-opacity="0.88"/>
      <stop offset="100%" stop-color="#fff6bd"/>
    </linearGradient>
    <linearGradient id="a_uppercut_iron" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#dce6f2"/>
      <stop offset="45%" stop-color="#657082"/>
      <stop offset="100%" stop-color="#1d2129"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_uppercut_bg)"/>
    <!-- Vertical upward speed lines -->
    <g stroke="#ff9e38" stroke-opacity="0.45" stroke-linecap="round">
      <line x1="78" y1="210" x2="96" y2="96" stroke-width="2"/>
      <line x1="216" y1="204" x2="206" y2="86" stroke-width="2"/>
      <line x1="184" y1="216" x2="188" y2="112" stroke-width="1.6"/>
    </g>
    <!-- Blazing Rising Uppercut Arc Ribbon -->
    <path d="M 68 220 C 78 164 114 114 154 72 C 138 122 126 172 134 220 Z" fill="url(#a_uppercut_arc)" opacity="0.85"/>
    <path d="M 88 218 C 98 166 124 118 154 78 C 142 124 134 170 138 218 Z" fill="#fff2b5" opacity="0.58"/>
    <!-- Stacked Shattered Shockwave Rings above the ascending fist -->
    <ellipse cx="160" cy="84" rx="64" ry="18" fill="none" stroke="#ff7c24" stroke-width="2.4" stroke-opacity="0.65"/>
    <ellipse cx="160" cy="88" rx="44" ry="12" fill="none" stroke="#ffe17d" stroke-width="2.8" stroke-opacity="0.88"/>
    <ellipse cx="160" cy="70" rx="34" ry="9" fill="none" stroke="#fff7cc" stroke-width="2" stroke-opacity="0.78"/>
    <!-- Shattered impact debris & sparks bursting off top -->
    <polygon points="104,68 120,60 116,74" fill="#ffae38"/>
    <polygon points="204,62 222,68 208,76" fill="#ff7324"/>
    <polygon points="154,52 164,62 148,64" fill="#fff4b8"/>
    <!-- Powerful Rising Iron-Plated Gauntlet & Forearm -->
    <g>
      <!-- Forearm thrusting upward from bottom-left -->
      <path d="M 102 222 L 130 140 L 174 148 L 154 222 Z" fill="url(#a_uppercut_iron)" stroke="#12141a" stroke-width="2.2"/>
      <!-- Segmented bracer plates & leather straps -->
      <line x1="122" y1="168" x2="168" y2="176" stroke="#161922" stroke-width="3"/>
      <line x1="112" y1="194" x2="162" y2="202" stroke="#161922" stroke-width="3"/>
      <line x1="136" y1="146" x2="124" y2="218" stroke="#ffffff" stroke-width="2" stroke-opacity="0.45"/>
      <!-- Heavy Armored Wrist Guard -->
      <polygon points="124,132 180,140 176,154 122,146" fill="#464e5c" stroke="#12141a" stroke-width="1.8"/>
      <!-- Clenched Rising Iron Fist punching skyward -->
      <path d="M 126 134 L 132 94 Q 142 80 166 82 Q 186 86 188 106 L 180 140 Z" fill="url(#a_uppercut_iron)" stroke="#12141a" stroke-width="2.4" stroke-linejoin="round"/>
      <!-- Glowing white-hot uppercut knuckle ridge -->
      <path d="M 136 92 Q 160 80 184 98" fill="none" stroke="#fff6c4" stroke-width="3.6" stroke-linecap="round"/>
      <!-- Armored fingers & wrapped thumb -->
      <line x1="148" y1="86" x2="146" y2="114" stroke="#181b22" stroke-width="2"/>
      <line x1="162" y1="86" x2="160" y2="116" stroke="#181b22" stroke-width="2"/>
      <line x1="176" y1="90" x2="174" y2="118" stroke="#181b22" stroke-width="2"/>
      <path d="M 134 114 L 166 118 Q 174 124 166 134 L 132 130 Z" fill="#5e6878" stroke="#12141a" stroke-width="1.8"/>
    </g>
    <!-- Impact Flash Star atop Knuckles -->
    <polygon points="160,84 168,68 168,82 184,84 168,90 172,102 160,92 146,100 152,88 138,82 154,80" fill="#fff7cc"/>
    <circle cx="160" cy="84" r="5" fill="#ffffff"/>
    <circle cx="94" cy="118" r="2.4" fill="#ffcf5c"/>
    <circle cx="218" cy="112" r="2.4" fill="#ff842b"/>""",
    ),
}
