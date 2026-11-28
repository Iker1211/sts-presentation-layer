// Bespoke Act 1 Slay the Spire Enemy & Boss SVG Sprites (viewBox="0 0 220 240", facing left)

export function wrapMonster(p, cls, label, defs, body, shadowRx = 66, shadowCy = 218) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 240" class="monster-svg ${cls}" role="img" aria-label="${label}">
  <defs>
    <radialGradient id="${p}_sh" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#070407" stop-opacity="0.72"/>
      <stop offset="70%" stop-color="#070407" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#070407" stop-opacity="0"/>
    </radialGradient>
    ${defs}
  </defs>
  <g class="monster-root">
    <ellipse cx="110" cy="${shadowCy}" rx="${shadowRx}" ry="12" fill="url(#${p}_sh)"/>
    <g class="monster-body">
      ${body}
    </g>
  </g>
</svg>`;
}

export function renderAct1Monster(key, p, label) {
  if (key === 'CULTIST') {
    return wrapMonster(p, 'm-cultist', label, `
      <linearGradient id="${p}_robe" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#3c528f"/><stop offset="52%" stop-color="#222f5c"/><stop offset="100%" stop-color="#10152e"/>
      </linearGradient>
      <linearGradient id="${p}_beak" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#f2e6cf"/><stop offset="100%" stop-color="#9e8f75"/>
      </linearGradient>
      <radialGradient id="${p}_aura" cx="50%" cy="46%" r="50%">
        <stop offset="0%" stop-color="#6ef0ff" stop-opacity="0.32"/><stop offset="100%" stop-color="#14325e" stop-opacity="0"/>
      </radialGradient>
    `, `
      <ellipse cx="112" cy="122" rx="74" ry="80" fill="url(#${p}_aura)"/>
      <!-- Flowing Ritual Robe & Hood -->
      <path d="M 88 86 L 142 86 L 164 214 L 138 206 L 116 218 L 94 206 L 68 214 Z" fill="url(#${p}_robe)" stroke="#0c0f1f" stroke-width="2.4" stroke-linejoin="round"/>
      <path d="M 102 92 L 106 212 M 130 92 L 140 208" stroke="#111936" stroke-width="2" opacity="0.7"/>
      <!-- Raised Wide Sleeves & Ritual Hands -->
      <path d="M 94 102 L 46 84 L 40 124 L 84 134 Z" fill="url(#${p}_robe)" stroke="#0c0f1f" stroke-width="2.2" stroke-linejoin="round"/>
      <path d="M 46 86 L 34 72 L 42 74 L 40 64 L 50 76 L 54 88 Z" fill="#181c2b" stroke="#0b0d17" stroke-width="1.5"/>
      <path d="M 138 102 L 178 82 L 184 122 L 144 136 Z" fill="url(#${p}_robe)" stroke="#0c0f1f" stroke-width="2.2" stroke-linejoin="round"/>
      <path d="M 178 84 L 190 68 L 182 74 L 184 62 L 174 76 Z" fill="#181c2b" stroke="#0b0d17" stroke-width="1.5"/>
      <!-- Gold Ritual Sash -->
      <path d="M 92 126 Q 116 138 142 126 L 144 138 Q 116 150 90 138 Z" fill="#d9a441" stroke="#1c1106" stroke-width="1.6"/>
      <!-- Feathered Crow Hood & Mask -->
      <path d="M 76 68 C 82 32 138 28 148 64 L 152 96 L 80 96 Z" fill="url(#${p}_robe)" stroke="#0c0f1f" stroke-width="2.4" stroke-linejoin="round"/>
      <!-- Crow Head Feathers -->
      <path d="M 122 36 L 142 20 L 136 42 L 154 32 L 144 52" fill="#233163" stroke="#0c0f1f" stroke-width="1.8" stroke-linejoin="round"/>
      <!-- Curved Crow Beak Facing Left -->
      <path d="M 88 64 L 44 74 L 86 84 Z" fill="url(#${p}_beak)" stroke="#141210" stroke-width="2" stroke-linejoin="round"/>
      <path d="M 54 74 L 86 76" stroke="#332c24" stroke-width="1.5"/>
      <!-- Glowing Cyan Cultist Eye -->
      <circle cx="96" cy="64" r="9" fill="#090d1a" stroke="#5c7bd1" stroke-width="1.4"/>
      <circle cx="94" cy="64" r="4.5" fill="#6ef0ff"/>
      <circle cx="93" cy="63" r="1.8" fill="#ffffff"/>
      <!-- Floating Ritual Sparkles -->
      <circle cx="42" cy="56" r="2.6" fill="#7df2ff"/>
      <circle cx="182" cy="54" r="2.4" fill="#7df2ff"/>
      <circle cx="114" cy="24" r="2.2" fill="#ffd973"/>
    `, 58);
  }

  if (key === 'JAW_WORM') {
    return wrapMonster(p, 'm-jaw-worm', label, `
      <linearGradient id="${p}_body" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#8b7d9e"/><stop offset="52%" stop-color="#524766"/><stop offset="100%" stop-color="#261f33"/>
      </linearGradient>
      <linearGradient id="${p}_belly" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" stop-color="#b5a3bf"/><stop offset="100%" stop-color="#695a78"/>
      </linearGradient>
    `, `
      <!-- Segmented Armored Worm Body (Right to Left) -->
      <ellipse cx="164" cy="176" rx="34" ry="30" fill="url(#${p}_body)" stroke="#140f1c" stroke-width="2.4"/>
      <ellipse cx="134" cy="166" rx="38" ry="36" fill="url(#${p}_body)" stroke="#140f1c" stroke-width="2.4"/>
      <ellipse cx="98" cy="154" rx="44" ry="42" fill="url(#${p}_body)" stroke="#140f1c" stroke-width="2.4"/>
      <!-- Dorsal Spikes -->
      <polygon points="94,114 104,86 116,114" fill="#3a2f4d" stroke="#140f1c" stroke-width="2"/>
      <polygon points="126,132 140,104 150,136" fill="#3a2f4d" stroke="#140f1c" stroke-width="2"/>
      <polygon points="158,148 174,126 178,154" fill="#3a2f4d" stroke="#140f1c" stroke-width="2"/>
      <!-- Stubby Claws -->
      <path d="M 80 192 L 68 212 L 88 212 Z M 116 196 L 108 216 L 128 216 Z M 154 200 L 148 216 L 166 216 Z" fill="#322842" stroke="#140f1c" stroke-width="2"/>
      <!-- Gaping Circular Multi-Fanged Maw Facing Left -->
      <ellipse cx="64" cy="154" rx="28" ry="36" fill="#4f121e" stroke="#140a10" stroke-width="2.5"/>
      <ellipse cx="60" cy="154" rx="18" ry="26" fill="#1c0409"/>
      <!-- Jagged Razor Fangs -->
      <polygon points="44,132 62,140 48,148" fill="#f0e8d8" stroke="#1c0d10" stroke-width="1.3"/>
      <polygon points="42,152 60,156 44,164" fill="#f0e8d8" stroke="#1c0d10" stroke-width="1.3"/>
      <polygon points="48,172 64,170 54,184" fill="#f0e8d8" stroke="#1c0d10" stroke-width="1.3"/>
      <polygon points="78,126 68,142 84,138" fill="#f0e8d8" stroke="#1c0d10" stroke-width="1.3"/>
      <polygon points="82,166 68,166 80,182" fill="#f0e8d8" stroke="#1c0d10" stroke-width="1.3"/>
      <!-- Fierce Glowing Yellow Eye -->
      <circle cx="94" cy="136" r="8" fill="#180e24" stroke="#d9c6e8" stroke-width="1.4"/>
      <circle cx="92" cy="136" r="4.2" fill="#ffe159"/>
      <circle cx="91" cy="135" r="1.5" fill="#140c14"/>
    `, 74);
  }

  if (key === 'RED_LOUSE' || key === 'GREEN_LOUSE') {
    const isRed = key === 'RED_LOUSE';
    const c1 = isRed ? '#d94538' : '#73bf4b';
    const c2 = isRed ? '#8a1b19' : '#3b7528';
    const c3 = isRed ? '#3d090b' : '#183611';
    const eye = isRed ? '#ffe478' : '#d6ff66';
    return wrapMonster(p, isRed ? 'm-red-louse' : 'm-green-louse', label, `
      <radialGradient id="${p}_shl" cx="44%" cy="32%" r="65%">
        <stop offset="0%" stop-color="${c1}"/><stop offset="58%" stop-color="${c2}"/><stop offset="100%" stop-color="${c3}"/>
      </radialGradient>
    `, `
      <!-- Stubby Pillbug Legs -->
      <path d="M 76 196 L 68 214 M 98 198 L 94 216 M 126 198 L 128 216 M 152 194 L 160 212" stroke="#1c1214" stroke-width="6" stroke-linecap="round"/>
      <!-- Curved Feelers / Antennae -->
      <path d="M 64 166 Q 36 144 34 116" fill="none" stroke="${c1}" stroke-width="3.2" stroke-linecap="round"/>
      <path d="M 72 158 Q 48 130 56 106" fill="none" stroke="${c2}" stroke-width="2.6" stroke-linecap="round"/>
      <!-- Domed Segmented Carapace -->
      <path d="M 52 192 C 50 124 94 102 138 110 C 174 118 186 154 180 194 C 146 204 82 204 52 192 Z" fill="url(#${p}_shl)" stroke="#140a0c" stroke-width="2.6" stroke-linejoin="round"/>
      <!-- Shell Segment Ridges -->
      <path d="M 96 114 C 92 146 92 174 98 198" fill="none" stroke="#140a0c" stroke-width="2.4"/>
      <path d="M 128 112 C 128 146 130 174 134 198" fill="none" stroke="#140a0c" stroke-width="2.4"/>
      <path d="M 156 122 C 160 150 162 174 160 194" fill="none" stroke="#140a0c" stroke-width="2.2"/>
      <!-- Specular Shell Highlights -->
      <path d="M 78 134 Q 108 118 144 124" fill="none" stroke="#ffffff" stroke-opacity="0.28" stroke-width="4" stroke-linecap="round"/>
      <!-- Beady Eyes & Mandibles -->
      <circle cx="68" cy="170" r="6.5" fill="#12080a"/>
      <circle cx="66.5" cy="169" r="3.4" fill="${eye}"/>
      <circle cx="84" cy="174" r="5.5" fill="#12080a"/>
      <circle cx="82.8" cy="173" r="2.8" fill="${eye}"/>
      <path d="M 56 186 L 68 192 L 76 186" fill="none" stroke="#12080a" stroke-width="2.2" stroke-linecap="round"/>
    `, 66);
  }

  if (key.startsWith('ACID_SLIME') || key.startsWith('SPIKE_SLIME')) {
    const isAcid = key.startsWith('ACID_SLIME');
    const sc = key.endsWith('_S') ? 0.62 : key.endsWith('_M') ? 0.82 : 1.0;
    const c1 = isAcid ? '#a6ff4d' : '#8578a8';
    const c2 = isAcid ? '#45a825' : '#4a3d6e';
    const c3 = isAcid ? '#164512' : '#1b142e';
    const eyeCol = isAcid ? '#fff475' : '#7ef0ff';
    const spikes = isAcid ? `
      <!-- Bubbling Acid Pores -->
      <circle cx="132" cy="126" r="10" fill="#c7ff78" fill-opacity="0.45" stroke="#1e5415" stroke-width="1.6"/>
      <circle cx="152" cy="154" r="7" fill="#c7ff78" fill-opacity="0.45" stroke="#1e5415" stroke-width="1.4"/>
      <circle cx="106" cy="96" r="6" fill="#9eff4d" stroke="#184712" stroke-width="1.6"/>
      <circle cx="144" cy="100" r="4.5" fill="#9eff4d" stroke="#184712" stroke-width="1.4"/>
    ` : `
      <!-- Razor Crystalline Slime Spikes -->
      <polygon points="74,122 52,86 92,108" fill="#a89ec9" stroke="#140f24" stroke-width="2"/>
      <polygon points="104,104 108,64 126,104" fill="#c4bce3" stroke="#140f24" stroke-width="2"/>
      <polygon points="134,110 162,78 156,124" fill="#a89ec9" stroke="#140f24" stroke-width="2"/>
      <polygon points="164,136 194,120 176,156" fill="#8b7fb3" stroke="#140f24" stroke-width="2"/>
    `;
    return wrapMonster(p, isAcid ? 'm-acid-slime' : 'm-spike-slime', label, `
      <radialGradient id="${p}_sl" cx="42%" cy="34%" r="68%">
        <stop offset="0%" stop-color="${c1}"/><stop offset="52%" stop-color="${c2}"/><stop offset="100%" stop-color="${c3}"/>
      </radialGradient>
    `, `
      <g transform="translate(110,214) scale(${sc}) translate(-110,-214)">
        ${spikes}
        <path d="M 42 198 C 36 146 72 98 116 100 C 162 102 188 148 182 198 C 164 214 140 206 116 212 C 90 216 64 214 42 198 Z" fill="url(#${p}_sl)" stroke="#101812" stroke-width="2.6" stroke-linejoin="round"/>
        <path d="M 68 128 Q 98 112 134 122" fill="none" stroke="#ffffff" stroke-opacity="0.34" stroke-width="5" stroke-linecap="round"/>
        <!-- Glowing Eyes & Dripping Grin -->
        <ellipse cx="78" cy="158" rx="9" ry="11" fill="#0d120f"/>
        <ellipse cx="76" cy="158" rx="4.5" ry="6" fill="${eyeCol}"/>
        <ellipse cx="108" cy="158" rx="9" ry="11" fill="#0d120f"/>
        <ellipse cx="106" cy="158" rx="4.5" ry="6" fill="${eyeCol}"/>
        <path d="M 66 184 Q 90 196 114 182" fill="none" stroke="#0c140e" stroke-width="3.2" stroke-linecap="round"/>
      </g>
    `, Math.round(70 * sc));
  }

  if (key === 'FUNGI_BEAST') {
    return wrapMonster(p, 'm-fungi-beast', label, `
      <linearGradient id="${p}_cap" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" stop-color="#c95cff"/><stop offset="58%" stop-color="#7d22a8"/><stop offset="100%" stop-color="#360c4d"/>
      </linearGradient>
      <linearGradient id="${p}_fur" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#5e5266"/><stop offset="100%" stop-color="#221c29"/>
      </linearGradient>
    `, `
      <!-- Floating Spore Cloud Particles -->
      <circle cx="62" cy="76" r="5" fill="#d98cff" opacity="0.55"/>
      <circle cx="152" cy="64" r="6" fill="#9eff78" opacity="0.45"/>
      <circle cx="176" cy="96" r="4" fill="#d98cff" opacity="0.55"/>
      <!-- Hunched Beast Legs & Torso -->
      <path d="M 68 176 L 56 214 L 74 214 L 84 184 M 140 176 L 154 214 L 172 214 L 158 176" fill="#2c2436" stroke="#110c17" stroke-width="2.4" stroke-linejoin="round"/>
      <ellipse cx="114" cy="166" rx="54" ry="34" fill="url(#${p}_fur)" stroke="#110c17" stroke-width="2.4"/>
      <!-- Oversized Bioluminescent Mushroom Caps on Back -->
      <rect x="108" y="102" width="16" height="42" rx="4" fill="#dfd2c0" stroke="#18101c" stroke-width="2"/>
      <path d="M 68 112 C 68 62 162 62 162 112 Z" fill="url(#${p}_cap)" stroke="#180824" stroke-width="2.4" stroke-linejoin="round"/>
      <circle cx="94" cy="88" r="6" fill="#e5b8ff"/>
      <circle cx="122" cy="80" r="7.5" fill="#9eff78" opacity="0.85"/>
      <circle cx="144" cy="96" r="5" fill="#e5b8ff"/>
      <!-- Smaller Side Mushroom -->
      <rect x="150" y="124" width="11" height="24" rx="3" fill="#d4c4b2" stroke="#18101c" stroke-width="1.8"/>
      <path d="M 134 128 C 134 102 178 102 178 128 Z" fill="url(#${p}_cap)" stroke="#180824" stroke-width="2"/>
      <!-- Beast Head Facing Left -->
      <path d="M 46 154 C 48 134 78 134 86 156 L 82 184 L 46 178 Z" fill="url(#${p}_fur)" stroke="#110c17" stroke-width="2.3" stroke-linejoin="round"/>
      <circle cx="62" cy="156" r="5.5" fill="#ff7442"/>
      <circle cx="61" cy="155" r="2.2" fill="#fff4b8"/>
      <path d="M 48 174 L 56 168 L 62 176 L 70 169" fill="none" stroke="#f0e6d8" stroke-width="2"/>
    `, 68);
  }

  if (key === 'GREMLIN_NOB') {
    return wrapMonster(p, 'm-gremlin-nob', label, `
      <linearGradient id="${p}_skin" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#d9483b"/><stop offset="55%" stop-color="#8c1c1c"/><stop offset="100%" stop-color="#3b090c"/>
      </linearGradient>
      <linearGradient id="${p}_club" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#8f5d38"/><stop offset="100%" stop-color="#30180b"/>
      </linearGradient>
    `, `
      <!-- Massive Spiked Bone-and-Iron Greatclub (Left Side) -->
      <g>
        <polygon points="56,144 26,48 56,36 74,136" fill="url(#${p}_club)" stroke="#140806" stroke-width="2.4" stroke-linejoin="round"/>
        <polygon points="32,68 14,58 38,54" fill="#d9dfe8" stroke="#140806" stroke-width="1.6"/>
        <polygon points="48,54 66,34 62,62" fill="#d9dfe8" stroke="#140806" stroke-width="1.6"/>
        <polygon points="40,94 18,90 44,82" fill="#d9dfe8" stroke="#140806" stroke-width="1.6"/>
        <line x1="36" y1="82" x2="62" y2="74" stroke="#5c6673" stroke-width="5"/>
      </g>
      <!-- Hulking Legs -->
      <path d="M 88 164 L 74 218 L 100 218 L 110 174 M 136 164 L 154 218 L 178 218 L 160 166" fill="url(#${p}_skin)" stroke="#170608" stroke-width="2.5" stroke-linejoin="round"/>
      <!-- Massive Muscular Torso -->
      <path d="M 72 86 C 84 64 156 64 170 92 L 166 168 L 80 168 Z" fill="url(#${p}_skin)" stroke="#170608" stroke-width="2.6" stroke-linejoin="round"/>
      <!-- Tattered Loincloth & Skull Belt -->
      <path d="M 82 158 L 164 158 L 156 196 L 122 184 L 90 198 Z" fill="#3a231b" stroke="#120906" stroke-width="2.2"/>
      <circle cx="122" cy="166" r="9" fill="#e8dcc8" stroke="#170908" stroke-width="1.8"/>
      <!-- Left Arm Gripping Greatclub -->
      <path d="M 82 96 L 52 128 L 68 150 L 94 128 Z" fill="url(#${p}_skin)" stroke="#170608" stroke-width="2.4" stroke-linejoin="round"/>
      <!-- Right Arm Raised -->
      <path d="M 162 96 L 192 132 L 174 152 L 154 124 Z" fill="url(#${p}_skin)" stroke="#170608" stroke-width="2.4" stroke-linejoin="round"/>
      <!-- Horned Feral Brute Head -->
      <path d="M 86 58 C 92 32 142 32 148 58 L 144 92 L 90 92 Z" fill="url(#${p}_skin)" stroke="#170608" stroke-width="2.4" stroke-linejoin="round"/>
      <!-- Big Swept Demon Horns & Pointed Ears -->
      <path d="M 92 48 C 72 36 66 16 78 8 C 82 22 90 32 104 40 Z" fill="#e8dbc8" stroke="#170908" stroke-width="2"/>
      <path d="M 142 48 C 162 36 168 16 156 8 C 152 22 144 32 130 40 Z" fill="#e8dbc8" stroke="#170908" stroke-width="2"/>
      <!-- Blazing Enraged Eyes & Underbite Tusks -->
      <polygon points="94,58 110,64 96,68" fill="#fff278"/>
      <polygon points="134,58 118,64 132,68" fill="#fff278"/>
      <path d="M 94 82 Q 114 74 136 82" fill="none" stroke="#170406" stroke-width="3.2"/>
      <polygon points="98,82 103,71 108,81" fill="#f7eedc" stroke="#170406" stroke-width="1.2"/>
      <polygon points="122,81 127,71 132,82" fill="#f7eedc" stroke="#170406" stroke-width="1.2"/>
    `, 74);
  }

  if (key === 'GREMLIN_LEADER' || key.includes('GREMLIN')) {
    const isLeader = key === 'GREMLIN_LEADER';
    const isShield = key === 'SHIELD_GREMLIN';
    const isWiz = key === 'GREMLIN_WIZARD';
    const isFat = key === 'FAT_GREMLIN';
    const isMad = key === 'MAD_GREMLIN';
    const skin1 = isLeader ? '#9647b8' : isMad ? '#d9483b' : isWiz ? '#5678c9' : isFat ? '#b8764b' : '#739e4b';
    const skin2 = isLeader ? '#4a1b66' : isMad ? '#6e1616' : isWiz ? '#22366e' : isFat ? '#5e351e' : '#324d1d';
    const sc = isLeader ? 1.05 : isFat ? 0.94 : 0.78;
    const gear = isLeader ? `
      <line x1="56" y1="36" x2="64" y2="216" stroke="#8c5a2b" stroke-width="5"/>
      <polygon points="56,36 44,58 66,58" fill="#cfd8e3" stroke="#141820" stroke-width="1.6"/>
      <polygon points="62,66 102,76 92,102 64,98" fill="#b51f24" stroke="#1c0608" stroke-width="1.8"/>
      <polygon points="94,56 102,38 112,52 122,36 130,56" fill="#f5c654" stroke="#1c0d04" stroke-width="1.6"/>
    ` : isShield ? `
      <path d="M 46 96 L 94 102 L 90 184 L 66 204 L 44 182 Z" fill="#68788c" stroke="#12161f" stroke-width="2.6"/>
      <polygon points="68,124 80,146 68,168 56,146" fill="#d9a441" stroke="#181006" stroke-width="1.6"/>
    ` : isWiz ? `
      <polygon points="88,78 122,22 148,78" fill="#2e235c" stroke="#100b24" stroke-width="2.2"/>
      <line x1="54" y1="68" x2="62" y2="206" stroke="#6e4422" stroke-width="4.5"/>
      <circle cx="54" cy="64" r="13" fill="#ff9e26" stroke="#240e04" stroke-width="2"/>
      <circle cx="54" cy="64" r="6" fill="#fff5b8"/>
    ` : `
      <polygon points="54,136 28,118 58,122" fill="#d0dae6" stroke="#12161f" stroke-width="1.8"/>
    `;
    return wrapMonster(p, 'm-gremlin', label, `
      <linearGradient id="${p}_gs" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="${skin1}"/><stop offset="100%" stop-color="${skin2}"/>
      </linearGradient>
    `, `
      <g transform="translate(110,216) scale(${sc}) translate(-110,-216)">
        <!-- Gremlin Body & Pointed Ears -->
        <path d="M 88 158 L 80 212 L 98 212 L 106 170 M 132 158 L 142 212 L 158 212 L 146 164" fill="url(#${p}_gs)" stroke="#120c14" stroke-width="2.4"/>
        <ellipse cx="116" cy="144" rx="${isFat ? 44 : 32}" ry="38" fill="url(#${p}_gs)" stroke="#120c14" stroke-width="2.4"/>
        <!-- Pointy Ears -->
        <polygon points="90,88 58,72 86,104" fill="url(#${p}_gs)" stroke="#120c14" stroke-width="2"/>
        <polygon points="142,88 176,72 146,104" fill="url(#${p}_gs)" stroke="#120c14" stroke-width="2"/>
        <circle cx="116" cy="96" r="28" fill="url(#${p}_gs)" stroke="#120c14" stroke-width="2.4"/>
        <!-- Glowing Eyes & Fangs -->
        <circle cx="104" cy="94" r="5.5" fill="#ffe666" stroke="#140a08" stroke-width="1.4"/>
        <circle cx="122" cy="94" r="5.5" fill="#ffe666" stroke="#140a08" stroke-width="1.4"/>
        <path d="M 98 108 Q 112 116 126 108" fill="none" stroke="#14080a" stroke-width="2.4"/>
        ${gear}
      </g>
    `, Math.round(56 * sc));
  }

  if (key === 'BLUE_SLAVER' || key === 'RED_SLAVER' || key === 'TASKMASTER') {
    const isBlue = key === 'BLUE_SLAVER';
    const isTask = key === 'TASKMASTER';
    const r1 = isBlue ? '#3b649c' : isTask ? '#8c1d24' : '#b52824';
    const r2 = isBlue ? '#192d4d' : isTask ? '#2e080e' : '#4a0d10';
    const weapon = isBlue ? `
      <!-- Steel Spear / Trident -->
      <line x1="34" y1="62" x2="146" y2="178" stroke="#6b4426" stroke-width="5"/>
      <polygon points="22,50 48,62 34,76" fill="#d0dae6" stroke="#101520" stroke-width="1.8"/>
    ` : `
      <!-- Spiked Crimson Whip -->
      <path d="M 78 134 C 44 128 24 94 46 72 C 62 56 38 42 24 54" fill="none" stroke="#c93628" stroke-width="4" stroke-linecap="round"/>
      <circle cx="34" cy="86" r="3" fill="#cfd8e3"/>
      <circle cx="44" cy="64" r="3" fill="#cfd8e3"/>
    `;
    return wrapMonster(p, 'm-slaver', label, `
      <linearGradient id="${p}_rb" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="${r1}"/><stop offset="100%" stop-color="${r2}"/>
      </linearGradient>
    `, `
      <path d="M 88 94 L 142 94 L 158 214 L 128 208 L 112 216 L 80 212 Z" fill="url(#${p}_rb)" stroke="#100b12" stroke-width="2.5" stroke-linejoin="round"/>
      <!-- Hood & Iron Mask -->
      <path d="M 86 68 C 88 38 140 38 142 68 L 146 98 L 82 98 Z" fill="url(#${p}_rb)" stroke="#100b12" stroke-width="2.4"/>
      <path d="M 92 66 L 130 66 L 126 92 L 96 92 Z" fill="${isTask ? '#4a5260' : '#17111a'}" stroke="#0d090f" stroke-width="1.8"/>
      <polygon points="98,74 108,77 100,80" fill="#ffe166"/>
      <polygon points="122,74 112,77 120,80" fill="#ffe166"/>
      ${isTask ? `<path d="M 94 56 L 78 36 L 102 50 M 132 56 L 148 36 L 124 50" fill="#a8b4c4" stroke="#10131a" stroke-width="1.6"/>` : ''}
      <!-- Armored Belt & Pauldrons -->
      <rect x="88" y="138" width="56" height="12" rx="2" fill="#2b1a14" stroke="#100806" stroke-width="1.8"/>
      <rect x="108" y="136" width="14" height="16" rx="2" fill="#e0b24c" stroke="#180e06" stroke-width="1.4"/>
      ${weapon}
    `, 58);
  }

  if (key === 'LOOTER' || key === 'MUGGER') {
    const isMug = key === 'MUGGER';
    const cloak = isMug ? '#453542' : '#4a5c4a';
    const dark = isMug ? '#1d141c' : '#1f291f';
    return wrapMonster(p, 'm-looter', label, `
      <linearGradient id="${p}_cl" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="${cloak}"/><stop offset="100%" stop-color="${dark}"/>
      </linearGradient>
    `, `
      <!-- Bulging Loot Sack on Back -->
      <ellipse cx="152" cy="134" rx="28" ry="34" fill="#9c7240" stroke="#1c1108" stroke-width="2.4"/>
      <path d="M 136 102 L 154 96 L 150 110" fill="none" stroke="#e0b85c" stroke-width="2.5"/>
      <!-- Hunched Bandit Body & Legs -->
      <path d="M 88 164 L 74 214 L 94 214 L 106 172 M 126 164 L 140 214 L 158 214 L 144 166" fill="#262229" stroke="#100d12" stroke-width="2.4"/>
      <path d="M 76 96 L 138 96 L 144 170 L 82 170 Z" fill="url(#${p}_cl)" stroke="#100d12" stroke-width="2.4" stroke-linejoin="round"/>
      <!-- Masked Hood Head -->
      <circle cx="106" cy="74" r="24" fill="url(#${p}_cl)" stroke="#100d12" stroke-width="2.4"/>
      <path d="M 84 74 L 122 74 L 118 96 L 88 94 Z" fill="${isMug ? '#8c1d24' : '#261b18'}" stroke="#100808" stroke-width="1.8"/>
      <circle cx="96" cy="68" r="3.4" fill="#ffe678"/>
      <circle cx="110" cy="68" r="3.4" fill="#ffe678"/>
      <!-- Twin Curved Bandit Daggers -->
      <path d="M 76 130 L 34 114 L 46 132 L 76 142 Z" fill="#cfd8e3" stroke="#10141c" stroke-width="1.8"/>
      <path d="M 84 150 L 42 162 L 56 174 L 88 158 Z" fill="#b4becb" stroke="#10141c" stroke-width="1.8"/>
    `, 62);
  }

  if (key === 'SENTRY') {
    return wrapMonster(p, 'm-sentry', label, `
      <linearGradient id="${p}_br" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#c99e56"/><stop offset="50%" stop-color="#6e5026"/><stop offset="100%" stop-color="#291d0e"/>
      </linearGradient>
      <radialGradient id="${p}_ey" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stop-color="#ffffff"/><stop offset="35%" stop-color="#ffe166"/><stop offset="72%" stop-color="#ff4814"/><stop offset="100%" stop-color="#a80a08" stop-opacity="0"/>
      </radialGradient>
    `, `
      <!-- Orbiting Energy Ring -->
      <ellipse cx="110" cy="122" rx="68" ry="20" transform="rotate(-14 110 122)" fill="none" stroke="#ff9d3b" stroke-width="2.2" stroke-opacity="0.72" stroke-dasharray="16 8"/>
      <!-- Ancient Floating Bronze & Obsidian Monolith Diamond -->
      <polygon points="110,22 154,116 110,198 66,116" fill="url(#${p}_br)" stroke="#140d06" stroke-width="2.8" stroke-linejoin="round"/>
      <polygon points="110,36 140,116 110,184 80,116" fill="#231c29" stroke="#d9aa52" stroke-width="1.6"/>
      <!-- Geometric Carvings -->
      <line x1="110" y1="38" x2="110" y2="86" stroke="#f0c46c" stroke-width="2"/>
      <line x1="110" y1="146" x2="110" y2="182" stroke="#f0c46c" stroke-width="2"/>
      <!-- Blazing Targeting Eye -->
      <circle cx="104" cy="116" r="26" fill="url(#${p}_ey)"/>
      <polygon points="84,116 104,102 124,116 104,130" fill="#ff661c" stroke="#fff2a6" stroke-width="1.6"/>
      <circle cx="102" cy="116" r="7" fill="#fff7cc"/>
    `, 52);
  }

  if (key === 'LAGAVULIN') {
    return wrapMonster(p, 'm-lagavulin', label, `
      <radialGradient id="${p}_lg" cx="48%" cy="38%" r="62%">
        <stop offset="0%" stop-color="#80323a"/><stop offset="55%" stop-color="#451822"/><stop offset="100%" stop-color="#1a080e"/>
      </radialGradient>
    `, `
      <!-- Giant Curved Scythe Claws -->
      <path d="M 68 158 C 30 132 22 96 48 82 C 42 104 54 124 80 136 Z" fill="#5e242c" stroke="#14060a" stroke-width="2.5" stroke-linejoin="round"/>
      <path d="M 66 178 C 28 174 22 198 48 214 C 48 198 60 190 80 190 Z" fill="#4a1a22" stroke="#14060a" stroke-width="2.4" stroke-linejoin="round"/>
      <!-- Massive Armored Beetle-Crab Shell -->
      <path d="M 56 184 C 48 106 94 56 146 66 C 188 74 198 134 188 188 C 160 208 86 208 56 184 Z" fill="url(#${p}_lg)" stroke="#120508" stroke-width="2.8" stroke-linejoin="round"/>
      <!-- Shell Plates & Armored Spines -->
      <path d="M 76 112 Q 124 84 176 116 M 68 148 Q 124 126 184 150" fill="none" stroke="#120508" stroke-width="3"/>
      <polygon points="116,64 128,40 142,66" fill="#5e242c" stroke="#120508" stroke-width="2"/>
      <polygon points="150,72 170,54 172,84" fill="#5e242c" stroke="#120508" stroke-width="2"/>
      <!-- Eerie Glowing Eyes Beneath Carapace -->
      <path d="M 62 154 L 104 160 L 100 176 L 64 172 Z" fill="#120408"/>
      <circle cx="76" cy="164" r="5" fill="#7df2ff"/>
      <circle cx="94" cy="167" r="4.5" fill="#7df2ff"/>
      <!-- Heavy Armored Legs -->
      <path d="M 88 196 L 82 218 M 118 198 L 118 220 M 152 194 L 160 218" stroke="#240c12" stroke-width="7" stroke-linecap="round"/>
    `, 78);
  }

  if (key === 'HEXAGHOST') {
    const orbs = [0, 1, 2, 3, 4, 5].map((i) => {
      const a = (i * Math.PI) / 3 - Math.PI / 2;
      const cx = (110 + Math.cos(a) * 74).toFixed(1);
      const cy = (114 + Math.sin(a) * 74).toFixed(1);
      return `<g>
        <circle cx="${cx}" cy="${cy}" r="16" fill="#32e8d0" opacity="0.28"/>
        <path d="M ${cx} ${Number(cy) - 16} Q ${Number(cx) + 12} ${Number(cy) - 2} ${cx} ${Number(cy) + 12} Q ${Number(cx) - 12} ${Number(cy) - 2} ${cx} ${Number(cy) - 16} Z" fill="#42f5d4" stroke="#0c3838" stroke-width="1.6"/>
        <circle cx="${cx}" cy="${Number(cy) + 1}" r="4.5" fill="#e6fff9"/>
      </g>`;
    }).join('');
    return wrapMonster(p, 'm-hexaghost', label, `
      <radialGradient id="${p}_hx" cx="50%" cy="46%" r="55%">
        <stop offset="0%" stop-color="#c4fff5"/><stop offset="45%" stop-color="#22bfa8"/><stop offset="100%" stop-color="#0b363b"/>
      </radialGradient>
    `, `
      <!-- Hexagonal Spectral Ring -->
      <polygon points="110,40 174,77 174,151 110,188 46,151 46,77" fill="none" stroke="#42f5d4" stroke-width="2.2" stroke-opacity="0.45"/>
      <!-- Central Spectral Ghost Core -->
      <path d="M 74 112 C 74 66 146 66 146 112 C 146 138 134 156 128 172 L 116 156 L 106 176 L 94 156 L 82 168 C 80 152 74 134 74 112 Z" fill="url(#${p}_hx)" stroke="#082429" stroke-width="2.5" stroke-linejoin="round"/>
      <!-- Glowing Hollow Spectral Eyes & Mouth -->
      <polygon points="88,104 104,112 92,118" fill="#071f24"/>
      <polygon points="132,104 116,112 128,118" fill="#071f24"/>
      <circle cx="95" cy="111" r="2.6" fill="#ffffff"/>
      <circle cx="125" cy="111" r="2.6" fill="#ffffff"/>
      <path d="M 94 134 Q 110 144 126 134" fill="none" stroke="#071f24" stroke-width="3" stroke-linecap="round"/>
      <!-- Six Orbiting Ghost Flames -->
      ${orbs}
    `, 66);
  }

  if (key === 'SLIME_BOSS') {
    return wrapMonster(p, 'm-slime-boss', label, `
      <radialGradient id="${p}_sb" cx="44%" cy="38%" r="65%">
        <stop offset="0%" stop-color="#b5ff4d"/><stop offset="50%" stop-color="#48b028"/><stop offset="100%" stop-color="#164212"/>
      </radialGradient>
    `, `
      <!-- Colossal Dripping Ooze Body -->
      <path d="M 24 206 C 18 134 62 78 114 78 C 166 78 202 132 198 204 C 176 222 148 212 114 218 C 78 224 44 220 24 206 Z" fill="url(#${p}_sb)" stroke="#0d240c" stroke-width="3" stroke-linejoin="round"/>
      <!-- Jagged Iron Top Hat & Crown -->
      <path d="M 68 86 L 160 86 L 152 74 L 140 74 L 134 30 L 86 30 L 80 74 L 68 74 Z" fill="#2c2e38" stroke="#0d0e14" stroke-width="2.5" stroke-linejoin="round"/>
      <rect x="83" y="64" width="54" height="10" fill="#b5201e" stroke="#180608" stroke-width="1.5"/>
      <polygon points="110,56 116,66 110,74 104,66" fill="#ffe166"/>
      <!-- Menacing Boss Eyes & Fanged Maw -->
      <polygon points="62,134 94,146 70,158" fill="#12090c"/>
      <polygon points="146,134 114,146 138,158" fill="#12090c"/>
      <circle cx="76" cy="146" r="5" fill="#fff066"/>
      <circle cx="132" cy="146" r="5" fill="#fff066"/>
      <path d="M 58 178 Q 104 202 150 178 Q 104 192 58 178 Z" fill="#140b0e"/>
      <polygon points="74,182 82,194 90,184" fill="#f0f5e6"/>
      <polygon points="118,184 126,194 134,182" fill="#f0f5e6"/>
      <!-- Slime Bubbles -->
      <circle cx="164" cy="156" r="10" fill="#cfff80" fill-opacity="0.45" stroke="#1c5215" stroke-width="1.6"/>
      <circle cx="48" cy="174" r="7" fill="#cfff80" fill-opacity="0.45" stroke="#1c5215" stroke-width="1.5"/>
    `, 84);
  }

  if (key === 'THE_GUARDIAN') {
    return wrapMonster(p, 'm-guardian', label, `
      <linearGradient id="${p}_gd" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#c9954c"/><stop offset="48%" stop-color="#634525"/><stop offset="100%" stop-color="#221712"/>
      </linearGradient>
      <radialGradient id="${p}_cr" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stop-color="#fff4b8"/><stop offset="45%" stop-color="#ff6a1c"/><stop offset="100%" stop-color="#9e120a" stop-opacity="0"/>
      </radialGradient>
    `, `
      <!-- Floating Spiked Defensive Outer Blades -->
      <polygon points="36,120 14,98 44,90" fill="#9ea8b8" stroke="#12141a" stroke-width="2"/>
      <polygon points="184,120 206,98 176,90" fill="#9ea8b8" stroke="#12141a" stroke-width="2"/>
      <polygon points="110,36 96,12 124,12" fill="#d9a441" stroke="#181006" stroke-width="2"/>
      <!-- Massive Ancient Bronze Construct Torso -->
      <polygon points="110,34 176,78 164,174 110,206 56,174 44,78" fill="url(#${p}_gd)" stroke="#120c08" stroke-width="2.8" stroke-linejoin="round"/>
      <polygon points="110,54 156,88 146,162 110,186 74,162 64,88" fill="#231c24" stroke="#d9a441" stroke-width="1.8"/>
      <!-- Heavy Floating Gauntlet Arms -->
      <polygon points="44,124 20,164 46,192 66,156" fill="url(#${p}_gd)" stroke="#120c08" stroke-width="2.4" stroke-linejoin="round"/>
      <polygon points="176,124 200,164 174,192 154,156" fill="url(#${p}_gd)" stroke="#120c08" stroke-width="2.4" stroke-linejoin="round"/>
      <!-- Blazing Orange Furnace Core & Visor -->
      <circle cx="110" cy="122" r="32" fill="url(#${p}_cr)"/>
      <polygon points="110,98 132,122 110,146 88,122" fill="#ff6a1c" stroke="#fff0a6" stroke-width="2"/>
      <circle cx="110" cy="122" r="10" fill="#fff7cc"/>
      <!-- Glowing Eye Slit -->
      <rect x="84" y="72" width="52" height="10" rx="3" fill="#0d080a" stroke="#d9a441" stroke-width="1.4"/>
      <rect x="92" y="74.5" width="36" height="5" rx="2" fill="#ffaa38"/>
    `, 74);
  }

  return null;
}
