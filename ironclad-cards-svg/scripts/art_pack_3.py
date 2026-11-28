#!/usr/bin/env python3
"""Bespoke dark-fantasy Slay the Spire SVG artwork for Ironclad cards 51-75.

Covers late Uncommons (51-59) and all 16 iconic Rare Ironclad cards (60-75).
Canvas viewport: x=24..276, y=50..224 (width=252, height=174), center=(150, 137).
Power cards clip to an oval medallion (cx=150, cy=136, rx=104, ry=84).
"""

from __future__ import annotations

ART_PACK: dict[str, tuple[str, str]] = {
    # ------------------------------------------------------------------
    # 51. BLOOD FOR BLOOD — Attack (Uncommon)
    # Twin crossed crimson sacrificial blades dripping glowing blood
    # into a cracked stone altar with dark red aura.
    # ------------------------------------------------------------------
    "BLOOD_FOR_BLOOD": (
        """    <radialGradient id="a_blood_for_blood_bg" cx="50%" cy="46%" r="65%">
      <stop offset="0%" stop-color="#5c0d18"/>
      <stop offset="52%" stop-color="#29060c"/>
      <stop offset="100%" stop-color="#0d0305"/>
    </radialGradient>
    <radialGradient id="a_blood_for_blood_aura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ff3b4a" stop-opacity="0.55"/>
      <stop offset="55%" stop-color="#a80f22" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#30040a" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_blood_for_blood_blade" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffd0d4"/>
      <stop offset="30%" stop-color="#b83240"/>
      <stop offset="72%" stop-color="#5e0e18"/>
      <stop offset="100%" stop-color="#2a060b"/>
    </linearGradient>
    <linearGradient id="a_blood_for_blood_altar" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#4e4044"/>
      <stop offset="45%" stop-color="#2b2124"/>
      <stop offset="100%" stop-color="#130d0f"/>
    </linearGradient>
    <linearGradient id="a_blood_for_blood_drop" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ff9ca3"/>
      <stop offset="45%" stop-color="#ff1f35"/>
      <stop offset="100%" stop-color="#870614"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_blood_for_blood_bg)"/>
    <!-- Dark Ritual Aura -->
    <circle cx="150" cy="126" r="76" fill="url(#a_blood_for_blood_aura)"/>
    <circle cx="150" cy="126" r="56" fill="none" stroke="#c92234" stroke-opacity="0.32" stroke-width="1.5" stroke-dasharray="6 4"/>
    <circle cx="150" cy="126" r="44" fill="none" stroke="#ff5260" stroke-opacity="0.24" stroke-width="1"/>
    <!-- Cracked Stone Altar -->
    <polygon points="44,186 256,186 270,224 30,224" fill="url(#a_blood_for_blood_altar)" stroke="#140b0d" stroke-width="1.5"/>
    <polygon points="62,174 238,174 252,188 48,188" fill="#3d3135" stroke="#180d10" stroke-width="1.4"/>
    <ellipse cx="150" cy="181" rx="52" ry="6.5" fill="#7d0917" stroke="#ff3848" stroke-opacity="0.55" stroke-width="1"/>
    <ellipse cx="150" cy="181" rx="32" ry="3.6" fill="#ff2438" opacity="0.85"/>
    <!-- Glowing Altar Fissures -->
    <path d="M 116 184 L 106 196 L 114 209 L 102 222" fill="none" stroke="#ff3b4a" stroke-width="1.8" stroke-linecap="round"/>
    <path d="M 150 185 L 146 199 L 156 211 L 151 224" fill="none" stroke="#ff6670" stroke-width="2" stroke-linecap="round"/>
    <path d="M 184 184 L 194 198 L 186 210 L 198 222" fill="none" stroke="#ff3b4a" stroke-width="1.8" stroke-linecap="round"/>
    <!-- Left Sacrificial Blade (Slashing Top-Left to Bottom-Right) -->
    <g>
      <path d="M 74 68 L 106 96 L 188 164 L 196 173 L 181 169 L 97 107 L 78 82 Z" fill="url(#a_blood_for_blood_blade)" stroke="#1c0508" stroke-width="1.5"/>
      <path d="M 84 78 L 186 165" fill="none" stroke="#ffd8db" stroke-width="1.3" opacity="0.8"/>
      <path d="M 122 109 L 175 154" fill="none" stroke="#ff263a" stroke-width="2.4" opacity="0.85"/>
      <!-- Crossguard & Hilt -->
      <path d="M 88 106 L 112 78 L 118 83 L 94 111 Z" fill="#4f3b3e" stroke="#180a0c" stroke-width="1.2"/>
      <path d="M 76 74 L 97 91 L 91 98 L 70 81 Z" fill="#2e181b" stroke="#140709" stroke-width="1.1"/>
      <circle cx="72" cy="76" r="5" fill="#b31b2b" stroke="#ffd0d4" stroke-width="1"/>
    </g>
    <!-- Right Sacrificial Blade (Slashing Top-Right to Bottom-Left) -->
    <g>
      <path d="M 226 68 L 194 96 L 112 164 L 104 173 L 119 169 L 203 107 L 222 82 Z" fill="url(#a_blood_for_blood_blade)" stroke="#1c0508" stroke-width="1.5"/>
      <path d="M 216 78 L 114 165" fill="none" stroke="#ffd8db" stroke-width="1.3" opacity="0.8"/>
      <path d="M 178 109 L 125 154" fill="none" stroke="#ff263a" stroke-width="2.4" opacity="0.85"/>
      <!-- Crossguard & Hilt -->
      <path d="M 212 106 L 188 78 L 182 83 L 206 111 Z" fill="#4f3b3e" stroke="#180a0c" stroke-width="1.2"/>
      <path d="M 224 74 L 203 91 L 209 98 L 230 81 Z" fill="#2e181b" stroke="#140709" stroke-width="1.1"/>
      <circle cx="228" cy="76" r="5" fill="#b31b2b" stroke="#ffd0d4" stroke-width="1"/>
    </g>
    <!-- Intersection Glow & Dripping Blood -->
    <circle cx="150" cy="133" r="10" fill="#ff3345" opacity="0.35"/>
    <path d="M 150 137 C 145 147 145 154 150 156 C 155 154 155 147 150 137 Z" fill="url(#a_blood_for_blood_drop)"/>
    <path d="M 150 160 C 146 168 146 174 150 176 C 154 174 154 168 150 160 Z" fill="url(#a_blood_for_blood_drop)"/>
    <path d="M 124 156 C 121 163 121 168 124 170 C 127 168 127 163 124 156 Z" fill="url(#a_blood_for_blood_drop)"/>
    <path d="M 176 156 C 173 163 173 168 176 170 C 179 168 179 163 176 156 Z" fill="url(#a_blood_for_blood_drop)"/>
    <!-- Rising Blood Motes -->
    <circle cx="110" cy="144" r="2.2" fill="#ff5c6c" opacity="0.8"/>
    <circle cx="192" cy="142" r="2" fill="#ff5c6c" opacity="0.8"/>
    <circle cx="150" cy="94" r="2.5" fill="#ff8a93" opacity="0.85"/>
    <circle cx="132" cy="84" r="1.6" fill="#ff4050" opacity="0.7"/>
    <circle cx="170" cy="86" r="1.6" fill="#ff4050" opacity="0.7"/>""",
    ),

    # ------------------------------------------------------------------
    # 52. INTIMIDATE — Skill (Uncommon)
    # Looming colossal horned Ironclad shadow towering menacingly with
    # piercing glowing amber eyes and radiating dread waves.
    # ------------------------------------------------------------------
    "INTIMIDATE": (
        """    <radialGradient id="a_intimidate_bg" cx="50%" cy="42%" r="68%">
      <stop offset="0%" stop-color="#4d1320"/>
      <stop offset="55%" stop-color="#1d0710"/>
      <stop offset="100%" stop-color="#070206"/>
    </radialGradient>
    <linearGradient id="a_intimidate_shadow" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#1c0d14"/>
      <stop offset="55%" stop-color="#0d0509"/>
      <stop offset="100%" stop-color="#040103"/>
    </linearGradient>
    <radialGradient id="a_intimidate_eye" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="35%" stop-color="#ffe066"/>
      <stop offset="75%" stop-color="#ff7b00"/>
      <stop offset="100%" stop-color="#9e1900" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_intimidate_rim" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ff6a33"/>
      <stop offset="50%" stop-color="#b51c2e"/>
      <stop offset="100%" stop-color="#360610"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_intimidate_bg)"/>
    <!-- Radiating Dread Waves -->
    <ellipse cx="150" cy="116" rx="112" ry="86" fill="none" stroke="#c72238" stroke-opacity="0.22" stroke-width="3"/>
    <ellipse cx="150" cy="116" rx="92" ry="70" fill="none" stroke="#e8353b" stroke-opacity="0.30" stroke-width="2.5"/>
    <ellipse cx="150" cy="116" rx="72" ry="54" fill="none" stroke="#ff6633" stroke-opacity="0.38" stroke-width="2"/>
    <path d="M 40 72 Q 70 112 42 158" fill="none" stroke="#ff453a" stroke-opacity="0.32" stroke-width="2.2"/>
    <path d="M 260 72 Q 230 112 258 158" fill="none" stroke="#ff453a" stroke-opacity="0.32" stroke-width="2.2"/>
    <!-- Towering Shoulders & Spiked Pauldrons -->
    <path d="M 38 224 L 54 156 L 84 134 L 114 142 L 186 142 L 216 134 L 246 156 L 262 224 Z" fill="url(#a_intimidate_shadow)" stroke="url(#a_intimidate_rim)" stroke-width="2"/>
    <polygon points="56,154 44,126 78,138" fill="#14070c" stroke="#c92e36" stroke-width="1.3"/>
    <polygon points="244,154 256,126 222,138" fill="#14070c" stroke="#c92e36" stroke-width="1.3"/>
    <path d="M 78 164 L 110 178 L 114 224" fill="none" stroke="#781824" stroke-width="1.6" opacity="0.65"/>
    <path d="M 222 164 L 190 178 L 186 224" fill="none" stroke="#781824" stroke-width="1.6" opacity="0.65"/>
    <!-- Colossal Horned Ironclad Helm -->
    <path d="M 116 106 C 98 92 84 74 88 58 C 96 70 108 80 124 88 Z" fill="#12060b" stroke="#ff5e3a" stroke-width="1.5"/>
    <path d="M 184 106 C 202 92 216 74 212 58 C 204 70 192 80 176 88 Z" fill="#12060b" stroke="#ff5e3a" stroke-width="1.5"/>
    <path d="M 116 94 Q 150 76 184 94 L 190 144 L 150 174 L 110 144 Z" fill="#0d0408" stroke="url(#a_intimidate_rim)" stroke-width="1.8"/>
    <!-- Menacing Brow & Visor Slit -->
    <path d="M 118 112 L 150 124 L 182 112 L 176 122 L 150 132 L 124 122 Z" fill="#2a0910"/>
    <!-- Piercing Glowing Amber Eyes -->
    <circle cx="134" cy="121" r="14" fill="url(#a_intimidate_eye)" opacity="0.8"/>
    <circle cx="166" cy="121" r="14" fill="url(#a_intimidate_eye)" opacity="0.8"/>
    <polygon points="124,117 143,123 136,126 126,122" fill="#fff9cc"/>
    <polygon points="176,117 157,123 164,126 174,122" fill="#fff9cc"/>
    <!-- Fiery Eye Trails -->
    <path d="M 124 118 Q 104 112 92 102" fill="none" stroke="#ffae2b" stroke-width="2" stroke-linecap="round" opacity="0.75"/>
    <path d="M 176 118 Q 196 112 208 102" fill="none" stroke="#ffae2b" stroke-width="2" stroke-linecap="round" opacity="0.75"/>
    <!-- Grim Jaw Grille -->
    <path d="M 130 144 L 150 154 L 170 144" fill="none" stroke="#8a1d28" stroke-width="2"/>
    <line x1="138" y1="149" x2="138" y2="162" stroke="#69141d" stroke-width="1.8"/>
    <line x1="150" y1="153" x2="150" y2="168" stroke="#8a1d28" stroke-width="2"/>
    <line x1="162" y1="149" x2="162" y2="162" stroke="#69141d" stroke-width="1.8"/>
    <!-- Cowering Dread Wisps -->
    <path d="M 52 204 Q 76 190 96 202" fill="none" stroke="#ff4d3b" stroke-opacity="0.45" stroke-width="1.5"/>
    <path d="M 248 204 Q 224 190 204 202" fill="none" stroke="#ff4d3b" stroke-opacity="0.45" stroke-width="1.5"/>""",
    ),

    # ------------------------------------------------------------------
    # 53. HEMOKINESIS — Attack (Uncommon)
    # Swirling telekinetic lance of bright liquid crimson blood
    # surging violently across a shadowed cavern.
    # ------------------------------------------------------------------
    "HEMOKINESIS": (
        """    <radialGradient id="a_hemokinesis_bg" cx="55%" cy="48%" r="68%">
      <stop offset="0%" stop-color="#450a18"/>
      <stop offset="55%" stop-color="#1a0610"/>
      <stop offset="100%" stop-color="#08030a"/>
    </radialGradient>
    <linearGradient id="a_hemokinesis_lance" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#6e0512"/>
      <stop offset="35%" stop-color="#d91128"/>
      <stop offset="75%" stop-color="#ff384c"/>
      <stop offset="100%" stop-color="#ffd4d8"/>
    </linearGradient>
    <linearGradient id="a_hemokinesis_ribbon" x1="0%" y1="50%" x2="100%" y2="50%">
      <stop offset="0%" stop-color="#8c0818" stop-opacity="0.3"/>
      <stop offset="55%" stop-color="#ff243d" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#ffadb5" stop-opacity="0.9"/>
    </linearGradient>
    <radialGradient id="a_hemokinesis_tip" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="35%" stop-color="#ff4d60"/>
      <stop offset="100%" stop-color="#a8071a" stop-opacity="0"/>
    </radialGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_hemokinesis_bg)"/>
    <!-- Shadowed Cavern Stalactites & Stalagmites -->
    <polygon points="24,50 64,50 48,88 34,70" fill="#0d060f"/>
    <polygon points="84,50 124,50 106,76" fill="#120714"/>
    <polygon points="186,50 232,50 212,84 198,66" fill="#0d060f"/>
    <polygon points="24,224 24,186 58,204 86,224" fill="#0c050d"/>
    <polygon points="196,224 226,192 252,202 276,184 276,224" fill="#0c050d"/>
    <!-- Swirling Telekinetic Blood Vortex Rings -->
    <ellipse cx="110" cy="158" rx="34" ry="12" transform="rotate(-28 110 158)" fill="none" stroke="#ff2b42" stroke-opacity="0.45" stroke-width="2"/>
    <ellipse cx="152" cy="135" rx="44" ry="15" transform="rotate(-28 152 135)" fill="none" stroke="#ff4a5d" stroke-opacity="0.58" stroke-width="2.4"/>
    <ellipse cx="192" cy="113" rx="30" ry="10" transform="rotate(-28 192 113)" fill="none" stroke="#ff9aa3" stroke-opacity="0.65" stroke-width="1.8"/>
    <!-- Trailing Liquid Crimson Ribbons -->
    <path d="M 38 196 C 72 186 92 146 134 134 C 166 125 186 104 228 90" fill="none" stroke="url(#a_hemokinesis_ribbon)" stroke-width="7" stroke-linecap="round"/>
    <path d="M 54 176 C 86 196 130 162 162 136 C 186 116 208 106 238 86" fill="none" stroke="#a60a1e" stroke-width="5" stroke-linecap="round" opacity="0.85"/>
    <!-- Main Liquid Blood Lance -->
    <path d="M 52 192 Q 124 148 198 104 L 246 78 L 214 120 Q 138 164 68 202 Z" fill="url(#a_hemokinesis_lance)" stroke="#3d030a" stroke-width="1.3"/>
    <!-- Glossy Liquid Specular Streak -->
    <path d="M 88 172 Q 154 134 228 90" fill="none" stroke="#ffe0e3" stroke-width="2.4" stroke-linecap="round" opacity="0.9"/>
    <path d="M 118 162 Q 166 134 212 106" fill="none" stroke="#ff6e7c" stroke-width="1.8" stroke-linecap="round" opacity="0.8"/>
    <!-- Lance Tip Kinetic Burst -->
    <circle cx="236" cy="84" r="24" fill="url(#a_hemokinesis_tip)"/>
    <polygon points="246,78 228,84 234,90" fill="#ffffff"/>
    <!-- Whipping Blood Droplets & Telekinetic Sparks -->
    <path d="M 96 132 C 102 126 110 124 114 128 C 108 134 100 136 96 132 Z" fill="#ff3b4e"/>
    <path d="M 156 160 C 164 154 172 152 176 157 C 168 163 160 164 156 160 Z" fill="#ff3b4e"/>
    <circle cx="132" cy="112" r="3" fill="#ff6675"/>
    <circle cx="174" cy="92" r="2.6" fill="#ff9ca6"/>
    <circle cx="198" cy="134" r="3.2" fill="#e6192e"/>
    <circle cx="82" cy="160" r="2.5" fill="#ff4d5e"/>
    <circle cx="216" cy="112" r="2" fill="#ffd4d8"/>""",
    ),

    # ------------------------------------------------------------------
    # 54. RECKLESS CHARGE — Attack (Uncommon)
    # Forward-leaning armored knight hurtling headlong with lowered
    # greatsword through flying debris and dizzy spiral sparks.
    # ------------------------------------------------------------------
    "RECKLESS_CHARGE": (
        """    <linearGradient id="a_reckless_charge_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1d0d0d"/>
      <stop offset="50%" stop-color="#4d1c12"/>
      <stop offset="100%" stop-color="#8c3614"/>
    </linearGradient>
    <linearGradient id="a_reckless_charge_armor" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#b8a8a0"/>
      <stop offset="45%" stop-color="#574a49"/>
      <stop offset="100%" stop-color="#1f1719"/>
    </linearGradient>
    <linearGradient id="a_reckless_charge_sword" x1="0%" y1="50%" x2="100%" y2="50%">
      <stop offset="0%" stop-color="#6b6e78"/>
      <stop offset="55%" stop-color="#dfe6f0"/>
      <stop offset="100%" stop-color="#fff4d6"/>
    </linearGradient>
    <radialGradient id="a_reckless_charge_burst" cx="72%" cy="52%" r="48%">
      <stop offset="0%" stop-color="#ffbb4d" stop-opacity="0.55"/>
      <stop offset="60%" stop-color="#e04819" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#360c08" stop-opacity="0"/>
    </radialGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_reckless_charge_bg)"/>
    <rect x="24" y="50" width="252" height="174" fill="url(#a_reckless_charge_burst)"/>
    <!-- Kinetic Speed Lines -->
    <line x1="28" y1="74" x2="152" y2="74" stroke="#ff9640" stroke-opacity="0.32" stroke-width="2"/>
    <line x1="24" y1="102" x2="128" y2="102" stroke="#ffd27d" stroke-opacity="0.28" stroke-width="1.5"/>
    <line x1="30" y1="158" x2="136" y2="158" stroke="#ff6c2b" stroke-opacity="0.35" stroke-width="2.2"/>
    <line x1="24" y1="186" x2="174" y2="186" stroke="#ffaa4d" stroke-opacity="0.25" stroke-width="1.8"/>
    <!-- Cracked Ground Wake -->
    <polygon points="24,200 276,192 276,224 24,224" fill="#1c0d0c"/>
    <!-- Billowing Crimson Cape -->
    <path d="M 108 118 Q 70 112 36 128 Q 62 142 42 162 Q 78 156 106 146 Z" fill="#991620" stroke="#2b060a" stroke-width="1.3"/>
    <!-- Forward-Leaning Armored Knight -->
    <path d="M 88 188 L 106 156 L 122 160 L 104 198 Z" fill="#2b2024" stroke="#120b0d" stroke-width="1.2"/>
    <path d="M 126 164 L 154 194 L 140 202 L 114 172 Z" fill="#3a2c30" stroke="#120b0d" stroke-width="1.2"/>
    <path d="M 102 126 L 146 116 L 154 156 L 110 166 Z" fill="url(#a_reckless_charge_armor)" stroke="#170f11" stroke-width="1.5"/>
    <!-- Horned Helm Tucked Headlong -->
    <path d="M 138 104 Q 158 98 168 116 L 160 134 L 138 128 Z" fill="url(#a_reckless_charge_armor)" stroke="#170f11" stroke-width="1.5"/>
    <path d="M 142 104 Q 126 90 120 82 Q 134 90 150 100 Z" fill="#d9cbb8" stroke="#241514" stroke-width="1.1"/>
    <line x1="152" y1="116" x2="165" y2="118" stroke="#ffcb47" stroke-width="2.4" stroke-linecap="round"/>
    <!-- Lowered Greatsword Hurtling Forward -->
    <polygon points="154,134 256,144 236,154 152,146" fill="url(#a_reckless_charge_sword)" stroke="#1e1517" stroke-width="1.4"/>
    <line x1="158" y1="140" x2="244" y2="146" stroke="#ffffff" stroke-width="1.2" opacity="0.85"/>
    <rect x="146" y="124" width="7" height="32" rx="2" fill="#8f6338" stroke="#1c0d0a" stroke-width="1.2"/>
    <rect x="128" y="136" width="18" height="7" rx="2" fill="#471d18" stroke="#180a08" stroke-width="1.1"/>
    <!-- Dizzy Spiral Sparks Above Helm (Dazed Motif) -->
    <path d="M 164 88 C 172 78 188 82 186 92 C 184 100 170 98 172 90 C 174 85 180 86 180 90" fill="none" stroke="#ffd859" stroke-width="2" stroke-linecap="round"/>
    <path d="M 188 76 C 194 68 206 72 204 80 C 202 86 192 84 194 78" fill="none" stroke="#c88cff" stroke-width="1.8" stroke-linecap="round"/>
    <polygon points="154,78 156,83 161,83 157,86 158,91 154,88 150,91 151,86 147,83 152,83" fill="#ffe680"/>
    <polygon points="204,96 205.5,100 209.5,100 206.5,102.5 207.5,106.5 204,104 200.5,106.5 201.5,102.5 198.5,100 202.5,100" fill="#d9a6ff"/>
    <!-- Flying Debris & Impact Shards -->
    <polygon points="212,172 228,162 234,176 218,184" fill="#47332e" stroke="#180d0b" stroke-width="1.1"/>
    <polygon points="180,182 194,174 198,188 184,192" fill="#593f38" stroke="#180d0b" stroke-width="1.1"/>
    <polygon points="72,184 84,176 88,188 76,194" fill="#3d2926"/>
    <polygon points="236,118 248,112 252,122 240,126" fill="#6e4738"/>
    <circle cx="242" cy="144" r="3.5" fill="#fff099"/>""",
    ),

    # ------------------------------------------------------------------
    # 55. INFERNAL BLADE — Skill (Uncommon)
    # Flaming jagged hellfire sword materializing out of a fiery
    # summoning rift in mid-air.
    # ------------------------------------------------------------------
    "INFERNAL_BLADE": (
        """    <radialGradient id="a_infernal_blade_bg" cx="50%" cy="50%" r="68%">
      <stop offset="0%" stop-color="#5c1318"/>
      <stop offset="50%" stop-color="#260817"/>
      <stop offset="100%" stop-color="#0b030c"/>
    </radialGradient>
    <radialGradient id="a_infernal_blade_rift" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff8c4"/>
      <stop offset="32%" stop-color="#ff8c1a"/>
      <stop offset="70%" stop-color="#c4190e"/>
      <stop offset="100%" stop-color="#380612" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_infernal_blade_steel" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#fff0a6"/>
      <stop offset="30%" stop-color="#ff6a14"/>
      <stop offset="68%" stop-color="#7a1212"/>
      <stop offset="100%" stop-color="#21060a"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_infernal_blade_bg)"/>
    <!-- Summoning Rift Tear in Mid-Air -->
    <ellipse cx="150" cy="136" rx="68" ry="62" fill="url(#a_infernal_blade_rift)"/>
    <path d="M 150 56 Q 178 96 172 136 Q 178 178 150 218 Q 122 178 128 136 Q 122 96 150 56 Z" fill="#21040b" stroke="#ff7a1f" stroke-width="2"/>
    <path d="M 150 66 Q 168 100 163 136 Q 168 172 150 208 Q 132 172 137 136 Q 132 100 150 66 Z" fill="#ff4d0a" opacity="0.55"/>
    <!-- Orbiting Summoning Rune Arcs -->
    <ellipse cx="150" cy="144" rx="82" ry="22" transform="rotate(-14 150 144)" fill="none" stroke="#ff9d2e" stroke-opacity="0.55" stroke-width="1.6" stroke-dasharray="10 5"/>
    <ellipse cx="150" cy="144" rx="64" ry="16" transform="rotate(14 150 144)" fill="none" stroke="#ff4824" stroke-opacity="0.45" stroke-width="1.4" stroke-dasharray="6 4"/>
    <!-- Roaring Hellfire Flame Plumes -->
    <path d="M 134 156 Q 112 126 128 96 Q 136 114 142 98 Q 146 72 154 58 Q 162 82 164 102 Q 176 92 176 118 Q 180 142 164 158 Z" fill="#ff5500" opacity="0.72"/>
    <path d="M 140 150 Q 128 124 142 102 Q 150 82 156 68 Q 164 96 168 122 Q 170 144 158 154 Z" fill="#ffbe33" opacity="0.82"/>
    <!-- Jagged Demon-Forged Hellfire Sword -->
    <path d="M 150 64 L 160 88 L 155 96 L 164 114 L 156 122 L 162 142 L 158 164 L 142 164 L 138 142 L 144 122 L 136 114 L 145 96 L 140 88 Z" fill="url(#a_infernal_blade_steel)" stroke="#290406" stroke-width="1.5"/>
    <line x1="150" y1="74" x2="150" y2="160" stroke="#fff7c2" stroke-width="2.2" stroke-linecap="round"/>
    <!-- Horned Demon Crossguard & Hilt -->
    <path d="M 116 158 Q 134 166 150 162 Q 166 166 184 158 L 174 172 Q 150 174 126 172 Z" fill="#3b1316" stroke="#ff8526" stroke-width="1.4"/>
    <rect x="145" y="170" width="10" height="28" rx="2" fill="#260b0f" stroke="#c9401a" stroke-width="1.2"/>
    <polygon points="150,208 142,198 150,193 158,198" fill="#ff9e2b" stroke="#2b080a" stroke-width="1.2"/>
    <circle cx="150" cy="166" r="4.5" fill="#fff099" stroke="#d92b0a" stroke-width="1.2"/>
    <!-- Summoning Embers -->
    <circle cx="96" cy="108" r="2.6" fill="#ffaa33"/>
    <circle cx="206" cy="102" r="2.8" fill="#ffaa33"/>
    <circle cx="110" cy="176" r="2.2" fill="#ff5522"/>
    <circle cx="194" cy="174" r="2.4" fill="#ff5522"/>
    <circle cx="122" cy="76" r="2" fill="#ffe680"/>
    <circle cx="182" cy="78" r="2" fill="#ffe680"/>""",
    ),

    # ------------------------------------------------------------------
    # 56. DUAL WIELD — Skill (Uncommon)
    # Symmetrical mirrored pair of gleaming twin steel broadswords
    # raised in parallel with shimmering duplicate energy trails.
    # ------------------------------------------------------------------
    "DUAL_WIELD": (
        """    <radialGradient id="a_dual_wield_bg" cx="50%" cy="48%" r="66%">
      <stop offset="0%" stop-color="#2c2440"/>
      <stop offset="55%" stop-color="#141426"/>
      <stop offset="100%" stop-color="#080812"/>
    </radialGradient>
    <linearGradient id="a_dual_wield_steel" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#7c8a9e"/>
      <stop offset="48%" stop-color="#f2f7ff"/>
      <stop offset="52%" stop-color="#9aa8bd"/>
      <stop offset="100%" stop-color="#434d5e"/>
    </linearGradient>
    <linearGradient id="a_dual_wield_ghost" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#7ee8ff" stop-opacity="0.72"/>
      <stop offset="65%" stop-color="#5292ff" stop-opacity="0.30"/>
      <stop offset="100%" stop-color="#2e40a8" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="a_dual_wield_glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffd27d" stop-opacity="0.5"/>
      <stop offset="55%" stop-color="#5cb8ff" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#141426" stop-opacity="0"/>
    </radialGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_dual_wield_bg)"/>
    <!-- Central Symmetrical Resonance Field -->
    <ellipse cx="150" cy="134" rx="86" ry="64" fill="url(#a_dual_wield_glow)"/>
    <line x1="150" y1="62" x2="150" y2="210" stroke="#85d4ff" stroke-opacity="0.28" stroke-width="1.2" stroke-dasharray="5 4"/>
    <!-- Shimmering Duplicate Energy Trails Bridging Twin Blades -->
    <path d="M 88 94 Q 150 74 212 94" fill="none" stroke="#78dfff" stroke-opacity="0.55" stroke-width="2"/>
    <path d="M 96 124 Q 150 110 204 124" fill="none" stroke="#ffd97d" stroke-opacity="0.65" stroke-width="2.2"/>
    <path d="M 102 154 Q 150 144 198 154" fill="none" stroke="#78dfff" stroke-opacity="0.45" stroke-width="1.8"/>
    <!-- Ghost Echo Afterimages (Outer Mirror Trails) -->
    <g opacity="0.55">
      <polygon points="82,70 96,86 116,162 104,166 84,92" fill="url(#a_dual_wield_ghost)"/>
      <polygon points="218,70 204,86 184,162 196,166 216,92" fill="url(#a_dual_wield_ghost)"/>
    </g>
    <!-- Left Gleaming Steel Broadsword -->
    <g>
      <polygon points="104,64 118,82 134,162 118,166 102,86" fill="url(#a_dual_wield_steel)" stroke="#161a24" stroke-width="1.5"/>
      <line x1="108" y1="74" x2="126" y2="162" stroke="#ffffff" stroke-width="1.4" opacity="0.9"/>
      <path d="M 98 164 L 146 155 L 148 163 L 100 172 Z" fill="#b88844" stroke="#1f150c" stroke-width="1.3"/>
      <polygon points="122,167 132,165 138,194 128,196" fill="#5e1920" stroke="#1a0b0d" stroke-width="1.2"/>
      <circle cx="134" cy="199" r="6" fill="#d9a44a" stroke="#1f150c" stroke-width="1.2"/>
      <circle cx="123" cy="164" r="3" fill="#78e8ff"/>
    </g>
    <!-- Right Mirrored Steel Broadsword -->
    <g>
      <polygon points="196,64 182,82 166,162 182,166 198,86" fill="url(#a_dual_wield_steel)" stroke="#161a24" stroke-width="1.5"/>
      <line x1="192" y1="74" x2="174" y2="162" stroke="#ffffff" stroke-width="1.4" opacity="0.9"/>
      <path d="M 202 164 L 154 155 L 152 163 L 200 172 Z" fill="#b88844" stroke="#1f150c" stroke-width="1.3"/>
      <polygon points="178,167 168,165 162,194 172,196" fill="#5e1920" stroke="#1a0b0d" stroke-width="1.2"/>
      <circle cx="166" cy="199" r="6" fill="#d9a44a" stroke="#1f150c" stroke-width="1.2"/>
      <circle cx="177" cy="164" r="3" fill="#78e8ff"/>
    </g>
    <!-- Shimmering Specular Star Flares -->
    <path d="M 104 64 L 104 54 M 104 64 L 104 74 M 96 64 L 112 64" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round"/>
    <path d="M 196 64 L 196 54 M 196 64 L 196 74 M 188 64 L 204 64" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round"/>
    <circle cx="150" cy="116" r="3" fill="#ffe899"/>
    <circle cx="80" cy="128" r="2.2" fill="#7ee8ff"/>
    <circle cx="220" cy="128" r="2.2" fill="#7ee8ff"/>""",
    ),

    # ------------------------------------------------------------------
    # 57. POWER THROUGH — Skill (Uncommon)
    # Armored titan bull-rushing straight through jagged shattered
    # barriers and thorns, glowing with iron resolve.
    # ------------------------------------------------------------------
    "POWER_THROUGH": (
        """    <radialGradient id="a_power_through_bg" cx="50%" cy="48%" r="68%">
      <stop offset="0%" stop-color="#5c3622"/>
      <stop offset="52%" stop-color="#241b20"/>
      <stop offset="100%" stop-color="#0b090e"/>
    </radialGradient>
    <radialGradient id="a_power_through_resolve" cx="50%" cy="48%" r="50%">
      <stop offset="0%" stop-color="#fff0a8" stop-opacity="0.72"/>
      <stop offset="48%" stop-color="#ff8c24" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#401a0a" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_power_through_iron" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#d4dce6"/>
      <stop offset="42%" stop-color="#6e7685"/>
      <stop offset="100%" stop-color="#222630"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_power_through_bg)"/>
    <!-- Radiant Iron Resolve Shockwave -->
    <circle cx="150" cy="134" r="78" fill="url(#a_power_through_resolve)"/>
    <path d="M 88 184 Q 98 84 150 76 Q 202 84 212 184" fill="none" stroke="#ffd875" stroke-width="3" opacity="0.72"/>
    <path d="M 74 190 Q 86 72 150 64 Q 214 72 226 190" fill="none" stroke="#ff8c33" stroke-width="1.8" opacity="0.45"/>
    <!-- Shattered Palisade Barriers Blasting Left & Right -->
    <polygon points="34,76 86,108 78,122 26,96" fill="#4f3528" stroke="#170d09" stroke-width="1.4"/>
    <polygon points="28,136 82,132 80,148 32,158" fill="#5c3e2e" stroke="#170d09" stroke-width="1.4"/>
    <polygon points="44,186 92,164 100,178 52,204" fill="#3d281f" stroke="#170d09" stroke-width="1.3"/>
    <polygon points="266,76 214,108 222,122 274,96" fill="#4f3528" stroke="#170d09" stroke-width="1.4"/>
    <polygon points="272,136 218,132 220,148 268,158" fill="#5c3e2e" stroke="#170d09" stroke-width="1.4"/>
    <polygon points="256,186 208,164 200,178 248,204" fill="#3d281f" stroke="#170d09" stroke-width="1.3"/>
    <!-- Jagged Snapping Thorns & Briars -->
    <path d="M 32 114 Q 62 120 84 106 L 78 118 Q 58 132 34 128" fill="none" stroke="#1f1114" stroke-width="3.2"/>
    <path d="M 268 114 Q 238 120 216 106 L 222 118 Q 242 132 266 128" fill="none" stroke="#1f1114" stroke-width="3.2"/>
    <polygon points="62,112 72,98 74,114" fill="#33151a"/>
    <polygon points="238,112 228,98 226,114" fill="#33151a"/>
    <!-- Bull-Rushing Armored Titan -->
    <path d="M 96 212 L 104 142 L 128 126 L 172 126 L 196 142 L 204 212 Z" fill="url(#a_power_through_iron)" stroke="#15171f" stroke-width="1.8"/>
    <!-- Massive Iron Pauldrons -->
    <path d="M 86 144 Q 98 116 128 122 L 122 158 L 90 162 Z" fill="url(#a_power_through_iron)" stroke="#15171f" stroke-width="1.6"/>
    <path d="M 214 144 Q 202 116 172 122 L 178 158 L 210 162 Z" fill="url(#a_power_through_iron)" stroke="#15171f" stroke-width="1.6"/>
    <!-- Lowered Charging Helm -->
    <path d="M 126 104 Q 150 88 174 104 L 172 138 L 150 152 L 128 138 Z" fill="url(#a_power_through_iron)" stroke="#15171f" stroke-width="1.7"/>
    <path d="M 128 106 Q 112 94 108 82 Q 122 92 134 98 Z" fill="#cfd6e0" stroke="#181a22" stroke-width="1.2"/>
    <path d="M 172 106 Q 188 94 192 82 Q 178 92 166 98 Z" fill="#cfd6e0" stroke="#181a22" stroke-width="1.2"/>
    <!-- Blazing Resolve Visor Glow -->
    <polygon points="134,122 150,127 166,122 162,129 150,132 138,129" fill="#fff5ba"/>
    <!-- Center Chest Ridge & Gold Rim -->
    <line x1="150" y1="152" x2="150" y2="210" stroke="#ffe499" stroke-width="2" opacity="0.8"/>
    <!-- Flying Splinters & Sparks -->
    <polygon points="88,88 100,82 96,94" fill="#d99a5b"/>
    <polygon points="212,88 200,82 204,94" fill="#d99a5b"/>
    <circle cx="114" cy="96" r="2.5" fill="#fff2a6"/>
    <circle cx="186" cy="96" r="2.5" fill="#fff2a6"/>
    <circle cx="76" cy="170" r="2.2" fill="#ff9e40"/>
    <circle cx="224" cy="170" r="2.2" fill="#ff9e40"/>""",
    ),

    # ------------------------------------------------------------------
    # 58. INFLAME — Power (Uncommon) — OVAL MEDALLION
    # Blazing torch-like pillar of golden-red fire erupting around a
    # clenched iron fist in the center of the medallion.
    # ------------------------------------------------------------------
    "INFLAME": (
        """    <radialGradient id="a_inflame_bg" cx="50%" cy="54%" r="60%">
      <stop offset="0%" stop-color="#b8340b"/>
      <stop offset="48%" stop-color="#4d0d08"/>
      <stop offset="100%" stop-color="#140304"/>
    </radialGradient>
    <linearGradient id="a_inflame_pillar" x1="0%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#ff3c00"/>
      <stop offset="45%" stop-color="#ff8c14"/>
      <stop offset="82%" stop-color="#ffe666"/>
      <stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>
    <linearGradient id="a_inflame_gauntlet" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffaa52"/>
      <stop offset="28%" stop-color="#5e4b49"/>
      <stop offset="72%" stop-color="#292023"/>
      <stop offset="100%" stop-color="#120c0e"/>
    </linearGradient>
    <radialGradient id="a_inflame_core" cx="50%" cy="52%" r="44%">
      <stop offset="0%" stop-color="#fff8bf" stop-opacity="0.8"/>
      <stop offset="55%" stop-color="#ff660a" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#400604" stop-opacity="0"/>
    </radialGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_inflame_bg)"/>
    <circle cx="150" cy="138" r="76" fill="url(#a_inflame_core)"/>
    <!-- Outer Erupting Fire Pillar -->
    <path d="M 106 214 Q 82 170 98 128 Q 108 144 114 118 Q 112 84 134 62 Q 140 84 150 56 Q 160 84 166 62 Q 188 84 186 118 Q 192 144 202 128 Q 218 170 194 214 Z" fill="#d92b07" opacity="0.88"/>
    <!-- Mid Golden-Orange Flame Pillar -->
    <path d="M 118 214 Q 100 174 116 134 Q 124 146 128 114 Q 134 86 150 66 Q 166 86 172 114 Q 176 146 184 134 Q 200 174 182 214 Z" fill="url(#a_inflame_pillar)"/>
    <!-- White-Hot Inner Flame Halo -->
    <path d="M 132 198 Q 122 158 136 122 Q 144 96 150 82 Q 156 96 164 122 Q 178 158 168 198 Z" fill="#fff3ad" opacity="0.82"/>
    <!-- Clenched Iron Gauntlet Fist (Centered in Medallion) -->
    <g>
      <!-- Armored Vambrace -->
      <path d="M 132 214 L 135 162 L 165 162 L 168 214 Z" fill="url(#a_inflame_gauntlet)" stroke="#ff9933" stroke-width="1.4"/>
      <line x1="150" y1="166" x2="150" y2="210" stroke="#ffbd59" stroke-width="1.5" opacity="0.7"/>
      <!-- Fist Palm & Knuckle Plates -->
      <rect x="126" y="122" width="48" height="42" rx="10" fill="url(#a_inflame_gauntlet)" stroke="#ffb84d" stroke-width="1.6"/>
      <!-- Segmented Armored Fingers -->
      <rect x="128" y="114" width="11" height="22" rx="4" fill="#3a2d2f" stroke="#ffc266" stroke-width="1.3"/>
      <rect x="139" y="110" width="11" height="24" rx="4" fill="#473738" stroke="#ffd27d" stroke-width="1.3"/>
      <rect x="150" y="111" width="11" height="23" rx="4" fill="#473738" stroke="#ffd27d" stroke-width="1.3"/>
      <rect x="161" y="116" width="11" height="20" rx="4" fill="#3a2d2f" stroke="#ffc266" stroke-width="1.3"/>
      <!-- Armored Thumb Clamped Across -->
      <path d="M 124 142 Q 134 134 156 138 Q 160 148 148 152 L 128 152 Z" fill="#544242" stroke="#ffcb6b" stroke-width="1.4"/>
      <!-- Hot Knuckle Rim Highlights -->
      <line x1="131" y1="117" x2="136" y2="117" stroke="#fff4bd" stroke-width="1.4" stroke-linecap="round"/>
      <line x1="142" y1="113" x2="147" y2="113" stroke="#fff4bd" stroke-width="1.4" stroke-linecap="round"/>
      <line x1="153" y1="114" x2="158" y2="114" stroke="#fff4bd" stroke-width="1.4" stroke-linecap="round"/>
      <line x1="164" y1="119" x2="169" y2="119" stroke="#fff4bd" stroke-width="1.4" stroke-linecap="round"/>
    </g>
    <!-- Rising Torch Sparks -->
    <circle cx="106" cy="104" r="2.8" fill="#ffe270"/>
    <circle cx="194" cy="100" r="2.8" fill="#ffe270"/>
    <circle cx="94" cy="144" r="2.2" fill="#ff7c24"/>
    <circle cx="206" cy="140" r="2.2" fill="#ff7c24"/>
    <circle cx="122" cy="82" r="2.4" fill="#fff5b8"/>
    <circle cx="178" cy="84" r="2.4" fill="#fff5b8"/>""",
    ),

    # ------------------------------------------------------------------
    # 59. SPOT WEAKNESS — Skill (Uncommon)
    # Glowing amber target reticle/eye locking precisely onto a
    # glowing crack in dark enemy armor plates.
    # ------------------------------------------------------------------
    "SPOT_WEAKNESS": (
        """    <radialGradient id="a_spot_weakness_bg" cx="50%" cy="50%" r="65%">
      <stop offset="0%" stop-color="#2c2a33"/>
      <stop offset="55%" stop-color="#16161d"/>
      <stop offset="100%" stop-color="#09090d"/>
    </radialGradient>
    <linearGradient id="a_spot_weakness_plate" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#4e5261"/>
      <stop offset="50%" stop-color="#2a2c36"/>
      <stop offset="100%" stop-color="#14151c"/>
    </linearGradient>
    <radialGradient id="a_spot_weakness_crack" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff8bf"/>
      <stop offset="35%" stop-color="#ff9914"/>
      <stop offset="72%" stop-color="#d92214" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#300606" stop-opacity="0"/>
    </radialGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_spot_weakness_bg)"/>
    <!-- Heavy Layered Dark Enemy Armor Plates -->
    <polygon points="24,54 146,54 134,132 24,126" fill="url(#a_spot_weakness_plate)" stroke="#0d0e14" stroke-width="2"/>
    <polygon points="154,54 276,54 276,126 164,132" fill="url(#a_spot_weakness_plate)" stroke="#0d0e14" stroke-width="2"/>
    <polygon points="24,134 138,140 148,224 24,224" fill="url(#a_spot_weakness_plate)" stroke="#0d0e14" stroke-width="2"/>
    <polygon points="276,134 162,140 152,224 276,224" fill="url(#a_spot_weakness_plate)" stroke="#0d0e14" stroke-width="2"/>
    <!-- Armor Plate Rivets -->
    <circle cx="62" cy="82" r="4" fill="#5e6373" stroke="#111218" stroke-width="1.2"/>
    <circle cx="238" cy="82" r="4" fill="#5e6373" stroke="#111218" stroke-width="1.2"/>
    <circle cx="62" cy="192" r="4" fill="#5e6373" stroke="#111218" stroke-width="1.2"/>
    <circle cx="238" cy="192" r="4" fill="#5e6373" stroke="#111218" stroke-width="1.2"/>
    <circle cx="104" cy="108" r="3.2" fill="#4f5463" stroke="#111218" stroke-width="1"/>
    <circle cx="196" cy="108" r="3.2" fill="#4f5463" stroke="#111218" stroke-width="1"/>
    <!-- Glowing Weak-Point Crack in the Armor Seam -->
    <circle cx="150" cy="136" r="44" fill="url(#a_spot_weakness_crack)"/>
    <path d="M 122 104 L 140 122 L 136 134 L 150 136 L 166 150 L 160 162 L 178 176" fill="none" stroke="#ff5e1a" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M 124 106 L 140 122 L 136 134 L 150 136 L 166 150 L 160 162 L 176 174" fill="none" stroke="#fff4b3" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M 150 136 L 172 118 L 182 120" fill="none" stroke="#ffb32e" stroke-width="2.2" stroke-linecap="round"/>
    <path d="M 150 136 L 128 156 L 116 158" fill="none" stroke="#ffb32e" stroke-width="2.2" stroke-linecap="round"/>
    <!-- Glowing Amber Target Reticle & Mystic Hawk-Eye -->
    <path d="M 80 136 Q 150 80 220 136 Q 150 192 80 136 Z" fill="none" stroke="#ffbe33" stroke-width="2.2" opacity="0.88"/>
    <circle cx="150" cy="136" r="46" fill="none" stroke="#ff9d1a" stroke-width="1.8" stroke-dasharray="14 8" opacity="0.85"/>
    <circle cx="150" cy="136" r="24" fill="none" stroke="#ffe478" stroke-width="2"/>
    <!-- Precision Crosshair Ticks -->
    <line x1="150" y1="68" x2="150" y2="104" stroke="#ffd859" stroke-width="2.2" stroke-linecap="round"/>
    <line x1="150" y1="168" x2="150" y2="204" stroke="#ffd859" stroke-width="2.2" stroke-linecap="round"/>
    <line x1="66" y1="136" x2="114" y2="136" stroke="#ffd859" stroke-width="2.2" stroke-linecap="round"/>
    <line x1="186" y1="136" x2="234" y2="136" stroke="#ffd859" stroke-width="2.2" stroke-linecap="round"/>
    <!-- Locked Focal Diamond -->
    <polygon points="150,126 160,136 150,146 140,136" fill="#ff3b1f" stroke="#fff6b8" stroke-width="1.8"/>
    <circle cx="150" cy="136" r="3.2" fill="#ffffff"/>""",
    ),

    # ------------------------------------------------------------------
    # 60. DOUBLE TAP — Skill (Rare)
    # Radiant golden-crimson twin afterimage sword strikes echoing one
    # behind the other with luminous ghost trail.
    # ------------------------------------------------------------------
    "DOUBLE_TAP": (
        """    <radialGradient id="a_double_tap_bg" cx="50%" cy="50%" r="68%">
      <stop offset="0%" stop-color="#4d1024"/>
      <stop offset="52%" stop-color="#1e0818"/>
      <stop offset="100%" stop-color="#09030b"/>
    </radialGradient>
    <linearGradient id="a_double_tap_arc1" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffae1a" stop-opacity="0.1"/>
      <stop offset="45%" stop-color="#ffcf4d" stop-opacity="0.88"/>
      <stop offset="100%" stop-color="#fff8d6"/>
    </linearGradient>
    <linearGradient id="a_double_tap_arc2" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#b80f24" stop-opacity="0.15"/>
      <stop offset="48%" stop-color="#ff2e40" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#ffe8c2"/>
    </linearGradient>
    <linearGradient id="a_double_tap_blade" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="35%" stop-color="#ffd280"/>
      <stop offset="75%" stop-color="#b5202e"/>
      <stop offset="100%" stop-color="#3d0810"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_double_tap_bg)"/>
    <!-- Background Radiant Echo Rings -->
    <circle cx="150" cy="136" r="78" fill="none" stroke="#ff9d2e" stroke-opacity="0.18" stroke-width="1.5"/>
    <circle cx="150" cy="136" r="56" fill="none" stroke="#ff384d" stroke-opacity="0.22" stroke-width="1.5"/>
    <!-- First Echo Afterimage Slash Arc (Golden Ghost Strike) -->
    <path d="M 46 168 Q 92 78 212 66 Q 134 94 74 186 Z" fill="url(#a_double_tap_arc1)" opacity="0.72"/>
    <path d="M 52 174 Q 98 84 212 66" fill="none" stroke="#fff6cc" stroke-width="2" opacity="0.85"/>
    <!-- Ghost Echo Sword Silhouette -->
    <g opacity="0.58">
      <polygon points="214,66 196,88 122,148 112,138 184,78" fill="#ffe082" stroke="#ff991a" stroke-width="1.2"/>
      <line x1="106" y1="128" x2="128" y2="154" stroke="#ffcf54" stroke-width="4" stroke-linecap="round"/>
      <line x1="116" y1="142" x2="96" y2="160" stroke="#ffb333" stroke-width="5" stroke-linecap="round"/>
    </g>
    <!-- Second Primary Blazing Slash Arc (Crimson-White Strike) -->
    <path d="M 66 202 Q 124 106 254 90 Q 170 124 100 214 Z" fill="url(#a_double_tap_arc2)"/>
    <path d="M 74 206 Q 134 114 254 90" fill="none" stroke="#ffffff" stroke-width="2.6"/>
    <!-- Primary Sword Trailing the Second Strike -->
    <g>
      <polygon points="254,90 232,114 148,176 138,164 222,102" fill="url(#a_double_tap_blade)" stroke="#2b060c" stroke-width="1.5"/>
      <line x1="148" y1="168" x2="244" y2="96" stroke="#ffffff" stroke-width="1.8" opacity="0.92"/>
      <!-- Guard & Hilt -->
      <path d="M 130 152 L 158 184 L 151 190 L 123 158 Z" fill="#e6a832" stroke="#2e1508" stroke-width="1.3"/>
      <path d="M 139 172 L 114 192 L 120 199 L 145 179 Z" fill="#4f121a" stroke="#1a0608" stroke-width="1.2"/>
      <circle cx="114" cy="198" r="5.5" fill="#ffd257" stroke="#2e1508" stroke-width="1.2"/>
    </g>
    <!-- Twin Echo Impact Flares -->
    <path d="M 214 66 L 214 54 M 214 66 L 214 78 M 202 66 L 226 66" stroke="#fff6b8" stroke-width="2" stroke-linecap="round"/>
    <path d="M 254 90 L 254 76 M 254 90 L 254 104 M 240 90 L 268 90" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round"/>
    <circle cx="176" cy="112" r="3" fill="#ffe680"/>
    <circle cx="198" cy="142" r="2.6" fill="#ff5966"/>
    <circle cx="94" cy="126" r="2.4" fill="#ffcf54"/>""",
    ),

    # ------------------------------------------------------------------
    # 61. DEMON FORM — Power (Rare) — OVAL MEDALLION
    # Iconic massive curved obsidian demon horns, blazing hellfire crown,
    # and glowing infernal eyes rising from molten flames.
    # ------------------------------------------------------------------
    "DEMON_FORM": (
        """    <radialGradient id="a_demon_form_bg" cx="50%" cy="56%" r="62%">
      <stop offset="0%" stop-color="#c92e0a"/>
      <stop offset="48%" stop-color="#54080c"/>
      <stop offset="100%" stop-color="#120205"/>
    </radialGradient>
    <linearGradient id="a_demon_form_flame" x1="0%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#ff2e00"/>
      <stop offset="45%" stop-color="#ff7c0a"/>
      <stop offset="80%" stop-color="#ffe259"/>
      <stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>
    <linearGradient id="a_demon_form_horn" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#3d141c"/>
      <stop offset="45%" stop-color="#14060a"/>
      <stop offset="100%" stop-color="#050103"/>
    </linearGradient>
    <radialGradient id="a_demon_form_eye" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="40%" stop-color="#ffea66"/>
      <stop offset="80%" stop-color="#ff5500"/>
      <stop offset="100%" stop-color="#a80a00" stop-opacity="0"/>
    </radialGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_demon_form_bg)"/>
    <!-- Blazing Hellfire Crown Behind Demon Head -->
    <path d="M 68 206 Q 58 148 86 112 Q 94 128 104 94 Q 114 114 128 70 Q 140 94 150 58 Q 160 94 172 70 Q 186 114 196 94 Q 206 128 214 112 Q 242 148 232 206 Z" fill="#d41e06" opacity="0.88"/>
    <path d="M 86 210 Q 82 158 104 122 Q 114 136 124 98 Q 138 114 150 74 Q 162 114 176 98 Q 186 136 196 122 Q 218 158 214 210 Z" fill="url(#a_demon_form_flame)"/>
    <!-- Massive Curved Obsidian Demon Horns (Left & Right) -->
    <path d="M 118 128 C 82 118 64 90 76 64 C 84 82 100 94 124 104 Z" fill="url(#a_demon_form_horn)" stroke="#ff6e24" stroke-width="1.8"/>
    <path d="M 182 128 C 218 118 236 90 224 64 C 216 82 200 94 176 104 Z" fill="url(#a_demon_form_horn)" stroke="#ff6e24" stroke-width="1.8"/>
    <!-- Horn Ridges -->
    <path d="M 86 84 Q 94 94 100 92" fill="none" stroke="#ff8533" stroke-width="1.3" opacity="0.7"/>
    <path d="M 96 98 Q 104 108 112 106" fill="none" stroke="#ff8533" stroke-width="1.3" opacity="0.7"/>
    <path d="M 214 84 Q 206 94 200 92" fill="none" stroke="#ff8533" stroke-width="1.3" opacity="0.7"/>
    <path d="M 204 98 Q 196 108 188 106" fill="none" stroke="#ff8533" stroke-width="1.3" opacity="0.7"/>
    <!-- Secondary Crown Horns -->
    <polygon points="128,106 118,74 140,100" fill="#17060a" stroke="#ffaa33" stroke-width="1.3"/>
    <polygon points="172,106 182,74 160,100" fill="#17060a" stroke="#ffaa33" stroke-width="1.3"/>
    <!-- Angular Obsidian Demonic Visage -->
    <path d="M 112 118 Q 150 94 188 118 L 192 156 L 170 192 L 150 206 L 130 192 L 108 156 Z" fill="#120408" stroke="#ff5e1a" stroke-width="2"/>
    <!-- Fiery Brow Crown Emblem -->
    <polygon points="150,106 158,122 150,134 142,122" fill="#ff9e24" stroke="#fff4a8" stroke-width="1.2"/>
    <!-- Piercing Infernal Eyes with Flame Trails -->
    <circle cx="132" cy="144" r="15" fill="url(#a_demon_form_eye)" opacity="0.9"/>
    <circle cx="168" cy="144" r="15" fill="url(#a_demon_form_eye)" opacity="0.9"/>
    <polygon points="120,138 143,146 134,151 122,145" fill="#ffffff"/>
    <polygon points="180,138 157,146 166,151 178,145" fill="#ffffff"/>
    <path d="M 122 140 Q 102 132 94 118" fill="none" stroke="#ffdd55" stroke-width="2.2" stroke-linecap="round"/>
    <path d="M 178 140 Q 198 132 206 118" fill="none" stroke="#ffdd55" stroke-width="2.2" stroke-linecap="round"/>
    <!-- Molten Fanged Maw & Chin Cracks -->
    <path d="M 128 172 L 136 182 L 144 174 L 150 185 L 156 174 L 164 182 L 172 172" fill="none" stroke="#ff7314" stroke-width="2.2" stroke-linejoin="round"/>
    <path d="M 126 172 Q 150 188 174 172" fill="none" stroke="#fff099" stroke-width="1.4" opacity="0.85"/>
    <!-- Rising Molten Embers -->
    <circle cx="72" cy="142" r="2.6" fill="#ffdd55"/>
    <circle cx="228" cy="142" r="2.6" fill="#ffdd55"/>
    <circle cx="96" cy="78" r="2.2" fill="#ff8524"/>
    <circle cx="204" cy="78" r="2.2" fill="#ff8524"/>""",
    ),

    # ------------------------------------------------------------------
    # 62. BLUDGEON — Attack (Rare)
    # Enormous spiked iron warclub/mace crashing downward with
    # cataclysmic radial shockwave and flying stone fragments.
    # ------------------------------------------------------------------
    "BLUDGEON": (
        """    <radialGradient id="a_bludgeon_bg" cx="50%" cy="76%" r="72%">
      <stop offset="0%" stop-color="#ff8524"/>
      <stop offset="36%" stop-color="#6e1a0e"/>
      <stop offset="75%" stop-color="#260b0c"/>
      <stop offset="100%" stop-color="#0d0506"/>
    </radialGradient>
    <radialGradient id="a_bludgeon_impact" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="30%" stop-color="#ffdf66"/>
      <stop offset="68%" stop-color="#ff5514" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="#5c0c06" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_bludgeon_iron" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#6e727d"/>
      <stop offset="35%" stop-color="#353842"/>
      <stop offset="75%" stop-color="#191a21"/>
      <stop offset="100%" stop-color="#52362d"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_bludgeon_bg)"/>
    <!-- Cataclysmic Radial Impact Flash & Shockwave Rays -->
    <ellipse cx="150" cy="192" rx="110" ry="52" fill="url(#a_bludgeon_impact)"/>
    <line x1="150" y1="186" x2="36" y2="96" stroke="#ffbb4d" stroke-opacity="0.5" stroke-width="2.4"/>
    <line x1="150" y1="186" x2="68" y2="62" stroke="#ffe480" stroke-opacity="0.38" stroke-width="2"/>
    <line x1="150" y1="186" x2="232" y2="62" stroke="#ffe480" stroke-opacity="0.38" stroke-width="2"/>
    <line x1="150" y1="186" x2="264" y2="96" stroke="#ffbb4d" stroke-opacity="0.5" stroke-width="2.4"/>
    <!-- Shattered Crater Ground -->
    <polygon points="24,196 106,184 150,204 194,184 276,196 276,224 24,224" fill="#1c1112" stroke="#ff7a24" stroke-width="1.4"/>
    <ellipse cx="150" cy="192" rx="88" ry="18" fill="none" stroke="#ffd266" stroke-width="2.5" opacity="0.82"/>
    <ellipse cx="150" cy="192" rx="56" ry="11" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.9"/>
    <!-- Enormous Iron Warclub Shaft & Colossal Spiked Head -->
    <g>
      <!-- Thick Iron-Banded Haft -->
      <polygon points="140,52 160,52 164,112 136,112" fill="#472d22" stroke="#140908" stroke-width="1.5"/>
      <rect x="136" y="70" width="28" height="7" fill="#595d69" stroke="#140908" stroke-width="1.2"/>
      <rect x="135" y="92" width="30" height="8" fill="#595d69" stroke="#140908" stroke-width="1.2"/>
      <!-- Massive Flanged Warclub Head Crashing Down -->
      <path d="M 122 108 L 178 108 L 194 166 L 172 192 L 128 192 L 106 166 Z" fill="url(#a_bludgeon_iron)" stroke="#120c0e" stroke-width="2"/>
      <!-- Heavy Riveted Iron Bands -->
      <path d="M 114 134 L 186 134 L 188 144 L 112 144 Z" fill="#4a4e5c" stroke="#120c0e" stroke-width="1.3"/>
      <path d="M 108 164 L 192 164 L 186 174 L 114 174 Z" fill="#4a4e5c" stroke="#120c0e" stroke-width="1.3"/>
      <!-- Brutal Iron Spikes -->
      <polygon points="116,126 92,122 112,138" fill="#828999" stroke="#120c0e" stroke-width="1.3"/>
      <polygon points="184,126 208,122 188,138" fill="#636875" stroke="#120c0e" stroke-width="1.3"/>
      <polygon points="110,156 80,158 108,170" fill="#9ca4b5" stroke="#120c0e" stroke-width="1.4"/>
      <polygon points="190,156 220,158 192,170" fill="#767c8c" stroke="#120c0e" stroke-width="1.4"/>
      <polygon points="142,136 150,158 158,136" fill="#a8b0c2" stroke="#120c0e" stroke-width="1.3"/>
      <polygon points="140,174 150,198 160,174" fill="#ffe699" stroke="#ff6614" stroke-width="1.3"/>
      <!-- Glowing Rim Light Along Bottom of Mace -->
      <path d="M 114 174 L 130 190 L 170 190 L 186 174" fill="none" stroke="#ffcb66" stroke-width="2.2" opacity="0.9"/>
    </g>
    <!-- Flying Shattered Stone Slabs & Debris -->
    <polygon points="48,144 74,132 82,152 56,162" fill="#423638" stroke="#140c0d" stroke-width="1.3"/>
    <polygon points="222,136 250,126 256,148 228,154" fill="#423638" stroke="#140c0d" stroke-width="1.3"/>
    <polygon points="62,174 86,168 92,184 68,188" fill="#594542" stroke="#140c0d" stroke-width="1.2"/>
    <polygon points="212,170 238,166 242,182 216,186" fill="#594542" stroke="#140c0d" stroke-width="1.2"/>
    <polygon points="90,98 106,90 108,104 94,108" fill="#4d3b38"/>
    <polygon points="198,94 214,88 216,102 200,106" fill="#4d3b38"/>""",
    ),

    # ------------------------------------------------------------------
    # 63. FEED — Attack (Rare)
    # Monstrous gaping crimson-black demonic jaws lined with sharp
    # gleaming fangs lunging forward with glowing red life-force wisps.
    # ------------------------------------------------------------------
    "FEED": (
        """    <radialGradient id="a_feed_bg" cx="50%" cy="50%" r="65%">
      <stop offset="0%" stop-color="#8c0b1e"/>
      <stop offset="46%" stop-color="#38050f"/>
      <stop offset="100%" stop-color="#0a0205"/>
    </radialGradient>
    <radialGradient id="a_feed_gullet" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ff4d63"/>
      <stop offset="42%" stop-color="#9e081c"/>
      <stop offset="80%" stop-color="#290309"/>
      <stop offset="100%" stop-color="#0d0104"/>
    </radialGradient>
    <linearGradient id="a_feed_fang" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#fff8e8"/>
      <stop offset="68%" stop-color="#d6c5b3"/>
      <stop offset="100%" stop-color="#8c2b33"/>
    </linearGradient>
    <linearGradient id="a_feed_fang_up" x1="0%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#fff8e8"/>
      <stop offset="68%" stop-color="#d6c5b3"/>
      <stop offset="100%" stop-color="#8c2b33"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_feed_bg)"/>
    <!-- Cavernous Glowing Crimson Maw Interior -->
    <ellipse cx="150" cy="137" rx="94" ry="62" fill="url(#a_feed_gullet)"/>
    <ellipse cx="150" cy="137" rx="52" ry="32" fill="#170206" opacity="0.72"/>
    <!-- Glowing Red Life-Force Wisps Drawn Inward -->
    <path d="M 38 124 Q 84 116 144 134" fill="none" stroke="#ff5c72" stroke-width="3" stroke-linecap="round" opacity="0.88"/>
    <path d="M 262 124 Q 216 116 156 134" fill="none" stroke="#ff5c72" stroke-width="3" stroke-linecap="round" opacity="0.88"/>
    <path d="M 46 154 Q 94 156 146 139" fill="none" stroke="#ff9aa8" stroke-width="2.2" stroke-linecap="round" opacity="0.85"/>
    <path d="M 254 154 Q 206 156 154 139" fill="none" stroke="#ff9aa8" stroke-width="2.2" stroke-linecap="round" opacity="0.85"/>
    <circle cx="150" cy="137" r="14" fill="#ff3b52" opacity="0.65"/>
    <circle cx="150" cy="137" r="6" fill="#ffd6dc"/>
    <!-- Upper Monstrous Demonic Jaw & Gums -->
    <path d="M 24 50 L 276 50 L 276 106 Q 232 82 150 80 Q 68 82 24 106 Z" fill="#1b050a" stroke="#780d1e" stroke-width="2"/>
    <path d="M 42 96 Q 150 74 258 96 L 248 106 Q 150 86 52 106 Z" fill="#6e0b1a"/>
    <!-- Upper Gleaming Fangs -->
    <polygon points="62,98 76,124 88,94" fill="url(#a_feed_fang)" stroke="#240509" stroke-width="1.3"/>
    <polygon points="94,90 112,134 124,88" fill="url(#a_feed_fang)" stroke="#240509" stroke-width="1.4"/>
    <polygon points="128,87 139,114 148,86" fill="url(#a_feed_fang)" stroke="#240509" stroke-width="1.2"/>
    <polygon points="152,86 161,114 172,87" fill="url(#a_feed_fang)" stroke="#240509" stroke-width="1.2"/>
    <polygon points="176,88 188,134 206,90" fill="url(#a_feed_fang)" stroke="#240509" stroke-width="1.4"/>
    <polygon points="212,94 224,124 238,98" fill="url(#a_feed_fang)" stroke="#240509" stroke-width="1.3"/>
    <!-- Lower Monstrous Demonic Jaw & Gums -->
    <path d="M 24 224 L 276 224 L 276 168 Q 232 192 150 194 Q 68 192 24 168 Z" fill="#1b050a" stroke="#780d1e" stroke-width="2"/>
    <path d="M 42 178 Q 150 200 258 178 L 248 168 Q 150 188 52 168 Z" fill="#6e0b1a"/>
    <!-- Lower Gleaming Fangs -->
    <polygon points="64,176 78,150 90,180" fill="url(#a_feed_fang_up)" stroke="#240509" stroke-width="1.3"/>
    <polygon points="98,184 114,144 128,186" fill="url(#a_feed_fang_up)" stroke="#240509" stroke-width="1.4"/>
    <polygon points="134,187 150,154 166,187" fill="url(#a_feed_fang_up)" stroke="#240509" stroke-width="1.4"/>
    <polygon points="172,186 186,144 202,184" fill="url(#a_feed_fang_up)" stroke="#240509" stroke-width="1.4"/>
    <polygon points="210,180 222,150 236,176" fill="url(#a_feed_fang_up)" stroke="#240509" stroke-width="1.3"/>
    <!-- Life-Force Essence Motes -->
    <circle cx="88" cy="136" r="3.2" fill="#ff7a8c"/>
    <circle cx="212" cy="136" r="3.2" fill="#ff7a8c"/>
    <circle cx="126" cy="144" r="2.4" fill="#ffc2cc"/>
    <circle cx="174" cy="130" r="2.4" fill="#ffc2cc"/>""",
    ),

    # ------------------------------------------------------------------
    # 64. LIMIT BREAK — Skill (Rare)
    # Heavy iron chains shattering violently into flying glowing links
    # as blinding white-gold explosive power bursts from within.
    # ------------------------------------------------------------------
    "LIMIT_BREAK": (
        """    <radialGradient id="a_limit_break_bg" cx="50%" cy="50%" r="68%">
      <stop offset="0%" stop-color="#ffaa2b"/>
      <stop offset="32%" stop-color="#9e1e0d"/>
      <stop offset="68%" stop-color="#2e090c"/>
      <stop offset="100%" stop-color="#0d0407"/>
    </radialGradient>
    <radialGradient id="a_limit_break_nova" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="28%" stop-color="#fff4a8"/>
      <stop offset="60%" stop-color="#ff7c14" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="#b5140c" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_limit_break_chain" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffe28a"/>
      <stop offset="35%" stop-color="#7c808f"/>
      <stop offset="75%" stop-color="#353742"/>
      <stop offset="100%" stop-color="#17171f"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_limit_break_bg)"/>
    <!-- Explosive Starburst Rays -->
    <polygon points="150,52 162,120 236,68 172,130 268,137 172,144 236,206 162,154 150,222 138,154 64,206 128,144 32,137 128,130 64,68 138,120" fill="#ff9e24" opacity="0.35"/>
    <circle cx="150" cy="137" r="72" fill="url(#a_limit_break_nova)"/>
    <!-- Heavy Iron Chains Anchoring 4 Corners & Snapping Apart -->
    <!-- Top-Left Chain -->
    <g stroke="#140c0f" stroke-width="1.4" fill="none">
      <rect x="34" y="60" width="28" height="15" rx="7" transform="rotate(32 48 68)" stroke="url(#a_limit_break_chain)" stroke-width="5.5"/>
      <rect x="56" y="74" width="28" height="15" rx="7" transform="rotate(32 70 82)" stroke="url(#a_limit_break_chain)" stroke-width="5.5"/>
      <path d="M 80 94 L 98 104 L 92 114 L 74 104" stroke="#ffae33" stroke-width="5" stroke-linecap="round"/>
    </g>
    <!-- Top-Right Chain -->
    <g fill="none">
      <rect x="238" y="60" width="28" height="15" rx="7" transform="rotate(-32 252 68)" stroke="url(#a_limit_break_chain)" stroke-width="5.5"/>
      <rect x="216" y="74" width="28" height="15" rx="7" transform="rotate(-32 230 82)" stroke="url(#a_limit_break_chain)" stroke-width="5.5"/>
      <path d="M 220 94 L 202 104 L 208 114 L 226 104" stroke="#ffae33" stroke-width="5" stroke-linecap="round"/>
    </g>
    <!-- Bottom-Left Chain -->
    <g fill="none">
      <rect x="34" y="198" width="28" height="15" rx="7" transform="rotate(-32 48 206)" stroke="url(#a_limit_break_chain)" stroke-width="5.5"/>
      <rect x="56" y="184" width="28" height="15" rx="7" transform="rotate(-32 70 192)" stroke="url(#a_limit_break_chain)" stroke-width="5.5"/>
      <path d="M 80 180 L 98 170 L 92 160 L 74 170" stroke="#ffae33" stroke-width="5" stroke-linecap="round"/>
    </g>
    <!-- Bottom-Right Chain -->
    <g fill="none">
      <rect x="238" y="198" width="28" height="15" rx="7" transform="rotate(32 252 206)" stroke="url(#a_limit_break_chain)" stroke-width="5.5"/>
      <rect x="216" y="184" width="28" height="15" rx="7" transform="rotate(32 230 192)" stroke="url(#a_limit_break_chain)" stroke-width="5.5"/>
      <path d="M 220 180 L 202 170 L 208 160 L 226 170" stroke="#ffae33" stroke-width="5" stroke-linecap="round"/>
    </g>
    <!-- Flying Shattered Glowing Chain Fragments -->
    <path d="M 114 78 A 10 6 0 0 1 132 82" fill="none" stroke="#ffd866" stroke-width="4.5" stroke-linecap="round"/>
    <path d="M 168 82 A 10 6 0 0 1 186 78" fill="none" stroke="#ffd866" stroke-width="4.5" stroke-linecap="round"/>
    <path d="M 112 196 A 10 6 0 0 0 132 192" fill="none" stroke="#ff9633" stroke-width="4.5" stroke-linecap="round"/>
    <path d="M 168 192 A 10 6 0 0 0 188 196" fill="none" stroke="#ff9633" stroke-width="4.5" stroke-linecap="round"/>
    <!-- Blinding White-Gold Power Core & Energy Arcs -->
    <polygon points="150,86 162,125 202,137 162,149 150,188 138,149 98,137 138,125" fill="#ffffff"/>
    <circle cx="150" cy="137" r="24" fill="#fff7cc" opacity="0.92"/>
    <circle cx="150" cy="137" r="12" fill="#ffffff"/>
    <!-- Shockwave Sparks -->
    <circle cx="96" cy="137" r="3" fill="#fff099"/>
    <circle cx="204" cy="137" r="3" fill="#fff099"/>
    <circle cx="150" cy="70" r="3" fill="#ffdf70"/>
    <circle cx="150" cy="204" r="3" fill="#ffdf70"/>
    <circle cx="110" cy="108" r="2.4" fill="#ffffff"/>
    <circle cx="190" cy="166" r="2.4" fill="#ffffff"/>""",
    ),

    # ------------------------------------------------------------------
    # 65. CORRUPTION — Power (Rare) — OVAL MEDALLION
    # Ominous violet-crimson cursed flames spiraling around a cracked
    # demonic skull and dissolving burning card shards.
    # ------------------------------------------------------------------
    "CORRUPTION": (
        """    <radialGradient id="a_corruption_bg" cx="50%" cy="50%" r="62%">
      <stop offset="0%" stop-color="#69125c"/>
      <stop offset="48%" stop-color="#2c0738"/>
      <stop offset="100%" stop-color="#0b0214"/>
    </radialGradient>
    <linearGradient id="a_corruption_flame" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#5e0d8c"/>
      <stop offset="50%" stop-color="#c9186b"/>
      <stop offset="100%" stop-color="#ff85c0"/>
    </linearGradient>
    <linearGradient id="a_corruption_skull" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#dfd0e8"/>
      <stop offset="55%" stop-color="#8b7699"/>
      <stop offset="100%" stop-color="#362442"/>
    </linearGradient>
    <radialGradient id="a_corruption_eye" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="40%" stop-color="#ff66b8"/>
      <stop offset="100%" stop-color="#9e0d6e" stop-opacity="0"/>
    </radialGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_corruption_bg)"/>
    <!-- Spiraling Violet-Crimson Cursed Flames -->
    <path d="M 82 178 C 56 138 78 76 144 68 C 110 88 94 128 110 166 Z" fill="url(#a_corruption_flame)" opacity="0.78"/>
    <path d="M 218 96 C 244 136 222 198 156 206 C 190 186 206 146 190 108 Z" fill="url(#a_corruption_flame)" opacity="0.78"/>
    <path d="M 96 76 C 142 54 198 66 218 108 C 186 84 146 78 106 96 Z" fill="#a61472" opacity="0.65"/>
    <path d="M 204 196 C 158 218 102 206 82 164 C 114 188 154 194 194 176 Z" fill="#7c109e" opacity="0.65"/>
    <!-- Dissolving Burning Card Shards Orbiting the Skull -->
    <g>
      <polygon points="72,110 92,102 98,128 78,136" fill="#2e1238" stroke="#ff66b8" stroke-width="1.3"/>
      <path d="M 74 114 L 84 122 L 94 116" fill="none" stroke="#ff99d6" stroke-width="1.2"/>
      <polygon points="208,100 228,110 220,136 200,126" fill="#2e1238" stroke="#ff66b8" stroke-width="1.3"/>
      <path d="M 206 112 L 216 118 L 222 110" fill="none" stroke="#ff99d6" stroke-width="1.2"/>
      <polygon points="84,162 102,156 106,178 90,184" fill="#240e2e" stroke="#cc33ff" stroke-width="1.2"/>
      <polygon points="198,158 216,164 210,186 192,178" fill="#240e2e" stroke="#cc33ff" stroke-width="1.2"/>
    </g>
    <!-- Horned Cracked Demonic Skull -->
    <path d="M 124 106 Q 108 86 106 72 Q 120 84 134 96 Z" fill="#4f3661" stroke="#1b0926" stroke-width="1.3"/>
    <path d="M 176 106 Q 192 86 194 72 Q 180 84 166 96 Z" fill="#4f3661" stroke="#1b0926" stroke-width="1.3"/>
    <path d="M 118 124 C 118 92 182 92 182 124 C 182 142 174 154 168 164 L 166 184 L 134 184 L 132 164 C 126 154 118 142 118 124 Z" fill="url(#a_corruption_skull)" stroke="#1b0826" stroke-width="1.8"/>
    <!-- Glowing Cursed Skull Cracks -->
    <path d="M 150 98 L 145 114 L 154 124 L 148 134" fill="none" stroke="#ff409c" stroke-width="2" stroke-linecap="round"/>
    <path d="M 168 106 L 162 118 L 172 124" fill="none" stroke="#d94dff" stroke-width="1.6" stroke-linecap="round"/>
    <!-- Blazing Amethyst-Crimson Eye Sockets -->
    <ellipse cx="136" cy="134" rx="11" ry="9" fill="#180421"/>
    <ellipse cx="164" cy="134" rx="11" ry="9" fill="#180421"/>
    <circle cx="136" cy="134" r="9" fill="url(#a_corruption_eye)"/>
    <circle cx="164" cy="134" r="9" fill="url(#a_corruption_eye)"/>
    <!-- Nasal Cavity & Grinning Teeth -->
    <polygon points="150,144 145,155 155,155" fill="#1a0524"/>
    <line x1="140" y1="168" x2="140" y2="182" stroke="#1e0729" stroke-width="2"/>
    <line x1="147" y1="169" x2="147" y2="183" stroke="#1e0729" stroke-width="2"/>
    <line x1="153" y1="169" x2="153" y2="183" stroke="#1e0729" stroke-width="2"/>
    <line x1="160" y1="168" x2="160" y2="182" stroke="#1e0729" stroke-width="2"/>
    <!-- Dissolving Ash Sparks -->
    <circle cx="88" cy="94" r="2.5" fill="#ff85d0"/>
    <circle cx="214" cy="92" r="2.5" fill="#ff85d0"/>
    <circle cx="122" cy="196" r="2.2" fill="#d966ff"/>
    <circle cx="178" cy="194" r="2.2" fill="#d966ff"/>""",
    ),

    # ------------------------------------------------------------------
    # 66. BARRICADE — Power (Rare) — OVAL MEDALLION
    # Impenetrable fortified dark-iron spiked bastion wall with heavy
    # rivets, iron battlement spikes, and unyielding golden steel sheen.
    # ------------------------------------------------------------------
    "BARRICADE": (
        """    <radialGradient id="a_barricade_bg" cx="50%" cy="32%" r="68%">
      <stop offset="0%" stop-color="#665236"/>
      <stop offset="48%" stop-color="#272936"/>
      <stop offset="100%" stop-color="#0d0e14"/>
    </radialGradient>
    <linearGradient id="a_barricade_wall" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#8c96a8"/>
      <stop offset="35%" stop-color="#484e5c"/>
      <stop offset="100%" stop-color="#1b1e26"/>
    </linearGradient>
    <linearGradient id="a_barricade_gold" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#fff2b3"/>
      <stop offset="48%" stop-color="#d49e38"/>
      <stop offset="100%" stop-color="#6b4610"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_barricade_bg)"/>
    <!-- Radiant Golden Steel Aura Behind Bastion -->
    <ellipse cx="150" cy="108" rx="92" ry="44" fill="#f5c65b" opacity="0.20"/>
    <!-- Wicked Iron Battlement Spikes Along Top Ridge -->
    <polygon points="74,108 82,76 90,108" fill="#a2acbf" stroke="#14161c" stroke-width="1.4"/>
    <polygon points="108,104 116,70 124,104" fill="#b4bfd4" stroke="#14161c" stroke-width="1.4"/>
    <polygon points="141,100 150,62 159,100" fill="url(#a_barricade_gold)" stroke="#1a1208" stroke-width="1.5"/>
    <polygon points="176,104 184,70 192,104" fill="#b4bfd4" stroke="#14161c" stroke-width="1.4"/>
    <polygon points="210,108 218,76 226,108" fill="#a2acbf" stroke="#14161c" stroke-width="1.4"/>
    <!-- Fortified Crenellated Iron Bastion Wall -->
    <path d="M 48 112 L 88 112 L 88 102 L 122 102 L 122 112 L 178 112 L 178 102 L 212 102 L 212 112 L 252 112 L 252 218 L 48 218 Z" fill="url(#a_barricade_wall)" stroke="#12141a" stroke-width="2"/>
    <!-- Horizontal Reinforced Armor Straps -->
    <rect x="52" y="122" width="196" height="14" fill="#323742" stroke="#d9aa4e" stroke-width="1.2"/>
    <rect x="52" y="186" width="196" height="14" fill="#282c36" stroke="#b88836" stroke-width="1.2"/>
    <!-- Heavy X-Braced Fortress Plates -->
    <polygon points="78,136 92,136 142,186 128,186" fill="#5b6273" stroke="#151820" stroke-width="1.2"/>
    <polygon points="222,136 208,136 158,186 172,186" fill="#5b6273" stroke="#151820" stroke-width="1.2"/>
    <polygon points="128,136 142,136 92,186 78,186" fill="#474d5c" stroke="#151820" stroke-width="1.2"/>
    <polygon points="172,136 158,136 208,186 222,186" fill="#474d5c" stroke="#151820" stroke-width="1.2"/>
    <!-- Unyielding Central Golden Steel Bastion Crest -->
    <path d="M 126 130 L 174 130 L 174 166 L 150 186 L 126 166 Z" fill="#242833" stroke="url(#a_barricade_gold)" stroke-width="2.6"/>
    <path d="M 134 138 L 166 138 L 166 162 L 150 176 L 134 162 Z" fill="url(#a_barricade_gold)" opacity="0.9"/>
    <line x1="150" y1="138" x2="150" y2="176" stroke="#fff7cc" stroke-width="2"/>
    <!-- Heavy Forged Iron Rivets -->
    <circle cx="72" cy="129" r="3.4" fill="#e6c373" stroke="#181208" stroke-width="1"/>
    <circle cx="104" cy="129" r="3.4" fill="#e6c373" stroke="#181208" stroke-width="1"/>
    <circle cx="196" cy="129" r="3.4" fill="#e6c373" stroke="#181208" stroke-width="1"/>
    <circle cx="228" cy="129" r="3.4" fill="#e6c373" stroke="#181208" stroke-width="1"/>
    <circle cx="72" cy="193" r="3.4" fill="#c79e4a" stroke="#181208" stroke-width="1"/>
    <circle cx="104" cy="193" r="3.4" fill="#c79e4a" stroke="#181208" stroke-width="1"/>
    <circle cx="196" cy="193" r="3.4" fill="#c79e4a" stroke="#181208" stroke-width="1"/>
    <circle cx="228" cy="193" r="3.4" fill="#c79e4a" stroke="#181208" stroke-width="1"/>
    <!-- Metallic Sheen Glint -->
    <line x1="60" y1="115" x2="240" y2="115" stroke="#fff4cc" stroke-opacity="0.65" stroke-width="1.6"/>""",
    ),

    # ------------------------------------------------------------------
    # 67. FIEND FIRE — Attack (Rare)
    # Infernal dragon-like torrent of hellfire and burning horned skull
    # embers engulfing floating cards into a massive fireball.
    # ------------------------------------------------------------------
    "FIEND_FIRE": (
        """    <radialGradient id="a_fiend_fire_bg" cx="52%" cy="48%" r="68%">
      <stop offset="0%" stop-color="#c43308"/>
      <stop offset="48%" stop-color="#4d0b08"/>
      <stop offset="100%" stop-color="#110305"/>
    </radialGradient>
    <radialGradient id="a_fiend_fire_ball" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="28%" stop-color="#ffea66"/>
      <stop offset="62%" stop-color="#ff5e0a"/>
      <stop offset="100%" stop-color="#9e0e06" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_fiend_fire_torrent" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#991008"/>
      <stop offset="45%" stop-color="#ff4d0a"/>
      <stop offset="85%" stop-color="#ffd24d"/>
      <stop offset="100%" stop-color="#fff8cc"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_fiend_fire_bg)"/>
    <!-- Sweeping Dragon-Like Torrent of Hellfire -->
    <path d="M 28 214 C 54 148 92 104 148 94 C 194 86 226 68 258 58 C 234 114 218 158 176 184 C 134 210 74 214 28 214 Z" fill="url(#a_fiend_fire_torrent)" opacity="0.82"/>
    <circle cx="152" cy="134" r="66" fill="url(#a_fiend_fire_ball)"/>
    <!-- Floating Cards Being Engulfed into the Fireball -->
    <g>
      <polygon points="44,82 68,74 78,104 54,112" fill="#2e1112" stroke="#ffaa33" stroke-width="1.5"/>
      <path d="M 68 74 Q 82 78 78 104" fill="#ff5e0a" opacity="0.7"/>
      <polygon points="222,74 246,84 236,114 212,104" fill="#2e1112" stroke="#ffaa33" stroke-width="1.5"/>
      <path d="M 222 74 Q 210 88 212 104" fill="#ff5e0a" opacity="0.7"/>
      <polygon points="46,160 72,154 78,184 52,190" fill="#290e10" stroke="#ff7314" stroke-width="1.4"/>
      <polygon points="218,156 244,162 238,192 212,186" fill="#290e10" stroke="#ff7314" stroke-width="1.4"/>
      <!-- Fiery Suction Trails From Cards -->
      <path d="M 74 96 Q 102 108 124 120" fill="none" stroke="#ffe066" stroke-width="2" stroke-linecap="round"/>
      <path d="M 218 96 Q 194 110 176 122" fill="none" stroke="#ffe066" stroke-width="2" stroke-linecap="round"/>
      <path d="M 76 168 Q 104 156 126 148" fill="none" stroke="#ff8524" stroke-width="2" stroke-linecap="round"/>
      <path d="M 216 168 Q 192 156 174 148" fill="none" stroke="#ff8524" stroke-width="2" stroke-linecap="round"/>
    </g>
    <!-- Burning Horned Fiend Skull Inside the Fireball -->
    <path d="M 122 114 C 102 98 96 76 108 62 C 114 78 122 88 134 98 Z" fill="#ff6e14" stroke="#fff099" stroke-width="1.4"/>
    <path d="M 182 114 C 202 98 208 76 196 62 C 190 78 182 88 170 98 Z" fill="#ff6e14" stroke="#fff099" stroke-width="1.4"/>
    <path d="M 120 124 C 120 92 184 92 184 124 L 178 158 L 166 178 L 138 178 L 126 158 Z" fill="#ff3b05" stroke="#fff299" stroke-width="1.8"/>
    <path d="M 128 124 C 128 102 176 102 176 124 L 170 154 L 152 168 L 134 154 Z" fill="#ffb824" opacity="0.88"/>
    <!-- Fiend Blazing Eyes & Roaring Jaw -->
    <polygon points="130,126 146,132 138,138 128,133" fill="#2b0405"/>
    <polygon points="174,126 158,132 166,138 176,133" fill="#2b0405"/>
    <circle cx="137" cy="132" r="3" fill="#ffffff"/>
    <circle cx="167" cy="132" r="3" fill="#ffffff"/>
    <polygon points="136,154 144,168 152,156 160,168 168,154 162,174 142,174" fill="#260305"/>
    <!-- Swirling Hellfire Embers -->
    <circle cx="96" cy="134" r="3" fill="#fff299"/>
    <circle cx="208" cy="132" r="3" fill="#fff299"/>
    <circle cx="152" cy="70" r="3.2" fill="#ffffff"/>
    <circle cx="118" cy="196" r="2.6" fill="#ff8c24"/>
    <circle cx="186" cy="194" r="2.6" fill="#ff8c24"/>""",
    ),

    # ------------------------------------------------------------------
    # 68. BERSERK — Power (Rare) — OVAL MEDALLION
    # Unhinged roaring warrior mask surrounded by crackling crimson-orange
    # lightning, fractured armor, and fierce radiant energy.
    # ------------------------------------------------------------------
    "BERSERK": (
        """    <radialGradient id="a_berserk_bg" cx="50%" cy="50%" r="60%">
      <stop offset="0%" stop-color="#b81b0c"/>
      <stop offset="48%" stop-color="#4d080d"/>
      <stop offset="100%" stop-color="#120205"/>
    </radialGradient>
    <linearGradient id="a_berserk_mask" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#8a7c7a"/>
      <stop offset="45%" stop-color="#45393c"/>
      <stop offset="100%" stop-color="#171014"/>
    </linearGradient>
    <radialGradient id="a_berserk_rage" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffe878" stop-opacity="0.72"/>
      <stop offset="50%" stop-color="#ff3814" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#360408" stop-opacity="0"/>
    </radialGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_berserk_bg)"/>
    <!-- Fierce Spiky Radial Rage Energy -->
    <circle cx="150" cy="136" r="76" fill="url(#a_berserk_rage)"/>
    <polygon points="150,56 162,92 198,68 182,106 232,102 196,132 238,158 192,162 212,202 168,180 150,216 132,180 88,202 108,162 62,158 104,132 68,102 118,106 102,68 138,92" fill="#ff3b14" opacity="0.34"/>
    <!-- Crackling Crimson-Orange Lightning Bolts -->
    <polyline points="62,92 86,104 78,118 106,126" fill="none" stroke="#ffdd66" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
    <polyline points="238,92 214,104 222,118 194,126" fill="none" stroke="#ffdd66" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
    <polyline points="72,184 96,166 90,152 114,148" fill="none" stroke="#ff882b" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
    <polyline points="228,184 204,166 210,152 186,148" fill="none" stroke="#ff882b" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
    <!-- Unhinged Fractured Ironclad War Mask -->
    <path d="M 110 102 Q 150 76 190 102 L 196 154 L 174 190 L 150 202 L 126 190 L 104 154 Z" fill="url(#a_berserk_mask)" stroke="#ff6624" stroke-width="2"/>
    <!-- Jagged Broken Horn Stubs -->
    <polygon points="116,98 96,74 128,88" fill="#3a2f33" stroke="#ff8533" stroke-width="1.3"/>
    <polygon points="184,98 204,74 172,88" fill="#3a2f33" stroke="#ff8533" stroke-width="1.3"/>
    <!-- Molten Energy Cracks Splitting the Mask -->
    <path d="M 150 86 L 146 106 L 154 118 L 150 132" fill="none" stroke="#ffae2b" stroke-width="2.2"/>
    <path d="M 110 136 L 124 146 L 118 162" fill="none" stroke="#ff6614" stroke-width="2"/>
    <path d="M 190 136 L 176 146 L 182 162" fill="none" stroke="#ff6614" stroke-width="2"/>
    <!-- Blazing Manic Eyes -->
    <polygon points="118,118 144,128 136,136 120,130" fill="#1c0406" stroke="#ff7c1f" stroke-width="1.2"/>
    <polygon points="182,118 156,128 164,136 180,130" fill="#1c0406" stroke="#ff7c1f" stroke-width="1.2"/>
    <polygon points="122,122 140,129 134,133 123,128" fill="#fff8c4"/>
    <polygon points="178,122 160,129 166,133 177,128" fill="#fff8c4"/>
    <!-- Roaring Open Mask Maw & Jagged Grille Fangs -->
    <path d="M 122 156 Q 150 144 178 156 L 172 184 Q 150 194 128 184 Z" fill="#240408" stroke="#ff8524" stroke-width="1.6"/>
    <polygon points="130,156 136,170 142,154" fill="#ffe699"/>
    <polygon points="144,154 150,172 156,154" fill="#ffffff"/>
    <polygon points="158,154 164,170 170,156" fill="#ffe699"/>
    <polygon points="134,184 140,172 146,186" fill="#ff9e33"/>
    <polygon points="154,186 160,172 166,184" fill="#ff9e33"/>
    <!-- Flying Fractured Armor Chips -->
    <polygon points="88,124 98,118 96,130" fill="#635458" stroke="#ff8c2b" stroke-width="1"/>
    <polygon points="212,124 202,118 204,130" fill="#635458" stroke="#ff8c2b" stroke-width="1"/>""",
    ),

    # ------------------------------------------------------------------
    # 69. IMPERVIOUS — Skill (Rare)
    # Colossal radiant ornate golden-iron tower shield standing
    # unbreakable against a barrage of deflected fiery bolts.
    # ------------------------------------------------------------------
    "IMPERVIOUS": (
        """    <radialGradient id="a_impervious_bg" cx="50%" cy="48%" r="68%">
      <stop offset="0%" stop-color="#4d3d29"/>
      <stop offset="52%" stop-color="#1e2330"/>
      <stop offset="100%" stop-color="#0a0c12"/>
    </radialGradient>
    <linearGradient id="a_impervious_shield" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#6b768c"/>
      <stop offset="48%" stop-color="#353b4a"/>
      <stop offset="100%" stop-color="#171a24"/>
    </linearGradient>
    <linearGradient id="a_impervious_gold" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#fff6c7"/>
      <stop offset="45%" stop-color="#e6b03c"/>
      <stop offset="100%" stop-color="#784f10"/>
    </linearGradient>
    <radialGradient id="a_impervious_dome" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffe899" stop-opacity="0.45"/>
      <stop offset="65%" stop-color="#e09a24" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#1e2330" stop-opacity="0"/>
    </radialGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_impervious_bg)"/>
    <!-- Radiant Golden Aegis Energy Dome -->
    <ellipse cx="150" cy="136" rx="94" ry="76" fill="url(#a_impervious_dome)"/>
    <ellipse cx="150" cy="136" rx="84" ry="68" fill="none" stroke="#ffd866" stroke-opacity="0.38" stroke-width="2"/>
    <!-- Colossal Ornate Golden-Iron Tower Shield -->
    <path d="M 102 70 Q 150 56 198 70 L 204 150 Q 202 188 150 212 Q 98 188 96 150 Z" fill="url(#a_impervious_shield)" stroke="url(#a_impervious_gold)" stroke-width="4.2"/>
    <!-- Inner Filigree Frame -->
    <path d="M 112 80 Q 150 69 188 80 L 192 148 Q 190 178 150 198 Q 110 178 108 148 Z" fill="none" stroke="#f5cb62" stroke-opacity="0.72" stroke-width="1.6"/>
    <!-- Structural Cross Straps & Sunburst Boss -->
    <line x1="150" y1="68" x2="150" y2="202" stroke="url(#a_impervious_gold)" stroke-width="4"/>
    <line x1="104" y1="130" x2="196" y2="130" stroke="url(#a_impervious_gold)" stroke-width="4"/>
    <polygon points="150,104 160,122 178,130 160,138 150,156 140,138 122,130 140,122" fill="url(#a_impervious_gold)" stroke="#261808" stroke-width="1.3"/>
    <circle cx="150" cy="130" r="10" fill="#fff7cc" stroke="#8f5d12" stroke-width="1.5"/>
    <!-- Incoming Barrage of Fiery Bolts Deflected Off the Shield -->
    <!-- Left Bolts Ricocheting -->
    <line x1="34" y1="84" x2="96" y2="108" stroke="#ff4814" stroke-width="3" stroke-linecap="round"/>
    <line x1="96" y1="108" x2="64" y2="66" stroke="#ffdf70" stroke-width="2" stroke-linecap="round"/>
    <line x1="28" y1="146" x2="94" y2="140" stroke="#ff5e1a" stroke-width="3.2" stroke-linecap="round"/>
    <line x1="94" y1="140" x2="54" y2="178" stroke="#ffdf70" stroke-width="2" stroke-linecap="round"/>
    <!-- Right Bolts Ricocheting -->
    <line x1="266" y1="88" x2="204" y2="112" stroke="#ff4814" stroke-width="3" stroke-linecap="round"/>
    <line x1="204" y1="112" x2="240" y2="68" stroke="#ffdf70" stroke-width="2" stroke-linecap="round"/>
    <line x1="270" y1="158" x2="202" y2="148" stroke="#ff5e1a" stroke-width="3.2" stroke-linecap="round"/>
    <line x1="202" y1="148" x2="246" y2="188" stroke="#ffdf70" stroke-width="2" stroke-linecap="round"/>
    <!-- Brilliant Deflection Spark Bursts -->
    <g stroke="#ffffff" stroke-width="1.8" stroke-linecap="round">
      <circle cx="96" cy="108" r="5" fill="#fff6b8" stroke="none"/>
      <line x1="88" y1="108" x2="104" y2="108"/>
      <line x1="96" y1="100" x2="96" y2="116"/>
      <circle cx="94" cy="140" r="5.5" fill="#fff6b8" stroke="none"/>
      <line x1="86" y1="140" x2="102" y2="140"/>
      <line x1="94" y1="132" x2="94" y2="148"/>
      <circle cx="204" cy="112" r="5" fill="#fff6b8" stroke="none"/>
      <line x1="196" y1="112" x2="212" y2="112"/>
      <line x1="204" y1="104" x2="204" y2="120"/>
      <circle cx="202" cy="148" r="5.5" fill="#fff6b8" stroke="none"/>
      <line x1="194" y1="148" x2="210" y2="148"/>
      <line x1="202" y1="140" x2="202" y2="156"/>
    </g>""",
    ),

    # ------------------------------------------------------------------
    # 70. JUGGERNAUT — Power (Rare) — OVAL MEDALLION
    # Hulking spiked iron colossus helmet and massive pauldrons
    # radiating shockwave impact arcs and molten orange cracks.
    # ------------------------------------------------------------------
    "JUGGERNAUT": (
        """    <radialGradient id="a_juggernaut_bg" cx="50%" cy="52%" r="62%">
      <stop offset="0%" stop-color="#8c3211"/>
      <stop offset="50%" stop-color="#331512"/>
      <stop offset="100%" stop-color="#10080a"/>
    </radialGradient>
    <linearGradient id="a_juggernaut_armor" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#9ca3b0"/>
      <stop offset="45%" stop-color="#494c57"/>
      <stop offset="100%" stop-color="#1b1c24"/>
    </linearGradient>
    <linearGradient id="a_juggernaut_arc" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ff6614" stop-opacity="0.2"/>
      <stop offset="50%" stop-color="#ffe066" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#ff6614" stop-opacity="0.2"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_juggernaut_bg)"/>
    <!-- Radiating Shockwave Impact Arcs Above Colossus -->
    <path d="M 76 112 A 78 64 0 0 1 224 112" fill="none" stroke="url(#a_juggernaut_arc)" stroke-width="3"/>
    <path d="M 92 104 A 62 50 0 0 1 208 104" fill="none" stroke="#ff9d2e" stroke-opacity="0.72" stroke-width="2.2"/>
    <path d="M 62 124 A 92 74 0 0 1 238 124" fill="none" stroke="#ff5e14" stroke-opacity="0.45" stroke-width="1.8"/>
    <!-- Massive Spiked Iron Pauldrons -->
    <path d="M 52 214 Q 58 144 106 138 L 122 214 Z" fill="url(#a_juggernaut_armor)" stroke="#141114" stroke-width="2"/>
    <path d="M 248 214 Q 242 144 194 138 L 178 214 Z" fill="url(#a_juggernaut_armor)" stroke="#141114" stroke-width="2"/>
    <!-- Pauldron Spikes -->
    <polygon points="72,150 56,118 90,140" fill="#7c8291" stroke="#141114" stroke-width="1.5"/>
    <polygon points="94,140 88,112 108,136" fill="#9ca4b5" stroke="#141114" stroke-width="1.4"/>
    <polygon points="228,150 244,118 210,140" fill="#7c8291" stroke="#141114" stroke-width="1.5"/>
    <polygon points="206,140 212,112 192,136" fill="#9ca4b5" stroke="#141114" stroke-width="1.4"/>
    <!-- Heavy Gorget & Torso Plate -->
    <polygon points="104,164 196,164 206,216 94,216" fill="#2e303a" stroke="#120f12" stroke-width="1.8"/>
    <!-- Hulking Iron Colossus Helmet -->
    <path d="M 110 118 Q 112 82 150 80 Q 188 82 190 118 L 186 168 L 150 182 L 114 168 Z" fill="url(#a_juggernaut_armor)" stroke="#120f12" stroke-width="2"/>
    <!-- Central Helmet Crest Spike -->
    <polygon points="143,82 150,60 157,82" fill="#b8c0cf" stroke="#141114" stroke-width="1.3"/>
    <!-- Narrow Glowing Furnace Visor Slit -->
    <rect x="120" y="122" width="60" height="10" rx="3" fill="#170808" stroke="#ff8c24" stroke-width="1.3"/>
    <line x1="125" y1="127" x2="175" y2="127" stroke="#fff4a8" stroke-width="3.4" stroke-linecap="round"/>
    <!-- Molten Orange Furnace Cracks Across Armor Plates -->
    <path d="M 118 152 L 134 158 L 144 172" fill="none" stroke="#ff7a14" stroke-width="2.2" stroke-linecap="round"/>
    <path d="M 182 152 L 166 158 L 156 172" fill="none" stroke="#ff7a14" stroke-width="2.2" stroke-linecap="round"/>
    <path d="M 78 176 L 96 184 L 106 202" fill="none" stroke="#ff6614" stroke-width="2" stroke-linecap="round"/>
    <path d="M 222 176 L 204 184 L 194 202" fill="none" stroke="#ff6614" stroke-width="2" stroke-linecap="round"/>
    <!-- Heavy Helmet Rivets -->
    <circle cx="122" cy="106" r="3" fill="#cfd6e3" stroke="#171418" stroke-width="1"/>
    <circle cx="150" cy="96" r="3" fill="#cfd6e3" stroke="#171418" stroke-width="1"/>
    <circle cx="178" cy="106" r="3" fill="#cfd6e3" stroke="#171418" stroke-width="1"/>
    <circle cx="126" cy="144" r="2.8" fill="#a8b0bf" stroke="#171418" stroke-width="1"/>
    <circle cx="174" cy="144" r="2.8" fill="#a8b0bf" stroke="#171418" stroke-width="1"/>""",
    ),

    # ------------------------------------------------------------------
    # 71. BRUTALITY — Power (Rare) — OVAL MEDALLION
    # Jagged blood-stained iron gauntlet gripping a thorny crimson
    # heart/crystal radiating fierce red slash lines.
    # ------------------------------------------------------------------
    "BRUTALITY": (
        """    <radialGradient id="a_brutality_bg" cx="50%" cy="46%" r="62%">
      <stop offset="0%" stop-color="#8f0d20"/>
      <stop offset="50%" stop-color="#3b050f"/>
      <stop offset="100%" stop-color="#0f0205"/>
    </radialGradient>
    <linearGradient id="a_brutality_heart" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffb8c0"/>
      <stop offset="32%" stop-color="#ff1e38"/>
      <stop offset="72%" stop-color="#9e071a"/>
      <stop offset="100%" stop-color="#40030b"/>
    </linearGradient>
    <linearGradient id="a_brutality_gauntlet" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7c808f"/>
      <stop offset="48%" stop-color="#393b47"/>
      <stop offset="100%" stop-color="#17151c"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_brutality_bg)"/>
    <!-- Fierce Red Diagonal Slash Lines Ripping Across Background -->
    <polygon points="62,76 238,162 232,168 58,84" fill="#ff263d" opacity="0.65"/>
    <polygon points="238,76 62,162 68,168 242,84" fill="#ff263d" opacity="0.65"/>
    <polygon points="82,62 218,196 212,200 78,66" fill="#ff6e7c" opacity="0.45"/>
    <polygon points="218,62 82,196 88,200 222,66" fill="#ff6e7c" opacity="0.45"/>
    <!-- Glowing Faceted Crimson Heart Crystal -->
    <path d="M 150 156 L 114 118 L 122 86 L 144 82 L 150 96 L 156 82 L 178 86 L 186 118 Z" fill="url(#a_brutality_heart)" stroke="#2b0308" stroke-width="1.8"/>
    <!-- Crystal Facet Highlights -->
    <polygon points="122,86 144,82 150,96 134,116" fill="#ff8a96" opacity="0.55"/>
    <polygon points="150,96 178,86 168,118 150,152" fill="#d90f28" opacity="0.65"/>
    <line x1="150" y1="96" x2="150" y2="154" stroke="#ffd4d8" stroke-width="1.4" opacity="0.8"/>
    <!-- Metallic Thorns Wrapping the Heart -->
    <path d="M 110 104 Q 150 120 190 98" fill="none" stroke="#1b141a" stroke-width="3"/>
    <polygon points="126,108 118,96 132,102" fill="#2e242c"/>
    <polygon points="172,104 182,92 178,108" fill="#2e242c"/>
    <!-- Jagged Blood-Stained Iron Gauntlet Gripping From Below -->
    <path d="M 130 218 L 134 166 L 166 166 L 170 218 Z" fill="url(#a_brutality_gauntlet)" stroke="#140d12" stroke-width="1.8"/>
    <!-- Armored Palm & Spiked Claws Clenching the Crystal -->
    <path d="M 116 154 L 184 154 L 176 178 L 124 178 Z" fill="url(#a_brutality_gauntlet)" stroke="#140d12" stroke-width="1.6"/>
    <polygon points="116,154 106,122 120,112 128,150" fill="#4f5261" stroke="#140d12" stroke-width="1.4"/>
    <polygon points="132,154 128,118 140,112 144,154" fill="#636878" stroke="#140d12" stroke-width="1.4"/>
    <polygon points="156,154 160,112 172,118 168,154" fill="#636878" stroke="#140d12" stroke-width="1.4"/>
    <polygon points="184,154 194,122 180,112 172,150" fill="#4f5261" stroke="#140d12" stroke-width="1.4"/>
    <!-- Blood Stains & Glowing Droplets Running Down Gauntlet -->
    <path d="M 122 134 L 126 164 L 130 156" fill="none" stroke="#ff1f38" stroke-width="2.6" stroke-linecap="round"/>
    <path d="M 150 154 L 150 186" fill="none" stroke="#ff263d" stroke-width="3" stroke-linecap="round"/>
    <path d="M 176 138 L 172 166" fill="none" stroke="#ff1f38" stroke-width="2.4" stroke-linecap="round"/>
    <path d="M 150 192 C 146 200 146 206 150 208 C 154 206 154 200 150 192 Z" fill="#ff3348"/>
    <circle cx="116" cy="176" r="2.6" fill="#ff4759"/>
    <circle cx="184" cy="174" r="2.6" fill="#ff4759"/>""",
    ),

    # ------------------------------------------------------------------
    # 72. REAPER — Attack (Rare)
    # Sweeping grim curved crimson-steel war scythe slicing in a wide
    # arc, trailing glowing emerald-red life-stealing soul wisps.
    # ------------------------------------------------------------------
    "REAPER": (
        """    <radialGradient id="a_reaper_bg" cx="54%" cy="46%" r="70%">
      <stop offset="0%" stop-color="#3d1424"/>
      <stop offset="52%" stop-color="#17121e"/>
      <stop offset="100%" stop-color="#070a0d"/>
    </radialGradient>
    <linearGradient id="a_reaper_arc" x1="0%" y1="50%" x2="100%" y2="50%">
      <stop offset="0%" stop-color="#36f59e" stop-opacity="0.12"/>
      <stop offset="45%" stop-color="#4fffa8" stop-opacity="0.72"/>
      <stop offset="78%" stop-color="#ff2e4d" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="#ffe0e4"/>
    </linearGradient>
    <linearGradient id="a_reaper_blade" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffe0e4"/>
      <stop offset="30%" stop-color="#b8253b"/>
      <stop offset="72%" stop-color="#4a1622"/>
      <stop offset="100%" stop-color="#1a0a10"/>
    </linearGradient>
    <linearGradient id="a_reaper_wisp" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#4fffb0"/>
      <stop offset="55%" stop-color="#ff4d6a"/>
      <stop offset="100%" stop-color="#ff99a8" stop-opacity="0.2"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_reaper_bg)"/>
    <!-- Wide Sweeping Reaping Slash Crescent -->
    <path d="M 32 162 C 74 74 176 58 262 114 C 194 94 114 112 64 188 Z" fill="url(#a_reaper_arc)" opacity="0.82"/>
    <path d="M 38 166 C 84 84 180 68 260 114" fill="none" stroke="#e8fff5" stroke-width="2" opacity="0.85"/>
    <!-- Long Twisted Dark-Iron Scythe Haft -->
    <path d="M 68 220 Q 124 166 196 92 L 204 100 Q 134 174 82 224 Z" fill="#2b2129" stroke="#10090e" stroke-width="1.6"/>
    <line x1="78" y1="216" x2="198" y2="96" stroke="#7a5e70" stroke-width="1.4" opacity="0.65"/>
    <!-- Ornate Collar & Skull Mount -->
    <polygon points="184,84 214,82 212,110 188,104" fill="#5e4b59" stroke="#140a10" stroke-width="1.4"/>
    <circle cx="199" cy="95" r="5" fill="#ff3852" stroke="#ffe0e4" stroke-width="1.1"/>
    <!-- Enormous Curved Crimson-Steel War Scythe Blade -->
    <path d="M 198 84 C 148 56 84 68 46 118 C 94 90 146 88 188 112 Z" fill="url(#a_reaper_blade)" stroke="#1a060b" stroke-width="1.8"/>
    <path d="M 46 118 C 92 86 146 82 192 104" fill="none" stroke="#ffb8c2" stroke-width="2" opacity="0.9"/>
    <path d="M 96 86 C 134 76 168 82 192 96" fill="none" stroke="#ff2b45" stroke-width="2.4" opacity="0.8"/>
    <!-- Back Counter-Spike -->
    <polygon points="208,86 244,74 214,102" fill="#8c2638" stroke="#1a060b" stroke-width="1.3"/>
    <!-- Glowing Emerald-to-Crimson Life-Stealing Soul Wisps -->
    <path d="M 52 134 C 84 156 122 146 148 168 C 174 190 214 186 248 158" fill="none" stroke="url(#a_reaper_wisp)" stroke-width="4" stroke-linecap="round"/>
    <path d="M 78 162 C 118 176 154 152 188 168 C 212 180 236 170 256 144" fill="none" stroke="#4fffa8" stroke-opacity="0.72" stroke-width="2.4" stroke-linecap="round"/>
    <path d="M 102 184 C 136 196 176 184 214 196" fill="none" stroke="#ff3852" stroke-opacity="0.75" stroke-width="2.2" stroke-linecap="round"/>
    <!-- Soul Orb Motes -->
    <circle cx="88" cy="146" r="4.5" fill="#6effbc" opacity="0.9"/>
    <circle cx="152" cy="168" r="4" fill="#ff5972" opacity="0.9"/>
    <circle cx="222" cy="166" r="5" fill="#4fffa8" opacity="0.88"/>
    <circle cx="122" cy="126" r="2.6" fill="#a8ffd6"/>
    <circle cx="186" cy="144" r="3" fill="#ff8596"/>""",
    ),

    # ------------------------------------------------------------------
    # 73. EXHUME — Skill (Rare)
    # Glowing iron-gauntleted hand reaching up out of smoldering dark
    # ash and embers, clutching a resurrected luminous golden card.
    # ------------------------------------------------------------------
    "EXHUME": (
        """    <radialGradient id="a_exhume_bg" cx="50%" cy="38%" r="68%">
      <stop offset="0%" stop-color="#5e3e1c"/>
      <stop offset="50%" stop-color="#261a1c"/>
      <stop offset="100%" stop-color="#0d0a0e"/>
    </radialGradient>
    <radialGradient id="a_exhume_cardglow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="32%" stop-color="#ffe680" stop-opacity="0.88"/>
      <stop offset="70%" stop-color="#ff9924" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#261a1c" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="a_exhume_card" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="35%" stop-color="#ffea8a"/>
      <stop offset="80%" stop-color="#e09a24"/>
      <stop offset="100%" stop-color="#9e540d"/>
    </linearGradient>
    <linearGradient id="a_exhume_hand" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#b8a898"/>
      <stop offset="45%" stop-color="#574d52"/>
      <stop offset="100%" stop-color="#211c21"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_exhume_bg)"/>
    <!-- Rising Resurrection Light Beams -->
    <polygon points="122,50 178,50 198,196 102,196" fill="#ffdf78" opacity="0.14"/>
    <polygon points="136,50 164,50 174,186 126,186" fill="#fff5ba" opacity="0.18"/>
    <circle cx="150" cy="102" r="64" fill="url(#a_exhume_cardglow)"/>
    <!-- Resurrected Luminous Golden Card -->
    <g transform="rotate(-6 150 104)">
      <rect x="122" y="64" width="56" height="78" rx="5" fill="url(#a_exhume_card)" stroke="#ffffff" stroke-width="2"/>
      <rect x="128" y="70" width="44" height="66" rx="3" fill="none" stroke="#8f4a0c" stroke-width="1.3"/>
      <!-- Card Inner Emblem -->
      <polygon points="150,80 162,102 150,124 138,102" fill="#fff8d6" stroke="#c97414" stroke-width="1.3"/>
      <circle cx="150" cy="102" r="5" fill="#ff7314"/>
    </g>
    <!-- Iron-Gauntleted Hand Reaching Up From Ash -->
    <g>
      <!-- Armored Wrist & Forearm -->
      <polygon points="132,208 136,158 164,158 168,208" fill="url(#a_exhume_hand)" stroke="#171217" stroke-width="1.6"/>
      <!-- Gauntlet Palm -->
      <path d="M 124 138 L 176 138 L 168 166 L 132 166 Z" fill="url(#a_exhume_hand)" stroke="#ffcb66" stroke-width="1.3"/>
      <!-- Armored Fingers Clutching Bottom Edge of Card -->
      <rect x="120" y="114" width="11" height="32" rx="4" fill="#4f464d" stroke="#ffd878" stroke-width="1.2"/>
      <rect x="134" y="118" width="11" height="28" rx="4" fill="#5e545c" stroke="#ffd878" stroke-width="1.2"/>
      <rect x="155" y="118" width="11" height="28" rx="4" fill="#5e545c" stroke="#ffd878" stroke-width="1.2"/>
      <rect x="169" y="114" width="11" height="32" rx="4" fill="#4f464d" stroke="#ffd878" stroke-width="1.2"/>
      <!-- Thumb Gripping Front -->
      <path d="M 134 148 Q 148 134 166 138 L 162 152 Q 146 154 134 148 Z" fill="#6b5e66" stroke="#ffe499" stroke-width="1.3"/>
    </g>
    <!-- Mounded Smoldering Dark Ash Heap & Glowing Ember Cracks -->
    <path d="M 24 202 Q 66 178 108 190 Q 150 176 194 190 Q 238 178 276 200 L 276 224 L 24 224 Z" fill="#1f181b" stroke="#0d090b" stroke-width="1.6"/>
    <path d="M 48 214 Q 96 196 150 206 Q 204 196 254 214 L 276 224 L 24 224 Z" fill="#140f12"/>
    <path d="M 76 196 Q 94 204 114 200" fill="none" stroke="#ff6614" stroke-width="2" stroke-linecap="round"/>
    <path d="M 186 200 Q 206 204 224 196" fill="none" stroke="#ff6614" stroke-width="2" stroke-linecap="round"/>
    <path d="M 122 212 Q 150 206 178 212" fill="none" stroke="#ff9d24" stroke-width="2.2" stroke-linecap="round"/>
    <!-- Floating Ash Cinders & Golden Motes -->
    <circle cx="96" cy="96" r="2.8" fill="#ffe680"/>
    <circle cx="204" cy="92" r="2.8" fill="#ffe680"/>
    <circle cx="84" cy="148" r="2.4" fill="#ff8524"/>
    <circle cx="216" cy="144" r="2.4" fill="#ff8524"/>
    <circle cx="110" cy="72" r="2" fill="#ffffff"/>
    <circle cx="192" cy="74" r="2" fill="#ffffff"/>""",
    ),

    # ------------------------------------------------------------------
    # 74. OFFERING — Skill (Rare)
    # Ornate golden sacrificial chalice overflowing with glowing crimson
    # blood beneath a hovering ritual dagger and rising bright energy flames.
    # ------------------------------------------------------------------
    "OFFERING": (
        """    <radialGradient id="a_offering_bg" cx="50%" cy="48%" r="68%">
      <stop offset="0%" stop-color="#6e121c"/>
      <stop offset="50%" stop-color="#2b0710"/>
      <stop offset="100%" stop-color="#0c0206"/>
    </radialGradient>
    <linearGradient id="a_offering_gold" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#8c5810"/>
      <stop offset="35%" stop-color="#ffe478"/>
      <stop offset="65%" stop-color="#e09e24"/>
      <stop offset="100%" stop-color="#663c08"/>
    </linearGradient>
    <linearGradient id="a_offering_flame" x1="0%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#ff2e1f"/>
      <stop offset="48%" stop-color="#ff991f"/>
      <stop offset="85%" stop-color="#fff099"/>
      <stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>
    <linearGradient id="a_offering_dagger" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#9ca6b8"/>
      <stop offset="50%" stop-color="#ffffff"/>
      <stop offset="100%" stop-color="#5e6473"/>
    </linearGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_offering_bg)"/>
    <!-- Rising Bright Energy Flames Around the Ritual -->
    <path d="M 96 196 Q 74 146 102 104 Q 112 124 124 88 Q 138 106 150 58 Q 162 106 176 88 Q 188 124 198 104 Q 226 146 204 196 Z" fill="url(#a_offering_flame)" opacity="0.46"/>
    <path d="M 114 190 Q 98 152 122 116 Q 136 130 150 76 Q 164 130 178 116 Q 202 152 186 190 Z" fill="#ffdf70" opacity="0.34"/>
    <!-- Shadowed Altar Pedestal -->
    <polygon points="74,208 226,208 240,224 60,224" fill="#211317" stroke="#0d0608" stroke-width="1.5"/>
    <!-- Ornate Golden Sacrificial Chalice -->
    <g>
      <!-- Base & Stem -->
      <path d="M 116 208 Q 150 194 184 208 Z" fill="url(#a_offering_gold)" stroke="#2e1805" stroke-width="1.5"/>
      <rect x="143" y="172" width="14" height="30" fill="url(#a_offering_gold)" stroke="#2e1805" stroke-width="1.3"/>
      <ellipse cx="150" cy="186" rx="11" ry="5" fill="#ffe680" stroke="#472608" stroke-width="1.2"/>
      <!-- Cup Bowl -->
      <path d="M 106 128 L 194 128 Q 190 174 150 176 Q 110 174 106 128 Z" fill="url(#a_offering_gold)" stroke="#2e1805" stroke-width="1.7"/>
      <ellipse cx="150" cy="128" rx="44" ry="8.5" fill="#780714" stroke="#ffe680" stroke-width="1.8"/>
      <!-- Glowing Crimson Blood Pool -->
      <ellipse cx="150" cy="128" rx="37" ry="6" fill="#ff1f38"/>
      <ellipse cx="150" cy="127" rx="22" ry="3" fill="#ff8a96" opacity="0.8"/>
      <!-- Chalice Ruby Gem -->
      <polygon points="150,144 157,154 150,164 143,154" fill="#ff1a35" stroke="#fff0a8" stroke-width="1.2"/>
      <!-- Overflowing Blood Cascades Down the Golden Rim -->
      <path d="M 122 132 C 120 148 122 162 126 168 C 130 162 128 148 130 133 Z" fill="#e61229"/>
      <path d="M 172 133 C 170 150 172 166 176 172 C 180 166 178 150 178 132 Z" fill="#e61229"/>
      <path d="M 134 134 C 133 142 135 148 138 150 C 141 148 140 142 140 134 Z" fill="#ff3348"/>
    </g>
    <!-- Hovering Ritual Dagger Above Chalice -->
    <g>
      <polygon points="150,114 142,84 150,76 158,84" fill="url(#a_offering_dagger)" stroke="#1f1418" stroke-width="1.3"/>
      <line x1="150" y1="80" x2="150" y2="110" stroke="#ff2b40" stroke-width="1.8"/>
      <path d="M 132 78 L 168 78 L 164 84 L 136 84 Z" fill="url(#a_offering_gold)" stroke="#2e1805" stroke-width="1.2"/>
      <rect x="146" y="60" width="8" height="18" rx="2" fill="#4f0d16" stroke="#26060a" stroke-width="1.1"/>
      <circle cx="150" cy="58" r="4.5" fill="#ffe066" stroke="#2e1805" stroke-width="1.1"/>
    </g>
    <!-- Falling Ritual Blood Drop -->
    <path d="M 150 116 C 147 121 147 124 150 125 C 153 124 153 121 150 116 Z" fill="#ff3b4f"/>
    <!-- Radiant Energy Sparks -->
    <circle cx="96" cy="98" r="2.8" fill="#fff099"/>
    <circle cx="204" cy="98" r="2.8" fill="#fff099"/>
    <circle cx="82" cy="148" r="2.4" fill="#ff8c24"/>
    <circle cx="218" cy="148" r="2.4" fill="#ff8c24"/>""",
    ),

    # ------------------------------------------------------------------
    # 75. IMMOLATE — Attack (Rare)
    # Cataclysmic towering eruption of white-hot magma and roaring
    # inferno flames consuming the entire battlefield with floating ash cinders.
    # ------------------------------------------------------------------
    "IMMOLATE": (
        """    <radialGradient id="a_immolate_bg" cx="50%" cy="62%" r="72%">
      <stop offset="0%" stop-color="#ffaa1a"/>
      <stop offset="38%" stop-color="#a81d08"/>
      <stop offset="76%" stop-color="#360708"/>
      <stop offset="100%" stop-color="#120204"/>
    </radialGradient>
    <linearGradient id="a_immolate_pillar" x1="0%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="28%" stop-color="#fff080"/>
      <stop offset="62%" stop-color="#ff5e0a"/>
      <stop offset="100%" stop-color="#a80e06"/>
    </linearGradient>
    <radialGradient id="a_immolate_core" cx="50%" cy="64%" r="48%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="38%" stop-color="#ffe870" stop-opacity="0.92"/>
      <stop offset="76%" stop-color="#ff4800" stop-opacity="0.48"/>
      <stop offset="100%" stop-color="#4d0804" stop-opacity="0"/>
    </radialGradient>""",
        """    <rect x="24" y="50" width="252" height="174" fill="url(#a_immolate_bg)"/>
    <!-- Pyroclastic Inferno Clouds Rolling Across Top -->
    <path d="M 24 96 Q 66 54 114 74 Q 150 48 186 74 Q 234 54 276 96 L 276 50 L 24 50 Z" fill="#470b08" opacity="0.88"/>
    <path d="M 42 108 Q 84 68 128 84 Q 150 56 172 84 Q 216 68 258 108 Q 212 94 150 96 Q 88 94 42 108 Z" fill="#b82408" opacity="0.72"/>
    <!-- Colossal Towering Magma & Inferno Flame Eruption -->
    <circle cx="150" cy="148" r="88" fill="url(#a_immolate_core)"/>
    <path d="M 74 224 Q 62 162 88 120 Q 98 136 106 96 Q 116 112 128 66 Q 140 86 150 54 Q 160 86 172 66 Q 184 112 194 96 Q 202 136 212 120 Q 238 162 226 224 Z" fill="#e63906" opacity="0.92"/>
    <path d="M 96 224 Q 88 168 110 124 Q 122 138 130 92 Q 142 104 150 66 Q 158 104 170 92 Q 178 138 190 124 Q 212 168 204 224 Z" fill="url(#a_immolate_pillar)"/>
    <!-- White-Hot Incandescent Magma Core -->
    <path d="M 118 224 Q 114 172 132 134 Q 142 104 150 86 Q 158 104 168 134 Q 186 172 182 224 Z" fill="#fff9cc" opacity="0.92"/>
    <ellipse cx="150" cy="196" rx="48" ry="26" fill="#ffffff" opacity="0.88"/>
    <!-- Searing Lava Arcs Blasting Outward -->
    <path d="M 122 168 Q 76 122 44 148" fill="none" stroke="#ffae2b" stroke-width="3" stroke-linecap="round"/>
    <path d="M 178 168 Q 224 122 256 148" fill="none" stroke="#ffae2b" stroke-width="3" stroke-linecap="round"/>
    <path d="M 134 134 Q 94 84 62 96" fill="none" stroke="#ffe066" stroke-width="2.2" stroke-linecap="round"/>
    <path d="M 166 134 Q 206 84 238 96" fill="none" stroke="#ffe066" stroke-width="2.2" stroke-linecap="round"/>
    <!-- Shattered Blackened Battlefield Horizon Silhouettes -->
    <polygon points="24,224 24,186 54,196 86,210 106,224" fill="#170607" stroke="#ff6614" stroke-width="1.2"/>
    <polygon points="276,224 276,186 246,196 214,210 194,224" fill="#170607" stroke="#ff6614" stroke-width="1.2"/>
    <!-- Floating Ash Cinders & Glowing Charred Embers -->
    <circle cx="52" cy="84" r="3" fill="#ffdf66"/>
    <circle cx="248" cy="82" r="3" fill="#ffdf66"/>
    <circle cx="72" cy="126" r="2.6" fill="#ff8524"/>
    <circle cx="228" cy="126" r="2.6" fill="#ff8524"/>
    <circle cx="44" cy="166" r="2.4" fill="#ff5514"/>
    <circle cx="256" cy="166" r="2.4" fill="#ff5514"/>
    <polygon points="88,76 96,72 94,80" fill="#210808" stroke="#ff9924" stroke-width="0.9"/>
    <polygon points="212,76 204,72 206,80" fill="#210808" stroke="#ff9924" stroke-width="0.9"/>
    <circle cx="114" cy="64" r="2.2" fill="#fff5b8"/>
    <circle cx="186" cy="64" r="2.2" fill="#fff5b8"/>""",
    ),
}
