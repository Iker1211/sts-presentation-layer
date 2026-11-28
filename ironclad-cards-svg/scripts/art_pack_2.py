"""Bespoke dark-fantasy Slay the Spire SVG artwork for Ironclad cards 26-50."""

from __future__ import annotations

ART_PACK: dict[str, tuple[str, str]] = {
    # =========================================================================
    # 26. GHOSTLY_ARMOR (Skill)
    # Translucent spectral cyan-blue glowing breastplate & helmet floating amid
    # ethereal wisps and faint phantom chains.
    # =========================================================================
    "GHOSTLY_ARMOR": (
        """    <radialGradient id="a_ghostly_armor_bg" cx="50%" cy="46%" r="65%">
      <stop offset="0%" stop-color="#194e69"/>
      <stop offset="48%" stop-color="#0c263b"/>
      <stop offset="100%" stop-color="#050d17"/>
    </radialGradient>
    <radialGradient id="a_ghostly_armor_aura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#9cfaff" stop-opacity="0.58"/>
      <stop offset="55%" stop-color="#35b8de" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#0a2842" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_ghostly_armor_plate" x1="15%" y1="0%" x2="85%" y2="100%">
      <stop offset="0%" stop-color="#c4fbff" stop-opacity="0.88"/>
      <stop offset="45%" stop-color="#4fd2f0" stop-opacity="0.62"/>
      <stop offset="85%" stop-color="#165a7d" stop-opacity="0.48"/>
      <stop offset="100%" stop-color="#0a2942" stop-opacity="0.15"/>
    </linearGradient>
    <linearGradient id="a_ghostly_armor_wisp" x1="0%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#1fa2cf" stop-opacity="0.05"/>
      <stop offset="50%" stop-color="#7ef2ff" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#e3feff" stop-opacity="0"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_ghostly_armor_bg)"/>
      <ellipse cx="150" cy="138" rx="88" ry="74" fill="url(#a_ghostly_armor_aura)"/>
      <!-- Faint spectral chains -->
      <path d="M 32 66 Q 74 96 106 118" fill="none" stroke="#80e8ff" stroke-opacity="0.32" stroke-width="2.5" stroke-dasharray="6 4"/>
      <path d="M 268 68 Q 226 98 194 118" fill="none" stroke="#80e8ff" stroke-opacity="0.32" stroke-width="2.5" stroke-dasharray="6 4"/>
      <path d="M 36 184 Q 78 164 108 158" fill="none" stroke="#53c7eb" stroke-opacity="0.24" stroke-width="2" stroke-dasharray="5 5"/>
      <path d="M 264 186 Q 220 166 192 158" fill="none" stroke="#53c7eb" stroke-opacity="0.24" stroke-width="2" stroke-dasharray="5 5"/>
      <!-- Rising ethereal wisps behind armor -->
      <path d="M 96 222 C 80 184 110 154 90 112 C 110 132 108 176 116 222 Z" fill="url(#a_ghostly_armor_wisp)"/>
      <path d="M 204 222 C 220 182 190 150 212 108 C 192 132 194 176 184 222 Z" fill="url(#a_ghostly_armor_wisp)"/>
      <path d="M 134 222 C 128 190 144 174 150 154 C 156 174 172 190 166 222 Z" fill="#5ce1ff" fill-opacity="0.24"/>
      <!-- Floating translucent pauldrons -->
      <path d="M 90 120 Q 98 106 122 114 L 116 144 Q 94 142 86 132 Z" fill="url(#a_ghostly_armor_plate)" stroke="#bdfaff" stroke-width="1.4" stroke-opacity="0.8"/>
      <path d="M 210 120 Q 202 106 178 114 L 184 144 Q 206 142 214 132 Z" fill="url(#a_ghostly_armor_plate)" stroke="#bdfaff" stroke-width="1.4" stroke-opacity="0.8"/>
      <!-- Translucent spectral breastplate -->
      <path d="M 116 116 L 150 124 L 184 116 L 178 164 L 164 192 L 150 180 L 136 192 L 122 164 Z" fill="url(#a_ghostly_armor_plate)" stroke="#a8f7ff" stroke-width="1.6" stroke-opacity="0.85"/>
      <!-- Hollow inner spectral rib glow -->
      <path d="M 132 132 Q 150 140 168 132 M 134 146 Q 150 154 166 146 M 138 160 Q 150 166 162 160" fill="none" stroke="#d9feff" stroke-opacity="0.65" stroke-width="1.6"/>
      <line x1="150" y1="124" x2="150" y2="178" stroke="#e0feff" stroke-opacity="0.7" stroke-width="1.8"/>
      <!-- Floating horned spectral helmet -->
      <path d="M 128 74 C 114 66 112 58 118 54 C 122 64 130 68 136 72 Z" fill="#8df4ff" fill-opacity="0.72" stroke="#d4fdff" stroke-width="1"/>
      <path d="M 172 74 C 186 66 188 58 182 54 C 178 64 170 68 164 72 Z" fill="#8df4ff" fill-opacity="0.72" stroke="#d4fdff" stroke-width="1"/>
      <path d="M 131 82 C 131 68 169 68 169 82 L 166 105 L 150 113 L 134 105 Z" fill="url(#a_ghostly_armor_plate)" stroke="#c7fcff" stroke-width="1.6"/>
      <path d="M 150 69 L 150 111" stroke="#e8ffff" stroke-opacity="0.6" stroke-width="1.4"/>
      <!-- Glowing hollow visor slit & eyes -->
      <polygon points="136,89 148,93 150,90 152,93 164,89 162,96 150,99 138,96" fill="#072136" fill-opacity="0.85"/>
      <ellipse cx="143" cy="93" rx="3.2" ry="1.6" fill="#ffffff"/>
      <ellipse cx="157" cy="93" rx="3.2" ry="1.6" fill="#ffffff"/>
      <!-- Foreground curling wisps & floating motes -->
      <path d="M 74 166 C 98 156 124 178 150 170 C 176 162 204 180 226 160" fill="none" stroke="#a6f7ff" stroke-opacity="0.5" stroke-width="2.2" stroke-linecap="round"/>
      <circle cx="96" cy="84" r="2.2" fill="#d9feff" fill-opacity="0.9"/>
      <circle cx="206" cy="92" r="2.6" fill="#9cf7ff" fill-opacity="0.85"/>
      <circle cx="114" cy="186" r="1.8" fill="#ffffff" fill-opacity="0.8"/>
      <circle cx="190" cy="176" r="2" fill="#a8f8ff" fill-opacity="0.8"/>
      <circle cx="150" cy="200" r="2.2" fill="#78e8ff" fill-opacity="0.7"/>""",
    ),

    # =========================================================================
    # 27. FIRE_BREATHING (Power - oval medallion!)
    # Horned iron-masked warrior exhaling a massive cone of roaring
    # white-yellow-crimson dragonfire.
    # =========================================================================
    "FIRE_BREATHING": (
        """    <radialGradient id="a_fire_breathing_bg" cx="58%" cy="48%" r="68%">
      <stop offset="0%" stop-color="#5e120a"/>
      <stop offset="52%" stop-color="#2b0708"/>
      <stop offset="100%" stop-color="#110305"/>
    </radialGradient>
    <linearGradient id="a_fire_breathing_outer" x1="0%" y1="50%" x2="100%" y2="50%">
      <stop offset="0%" stop-color="#ff6a14"/>
      <stop offset="45%" stop-color="#e3260b"/>
      <stop offset="85%" stop-color="#9e0e0b"/>
      <stop offset="100%" stop-color="#4d0607" stop-opacity="0.1"/>
    </linearGradient>
    <linearGradient id="a_fire_breathing_mid" x1="0%" y1="50%" x2="100%" y2="50%">
      <stop offset="0%" stop-color="#fff8c4"/>
      <stop offset="35%" stop-color="#ffbe26"/>
      <stop offset="78%" stop-color="#f2490c"/>
      <stop offset="100%" stop-color="#b81608" stop-opacity="0.2"/>
    </linearGradient>
    <linearGradient id="a_fire_breathing_core" x1="0%" y1="50%" x2="100%" y2="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="50%" stop-color="#fff094"/>
      <stop offset="100%" stop-color="#ff8c1a" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="a_fire_breathing_mask" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#6b6875"/>
      <stop offset="50%" stop-color="#35323d"/>
      <stop offset="100%" stop-color="#17141c"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_fire_breathing_bg)"/>
      <!-- Heat aura glow -->
      <ellipse cx="176" cy="136" rx="82" ry="62" fill="#ff5514" fill-opacity="0.22"/>
      <!-- Massive roaring cone of dragonfire (outer crimson billows) -->
      <path d="M 118 144 C 146 116 184 82 238 82 C 224 98 232 106 246 112 C 228 126 238 138 248 152 C 226 158 232 174 236 186 C 188 186 148 168 118 152 Z" fill="url(#a_fire_breathing_outer)"/>
      <!-- Mid roaring golden-orange flame tongues -->
      <path d="M 118 145 C 146 124 182 98 228 100 C 212 114 224 122 234 134 C 216 144 224 156 226 170 C 184 170 148 158 118 150 Z" fill="url(#a_fire_breathing_mid)"/>
      <!-- Incandescent white-yellow jet core -->
      <path d="M 116 146 C 144 134 176 120 212 126 C 194 136 202 146 210 152 C 176 156 146 153 116 149 Z" fill="url(#a_fire_breathing_core)"/>
      <!-- Curling flame wisps above & below cone -->
      <path d="M 148 116 C 166 94 188 86 208 82 C 190 94 178 104 166 116 Z" fill="#ff9e24" fill-opacity="0.78"/>
      <path d="M 154 164 C 174 178 198 184 218 190 C 196 178 182 170 168 160 Z" fill="#e6300e" fill-opacity="0.8"/>
      <!-- Horned Ironclad warrior profile (left side of oval) -->
      <path d="M 60 198 L 68 156 L 104 160 L 116 198 Z" fill="#2b1214" stroke="#5e2724" stroke-width="1.4"/>
      <path d="M 68 164 Q 88 156 108 166 L 100 184 Q 82 180 64 184 Z" fill="url(#a_fire_breathing_mask)" stroke="#ff8b42" stroke-opacity="0.45" stroke-width="1.2"/>
      <!-- Swept obsidian horns -->
      <path d="M 86 102 C 74 84 62 78 54 80 C 66 86 72 96 78 110 Z" fill="#231f29" stroke="#ff9d47" stroke-opacity="0.5" stroke-width="1"/>
      <path d="M 98 96 C 90 78 80 70 72 70 C 82 78 88 88 92 104 Z" fill="#3a3542" stroke="#ffb866" stroke-opacity="0.6" stroke-width="1.1"/>
      <!-- Iron war-mask head in profile -->
      <path d="M 74 114 C 76 96 106 94 116 112 L 122 132 L 112 136 L 120 144 L 114 160 L 82 158 Z" fill="url(#a_fire_breathing_mask)" stroke="#ffaa52" stroke-opacity="0.65" stroke-width="1.5"/>
      <!-- Open roaring jaw grill with furnace glow inside -->
      <polygon points="104,136 122,135 123,152 104,154" fill="#fff3b0"/>
      <path d="M 106 137 L 118 139 L 110 144 L 118 148 L 106 152" fill="none" stroke="#ff5e14" stroke-width="1.5"/>
      <!-- Fierce glowing eye -->
      <polygon points="94,120 110,122 104,128 92,126" fill="#170607"/>
      <polygon points="96,121 108,123 103,126" fill="#fff078"/>
      <!-- Rim highlights on mask nose/cheek -->
      <path d="M 110 108 L 118 128 L 110 132" fill="none" stroke="#ffe3a1" stroke-opacity="0.85" stroke-width="1.4"/>
      <!-- Flying fire sparks & embers -->
      <circle cx="152" cy="96" r="2.4" fill="#ffe680"/>
      <circle cx="186" cy="84" r="2.2" fill="#ff9e2b"/>
      <circle cx="222" cy="94" r="2.5" fill="#fff0a6"/>
      <circle cx="236" cy="138" r="2.8" fill="#ffffff"/>
      <circle cx="216" cy="176" r="2.2" fill="#ff741f"/>
      <circle cx="174" cy="184" r="2" fill="#ffba3b"/>
      <line x1="164" y1="126" x2="196" y2="116" stroke="#ffffff" stroke-opacity="0.7" stroke-width="1.4" stroke-linecap="round"/>
      <line x1="176" y1="150" x2="212" y2="156" stroke="#ffe580" stroke-opacity="0.7" stroke-width="1.4" stroke-linecap="round"/>""",
    ),

    # =========================================================================
    # 28. DROPKICK (Attack)
    # Dynamic airborne armored boot kicking forward diagonally with blazing
    # speed lines and exploding star-burst impact.
    # =========================================================================
    "DROPKICK": (
        """    <linearGradient id="a_dropkick_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#19080c"/>
      <stop offset="52%" stop-color="#4d1210"/>
      <stop offset="100%" stop-color="#1c0608"/>
    </linearGradient>
    <linearGradient id="a_dropkick_steel" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#c6d0de"/>
      <stop offset="45%" stop-color="#687385"/>
      <stop offset="100%" stop-color="#222630"/>
    </linearGradient>
    <radialGradient id="a_dropkick_burst" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="32%" stop-color="#ffe57a"/>
      <stop offset="68%" stop-color="#ff621c"/>
      <stop offset="100%" stop-color="#a80e0e" stop-opacity="0"/>
    </radialGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_dropkick_bg)"/>
      <!-- Blazing diagonal speed streaks -->
      <g stroke-linecap="round">
        <line x1="32" y1="62" x2="146" y2="120" stroke="#ff7a2e" stroke-opacity="0.55" stroke-width="3"/>
        <line x1="28" y1="88" x2="132" y2="140" stroke="#ffd266" stroke-opacity="0.45" stroke-width="2"/>
        <line x1="56" y1="54" x2="178" y2="112" stroke="#e62929" stroke-opacity="0.5" stroke-width="2.5"/>
        <line x1="34" y1="128" x2="128" y2="174" stroke="#ff5224" stroke-opacity="0.4" stroke-width="2.2"/>
        <line x1="94" y1="54" x2="196" y2="102" stroke="#ffb84d" stroke-opacity="0.35" stroke-width="1.6"/>
      </g>
      <!-- Impact radial glow & shock ring -->
      <circle cx="196" cy="154" r="66" fill="url(#a_dropkick_burst)"/>
      <ellipse cx="198" cy="155" rx="34" ry="52" transform="rotate(-26 198 155)" fill="none" stroke="#ffd873" stroke-opacity="0.7" stroke-width="2.5"/>
      <!-- Exploding jagged crimson-gold star-burst -->
      <polygon points="196,90 206,132 246,110 218,144 262,154 218,164 246,198 204,174 192,216 184,174 148,196 174,160 144,142 182,138" fill="#e6221c" fill-opacity="0.9"/>
      <polygon points="196,106 204,136 234,122 214,146 246,154 212,162 232,186 202,168 192,198 186,168 162,182 180,158 160,144 186,142" fill="#ffd966"/>
      <circle cx="194" cy="153" r="14" fill="#ffffff"/>
      <!-- Trailing scarlet cape/tunic cloth -->
      <path d="M 32 108 Q 74 96 108 118 L 88 144 Q 56 132 32 140 Z" fill="#8f1717" stroke="#e04631" stroke-width="1.4"/>
      <!-- Dynamic airborne armored leg & greave -->
      <path d="M 36 62 L 88 80 L 146 116 L 128 146 L 68 112 L 28 96 Z" fill="url(#a_dropkick_steel)" stroke="#171921" stroke-width="2"/>
      <!-- Knee poleyn armor cap -->
      <polygon points="84,74 106,86 102,114 78,104" fill="#b4bfcf" stroke="#242936" stroke-width="1.6"/>
      <line x1="86" y1="84" x2="100" y2="92" stroke="#ffffff" stroke-opacity="0.75" stroke-width="1.6"/>
      <!-- Heavy riveted armored sabaton / boot kicking diagonally -->
      <path d="M 140 112 L 180 124 L 194 146 L 182 174 L 164 176 L 154 156 L 126 144 Z" fill="url(#a_dropkick_steel)" stroke="#161820" stroke-width="2.2"/>
      <!-- Articulated boot plates & spiked sole -->
      <path d="M 146 122 L 168 130 M 142 132 L 176 144 M 156 148 L 184 156" stroke="#1e222b" stroke-width="1.8"/>
      <polygon points="180,124 196,146 186,174 178,172 186,148 174,130" fill="#ffe6a8" fill-opacity="0.88"/>
      <!-- Rivets & bright rim highlight -->
      <circle cx="136" cy="124" r="1.8" fill="#eef4fc"/>
      <circle cx="152" cy="134" r="1.8" fill="#eef4fc"/>
      <circle cx="164" cy="146" r="1.8" fill="#eef4fc"/>
      <path d="M 52 72 L 138 114" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-linecap="round"/>
      <!-- Flying impact debris & sparks -->
      <polygon points="228,118 242,108 238,124" fill="#fff2a6"/>
      <polygon points="236,174 252,184 234,186" fill="#ff9e2b"/>
      <polygon points="168,194 178,208 162,204" fill="#ff5424"/>
      <circle cx="252" cy="138" r="2.4" fill="#ffffff"/>
      <circle cx="222" cy="88" r="2.2" fill="#ffd966"/>""",
    ),

    # =========================================================================
    # 29. CARNAGE (Attack)
    # Brutal oversized notched demonic cleaver dripping crimson plasma
    # surrounded by ghostly violet-red ethereal smoke.
    # =========================================================================
    "CARNAGE": (
        """    <radialGradient id="a_carnage_bg" cx="54%" cy="46%" r="68%">
      <stop offset="0%" stop-color="#451033"/>
      <stop offset="52%" stop-color="#21081c"/>
      <stop offset="100%" stop-color="#0b030c"/>
    </radialGradient>
    <linearGradient id="a_carnage_smoke" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#8b2cc9" stop-opacity="0.1"/>
      <stop offset="50%" stop-color="#d6387b" stop-opacity="0.48"/>
      <stop offset="100%" stop-color="#7c22ad" stop-opacity="0.08"/>
    </linearGradient>
    <linearGradient id="a_carnage_blade" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#888e9e"/>
      <stop offset="45%" stop-color="#3c3d4a"/>
      <stop offset="100%" stop-color="#17151f"/>
    </linearGradient>
    <linearGradient id="a_carnage_edge" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ff2442"/>
      <stop offset="55%" stop-color="#ff8596"/>
      <stop offset="100%" stop-color="#ffd9df"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_carnage_bg)"/>
      <!-- Ghostly violet-red ethereal smoke ribbons -->
      <path d="M 28 192 C 64 156 82 94 134 74 C 166 62 204 80 248 56 C 218 98 188 102 152 108 C 110 116 86 178 46 216 Z" fill="url(#a_carnage_smoke)"/>
      <path d="M 74 222 C 114 196 156 172 198 154 C 228 142 252 114 272 90 C 254 140 226 168 184 186 C 142 204 118 214 96 224 Z" fill="#9c2fd1" fill-opacity="0.34"/>
      <ellipse cx="158" cy="128" rx="74" ry="52" transform="rotate(-28 158 128)" fill="#e02454" fill-opacity="0.18"/>
      <!-- Cleaver hilt & demonic skull pommel (lower-left) -->
      <line x1="60" y1="202" x2="104" y2="168" stroke="#472026" stroke-width="11" stroke-linecap="round"/>
      <line x1="66" y1="197" x2="98" y2="173" stroke="#8c2e38" stroke-width="5" stroke-dasharray="5 4"/>
      <circle cx="56" cy="205" r="8" fill="#525563" stroke="#18151f" stroke-width="2"/>
      <circle cx="56" cy="205" r="3" fill="#ff2e4c"/>
      <!-- Jagged demonic crossguard -->
      <path d="M 88 152 L 106 166 L 122 186 L 110 182 L 96 172 L 82 162 Z" fill="#464454" stroke="#14111a" stroke-width="1.8"/>
      <!-- Massive brutal notched demonic cleaver blade -->
      <path d="M 98 160 L 194 74 L 238 66 L 246 84 L 222 108 L 228 118 L 210 128 L 214 136 L 192 146 L 174 156 L 170 148 L 154 162 L 116 178 Z" fill="url(#a_carnage_blade)" stroke="#14101a" stroke-width="2.2"/>
      <!-- Glowing razor-sharp notched crimson plasma cutting edge -->
      <path d="M 116 178 L 154 162 L 170 148 L 174 156 L 192 146 L 214 136 L 210 128 L 228 118 L 222 108 L 246 84" fill="none" stroke="url(#a_carnage_edge)" stroke-width="3.4" stroke-linejoin="round"/>
      <!-- Demonic blood-fuller rune groove & spine spikes -->
      <path d="M 116 156 L 196 86 L 222 80" fill="none" stroke="#ff2647" stroke-width="2.8" stroke-linecap="round"/>
      <path d="M 122 152 L 194 90" fill="none" stroke="#ffadb8" stroke-opacity="0.7" stroke-width="1"/>
      <polygon points="134,126 142,110 148,116" fill="#6d7082" stroke="#17141f" stroke-width="1.2"/>
      <polygon points="164,100 174,84 180,90" fill="#6d7082" stroke="#17141f" stroke-width="1.2"/>
      <circle cx="218" cy="84" r="5" fill="#170614" stroke="#ff3859" stroke-width="1.4"/>
      <!-- Dripping glowing crimson plasma drops -->
      <path d="M 154 162 C 154 176 149 186 154 190 C 159 186 154 176 154 162 Z" fill="#ff2442"/>
      <path d="M 186 148 C 186 168 180 182 186 188 C 192 182 186 168 186 148 Z" fill="#ff3352"/>
      <path d="M 212 134 C 212 150 208 160 212 164 C 216 160 212 150 212 134 Z" fill="#ff4766"/>
      <path d="M 230 108 C 230 124 226 132 230 136 C 234 132 230 124 230 108 Z" fill="#ff2442"/>
      <circle cx="154" cy="204" r="2.6" fill="#ff5470"/>
      <circle cx="186" cy="202" r="3.2" fill="#ff2442"/>
      <circle cx="212" cy="178" r="2.2" fill="#ff7a92"/>
      <!-- Ghostly floating violet-pink embers -->
      <circle cx="88" cy="96" r="2.4" fill="#e673ff" fill-opacity="0.8"/>
      <circle cx="122" cy="78" r="2" fill="#ff739e" fill-opacity="0.85"/>
      <circle cx="238" cy="158" r="2.2" fill="#d966ff" fill-opacity="0.75"/>""",
    ),

    # =========================================================================
    # 30. BLOODLETTING (Skill)
    # Ceremonial curved iron blade cutting across an open gauntlet palm as
    # glowing ruby blood drops turn into bright amber energy sparks.
    # =========================================================================
    "BLOODLETTING": (
        """    <radialGradient id="a_bloodletting_bg" cx="56%" cy="54%" r="68%">
      <stop offset="0%" stop-color="#450c14"/>
      <stop offset="55%" stop-color="#21060b"/>
      <stop offset="100%" stop-color="#0c0205"/>
    </radialGradient>
    <linearGradient id="a_bloodletting_iron" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#9ca3b5"/>
      <stop offset="50%" stop-color="#4a505e"/>
      <stop offset="100%" stop-color="#1b1d24"/>
    </linearGradient>
    <linearGradient id="a_bloodletting_blade" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#e3ebf5"/>
      <stop offset="55%" stop-color="#8b96a8"/>
      <stop offset="100%" stop-color="#3c4352"/>
    </linearGradient>
    <radialGradient id="a_bloodletting_energy" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff8bf"/>
      <stop offset="45%" stop-color="#ffaa1c"/>
      <stop offset="100%" stop-color="#d92114" stop-opacity="0"/>
    </radialGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_bloodletting_bg)"/>
      <!-- Warm alchemical energy glow on right side -->
      <ellipse cx="192" cy="158" rx="64" ry="56" fill="url(#a_bloodletting_energy)" fill-opacity="0.55"/>
      <!-- Open armored gauntlet palm (left-center) -->
      <path d="M 68 222 L 82 166 L 146 168 L 154 222 Z" fill="#2d313d" stroke="#14151c" stroke-width="2"/>
      <!-- Splayed armored fingers -->
      <path d="M 80 164 L 68 124 L 78 120 L 92 156 Z" fill="url(#a_bloodletting_iron)" stroke="#14151c" stroke-width="1.5"/>
      <path d="M 94 156 L 90 106 L 102 104 L 106 152 Z" fill="url(#a_bloodletting_iron)" stroke="#14151c" stroke-width="1.5"/>
      <path d="M 108 152 L 112 100 L 124 102 L 122 154 Z" fill="url(#a_bloodletting_iron)" stroke="#14151c" stroke-width="1.5"/>
      <path d="M 124 154 L 134 112 L 144 116 L 136 160 Z" fill="url(#a_bloodletting_iron)" stroke="#14151c" stroke-width="1.5"/>
      <path d="M 140 166 L 164 148 L 170 156 L 148 178 Z" fill="url(#a_bloodletting_iron)" stroke="#14151c" stroke-width="1.5"/>
      <!-- Gauntlet palm plate & crimson blood slit -->
      <path d="M 80 154 C 96 144 134 146 146 162 L 144 192 C 122 198 96 196 80 186 Z" fill="url(#a_bloodletting_iron)" stroke="#14151c" stroke-width="1.8"/>
      <path d="M 92 158 Q 116 154 142 162" fill="none" stroke="#ff1e38" stroke-width="3.6" stroke-linecap="round"/>
      <path d="M 96 158 Q 116 155 138 161" fill="none" stroke="#ff99a8" stroke-width="1.2" stroke-linecap="round"/>
      <!-- Ceremonial curved iron ritual blade cutting across palm -->
      <path d="M 90 156 C 126 144 164 126 198 92 C 184 124 150 148 106 162 Z" fill="url(#a_bloodletting_blade)" stroke="#1a1c24" stroke-width="1.6"/>
      <path d="M 96 158 C 134 146 166 128 192 100" fill="none" stroke="#ff2942" stroke-width="1.8"/>
      <!-- Ornate hilt & crossguard (upper-right) -->
      <path d="M 192 84 L 210 102 L 204 106 L 188 90 Z" fill="#c99c4a" stroke="#24150c" stroke-width="1.4"/>
      <line x1="200" y1="92" x2="226" y2="68" stroke="#522026" stroke-width="8" stroke-linecap="round"/>
      <circle cx="230" cy="65" r="5" fill="#d9a64e" stroke="#24150c" stroke-width="1.4"/>
      <!-- Glowing ruby blood drops falling & transmuting into amber energy -->
      <path d="M 122 162 C 122 174 117 180 122 184 C 127 180 122 174 122 162 Z" fill="#f0162c"/>
      <path d="M 138 164 C 138 178 133 185 138 190 C 143 185 138 178 138 164 Z" fill="#ff293e"/>
      <!-- Transmutation energy arc from ruby drops to golden orbs -->
      <path d="M 138 190 Q 168 198 188 172 Q 204 150 222 134" fill="none" stroke="#ffae24" stroke-width="2.4" stroke-opacity="0.75" stroke-dasharray="6 3"/>
      <path d="M 124 186 Q 158 212 198 188 Q 222 174 236 146" fill="none" stroke="#ff5e1f" stroke-width="1.8" stroke-opacity="0.6"/>
      <!-- Rising bright amber energy orbs & 4-point spark stars -->
      <circle cx="164" cy="186" r="5" fill="#ff6b1c"/>
      <circle cx="164" cy="186" r="2.2" fill="#fff4b8"/>
      <circle cx="188" cy="170" r="6.5" fill="#ffb824"/>
      <circle cx="188" cy="170" r="3" fill="#ffffff"/>
      <polygon points="212,130 216,142 228,146 216,150 212,162 208,150 196,146 208,142" fill="#ffe678"/>
      <polygon points="212,136 214,144 222,146 214,148 212,156 210,148 202,146 210,144" fill="#ffffff"/>
      <polygon points="236,110 238,118 246,120 238,122 236,130 234,122 226,120 234,118" fill="#ffd257"/>
      <circle cx="196" cy="128" r="2.2" fill="#fff2a6"/>
      <circle cx="232" cy="166" r="2.4" fill="#ff9d24"/>""",
    ),

    # =========================================================================
    # 31. RUPTURE (Power - oval medallion!)
    # Cracked obsidian-iron chestplate splitting open from within, radiating
    # blinding molten magma light and red lightning.
    # =========================================================================
    "RUPTURE": (
        """    <radialGradient id="a_rupture_bg" cx="50%" cy="50%" r="64%">
      <stop offset="0%" stop-color="#61100a"/>
      <stop offset="52%" stop-color="#290708"/>
      <stop offset="100%" stop-color="#0f0305"/>
    </radialGradient>
    <radialGradient id="a_rupture_core" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="28%" stop-color="#fff085"/>
      <stop offset="62%" stop-color="#ff5e14"/>
      <stop offset="100%" stop-color="#c91010" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_rupture_obsidian" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#5a5c6b"/>
      <stop offset="50%" stop-color="#292833"/>
      <stop offset="100%" stop-color="#111017"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_rupture_bg)"/>
      <!-- Blinding radial magma rays -->
      <g fill="#ff731c" fill-opacity="0.28">
        <polygon points="150,136 82,72 106,66"/>
        <polygon points="150,136 196,66 218,76"/>
        <polygon points="150,136 244,118 244,146"/>
        <polygon points="150,136 56,120 56,148"/>
        <polygon points="150,136 92,204 118,208"/>
        <polygon points="150,136 184,208 212,202"/>
      </g>
      <circle cx="150" cy="136" r="66" fill="url(#a_rupture_core)"/>
      <!-- Cracked obsidian-iron chestplate split into fracturing halves -->
      <!-- Left half recoiling left -->
      <path d="M 88 98 L 128 88 L 142 114 L 130 138 L 142 162 L 132 192 L 96 178 L 84 136 Z" fill="url(#a_rupture_obsidian)" stroke="#ff7a24" stroke-width="1.6"/>
      <!-- Right half recoiling right -->
      <path d="M 212 98 L 172 88 L 158 114 L 170 138 L 158 162 L 168 192 L 204 178 L 216 136 Z" fill="url(#a_rupture_obsidian)" stroke="#ff7a24" stroke-width="1.6"/>
      <!-- Shoulder pauldron plates -->
      <path d="M 68 116 Q 76 92 98 94 L 94 128 Q 74 130 68 116 Z" fill="#2d2b36" stroke="#6d6e7d" stroke-width="1.3"/>
      <path d="M 232 116 Q 224 92 202 94 L 206 128 Q 226 130 232 116 Z" fill="#2d2b36" stroke="#6d6e7d" stroke-width="1.3"/>
      <!-- Secondary glowing magma cracks across armor plates -->
      <path d="M 134 118 L 106 112 L 94 124 M 132 152 L 108 162 L 98 156" fill="none" stroke="#ff9d24" stroke-width="2" stroke-linecap="round"/>
      <path d="M 166 118 L 194 112 L 206 124 M 168 152 L 192 162 L 202 156" fill="none" stroke="#ff9d24" stroke-width="2" stroke-linecap="round"/>
      <!-- Blinding molten fissure core splitting the chest -->
      <polygon points="146,84 154,84 162,114 172,138 160,164 156,196 144,196 140,164 128,138 138,114" fill="#ff7314"/>
      <polygon points="148,92 152,92 157,116 164,138 155,162 152,188 148,188 145,162 136,138 143,116" fill="#fff7b0"/>
      <ellipse cx="150" cy="138" rx="11" ry="18" fill="#ffffff"/>
      <!-- Crackling jagged red-gold lightning arcs -->
      <polyline points="150,118 136,92 142,80 128,68" fill="none" stroke="#ff3824" stroke-width="2.2" stroke-linejoin="round"/>
      <polyline points="150,118 164,90 158,78 174,66" fill="none" stroke="#ff3824" stroke-width="2.2" stroke-linejoin="round"/>
      <polyline points="164,138 196,128 208,138 232,126" fill="none" stroke="#ff5224" stroke-width="2" stroke-linejoin="round"/>
      <polyline points="136,138 104,130 92,140 68,130" fill="none" stroke="#ff5224" stroke-width="2" stroke-linejoin="round"/>
      <polyline points="152,164 170,184 162,194 178,204" fill="none" stroke="#ffb838" stroke-width="1.8" stroke-linejoin="round"/>
      <!-- Flying fractured obsidian shards & embers -->
      <polygon points="116,78 124,74 122,84" fill="#2d2c38" stroke="#ff9438" stroke-width="0.9"/>
      <polygon points="184,82 192,76 188,88" fill="#2d2c38" stroke="#ff9438" stroke-width="0.9"/>
      <circle cx="110" cy="96" r="2.2" fill="#ffe680"/>
      <circle cx="194" cy="100" r="2.4" fill="#ffffff"/>
      <circle cx="150" cy="76" r="2.5" fill="#fff099"/>""",
    ),

    # =========================================================================
    # 32. SECOND_WIND (Skill)
    # Glowing swirling wind currents lifting burning card embers while forging
    # a luminous golden-steel protective aura around a warrior.
    # =========================================================================
    "SECOND_WIND": (
        """    <radialGradient id="a_second_wind_bg" cx="50%" cy="48%" r="68%">
      <stop offset="0%" stop-color="#224563"/>
      <stop offset="52%" stop-color="#112238"/>
      <stop offset="100%" stop-color="#070e1a"/>
    </radialGradient>
    <radialGradient id="a_second_wind_aura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff4b8" stop-opacity="0.52"/>
      <stop offset="58%" stop-color="#f2b84b" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#3a7ca5" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_second_wind_wind" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#6ce0ff" stop-opacity="0.15"/>
      <stop offset="50%" stop-color="#d4f7ff" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#ffe794" stop-opacity="0.7"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_second_wind_bg)"/>
      <!-- Radiant golden-steel dome aura behind warrior -->
      <ellipse cx="150" cy="144" rx="74" ry="66" fill="url(#a_second_wind_aura)"/>
      <!-- Protective luminous golden-steel shield dome arcs -->
      <path d="M 92 204 C 84 128 112 82 150 82 C 188 82 216 128 208 204" fill="#ffe694" fill-opacity="0.12" stroke="#ffe184" stroke-width="2.8" stroke-opacity="0.88"/>
      <path d="M 102 204 C 96 138 118 94 150 94 C 182 94 204 138 198 204" fill="none" stroke="#c7e8ff" stroke-width="1.4" stroke-opacity="0.65"/>
      <!-- Silhouetted braced Ironclad warrior inside aura -->
      <path d="M 122 216 L 128 158 L 114 142 L 126 122 L 140 120 L 142 104 C 142 96 158 96 158 104 L 160 120 L 174 122 L 186 142 L 172 158 L 178 216 Z" fill="#182130" stroke="#ffd978" stroke-opacity="0.72" stroke-width="1.5"/>
      <!-- Warrior horned helm crest & glowing eyes -->
      <path d="M 142 102 L 132 92 L 140 106 Z M 158 102 L 168 92 L 160 106 Z" fill="#2c3a4f" stroke="#ffe184" stroke-width="0.9"/>
      <line x1="145" y1="108" x2="149" y2="109" stroke="#fff6b8" stroke-width="2" stroke-linecap="round"/>
      <line x1="155" y1="108" x2="151" y2="109" stroke="#fff6b8" stroke-width="2" stroke-linecap="round"/>
      <!-- Glowing swirling wind ribbons lifting embers -->
      <path d="M 32 186 C 72 184 96 146 150 144 C 204 142 224 106 266 84" fill="none" stroke="url(#a_second_wind_wind)" stroke-width="4" stroke-linecap="round"/>
      <path d="M 36 148 C 78 134 108 112 154 114 C 198 116 232 94 264 66" fill="none" stroke="#9ce8ff" stroke-opacity="0.68" stroke-width="2.4" stroke-linecap="round"/>
      <path d="M 48 212 C 98 198 134 176 184 166 C 222 158 248 136 268 118" fill="none" stroke="#ffd873" stroke-opacity="0.72" stroke-width="2.6" stroke-linecap="round"/>
      <!-- Burning card silhouettes swept upward into the wind -->
      <g transform="rotate(-18 68 158)">
        <rect x="56" y="142" width="22" height="30" rx="2" fill="#2b1214" stroke="#ff7a24" stroke-width="1.6"/>
        <path d="M 56 148 L 66 142 L 78 150" fill="none" stroke="#ffe078" stroke-width="1.5"/>
      </g>
      <g transform="rotate(14 232 104)">
        <rect x="220" y="88" width="22" height="30" rx="2" fill="#2b1214" stroke="#ff942e" stroke-width="1.6"/>
        <path d="M 220 96 L 234 88 L 242 98" fill="none" stroke="#fff099" stroke-width="1.5"/>
      </g>
      <g transform="rotate(-10 86 96)">
        <rect x="76" y="82" width="18" height="25" rx="2" fill="#291216" stroke="#ff6321" stroke-width="1.4" fill-opacity="0.85"/>
      </g>
      <!-- Rising fiery embers & wind sparkles -->
      <circle cx="76" cy="134" r="2.4" fill="#ff7a1c"/>
      <circle cx="102" cy="122" r="2" fill="#ffe178"/>
      <circle cx="204" cy="118" r="2.5" fill="#ff9e2b"/>
      <circle cx="216" cy="144" r="2.2" fill="#fff0a6"/>
      <circle cx="182" cy="82" r="2" fill="#d9f9ff"/>
      <circle cx="118" cy="80" r="2" fill="#fff4bd"/>
      <circle cx="242" cy="136" r="1.8" fill="#ff6b21"/>""",
    ),

    # =========================================================================
    # 33. SEARING_BLOW (Attack)
    # Incandescent white-hot molten greatsword blazing with intense furnace
    # flare and rising golden sparks.
    # =========================================================================
    "SEARING_BLOW": (
        """    <radialGradient id="a_searing_blow_bg" cx="56%" cy="44%" r="68%">
      <stop offset="0%" stop-color="#6e1d08"/>
      <stop offset="48%" stop-color="#300a06"/>
      <stop offset="100%" stop-color="#110404"/>
    </radialGradient>
    <radialGradient id="a_searing_blow_flare" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95"/>
      <stop offset="30%" stop-color="#ffea80" stop-opacity="0.72"/>
      <stop offset="65%" stop-color="#ff6212" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#a81208" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_searing_blow_blade" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ff6214"/>
      <stop offset="35%" stop-color="#ffd247"/>
      <stop offset="72%" stop-color="#fff8bf"/>
      <stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_searing_blow_bg)"/>
      <!-- Intense furnace bloom behind blade -->
      <ellipse cx="164" cy="122" rx="92" ry="74" transform="rotate(-38 164 122)" fill="url(#a_searing_blow_flare)"/>
      <!-- Roaring heat flames licking upward off the blade -->
      <path d="M 106 164 C 102 128 130 98 144 68 C 148 92 162 84 182 58 C 186 84 212 72 232 62 C 224 94 202 114 196 138 C 166 154 136 166 106 164 Z" fill="#e6300c" fill-opacity="0.58"/>
      <path d="M 118 158 C 122 132 146 106 166 80 C 172 96 196 80 220 68 C 210 96 184 122 164 146 Z" fill="#ff9e1c" fill-opacity="0.62"/>
      <!-- Greatsword blackened iron grip & horned crossguard -->
      <line x1="64" y1="208" x2="104" y2="174" stroke="#2c242b" stroke-width="10" stroke-linecap="round"/>
      <line x1="68" y1="204" x2="100" y2="178" stroke="#664038" stroke-width="4" stroke-dasharray="5 4"/>
      <circle cx="60" cy="211" r="7.5" fill="#473c45" stroke="#161015" stroke-width="1.8"/>
      <path d="M 80 156 L 106 168 L 128 194 L 112 192 L 96 178 L 78 168 Z" fill="#3a3038" stroke="#ff7a24" stroke-width="1.4"/>
      <!-- Massive incandescent molten greatsword blade -->
      <polygon points="102,164 208,66 234,60 226,86 120,180" fill="#ff3b0c"/>
      <polygon points="106,166 208,70 230,64 222,84 118,176" fill="url(#a_searing_blow_blade)"/>
      <!-- White-hot superheated central spine -->
      <polygon points="114,168 212,76 226,68 218,80 120,172" fill="#ffffff"/>
      <!-- Furnace lens flare star at blade sweet-spot -->
      <polygon points="178,76 182,102 208,106 182,110 178,136 174,110 148,106 174,102" fill="#ffffff" fill-opacity="0.92"/>
      <circle cx="178" cy="106" r="10" fill="#ffffff"/>
      <!-- Rising fiery golden sparks & slag streaks -->
      <g stroke="#ffe680" stroke-linecap="round">
        <line x1="94" y1="130" x2="100" y2="112" stroke-width="2"/>
        <line x1="138" y1="184" x2="148" y2="164" stroke-width="2.2"/>
        <line x1="204" y1="146" x2="216" y2="124" stroke-width="2"/>
        <line x1="234" y1="116" x2="244" y2="96" stroke-width="1.8"/>
        <line x1="126" y1="90" x2="134" y2="70" stroke-width="1.8"/>
      </g>
      <circle cx="88" cy="108" r="2.2" fill="#ffd966"/>
      <circle cx="148" cy="64" r="2.4" fill="#ffffff"/>
      <circle cx="240" cy="84" r="2.6" fill="#fff099"/>
      <circle cx="192" cy="164" r="2.4" fill="#ff8c1a"/>
      <circle cx="164" cy="196" r="2.2" fill="#ffb838"/>
      <circle cx="222" cy="176" r="2" fill="#ff5414"/>""",
    ),

    # =========================================================================
    # 34. BATTLE_TRANCE (Skill)
    # Intense crimson-glowing warrior eyes locked in tunnel-vision focus with
    # hypnotic concentric red-gold rings and floating card silhouettes.
    # =========================================================================
    "BATTLE_TRANCE": (
        """    <radialGradient id="a_battle_trance_bg" cx="50%" cy="48%" r="68%">
      <stop offset="0%" stop-color="#4d0914"/>
      <stop offset="50%" stop-color="#21050c"/>
      <stop offset="100%" stop-color="#0a0205"/>
    </radialGradient>
    <radialGradient id="a_battle_trance_eye" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="40%" stop-color="#ff4d4d"/>
      <stop offset="100%" stop-color="#b8091a" stop-opacity="0"/>
    </radialGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_battle_trance_bg)"/>
      <!-- Hypnotic concentric crimson-gold tunnel-vision rings -->
      <ellipse cx="150" cy="134" rx="116" ry="78" fill="none" stroke="#9e1222" stroke-width="2.4" stroke-opacity="0.55"/>
      <ellipse cx="150" cy="134" rx="94" ry="64" fill="none" stroke="#e02434" stroke-width="2.2" stroke-opacity="0.68" stroke-dasharray="28 10"/>
      <ellipse cx="150" cy="134" rx="74" ry="50" fill="none" stroke="#ff942e" stroke-width="2" stroke-opacity="0.72"/>
      <ellipse cx="150" cy="134" rx="54" ry="36" fill="none" stroke="#ffd257" stroke-width="1.6" stroke-opacity="0.75" stroke-dasharray="16 8"/>
      <ellipse cx="150" cy="134" rx="34" ry="22" fill="none" stroke="#ff3847" stroke-width="1.4" stroke-opacity="0.65"/>
      <!-- Radial focus lines converging on center -->
      <g stroke="#ff5238" stroke-opacity="0.32" stroke-width="1.4">
        <line x1="34" y1="62" x2="108" y2="112"/>
        <line x1="266" y1="62" x2="192" y2="112"/>
        <line x1="34" y1="210" x2="108" y2="156"/>
        <line x1="266" y1="210" x2="192" y2="156"/>
      </g>
      <!-- Shadowed warrior helm silhouette framing the hypnotic eyes -->
      <path d="M 96 134 C 98 96 122 80 150 80 C 178 80 202 96 204 134 L 194 168 L 150 184 L 106 168 Z" fill="#14090d" stroke="#5e1922" stroke-width="1.6"/>
      <path d="M 104 120 L 146 132 L 150 124 L 154 132 L 196 120" fill="none" stroke="#a8242e" stroke-width="1.8"/>
      <!-- Fierce glowing crimson warrior eyes with flare -->
      <ellipse cx="126" cy="134" rx="22" ry="11" fill="url(#a_battle_trance_eye)"/>
      <ellipse cx="174" cy="134" rx="22" ry="11" fill="url(#a_battle_trance_eye)"/>
      <polygon points="110,128 142,135 138,140 116,138" fill="#ff2438"/>
      <polygon points="190,128 158,135 162,140 184,138" fill="#ff2438"/>
      <ellipse cx="127" cy="134" rx="6.5" ry="2.6" fill="#ffffff"/>
      <ellipse cx="173" cy="134" rx="6.5" ry="2.6" fill="#ffffff"/>
      <!-- Horizontal trance lens flare streaks -->
      <line x1="94" y1="134" x2="146" y2="134" stroke="#ff99a8" stroke-opacity="0.8" stroke-width="1.2"/>
      <line x1="154" y1="134" x2="206" y2="134" stroke="#ff99a8" stroke-opacity="0.8" stroke-width="1.2"/>
      <!-- Three floating card silhouettes in the hypnotic periphery -->
      <g transform="rotate(-16 62 126)">
        <rect x="48" y="106" width="26" height="38" rx="3" fill="#210910" stroke="#ffd257" stroke-width="1.6"/>
        <rect x="52" y="111" width="18" height="14" rx="1" fill="#e62938" fill-opacity="0.55"/>
        <line x1="53" y1="132" x2="69" y2="132" stroke="#ffd257" stroke-opacity="0.6" stroke-width="1.2"/>
      </g>
      <g transform="rotate(16 238 126)">
        <rect x="226" y="106" width="26" height="38" rx="3" fill="#210910" stroke="#ffd257" stroke-width="1.6"/>
        <rect x="230" y="111" width="18" height="14" rx="1" fill="#e62938" fill-opacity="0.55"/>
        <line x1="231" y1="132" x2="247" y2="132" stroke="#ffd257" stroke-opacity="0.6" stroke-width="1.2"/>
      </g>
      <g>
        <rect x="137" y="182" width="26" height="34" rx="3" fill="#210910" stroke="#ff9e38" stroke-width="1.5"/>
        <rect x="141" y="187" width="18" height="12" rx="1" fill="#ff4747" fill-opacity="0.6"/>
      </g>""",
    ),

    # =========================================================================
    # 35. SENTINEL (Skill)
    # Towering stoic armored knight statue holding a tall shield and halberd
    # bathed in sacred amber torchlight.
    # =========================================================================
    "SENTINEL": (
        """    <linearGradient id="a_sentinel_bg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#171926"/>
      <stop offset="55%" stop-color="#292433"/>
      <stop offset="100%" stop-color="#0e0d14"/>
    </linearGradient>
    <radialGradient id="a_sentinel_torch" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff4b8" stop-opacity="0.9"/>
      <stop offset="45%" stop-color="#ff9d24" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#a83c08" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_sentinel_armor" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#c4beaa"/>
      <stop offset="45%" stop-color="#696e7d"/>
      <stop offset="100%" stop-color="#222530"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_sentinel_bg)"/>
      <!-- Vaulted sanctuary stone arch backdrop -->
      <path d="M 64 224 L 64 114 C 64 74 106 58 150 58 C 194 58 236 74 236 114 L 236 224 Z" fill="#181924" stroke="#454454" stroke-width="2.5"/>
      <path d="M 80 224 L 80 120 C 80 88 112 72 150 72 C 188 72 220 88 220 120 L 220 224 Z" fill="#11121c"/>
      <!-- Sacred amber torchlight halos & wall sconces -->
      <circle cx="60" cy="112" r="44" fill="url(#a_sentinel_torch)"/>
      <circle cx="240" cy="112" r="44" fill="url(#a_sentinel_torch)"/>
      <polygon points="55,124 65,124 62,140 58,140" fill="#4f4842"/>
      <path d="M 60 98 C 66 108 66 118 60 124 C 54 118 54 108 60 98 Z" fill="#ff9d24"/>
      <path d="M 60 105 C 63 112 63 118 60 122 C 57 118 57 112 60 105 Z" fill="#fff5ba"/>
      <polygon points="235,124 245,124 242,140 238,140" fill="#4f4842"/>
      <path d="M 240 98 C 246 108 246 118 240 124 C 234 118 234 108 240 98 Z" fill="#ff9d24"/>
      <path d="M 240 105 C 243 112 243 118 240 122 C 237 118 237 112 240 105 Z" fill="#fff5ba"/>
      <!-- Warm sacred light beam behind knight -->
      <polygon points="124,64 176,64 196,224 104,224" fill="#ffb84d" fill-opacity="0.1"/>
      <!-- Tall vertical halberd on right -->
      <line x1="194" y1="60" x2="194" y2="222" stroke="#66584c" stroke-width="4"/>
      <path d="M 194 64 L 218 76 C 220 92 214 108 194 114 Z" fill="url(#a_sentinel_armor)" stroke="#ffe09e" stroke-opacity="0.7" stroke-width="1.3"/>
      <polygon points="194,56 198,68 190,68" fill="#e8e2d5"/>
      <polygon points="194,84 180,90 194,96" fill="#8b8f9e"/>
      <!-- Towering stoic armored knight statue -->
      <path d="M 116 222 L 122 132 L 178 132 L 184 222 Z" fill="#2c303d" stroke="#14151c" stroke-width="1.8"/>
      <!-- Broad layered pauldrons -->
      <path d="M 102 128 Q 108 106 132 112 L 126 144 Q 104 144 102 128 Z" fill="url(#a_sentinel_armor)" stroke="#ffd584" stroke-opacity="0.55" stroke-width="1.4"/>
      <path d="M 198 128 Q 192 106 168 112 L 174 144 Q 196 144 198 128 Z" fill="url(#a_sentinel_armor)" stroke="#ffd584" stroke-opacity="0.55" stroke-width="1.4"/>
      <!-- Crested greathelm -->
      <path d="M 134 86 C 134 70 166 70 166 86 L 164 114 L 150 120 L 136 114 Z" fill="url(#a_sentinel_armor)" stroke="#ffe3a6" stroke-opacity="0.65" stroke-width="1.4"/>
      <polygon points="148,66 152,66 154,84 146,84" fill="#d49e3d"/>
      <!-- T-visor slit -->
      <path d="M 140 94 L 160 94 M 150 94 L 150 112" stroke="#111218" stroke-width="3.2" stroke-linecap="round"/>
      <!-- Tall planted tower shield in front -->
      <path d="M 116 136 L 150 128 L 184 136 L 180 192 L 150 220 L 120 192 Z" fill="url(#a_sentinel_armor)" stroke="#d9a54a" stroke-width="2.4"/>
      <path d="M 124 142 L 150 136 L 176 142 L 172 188 L 150 210 L 128 188 Z" fill="#2b2f3d" stroke="#858c9e" stroke-width="1.2"/>
      <!-- Sacred glowing amber crest on shield -->
      <polygon points="150,148 162,170 150,196 138,170" fill="#ffbd42" fill-opacity="0.88" stroke="#fff3b8" stroke-width="1.2"/>
      <line x1="150" y1="154" x2="150" y2="190" stroke="#ffffff" stroke-opacity="0.7" stroke-width="1.4"/>""",
    ),

    # =========================================================================
    # 36. ENTRENCH (Skill)
    # Layered interlocking fortress steel shields stacked into an impenetrable
    # chevron rampart with metallic sheen.
    # =========================================================================
    "ENTRENCH": (
        """    <linearGradient id="a_entrench_bg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#17202e"/>
      <stop offset="55%" stop-color="#273447"/>
      <stop offset="100%" stop-color="#0d121a"/>
    </linearGradient>
    <linearGradient id="a_entrench_steel_hi" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e3edf7"/>
      <stop offset="40%" stop-color="#92a1b5"/>
      <stop offset="78%" stop-color="#4b5769"/>
      <stop offset="100%" stop-color="#232a36"/>
    </linearGradient>
    <linearGradient id="a_entrench_steel_mid" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#9aa9bd"/>
      <stop offset="55%" stop-color="#4e5b6e"/>
      <stop offset="100%" stop-color="#1c232e"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_entrench_bg)"/>
      <!-- Atmospheric bastion glow behind chevron wall -->
      <ellipse cx="150" cy="116" rx="108" ry="64" fill="#82b4e6" fill-opacity="0.16"/>
      <!-- Rear outer fortress shields (left & right wings) -->
      <path d="M 30 96 L 78 86 L 84 198 L 42 214 L 30 184 Z" fill="#323d4d" stroke="#8596ad" stroke-width="1.8"/>
      <path d="M 270 96 L 222 86 L 216 198 L 258 214 L 270 184 Z" fill="#323d4d" stroke="#8596ad" stroke-width="1.8"/>
      <!-- Mid interlocking chevron shields -->
      <path d="M 62 82 L 118 72 L 122 194 L 84 216 L 56 186 Z" fill="url(#a_entrench_steel_mid)" stroke="#d4a657" stroke-width="2"/>
      <path d="M 238 82 L 182 72 L 178 194 L 216 216 L 244 186 Z" fill="url(#a_entrench_steel_mid)" stroke="#d4a657" stroke-width="2"/>
      <!-- Chevron reinforcement ribs on mid shields -->
      <polyline points="68,124 90,108 114,124" fill="none" stroke="#dbe7f5" stroke-opacity="0.55" stroke-width="2.5"/>
      <polyline points="68,154 90,138 114,154" fill="none" stroke="#dbe7f5" stroke-opacity="0.45" stroke-width="2.5"/>
      <polyline points="232,124 210,108 186,124" fill="none" stroke="#dbe7f5" stroke-opacity="0.55" stroke-width="2.5"/>
      <polyline points="232,154 210,138 186,154" fill="none" stroke="#dbe7f5" stroke-opacity="0.45" stroke-width="2.5"/>
      <!-- Massive central keystone fortress shield -->
      <path d="M 104 72 L 150 58 L 196 72 L 192 178 L 150 218 L 108 178 Z" fill="url(#a_entrench_steel_hi)" stroke="#1a2029" stroke-width="2.8"/>
      <path d="M 112 80 L 150 68 L 188 80 L 184 172 L 150 206 L 116 172 Z" fill="none" stroke="#e0b25e" stroke-width="2.2"/>
      <!-- Central bold raised ridge & metallic sheen band -->
      <polygon points="150,68 188,80 184,172 150,206" fill="#18202c" fill-opacity="0.28"/>
      <polygon points="114,114 186,84 186,102 114,132" fill="#ffffff" fill-opacity="0.24"/>
      <line x1="150" y1="66" x2="150" y2="208" stroke="#f0f7ff" stroke-opacity="0.85" stroke-width="2.2"/>
      <!-- Interlocking central chevron brace & iron rivets -->
      <polygon points="118,126 150,104 182,126 182,140 150,118 118,140" fill="#323d4f" stroke="#d4a657" stroke-width="1.4"/>
      <circle cx="120" cy="86" r="2.2" fill="#edf4fc"/>
      <circle cx="180" cy="86" r="2.2" fill="#edf4fc"/>
      <circle cx="122" cy="166" r="2.2" fill="#edf4fc"/>
      <circle cx="178" cy="166" r="2.2" fill="#edf4fc"/>
      <circle cx="150" cy="84" r="2.6" fill="#ffd984"/>
      <!-- Deflection glint star at upper crest -->
      <polygon points="150,52 153,62 163,65 153,68 150,78 147,68 137,65 147,62" fill="#ffffff"/>""",
    ),

    # =========================================================================
    # 37. RAGE (Skill)
    # Surging volcanic fury aura around an Ironclad silhouette surrounded by
    # jagged crimson energy spikes and protective ember shield arcs.
    # =========================================================================
    "RAGE": (
        """    <radialGradient id="a_rage_bg" cx="50%" cy="54%" r="68%">
      <stop offset="0%" stop-color="#5e0d12"/>
      <stop offset="50%" stop-color="#2b060a"/>
      <stop offset="100%" stop-color="#0f0205"/>
    </radialGradient>
    <radialGradient id="a_rage_aura" cx="50%" cy="52%" r="52%">
      <stop offset="0%" stop-color="#ffe07d"/>
      <stop offset="38%" stop-color="#ff4d1c"/>
      <stop offset="78%" stop-color="#b50d16" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#3b0509" stop-opacity="0"/>
    </radialGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_rage_bg)"/>
      <!-- Surging volcanic aura glow -->
      <ellipse cx="150" cy="144" rx="92" ry="74" fill="url(#a_rage_aura)"/>
      <!-- Jagged crimson fury energy spikes bursting outward -->
      <polygon points="150,56 164,104 202,64 184,114 238,88 196,132 252,136 198,154 238,186 184,174 196,216 150,182 104,216 116,174 62,186 102,154 48,136 104,132 62,88 116,114 98,64 136,104" fill="#d91822" fill-opacity="0.82"/>
      <polygon points="150,74 160,112 188,84 176,122 216,108 186,138 222,146 184,158 206,184 168,172 150,196 132,172 94,184 116,158 78,146 114,138 84,108 124,122 112,84 140,112" fill="#ff7c1c" fill-opacity="0.86"/>
      <!-- Protective glowing ember shield arcs orbiting the warrior -->
      <path d="M 88 204 C 58 170 58 106 94 76" fill="none" stroke="#ffd966" stroke-width="4.2" stroke-linecap="round"/>
      <path d="M 88 204 C 58 170 58 106 94 76" fill="none" stroke="#ffffff" stroke-width="1.4" stroke-linecap="round"/>
      <path d="M 212 204 C 242 170 242 106 206 76" fill="none" stroke="#ffd966" stroke-width="4.2" stroke-linecap="round"/>
      <path d="M 212 204 C 242 170 242 106 206 76" fill="none" stroke="#ffffff" stroke-width="1.4" stroke-linecap="round"/>
      <path d="M 102 194 C 80 166 80 116 108 92" fill="none" stroke="#ff5e1c" stroke-opacity="0.7" stroke-width="2"/>
      <path d="M 198 194 C 220 166 220 116 192 92" fill="none" stroke="#ff5e1c" stroke-opacity="0.7" stroke-width="2"/>
      <!-- Roaring Ironclad obsidian silhouette centered -->
      <path d="M 122 222 L 128 164 L 106 146 L 98 124 L 114 118 L 122 132 L 136 122 L 138 102 L 126 88 L 140 94 L 150 90 L 160 94 L 174 88 L 162 102 L 164 122 L 178 132 L 186 118 L 202 124 L 194 146 L 172 164 L 178 222 Z" fill="#17090d" stroke="#ffaa38" stroke-width="1.6"/>
      <!-- Blazing furious eyes & roaring helm slit -->
      <polygon points="140,104 148,108 140,109" fill="#fff6b8"/>
      <polygon points="160,104 152,108 160,109" fill="#fff6b8"/>
      <path d="M 142 115 Q 150 119 158 115" fill="none" stroke="#ff4d1c" stroke-width="2"/>
      <!-- Rising volcanic ember sparks -->
      <circle cx="80" cy="96" r="2.4" fill="#ffe680"/>
      <circle cx="220" cy="96" r="2.4" fill="#ffe680"/>
      <circle cx="62" cy="158" r="2.2" fill="#ff6a1c"/>
      <circle cx="238" cy="158" r="2.2" fill="#ff6a1c"/>
      <circle cx="150" cy="68" r="2.8" fill="#ffffff"/>
      <circle cx="122" cy="76" r="2" fill="#ffb838"/>
      <circle cx="178" cy="76" r="2" fill="#ffb838"/>""",
    ),

    # =========================================================================
    # 38. FEEL_NO_PAIN (Power - oval medallion!)
    # Stoic iron helmet pierced/struck by arrows and blades while glowing steel
    # barrier runes shimmer calmly around it.
    # =========================================================================
    "FEEL_NO_PAIN": (
        """    <radialGradient id="a_feel_no_pain_bg" cx="50%" cy="50%" r="64%">
      <stop offset="0%" stop-color="#223047"/>
      <stop offset="56%" stop-color="#111826"/>
      <stop offset="100%" stop-color="#070a12"/>
    </radialGradient>
    <linearGradient id="a_feel_no_pain_helm" x1="15%" y1="0%" x2="85%" y2="100%">
      <stop offset="0%" stop-color="#c4cfde"/>
      <stop offset="48%" stop-color="#5d687a"/>
      <stop offset="100%" stop-color="#1e222b"/>
    </linearGradient>
    <radialGradient id="a_feel_no_pain_rune" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#9ce8ff" stop-opacity="0.35"/>
      <stop offset="68%" stop-color="#4bb8e8" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#1b4366" stop-opacity="0"/>
    </radialGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_feel_no_pain_bg)"/>
      <!-- Calm luminous steel barrier halo -->
      <ellipse cx="150" cy="136" rx="78" ry="62" fill="url(#a_feel_no_pain_rune)"/>
      <ellipse cx="150" cy="136" rx="74" ry="58" fill="none" stroke="#8be4ff" stroke-opacity="0.65" stroke-width="2" stroke-dasharray="18 8"/>
      <ellipse cx="150" cy="136" rx="64" ry="50" fill="none" stroke="#d4f6ff" stroke-opacity="0.38" stroke-width="1.2"/>
      <!-- Glowing arcane barrier runes around the ring -->
      <g stroke="#a8f0ff" stroke-width="1.8" fill="none" stroke-linecap="round">
        <path d="M 146 74 L 150 68 L 154 74 M 150 68 L 150 80"/>
        <path d="M 80 130 L 86 136 L 80 142 M 74 136 L 86 136"/>
        <path d="M 220 130 L 214 136 L 220 142 M 226 136 L 214 136"/>
        <path d="M 146 196 L 150 202 L 154 196 M 150 190 L 150 202"/>
      </g>
      <!-- Stoic closed iron war-helm centered -->
      <path d="M 118 118 C 118 88 182 88 182 118 L 178 168 L 150 184 L 122 168 Z" fill="url(#a_feel_no_pain_helm)" stroke="#161922" stroke-width="2.2"/>
      <path d="M 150 92 L 150 182" stroke="#eef5ff" stroke-opacity="0.45" stroke-width="1.6"/>
      <!-- Unflinching T-visor & breath vents -->
      <path d="M 128 128 L 172 128 M 150 128 L 150 166" stroke="#0c0f17" stroke-width="4.5" stroke-linecap="round"/>
      <line x1="132" y1="146" x2="142" y2="148" stroke="#141824" stroke-width="2"/>
      <line x1="132" y1="154" x2="142" y2="156" stroke="#141824" stroke-width="2"/>
      <line x1="168" y1="146" x2="158" y2="148" stroke="#141824" stroke-width="2"/>
      <line x1="168" y1="154" x2="158" y2="156" stroke="#141824" stroke-width="2"/>
      <!-- Incoming arrow glancing off upper-left temple -->
      <line x1="68" y1="90" x2="120" y2="108" stroke="#8c6d52" stroke-width="2.6"/>
      <polygon points="116,104 126,110 114,112" fill="#d9e4f0"/>
      <polygon points="66,88 76,86 72,94" fill="#c94b38"/>
      <!-- Jagged dagger blade shattering against right cheek-guard -->
      <polygon points="180,144 218,128 224,136 184,150" fill="#a8b5c7" stroke="#1b202b" stroke-width="1.4"/>
      <line x1="220" y1="132" x2="236" y2="124" stroke="#5c362e" stroke-width="4.5" stroke-linecap="round"/>
      <!-- Broken spearhead glancing off upper-right dome -->
      <polygon points="174,102 206,80 198,94" fill="#cdd9e8" stroke="#222836" stroke-width="1.2"/>
      <!-- Calm silver-cyan deflection impact sparks -->
      <polygon points="122,102 124,108 130,110 124,112 122,118 120,112 114,110 120,108" fill="#ffffff"/>
      <polygon points="180,138 182,144 188,146 182,148 180,154 178,148 172,146 178,144" fill="#c7f6ff"/>
      <circle cx="174" cy="102" r="3" fill="#ffffff"/>
      <circle cx="106" cy="96" r="1.8" fill="#a8f0ff"/>
      <circle cx="196" cy="158" r="2" fill="#a8f0ff"/>""",
    ),

    # =========================================================================
    # 39. DISARM (Skill)
    # Enemy jagged sword snapping cleanly in half mid-air as bright metallic
    # fragments and sparks fly apart.
    # =========================================================================
    "DISARM": (
        """    <radialGradient id="a_disarm_bg" cx="50%" cy="48%" r="68%">
      <stop offset="0%" stop-color="#3d1e28"/>
      <stop offset="52%" stop-color="#1f111a"/>
      <stop offset="100%" stop-color="#0c070d"/>
    </radialGradient>
    <linearGradient id="a_disarm_steel" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e3ebf5"/>
      <stop offset="48%" stop-color="#8490a3"/>
      <stop offset="100%" stop-color="#2c3240"/>
    </linearGradient>
    <radialGradient id="a_disarm_snap" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="35%" stop-color="#ffe278"/>
      <stop offset="72%" stop-color="#ff621c" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#a81414" stop-opacity="0"/>
    </radialGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_disarm_bg)"/>
      <!-- Explosive fracture flash behind snap point -->
      <circle cx="152" cy="134" r="58" fill="url(#a_disarm_snap)"/>
      <!-- Recoil motion arcs -->
      <path d="M 88 128 Q 74 146 78 168" fill="none" stroke="#ff9d47" stroke-opacity="0.5" stroke-width="2" stroke-dasharray="6 4"/>
      <path d="M 208 136 Q 222 118 220 96" fill="none" stroke="#ff9d47" stroke-opacity="0.5" stroke-width="2" stroke-dasharray="6 4"/>
      <!-- Lower snapped half of jagged enemy sword (recoiling down-left) -->
      <g transform="rotate(8 104 166)">
        <line x1="56" y1="204" x2="84" y2="180" stroke="#472226" stroke-width="8" stroke-linecap="round"/>
        <circle cx="52" cy="207" r="6" fill="#5e6575" stroke="#181b24" stroke-width="1.6"/>
        <path d="M 68 166 L 86 178 L 102 196 L 90 192 L 78 182 L 66 174 Z" fill="#4f5666" stroke="#181b24" stroke-width="1.6"/>
        <!-- Jagged blade lower section with sharp snapped break -->
        <polygon points="82,174 134,132 138,142 130,148 140,154 94,188" fill="url(#a_disarm_steel)" stroke="#191d26" stroke-width="2"/>
        <line x1="90" y1="176" x2="132" y2="142" stroke="#ffffff" stroke-opacity="0.65" stroke-width="1.6"/>
      </g>
      <!-- Upper snapped half of jagged enemy blade (spinning up-right) -->
      <g transform="rotate(-14 198 104)">
        <polygon points="164,122 174,116 170,108 232,64 246,66 236,84 214,98 220,104 198,116 172,134" fill="url(#a_disarm_steel)" stroke="#191d26" stroke-width="2"/>
        <line x1="174" y1="120" x2="236" y2="72" stroke="#ffffff" stroke-opacity="0.7" stroke-width="1.6"/>
      </g>
      <!-- Brilliant fracture star-burst & kinetic snap slash -->
      <polygon points="152,86 158,122 188,108 164,132 194,146 160,144 168,178 148,148 122,166 140,138 112,126 144,126" fill="#ffe680" fill-opacity="0.92"/>
      <circle cx="152" cy="134" r="11" fill="#ffffff"/>
      <line x1="126" y1="98" x2="178" y2="170" stroke="#ffffff" stroke-width="2.6" stroke-linecap="round"/>
      <!-- Flying metallic steel shards & bright sparks -->
      <polygon points="134,98 146,92 142,106" fill="#dce6f2" stroke="#222836" stroke-width="1"/>
      <polygon points="172,158 186,166 170,170" fill="#b8c4d4" stroke="#222836" stroke-width="1"/>
      <polygon points="122,152 110,162 124,164" fill="#dce6f2" stroke="#222836" stroke-width="1"/>
      <polygon points="184,116 196,112 190,124" fill="#eef4fc" stroke="#222836" stroke-width="1"/>
      <circle cx="118" cy="108" r="2.4" fill="#ff9e2b"/>
      <circle cx="188" cy="152" r="2.6" fill="#ffe680"/>
      <circle cx="144" cy="182" r="2.2" fill="#ff5e1c"/>
      <circle cx="164" cy="84" r="2.2" fill="#ffffff"/>""",
    ),

    # =========================================================================
    # 40. SEEING_RED (Skill)
    # Extreme close-up of fierce glowing blood-red eyes behind a dark helmet
    # slit with radiating crimson starburst energy.
    # =========================================================================
    "SEEING_RED": (
        """    <radialGradient id="a_seeing_red_bg" cx="50%" cy="50%" r="65%">
      <stop offset="0%" stop-color="#7a0710"/>
      <stop offset="48%" stop-color="#2e0307"/>
      <stop offset="100%" stop-color="#090103"/>
    </radialGradient>
    <linearGradient id="a_seeing_red_visor" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#3b3138"/>
      <stop offset="50%" stop-color="#1d161b"/>
      <stop offset="100%" stop-color="#0d090c"/>
    </linearGradient>
    <radialGradient id="a_seeing_red_eye" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="30%" stop-color="#ff3847"/>
      <stop offset="70%" stop-color="#c90814" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="#5e0308" stop-opacity="0"/>
    </radialGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_seeing_red_bg)"/>
      <!-- Radiating crimson adrenaline starburst rays across entire portrait -->
      <g fill="#ff1e2e" fill-opacity="0.28">
        <polygon points="150,136 24,50 68,50"/>
        <polygon points="150,136 116,50 144,50"/>
        <polygon points="150,136 176,50 212,50"/>
        <polygon points="150,136 254,50 276,78"/>
        <polygon points="150,136 276,120 276,154"/>
        <polygon points="150,136 276,196 244,224"/>
        <polygon points="150,136 188,224 156,224"/>
        <polygon points="150,136 114,224 76,224"/>
        <polygon points="150,136 24,196 24,158"/>
        <polygon points="150,136 24,116 24,84"/>
      </g>
      <!-- Extreme close-up dark iron helmet brow plate (upper) -->
      <path d="M 24 50 L 276 50 L 276 112 L 222 114 L 150 132 L 78 114 L 24 112 Z" fill="url(#a_seeing_red_visor)" stroke="#ff3847" stroke-opacity="0.6" stroke-width="2"/>
      <!-- Helmet nasal ridge & rivets -->
      <polygon points="136,50 164,50 156,134 144,134" fill="#2c242b" stroke="#594750" stroke-width="1.2"/>
      <circle cx="58" cy="86" r="3" fill="#5e4d56"/>
      <circle cx="242" cy="86" r="3" fill="#5e4d56"/>
      <!-- Lower helmet cheek-guard plate -->
      <path d="M 24 162 L 84 156 L 150 148 L 216 156 L 276 162 L 276 224 L 24 224 Z" fill="url(#a_seeing_red_visor)" stroke="#ff2e3d" stroke-opacity="0.55" stroke-width="2"/>
      <polygon points="142,148 158,148 164,224 136,224" fill="#261f25" stroke="#4f3e46" stroke-width="1.2"/>
      <!-- Battle scratches on dark visor -->
      <line x1="66" y1="68" x2="94" y2="106" stroke="#806c75" stroke-opacity="0.45" stroke-width="1.5"/>
      <line x1="214" y1="168" x2="238" y2="204" stroke="#806c75" stroke-opacity="0.4" stroke-width="1.5"/>
      <!-- Pitch-black shadow inside helmet slit -->
      <polygon points="28,114 78,116 144,134 144,148 84,154 28,160" fill="#080102"/>
      <polygon points="272,114 222,116 156,134 156,148 216,154 272,160" fill="#080102"/>
      <!-- Blazing blood-red eyes with intense crimson flare -->
      <ellipse cx="104" cy="136" rx="44" ry="20" fill="url(#a_seeing_red_eye)"/>
      <ellipse cx="196" cy="136" rx="44" ry="20" fill="url(#a_seeing_red_eye)"/>
      <polygon points="74,126 132,136 124,146 84,144" fill="#ff1728"/>
      <polygon points="226,126 168,136 176,146 216,144" fill="#ff1728"/>
      <ellipse cx="106" cy="136" rx="12" ry="4.5" fill="#fff0f2"/>
      <ellipse cx="194" cy="136" rx="12" ry="4.5" fill="#fff0f2"/>
      <!-- Piercing horizontal starburst flare beams -->
      <line x1="34" y1="136" x2="142" y2="136" stroke="#ff9ea8" stroke-width="2" stroke-opacity="0.88"/>
      <line x1="158" y1="136" x2="266" y2="136" stroke="#ff9ea8" stroke-width="2" stroke-opacity="0.88"/>
      <polygon points="106,118 109,133 128,136 109,139 106,154 103,139 84,136 103,133" fill="#ffffff" fill-opacity="0.9"/>
      <polygon points="194,118 197,133 216,136 197,139 194,154 191,139 172,136 191,133" fill="#ffffff" fill-opacity="0.9"/>""",
    ),

    # =========================================================================
    # 41. DARK_EMBRACE (Power - oval medallion!)
    # Shadowy demonic smoky arms/tendrils cradling glowing crimson soul embers
    # and rising spectral cards.
    # =========================================================================
    "DARK_EMBRACE": (
        """    <radialGradient id="a_dark_embrace_bg" cx="50%" cy="54%" r="66%">
      <stop offset="0%" stop-color="#381040"/>
      <stop offset="52%" stop-color="#190721"/>
      <stop offset="100%" stop-color="#08030d"/>
    </radialGradient>
    <radialGradient id="a_dark_embrace_soul" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffe0b5"/>
      <stop offset="35%" stop-color="#ff3355"/>
      <stop offset="72%" stop-color="#9e1447" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#2b072e" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_dark_embrace_arm" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38194a"/>
      <stop offset="55%" stop-color="#160921"/>
      <stop offset="100%" stop-color="#0a0412"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_dark_embrace_bg)"/>
      <!-- Glowing crimson soul-ember core aura -->
      <ellipse cx="150" cy="144" rx="64" ry="54" fill="url(#a_dark_embrace_soul)"/>
      <!-- Three rising spectral card silhouettes emerging from the embrace -->
      <g transform="rotate(-14 114 106)">
        <rect x="102" y="84" width="24" height="36" rx="3" fill="#2e0c29" fill-opacity="0.82" stroke="#ff5c7a" stroke-width="1.5"/>
        <rect x="106" y="89" width="16" height="14" rx="1" fill="#ff3355" fill-opacity="0.45"/>
      </g>
      <g transform="rotate(14 186 106)">
        <rect x="174" y="84" width="24" height="36" rx="3" fill="#2e0c29" fill-opacity="0.82" stroke="#ff5c7a" stroke-width="1.5"/>
        <rect x="178" y="89" width="16" height="14" rx="1" fill="#ff3355" fill-opacity="0.45"/>
      </g>
      <g>
        <rect x="136" y="74" width="28" height="42" rx="3" fill="#3b0e30" fill-opacity="0.88" stroke="#ff99a8" stroke-width="1.7"/>
        <rect x="141" y="80" width="18" height="16" rx="1" fill="#ff4766" fill-opacity="0.58"/>
        <line x1="142" y1="104" x2="158" y2="104" stroke="#ffd1d9" stroke-opacity="0.7" stroke-width="1.3"/>
      </g>
      <!-- Left shadowy demonic smoky arm/tendril curving inward -->
      <path d="M 48 164 C 54 114 82 98 112 126 C 122 136 130 148 142 152 C 126 164 104 176 82 192 C 62 186 50 176 48 164 Z" fill="url(#a_dark_embrace_arm)" stroke="#7a329c" stroke-opacity="0.75" stroke-width="1.6"/>
      <!-- Left demonic clawed fingers cradling center -->
      <path d="M 118 142 L 138 140 L 128 150 M 120 152 L 144 154 L 130 162 M 116 162 L 140 168 L 124 174" fill="none" stroke="#9e45c4" stroke-width="2" stroke-linecap="round"/>
      <!-- Right shadowy demonic smoky arm/tendril curving inward -->
      <path d="M 252 164 C 246 114 218 98 188 126 C 178 136 170 148 158 152 C 174 164 196 176 218 192 C 238 186 250 176 252 164 Z" fill="url(#a_dark_embrace_arm)" stroke="#7a329c" stroke-opacity="0.75" stroke-width="1.6"/>
      <!-- Right demonic clawed fingers cradling center -->
      <path d="M 182 142 L 162 140 L 172 150 M 180 152 L 156 154 L 170 162 M 184 162 L 160 168 L 176 174" fill="none" stroke="#9e45c4" stroke-width="2" stroke-linecap="round"/>
      <!-- Cradled pulsing crimson soul ember & ghostly wisps -->
      <path d="M 150 124 C 162 138 164 154 150 166 C 136 154 138 138 150 124 Z" fill="#ff294c"/>
      <path d="M 150 132 C 157 142 157 152 150 160 C 143 152 143 142 150 132 Z" fill="#ffb8a6"/>
      <circle cx="150" cy="148" r="5" fill="#ffffff"/>
      <!-- Swirling shadow wisps & glowing crimson motes -->
      <path d="M 74 196 C 110 178 190 178 226 196" fill="none" stroke="#6d268c" stroke-opacity="0.55" stroke-width="2.5"/>
      <circle cx="96" cy="96" r="2.2" fill="#ff5470"/>
      <circle cx="204" cy="96" r="2.2" fill="#ff5470"/>
      <circle cx="128" cy="126" r="2" fill="#ffd1a6"/>
      <circle cx="172" cy="126" r="2" fill="#ffd1a6"/>
      <circle cx="150" cy="184" r="2.4" fill="#ff3859"/>""",
    ),

    # =========================================================================
    # 42. COMBUST (Power - oval medallion!)
    # Internal fireball detonating outward from a silhouetted chest in
    # concentric shockwaves of orange-red flame.
    # =========================================================================
    "COMBUST": (
        """    <radialGradient id="a_combust_bg" cx="50%" cy="52%" r="64%">
      <stop offset="0%" stop-color="#691408"/>
      <stop offset="52%" stop-color="#2b0606"/>
      <stop offset="100%" stop-color="#0f0203"/>
    </radialGradient>
    <radialGradient id="a_combust_blast" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="28%" stop-color="#fff078"/>
      <stop offset="60%" stop-color="#ff6a14"/>
      <stop offset="100%" stop-color="#b8100a" stop-opacity="0"/>
    </radialGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_combust_bg)"/>
      <!-- Concentric fiery shockwave rings expanding outward -->
      <ellipse cx="150" cy="142" rx="86" ry="66" fill="none" stroke="#e62b0e" stroke-opacity="0.52" stroke-width="3.5"/>
      <ellipse cx="150" cy="142" rx="66" ry="50" fill="none" stroke="#ff7a1c" stroke-opacity="0.72" stroke-width="3"/>
      <ellipse cx="150" cy="142" rx="46" ry="35" fill="none" stroke="#ffe066" stroke-opacity="0.85" stroke-width="2.4"/>
      <!-- Silhouetted warrior torso arching back during internal detonation -->
      <path d="M 104 214 L 114 148 L 96 130 L 112 112 L 136 110 C 138 92 162 92 164 110 L 188 112 L 204 130 L 186 148 L 196 214 Z" fill="#170809" stroke="#ff8524" stroke-opacity="0.6" stroke-width="1.5"/>
      <!-- Horned head silhouetted -->
      <path d="M 136 96 L 126 84 L 138 92 Z M 164 96 L 174 84 L 162 92 Z" fill="#170809" stroke="#ff9438" stroke-width="1"/>
      <!-- Detonating fiery explosion petals bursting straight out of chest -->
      <circle cx="150" cy="142" r="56" fill="url(#a_combust_blast)"/>
      <polygon points="150,74 162,118 202,90 176,128 226,136 180,152 212,186 168,164 150,206 132,164 88,186 120,152 74,136 124,128 98,90 138,118" fill="#e6280c" fill-opacity="0.82"/>
      <polygon points="150,92 158,124 188,106 168,134 204,140 170,150 192,174 162,158 150,190 138,158 108,174 130,150 96,140 132,134 112,106 142,124" fill="#ffb824" fill-opacity="0.92"/>
      <!-- Incandescent white-hot blast core at chest center -->
      <polygon points="150,112 156,132 178,142 156,152 150,172 144,152 122,142 144,132" fill="#fff9c4"/>
      <circle cx="150" cy="142" r="13" fill="#ffffff"/>
      <!-- Flying fiery sparks & flame droplets -->
      <circle cx="88" cy="108" r="2.6" fill="#ffe680"/>
      <circle cx="212" cy="108" r="2.6" fill="#ffe680"/>
      <circle cx="76" cy="166" r="2.4" fill="#ff621c"/>
      <circle cx="224" cy="166" r="2.4" fill="#ff621c"/>
      <circle cx="150" cy="70" r="2.5" fill="#ffffff"/>
      <line x1="112" y1="104" x2="96" y2="88" stroke="#ffe078" stroke-width="1.8" stroke-linecap="round"/>
      <line x1="188" y1="104" x2="204" y2="88" stroke="#ffe078" stroke-width="1.8" stroke-linecap="round"/>""",
    ),

    # =========================================================================
    # 43. WHIRLWIND (Attack)
    # Sweeping cyclone vortex of multiple spinning steel blades, wind ribbons,
    # and crimson sparks spiraling upward.
    # =========================================================================
    "WHIRLWIND": (
        """    <linearGradient id="a_whirlwind_bg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#2e1526"/>
      <stop offset="55%" stop-color="#190e1c"/>
      <stop offset="100%" stop-color="#0a060d"/>
    </linearGradient>
    <linearGradient id="a_whirlwind_slash" x1="0%" y1="50%" x2="100%" y2="50%">
      <stop offset="0%" stop-color="#ff2e42" stop-opacity="0.15"/>
      <stop offset="35%" stop-color="#dce6f5" stop-opacity="0.92"/>
      <stop offset="70%" stop-color="#8b9cb5" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#ff4d2e" stop-opacity="0.1"/>
    </linearGradient>
    <linearGradient id="a_whirlwind_blade" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f2f7ff"/>
      <stop offset="55%" stop-color="#8a99b0"/>
      <stop offset="100%" stop-color="#323a47"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_whirlwind_bg)"/>
      <!-- Central cyclone funnel silhouette -->
      <path d="M 52 62 C 102 54 198 54 248 62 C 218 118 178 170 150 218 C 122 170 82 118 52 62 Z" fill="#592038" fill-opacity="0.28"/>
      <!-- Sweeping spiral metallic slash ribbons ascending the vortex -->
      <path d="M 118 198 C 138 206 176 202 184 188 C 166 196 138 194 118 188 Z" fill="url(#a_whirlwind_slash)"/>
      <path d="M 86 164 C 124 180 198 176 218 152 C 186 164 128 164 92 150 Z" fill="url(#a_whirlwind_slash)"/>
      <path d="M 56 122 C 110 144 214 138 246 108 C 204 126 114 126 64 106 Z" fill="url(#a_whirlwind_slash)"/>
      <path d="M 38 78 C 102 104 222 98 264 66 C 214 86 106 86 48 64 Z" fill="url(#a_whirlwind_slash)"/>
      <!-- Crimson fury energy edge streaks wrapping the cyclone -->
      <path d="M 60 112 C 116 134 206 128 242 100" fill="none" stroke="#ff3347" stroke-width="2.6" stroke-linecap="round"/>
      <path d="M 92 154 C 132 170 192 166 216 144" fill="none" stroke="#ff5e2e" stroke-width="2.4" stroke-linecap="round"/>
      <path d="M 44 70 C 106 94 214 88 258 60" fill="none" stroke="#ff8538" stroke-width="2" stroke-linecap="round"/>
      <!-- Spinning steel blade tips emerging around the vortex -->
      <polygon points="212,108 262,84 242,118 206,120" fill="url(#a_whirlwind_blade)" stroke="#1b202b" stroke-width="1.5"/>
      <polygon points="88,144 40,126 56,156 96,158" fill="url(#a_whirlwind_blade)" stroke="#1b202b" stroke-width="1.5"/>
      <polygon points="184,168 232,162 212,184 176,180" fill="url(#a_whirlwind_blade)" stroke="#1b202b" stroke-width="1.5"/>
      <!-- Silhouetted spinning warrior core inside vortex -->
      <path d="M 138 118 L 162 118 L 158 178 L 142 178 Z" fill="#170b14" fill-opacity="0.72"/>
      <circle cx="150" cy="108" r="9" fill="#170b14" fill-opacity="0.8"/>
      <!-- Swirling wind lines & flying crimson-gold sparks -->
      <path d="M 74 96 Q 150 116 228 84" fill="none" stroke="#ffffff" stroke-opacity="0.58" stroke-width="1.5"/>
      <path d="M 104 182 Q 150 196 196 172" fill="none" stroke="#ffd266" stroke-opacity="0.7" stroke-width="1.6"/>
      <circle cx="56" cy="96" r="2.4" fill="#ff4757"/>
      <circle cx="244" cy="128" r="2.6" fill="#ffd966"/>
      <circle cx="82" cy="184" r="2.2" fill="#ff742e"/>
      <circle cx="216" cy="64" r="2.4" fill="#ffffff"/>
      <circle cx="122" cy="68" r="2" fill="#ff9e38"/>""",
    ),

    # =========================================================================
    # 44. SEVER_SOUL (Attack)
    # Spectral dark-crimson blade slicing straight through a glowing ghostly
    # soul-orb, splitting it with dark energy wisps.
    # =========================================================================
    "SEVER_SOUL": (
        """    <radialGradient id="a_sever_soul_bg" cx="50%" cy="50%" r="68%">
      <stop offset="0%" stop-color="#26133b"/>
      <stop offset="52%" stop-color="#110921"/>
      <stop offset="100%" stop-color="#06040d"/>
    </radialGradient>
    <radialGradient id="a_sever_soul_orb" cx="45%" cy="45%" r="55%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="35%" stop-color="#8cf4ff"/>
      <stop offset="72%" stop-color="#5d63f0"/>
      <stop offset="100%" stop-color="#2c1669" stop-opacity="0.2"/>
    </radialGradient>
    <linearGradient id="a_sever_soul_blade" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#21060f"/>
      <stop offset="48%" stop-color="#7a0d26"/>
      <stop offset="100%" stop-color="#ff294c"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_sever_soul_bg)"/>
      <!-- Escaping ghostly soul wisps -->
      <path d="M 116 98 C 90 78 66 86 48 68 C 72 72 96 70 124 88 Z" fill="#70dfff" fill-opacity="0.4"/>
      <path d="M 184 176 C 210 194 234 186 254 206 C 228 202 204 204 176 186 Z" fill="#8f63ff" fill-opacity="0.4"/>
      <ellipse cx="150" cy="138" rx="68" ry="56" fill="#4f99ff" fill-opacity="0.16"/>
      <!-- Upper-left cleaved half of glowing ghostly soul-orb -->
      <path d="M 110 162 A 42 42 0 0 1 174 100 L 146 124 L 140 138 Z" fill="url(#a_sever_soul_orb)" stroke="#b8fbff" stroke-width="1.6"/>
      <!-- Lower-right cleaved half drifting apart -->
      <path d="M 190 114 A 42 42 0 0 1 126 176 L 154 152 L 160 138 Z" fill="url(#a_sever_soul_orb)" stroke="#9e85ff" stroke-width="1.6"/>
      <!-- Hollow spectral eyes inside the split soul -->
      <ellipse cx="132" cy="120" rx="5" ry="7" fill="#180a30" fill-opacity="0.72"/>
      <ellipse cx="168" cy="156" rx="5" ry="7" fill="#180a30" fill-opacity="0.72"/>
      <!-- Glowing cyan-white energy rift inside the cleave -->
      <path d="M 102 174 L 198 98" stroke="#c7fcff" stroke-width="6" stroke-opacity="0.45" stroke-linecap="round"/>
      <!-- Vivid blood-red crescent energy wake of the slash -->
      <path d="M 46 212 C 110 176 174 128 250 58 C 194 128 128 182 58 218 Z" fill="#e61938" fill-opacity="0.65"/>
      <!-- Spectral dark-crimson blade slicing straight through the orb -->
      <polygon points="56,204 226,66 250,58 238,78 72,212" fill="url(#a_sever_soul_blade)" stroke="#ff5c78" stroke-width="1.5"/>
      <line x1="64" y1="206" x2="244" y2="62" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round"/>
      <!-- Dark-crimson rift sparks & spectral fragments -->
      <polygon points="150,118 153,134 168,138 153,142 150,158 147,142 132,138 147,134" fill="#ffffff"/>
      <circle cx="94" cy="144" r="2.6" fill="#8cf4ff"/>
      <circle cx="206" cy="132" r="2.6" fill="#b88cff"/>
      <circle cx="122" cy="192" r="2.4" fill="#ff3355"/>
      <circle cx="178" cy="84" r="2.4" fill="#ff3355"/>
      <circle cx="150" cy="88" r="2" fill="#d9feff"/>""",
    ),

    # =========================================================================
    # 45. RAMPAGE (Attack)
    # Escalating jagged crimson claw/axe slashes stacking larger and fiercer
    # with cracked ground and rising magma sparks.
    # =========================================================================
    "RAMPAGE": (
        """    <linearGradient id="a_rampage_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#170507"/>
      <stop offset="55%" stop-color="#3d0b0e"/>
      <stop offset="100%" stop-color="#140406"/>
    </linearGradient>
    <linearGradient id="a_rampage_slash1" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#a80a17"/>
      <stop offset="100%" stop-color="#ff4d38"/>
    </linearGradient>
    <linearGradient id="a_rampage_slash2" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#d9141e"/>
      <stop offset="60%" stop-color="#ff7a1c"/>
      <stop offset="100%" stop-color="#ffe078"/>
    </linearGradient>
    <linearGradient id="a_rampage_slash3" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ff2424"/>
      <stop offset="48%" stop-color="#ffaa24"/>
      <stop offset="85%" stop-color="#fff8bf"/>
      <stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_rampage_bg)"/>
      <!-- Cracked volcanic stone floor with glowing magma fissures -->
      <polygon points="24,186 276,180 276,224 24,224" fill="#211417"/>
      <polyline points="42,224 72,198 112,208 158,188 198,204 248,186" fill="none" stroke="#ff5e14" stroke-width="2.6"/>
      <polyline points="112,208 128,224 M 158,188 176,222 M 198,204 218,224" fill="none" stroke="#ffae24" stroke-width="1.8"/>
      <!-- Slash 1 (small fierce red slash on left) -->
      <path d="M 48 156 C 64 136 82 118 104 106 C 88 124 74 142 62 162 Z" fill="url(#a_rampage_slash1)"/>
      <path d="M 52 156 C 68 138 84 122 98 112" fill="none" stroke="#ff8570" stroke-width="1.4" stroke-linecap="round"/>
      <!-- Slash 2 (medium blazing red-orange slash in center) -->
      <path d="M 78 180 C 106 144 138 112 178 86 C 150 120 124 152 100 186 Z" fill="url(#a_rampage_slash2)"/>
      <path d="M 88 178 C 114 146 142 118 170 94" fill="none" stroke="#fff099" stroke-width="2" stroke-linecap="round"/>
      <!-- Slash 3 (MASSIVE jagged incandescent mega-cleave on right) -->
      <path d="M 118 206 C 154 156 196 108 256 60 C 228 108 192 158 154 210 Z" fill="#e61c1c"/>
      <path d="M 126 202 C 160 156 198 112 250 66 C 220 112 188 156 148 204 Z" fill="url(#a_rampage_slash3)"/>
      <path d="M 138 196 C 170 154 202 114 242 74" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>
      <!-- Jagged impact cross-sparks at base of escalating slashes -->
      <polygon points="146,184 152,196 164,198 152,202 146,214 140,202 128,198 140,196" fill="#fff29c"/>
      <!-- Shattered rock fragments & rising magma sparks -->
      <polygon points="94,194 106,188 102,200" fill="#382328" stroke="#ff7a24" stroke-width="0.9"/>
      <polygon points="212,174 226,166 222,182" fill="#382328" stroke="#ff7a24" stroke-width="0.9"/>
      <polygon points="184,186 194,178 192,192" fill="#2e1c21" stroke="#ffb838" stroke-width="0.9"/>
      <circle cx="88" cy="96" r="2.2" fill="#ff5438"/>
      <circle cx="144" cy="82" r="2.6" fill="#ffaa24"/>
      <circle cx="212" cy="70" r="2.8" fill="#ffffff"/>
      <circle cx="242" cy="126" r="2.4" fill="#ffe078"/>
      <circle cx="62" cy="184" r="2" fill="#ff3824"/>
      <circle cx="236" cy="162" r="2.2" fill="#ff7a1c"/>""",
    ),

    # =========================================================================
    # 46. SHOCKWAVE (Skill)
    # Massive iron warhammer slamming the stone floor, sending concentric
    # glowing amber-purple seismic shockwaves outward.
    # =========================================================================
    "SHOCKWAVE": (
        """    <radialGradient id="a_shockwave_bg" cx="50%" cy="68%" r="70%">
      <stop offset="0%" stop-color="#451c54"/>
      <stop offset="52%" stop-color="#1e0d2b"/>
      <stop offset="100%" stop-color="#0b0512"/>
    </radialGradient>
    <linearGradient id="a_shockwave_hammer" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#bfc9d9"/>
      <stop offset="50%" stop-color="#5c6578"/>
      <stop offset="100%" stop-color="#1e222b"/>
    </linearGradient>
    <radialGradient id="a_shockwave_impact" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="35%" stop-color="#ffd966"/>
      <stop offset="72%" stop-color="#b84dff" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#4a1470" stop-opacity="0"/>
    </radialGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_shockwave_bg)"/>
      <!-- Dungeon stone floor horizon -->
      <polygon points="24,158 276,158 276,224 24,224" fill="#181224"/>
      <!-- Downward kinetic slam speed lines -->
      <g stroke="#d49eff" stroke-opacity="0.45" stroke-width="2" stroke-linecap="round">
        <line x1="116" y1="54" x2="116" y2="116"/>
        <line x1="184" y1="54" x2="184" y2="116"/>
        <line x1="100" y1="64" x2="100" y2="108"/>
        <line x1="200" y1="64" x2="200" y2="108"/>
      </g>
      <!-- Concentric glowing amber-purple seismic shockwaves -->
      <ellipse cx="150" cy="176" rx="116" ry="34" fill="none" stroke="#a63dff" stroke-width="4.5" stroke-opacity="0.72"/>
      <ellipse cx="150" cy="176" rx="116" ry="34" fill="none" stroke="#e2b8ff" stroke-width="1.4" stroke-opacity="0.8"/>
      <ellipse cx="150" cy="176" rx="82" ry="24" fill="none" stroke="#ff9424" stroke-width="4" stroke-opacity="0.85"/>
      <ellipse cx="150" cy="176" rx="48" ry="15" fill="none" stroke="#fff085" stroke-width="3.2"/>
      <!-- Impact crater glow & radial stone cracks -->
      <ellipse cx="150" cy="174" rx="56" ry="22" fill="url(#a_shockwave_impact)"/>
      <g stroke="#ffd966" stroke-width="1.6" stroke-opacity="0.75">
        <line x1="150" y1="176" x2="96" y2="196"/>
        <line x1="150" y1="176" x2="204" y2="196"/>
        <line x1="150" y1="176" x2="124" y2="216"/>
        <line x1="150" y1="176" x2="176" y2="216"/>
      </g>
      <!-- Massive iron warhammer shaft & colossal studded head slamming down -->
      <rect x="144" y="52" width="12" height="70" fill="#4f3b32" stroke="#181214" stroke-width="1.8"/>
      <polygon points="110,114 190,114 196,136 188,168 112,168 104,136" fill="url(#a_shockwave_hammer)" stroke="#171921" stroke-width="2.4"/>
      <!-- Hammer iron bands & studs -->
      <rect x="136" y="114" width="28" height="54" fill="#3a4152" stroke="#171921" stroke-width="1.6"/>
      <circle cx="122" cy="128" r="3" fill="#e0e8f5"/>
      <circle cx="178" cy="128" r="3" fill="#e0e8f5"/>
      <circle cx="122" cy="154" r="3" fill="#e0e8f5"/>
      <circle cx="178" cy="154" r="3" fill="#e0e8f5"/>
      <line x1="112" y1="166" x2="188" y2="166" stroke="#fff3a8" stroke-width="2.4"/>
      <!-- Shattered stone slabs launched airborne by shockwave -->
      <polygon points="56,158 76,144 82,162 62,170" fill="#3a334a" stroke="#c478ff" stroke-width="1.2"/>
      <polygon points="244,158 224,144 218,162 238,170" fill="#3a334a" stroke="#c478ff" stroke-width="1.2"/>
      <polygon points="78,128 92,120 94,132" fill="#4a405c" stroke="#ffbe47" stroke-width="1"/>
      <polygon points="222,128 208,120 206,132" fill="#4a405c" stroke="#ffbe47" stroke-width="1"/>
      <circle cx="72" cy="112" r="2.4" fill="#ffd966"/>
      <circle cx="228" cy="112" r="2.4" fill="#ffd966"/>
      <circle cx="96" cy="148" r="2.2" fill="#d98cff"/>
      <circle cx="204" cy="148" r="2.2" fill="#d98cff"/>""",
    ),

    # =========================================================================
    # 47. METALLICIZE (Power - oval medallion!)
    # Liquid molten chrome/steel plating flowing over an armored torso and
    # hardening into gleaming silver-iron facets.
    # =========================================================================
    "METALLICIZE": (
        """    <radialGradient id="a_metallicize_bg" cx="50%" cy="46%" r="64%">
      <stop offset="0%" stop-color="#2e3f54"/>
      <stop offset="56%" stop-color="#16202e"/>
      <stop offset="100%" stop-color="#090e14"/>
    </radialGradient>
    <linearGradient id="a_metallicize_liquid" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="35%" stop-color="#c4d6e8"/>
      <stop offset="70%" stop-color="#697d94"/>
      <stop offset="100%" stop-color="#283442"/>
    </linearGradient>
    <linearGradient id="a_metallicize_facet_hi" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f7fbff"/>
      <stop offset="55%" stop-color="#a8bbd1"/>
      <stop offset="100%" stop-color="#53657a"/>
    </linearGradient>
    <linearGradient id="a_metallicize_facet_lo" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7c90a8"/>
      <stop offset="100%" stop-color="#263140"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_metallicize_bg)"/>
      <!-- Subtle cool chrome backlight -->
      <ellipse cx="150" cy="136" rx="76" ry="62" fill="#a8d0f5" fill-opacity="0.16"/>
      <!-- Armored torso base silhouette -->
      <path d="M 96 198 L 90 132 Q 100 108 132 104 L 136 86 Q 150 80 164 86 L 168 104 Q 200 108 210 132 L 204 198 Z" fill="#232c38" stroke="#10151c" stroke-width="2"/>
      <!-- Left side: flowing liquid molten chrome cascading over shoulder & chest -->
      <path d="M 134 86 C 122 94 114 106 96 116 C 84 126 88 152 96 168 C 102 152 106 166 112 184 C 118 164 126 172 134 192 C 142 174 146 154 148 114 Z" fill="url(#a_metallicize_liquid)" stroke="#ffffff" stroke-opacity="0.65" stroke-width="1.4"/>
      <path d="M 102 124 C 110 116 122 114 132 122 C 124 134 114 144 106 154 Z" fill="#ffffff" fill-opacity="0.5"/>
      <!-- Dripping liquid chrome tendrils -->
      <path d="M 94 166 C 94 180 90 186 94 190 C 98 186 94 180 94 166 Z" fill="#dce8f5"/>
      <path d="M 114 180 C 114 194 110 200 114 204 C 118 200 114 194 114 180 Z" fill="#e8f2fc"/>
      <!-- Right side: hardened razor-sharp angular silver-iron armor facets -->
      <polygon points="150,104 176,106 166,138 148,136" fill="url(#a_metallicize_facet_hi)" stroke="#eef6ff" stroke-width="1.2"/>
      <polygon points="176,106 208,124 194,148 166,138" fill="url(#a_metallicize_facet_lo)" stroke="#c7d8eb" stroke-width="1.2"/>
      <polygon points="148,136 166,138 186,166 150,174" fill="url(#a_metallicize_facet_hi)" stroke="#ffffff" stroke-width="1.2"/>
      <polygon points="166,138 194,148 204,186 186,166" fill="url(#a_metallicize_facet_lo)" stroke="#f5b85c" stroke-opacity="0.7" stroke-width="1.3"/>
      <polygon points="150,174 186,166 196,198 148,200" fill="#3a495c" stroke="#9db2c9" stroke-width="1.1"/>
      <!-- Hardened angular chin/neck collar -->
      <polygon points="136,88 150,82 164,88 158,108 142,108" fill="url(#a_metallicize_facet_hi)" stroke="#ffffff" stroke-opacity="0.7" stroke-width="1.1"/>
      <!-- Crisp specular star-glints on hardened chrome facets -->
      <polygon points="166,126 169,135 178,138 169,141 166,150 163,141 154,138 163,135" fill="#ffffff"/>
      <polygon points="194,112 196,118 202,120 196,122 194,128 192,122 186,120 192,118" fill="#ffffff"/>
      <polygon points="122,102 124,108 130,110 124,112 122,118 120,112 114,110 120,108" fill="#e8f6ff"/>
      <circle cx="186" cy="166" r="2.6" fill="#ffe6b0"/>""",
    ),

    # =========================================================================
    # 48. BURNING_PACT (Skill)
    # Ancient parchment scroll/card burning in bright demonic fire while golden
    # runes and two fresh luminous card silhouettes rise from the flames.
    # =========================================================================
    "BURNING_PACT": (
        """    <radialGradient id="a_burning_pact_bg" cx="50%" cy="62%" r="68%">
      <stop offset="0%" stop-color="#57150a"/>
      <stop offset="52%" stop-color="#260809"/>
      <stop offset="100%" stop-color="#0d0305"/>
    </radialGradient>
    <linearGradient id="a_burning_pact_scroll" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f0dcb0"/>
      <stop offset="58%" stop-color="#b88e52"/>
      <stop offset="100%" stop-color="#3b1d12"/>
    </linearGradient>
    <linearGradient id="a_burning_pact_fire" x1="0%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#d91a0c"/>
      <stop offset="48%" stop-color="#ff7a14"/>
      <stop offset="85%" stop-color="#ffe678"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.2"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_burning_pact_bg)"/>
      <!-- Rising warm golden radiance beams -->
      <polygon points="124,180 76,62 118,62 146,160" fill="#ffd966" fill-opacity="0.16"/>
      <polygon points="176,180 224,62 182,62 154,160" fill="#ffd966" fill-opacity="0.16"/>
      <!-- Two fresh luminous card silhouettes rising gracefully from flames -->
      <g transform="rotate(-14 86 102)">
        <rect x="68" y="76" width="36" height="52" rx="4" fill="#3b1e0c" fill-opacity="0.72" stroke="#fff0a6" stroke-width="2"/>
        <rect x="74" y="83" width="24" height="20" rx="2" fill="#ffd257" fill-opacity="0.58"/>
        <line x1="75" y1="112" x2="97" y2="112" stroke="#fff6cc" stroke-width="1.6"/>
        <line x1="78" y1="119" x2="94" y2="119" stroke="#ffe184" stroke-width="1.3"/>
      </g>
      <g transform="rotate(14 214 102)">
        <rect x="196" y="76" width="36" height="52" rx="4" fill="#3b1e0c" fill-opacity="0.72" stroke="#fff0a6" stroke-width="2"/>
        <rect x="202" y="83" width="24" height="20" rx="2" fill="#ffd257" fill-opacity="0.58"/>
        <line x1="203" y1="112" x2="225" y2="112" stroke="#fff6cc" stroke-width="1.6"/>
        <line x1="206" y1="119" x2="222" y2="119" stroke="#ffe184" stroke-width="1.3"/>
      </g>
      <!-- Outer roaring demonic flame bed -->
      <path d="M 94 218 C 82 182 106 154 114 126 C 122 148 134 118 150 96 C 166 122 178 148 186 126 C 196 154 218 182 206 218 Z" fill="url(#a_burning_pact_fire)"/>
      <!-- Burning ancient parchment card/scroll in center -->
      <path d="M 118 144 L 178 138 L 184 196 L 166 192 L 154 204 L 136 196 L 122 204 Z" fill="url(#a_burning_pact_scroll)" stroke="#240b06" stroke-width="1.8"/>
      <!-- Charred ember edge & pact seal on parchment -->
      <path d="M 122 204 L 136 196 L 154 204 L 166 192 L 184 196" fill="none" stroke="#ff5e14" stroke-width="3"/>
      <circle cx="150" cy="166" r="10" fill="#a8141c" stroke="#ffd257" stroke-width="1.4"/>
      <line x1="132" y1="150" x2="168" y2="148" stroke="#664024" stroke-width="1.4"/>
      <line x1="134" y1="184" x2="164" y2="182" stroke="#664024" stroke-width="1.4"/>
      <!-- Foreground licking incandescent flame tongues -->
      <path d="M 112 218 C 110 192 128 184 134 168 C 138 184 146 174 150 156 C 156 174 164 184 168 168 C 174 184 190 192 188 218 Z" fill="#ffe678" fill-opacity="0.72"/>
      <!-- Floating glowing golden eldritch pact runes -->
      <g stroke="#fff2a6" stroke-width="1.8" fill="none" stroke-linecap="round">
        <path d="M 145 72 L 150 62 L 155 72 M 146 69 L 154 69"/>
        <path d="M 134 106 L 140 100 L 134 94"/>
        <path d="M 166 106 L 160 100 L 166 94"/>
      </g>
      <circle cx="120" cy="112" r="2.2" fill="#ffe680"/>
      <circle cx="180" cy="112" r="2.2" fill="#ffe680"/>
      <circle cx="150" cy="84" r="2.6" fill="#ffffff"/>
      <circle cx="104" cy="154" r="2" fill="#ff7a1c"/>
      <circle cx="196" cy="154" r="2" fill="#ff7a1c"/>""",
    ),

    # =========================================================================
    # 49. PUMMEL (Attack)
    # Flurry of four rapid overlapping iron-gauntlet fist impacts bursting in
    # staggered crimson-gold shock stars.
    # =========================================================================
    "PUMMEL": (
        """    <radialGradient id="a_pummel_bg" cx="52%" cy="52%" r="68%">
      <stop offset="0%" stop-color="#4d1014"/>
      <stop offset="52%" stop-color="#21070b"/>
      <stop offset="100%" stop-color="#0d0305"/>
    </radialGradient>
    <linearGradient id="a_pummel_steel" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#d2dce8"/>
      <stop offset="48%" stop-color="#707a8c"/>
      <stop offset="100%" stop-color="#242933"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_pummel_bg)"/>
      <!-- Kinetic flurry motion arcs connecting the 4 strikes -->
      <path d="M 62 84 Q 134 62 194 98" fill="none" stroke="#ff7a24" stroke-opacity="0.45" stroke-width="3" stroke-dasharray="10 6"/>
      <path d="M 88 170 Q 134 194 188 156" fill="none" stroke="#ff3824" stroke-opacity="0.5" stroke-width="3.5" stroke-dasharray="12 6"/>
      <!-- IMPACT 1 (Upper-left recessed fist & shock star) -->
      <polygon points="84,66 90,88 112,82 96,98 114,112 90,106 84,126 78,106 56,112 72,98 58,82 78,88" fill="#e62b1e" fill-opacity="0.85"/>
      <polygon points="84,78 88,92 102,90 92,98 100,108 86,102 84,114 80,102 68,108 76,98 66,90 80,92" fill="#ffe078"/>
      <g transform="translate(82 96) rotate(-18) scale(0.76)">
        <rect x="-20" y="-14" width="38" height="28" rx="6" fill="url(#a_pummel_steel)" stroke="#171921" stroke-width="2.2"/>
        <line x1="-10" y1="-14" x2="-10" y2="14" stroke="#1b1f29" stroke-width="2"/>
        <line x1="0" y1="-14" x2="0" y2="14" stroke="#1b1f29" stroke-width="2"/>
        <line x1="10" y1="-14" x2="10" y2="14" stroke="#1b1f29" stroke-width="2"/>
      </g>
      <!-- IMPACT 2 (Lower-left slamming gauntlet) -->
      <polygon points="94,132 102,156 128,150 108,168 126,188 100,178 92,202 84,178 60,186 76,166 58,150 84,156" fill="#d9211c" fill-opacity="0.88"/>
      <polygon points="94,146 98,160 114,158 102,168 112,180 96,174 92,188 88,174 74,178 84,168 74,158 88,160" fill="#ffd257"/>
      <g transform="translate(94 166) rotate(14) scale(0.88)">
        <rect x="-22" y="-15" width="42" height="30" rx="6" fill="url(#a_pummel_steel)" stroke="#171921" stroke-width="2.2"/>
        <line x1="-11" y1="-15" x2="-11" y2="15" stroke="#1b1f29" stroke-width="2"/>
        <line x1="0" y1="-15" x2="0" y2="15" stroke="#1b1f29" stroke-width="2"/>
        <line x1="11" y1="-15" x2="11" y2="15" stroke="#1b1f29" stroke-width="2"/>
        <rect x="-18" y="6" width="34" height="8" rx="3" fill="#464d5c" stroke="#171921" stroke-width="1.6"/>
      </g>
      <!-- IMPACT 3 (Upper-right thrusting gauntlet) -->
      <polygon points="204,70 212,96 240,88 218,108 240,128 212,118 204,146 196,118 168,128 190,108 170,88 196,96" fill="#e62b1c" fill-opacity="0.9"/>
      <polygon points="204,84 210,100 226,96 214,108 226,120 210,114 204,132 198,114 182,120 194,108 182,96 198,100" fill="#ffe680"/>
      <g transform="translate(202 108) rotate(16) scale(0.92)">
        <rect x="-22" y="-15" width="42" height="30" rx="6" fill="url(#a_pummel_steel)" stroke="#171921" stroke-width="2.2"/>
        <line x1="-11" y1="-15" x2="-11" y2="15" stroke="#1b1f29" stroke-width="2"/>
        <line x1="0" y1="-15" x2="0" y2="15" stroke="#1b1f29" stroke-width="2"/>
        <line x1="11" y1="-15" x2="11" y2="15" stroke="#1b1f29" stroke-width="2"/>
      </g>
      <!-- IMPACT 4 (Center-right HERO foreground massive spiked iron fist!) -->
      <polygon points="166,102 178,136 218,122 188,150 222,178 180,166 168,208 156,166 116,180 146,152 114,124 154,136" fill="#ff291c"/>
      <polygon points="166,116 174,140 202,132 182,152 204,170 176,162 166,192 158,162 132,172 152,152 130,134 158,140" fill="#fff085"/>
      <g transform="translate(166 154) rotate(-8) scale(1.16)">
        <!-- Spiked steel knuckles -->
        <polygon points="-16,-15 -11,-23 -6,-15" fill="#f0f6ff" stroke="#171921" stroke-width="1.2"/>
        <polygon points="-5,-15 0,-24 5,-15" fill="#f0f6ff" stroke="#171921" stroke-width="1.2"/>
        <polygon points="6,-15 11,-23 16,-15" fill="#f0f6ff" stroke="#171921" stroke-width="1.2"/>
        <rect x="-24" y="-16" width="48" height="32" rx="7" fill="url(#a_pummel_steel)" stroke="#14161f" stroke-width="2.2"/>
        <line x1="-12" y1="-16" x2="-12" y2="16" stroke="#181c26" stroke-width="2"/>
        <line x1="0" y1="-16" x2="0" y2="16" stroke="#181c26" stroke-width="2"/>
        <line x1="12" y1="-16" x2="12" y2="16" stroke="#181c26" stroke-width="2"/>
        <rect x="-20" y="6" width="38" height="9" rx="3" fill="#4f5869" stroke="#14161f" stroke-width="1.6"/>
        <line x1="-18" y1="-10" x2="18" y2="-10" stroke="#ffffff" stroke-opacity="0.7" stroke-width="1.8"/>
      </g>
      <!-- Flying impact sparks -->
      <circle cx="144" cy="96" r="2.6" fill="#ffffff"/>
      <circle cx="236" cy="158" r="2.4" fill="#ffe078"/>
      <circle cx="122" cy="204" r="2.2" fill="#ff7a24"/>""",
    ),

    # =========================================================================
    # 50. FLAME_BARRIER (Skill)
    # Blazing semicircular wall of roaring orange-gold flames curving
    # defensively around an iron shield core.
    # =========================================================================
    "FLAME_BARRIER": (
        """    <radialGradient id="a_flame_barrier_bg" cx="50%" cy="56%" r="68%">
      <stop offset="0%" stop-color="#57150a"/>
      <stop offset="52%" stop-color="#240708"/>
      <stop offset="100%" stop-color="#0d0304"/>
    </radialGradient>
    <radialGradient id="a_flame_barrier_glow" cx="50%" cy="55%" r="55%">
      <stop offset="0%" stop-color="#fff4ad" stop-opacity="0.65"/>
      <stop offset="48%" stop-color="#ff7a14" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#a81208" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_flame_barrier_shield" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#b8c2d1"/>
      <stop offset="48%" stop-color="#555e6e"/>
      <stop offset="100%" stop-color="#1d212b"/>
    </linearGradient>
    <linearGradient id="a_flame_barrier_wall" x1="0%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#c9180c"/>
      <stop offset="45%" stop-color="#ff6b14"/>
      <stop offset="82%" stop-color="#ffcf38"/>
      <stop offset="100%" stop-color="#fff9c4"/>
    </linearGradient>""",
        """      <rect x="24" y="50" width="252" height="174" fill="url(#a_flame_barrier_bg)"/>
      <!-- Blazing semicircle heat bloom -->
      <ellipse cx="150" cy="144" rx="108" ry="82" fill="url(#a_flame_barrier_glow)"/>
      <!-- Outer roaring semicircular crimson-orange flame wall -->
      <path d="M 46 210 C 38 158 54 114 78 90 C 80 108 92 98 106 72 C 114 90 132 76 150 58 C 168 76 186 90 194 72 C 208 98 220 108 222 90 C 246 114 262 158 254 210 C 234 198 222 162 210 134 C 194 108 174 96 150 96 C 126 96 106 108 90 134 C 78 162 66 198 46 210 Z" fill="url(#a_flame_barrier_wall)"/>
      <!-- Mid bright golden-orange defensive fire arch -->
      <path d="M 64 206 C 60 156 80 112 114 92 C 128 84 138 78 150 72 C 162 78 172 84 186 92 C 220 112 240 156 236 206 C 220 190 212 156 198 132 C 184 112 168 104 150 104 C 132 104 116 112 102 132 C 88 156 80 190 64 206 Z" fill="#ffae24" fill-opacity="0.88"/>
      <!-- Inner incandescent white-gold heat barrier ring -->
      <path d="M 80 202 C 78 144 106 102 150 102 C 194 102 222 144 220 202" fill="none" stroke="#fff7b8" stroke-width="4.2" stroke-linecap="round"/>
      <path d="M 88 202 C 88 150 112 112 150 112 C 188 112 212 150 212 202" fill="none" stroke="#ffffff" stroke-opacity="0.65" stroke-width="1.6"/>
      <!-- Centered forged iron shield core -->
      <path d="M 118 124 L 150 114 L 182 124 L 178 174 L 150 200 L 122 174 Z" fill="url(#a_flame_barrier_shield)" stroke="#ffae38" stroke-width="2.4"/>
      <path d="M 126 130 L 150 122 L 174 130 L 170 168 L 150 190 L 130 168 Z" fill="#262a36" stroke="#7d8799" stroke-width="1.2"/>
      <!-- Shield iron rivets -->
      <circle cx="126" cy="130" r="2" fill="#ffe699"/>
      <circle cx="174" cy="130" r="2" fill="#ffe699"/>
      <circle cx="130" cy="168" r="2" fill="#ffe699"/>
      <circle cx="170" cy="168" r="2" fill="#ffe699"/>
      <!-- Glowing embossed furnace flame crest on shield core -->
      <path d="M 150 132 C 162 146 164 162 150 176 C 136 162 138 146 150 132 Z" fill="#ff6b14"/>
      <path d="M 150 142 C 156 150 157 160 150 170 C 143 160 144 150 150 142 Z" fill="#fff29c"/>
      <!-- Radiant repelling ember sparks flying outward -->
      <circle cx="52" cy="96" r="2.6" fill="#ffe680"/>
      <circle cx="248" cy="96" r="2.6" fill="#ffe680"/>
      <circle cx="88" cy="68" r="2.2" fill="#ff9e24"/>
      <circle cx="212" cy="68" r="2.2" fill="#ff9e24"/>
      <circle cx="38" cy="152" r="2.2" fill="#ff5414"/>
      <circle cx="262" cy="152" r="2.2" fill="#ff5414"/>
      <circle cx="150" cy="54" r="2.6" fill="#ffffff"/>""",
    ),
}
