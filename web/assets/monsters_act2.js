// Bespoke Act 2 Slay the Spire Enemy & Boss SVG Sprites (viewBox="0 0 220 240", facing left)
import { wrapMonster } from './monsters_act1.js';

export function renderAct2Monster(key, p, label) {
  if (key === 'BYRD') {
    return wrapMonster(p, 'm-byrd', label, `
      <linearGradient id="${p}_wf" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#6e4b85"/><stop offset="55%" stop-color="#3c254d"/><stop offset="100%" stop-color="#190e24"/>
      </linearGradient>
    `, `
      <!-- Outstretched Serrated Wings -->
      <path d="M 102 108 L 32 42 L 48 82 L 26 88 L 62 114 L 46 124 L 94 128 Z" fill="url(#${p}_wf)" stroke="#12091c" stroke-width="2.3" stroke-linejoin="round"/>
      <path d="M 122 108 L 194 46 L 176 86 L 196 94 L 160 118 L 172 132 L 128 130 Z" fill="url(#${p}_wf)" stroke="#12091c" stroke-width="2.3" stroke-linejoin="round"/>
      <!-- Bird Torso & Talons -->
      <ellipse cx="110" cy="134" rx="28" ry="38" fill="url(#${p}_wf)" stroke="#12091c" stroke-width="2.4"/>
      <path d="M 96 170 L 86 196 L 76 202 M 86 196 L 94 204 M 122 170 L 130 196 L 122 204 M 130 196 L 142 202" fill="none" stroke="#d9a441" stroke-width="3.2" stroke-linecap="round"/>
      <!-- Head & Razor Hooked Beak -->
      <circle cx="98" cy="88" r="22" fill="url(#${p}_wf)" stroke="#12091c" stroke-width="2.4"/>
      <path d="M 80 84 L 46 92 L 76 102 Z" fill="#e6be5c" stroke="#1c1106" stroke-width="2" stroke-linejoin="round"/>
      <circle cx="90" cy="84" r="5" fill="#ff4824"/>
      <circle cx="89" cy="83" r="2" fill="#fff29c"/>
    `, 54);
  }

  if (key === 'CHOSEN') {
    return wrapMonster(p, 'm-chosen', label, `
      <linearGradient id="${p}_ch" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#6b3b8c"/><stop offset="55%" stop-color="#36184d"/><stop offset="100%" stop-color="#170924"/>
      </linearGradient>
      <linearGradient id="${p}_gd" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#ffe184"/><stop offset="100%" stop-color="#9e6a1e"/>
      </linearGradient>
    `, `
      <!-- Floating Hex Runes -->
      <polygon points="44,96 54,84 64,96 54,108" fill="none" stroke="#c87eff" stroke-width="2"/>
      <polygon points="164,84 174,72 184,84 174,96" fill="none" stroke="#f5c654" stroke-width="2"/>
      <!-- Levitating Tattered Violet-Gold Robes -->
      <path d="M 88 86 L 136 86 L 154 202 L 132 188 L 114 208 L 96 188 L 72 204 Z" fill="url(#${p}_ch)" stroke="#11061c" stroke-width="2.4" stroke-linejoin="round"/>
      <path d="M 96 90 L 128 90 L 122 184 L 102 184 Z" fill="#b52028" opacity="0.65"/>
      <!-- Raised Cursing Arms -->
      <path d="M 88 102 L 50 116 L 54 134 L 90 124 Z" fill="url(#${p}_ch)" stroke="#11061c" stroke-width="2"/>
      <path d="M 136 102 L 172 114 L 168 132 L 134 124 Z" fill="url(#${p}_ch)" stroke="#11061c" stroke-width="2"/>
      <!-- Ornate Golden Cursed Mask & Halo -->
      <circle cx="112" cy="60" r="32" fill="none" stroke="#f5c654" stroke-width="2" stroke-dasharray="8 6"/>
      <path d="M 92 46 Q 112 28 132 46 L 130 82 L 112 94 L 94 82 Z" fill="url(#${p}_gd)" stroke="#1c1106" stroke-width="2.2"/>
      <polygon points="98,60 108,64 100,68" fill="#1c0829"/>
      <polygon points="126,60 116,64 124,68" fill="#1c0829"/>
      <circle cx="103" cy="64" r="2.2" fill="#d38cff"/>
      <circle cx="121" cy="64" r="2.2" fill="#d38cff"/>
    `, 54);
  }

  if (key === 'SHELLED_PARASITE') {
    return wrapMonster(p, 'm-shelled-parasite', label, `
      <radialGradient id="${p}_sp" cx="48%" cy="40%" r="60%">
        <stop offset="0%" stop-color="#6e8c4b"/><stop offset="55%" stop-color="#3a4d24"/><stop offset="100%" stop-color="#192410"/>
      </radialGradient>
    `, `
      <!-- Writhing Dark Tendrils -->
      <path d="M 76 176 Q 42 186 30 206 M 88 186 Q 64 204 52 216 M 140 184 Q 168 196 184 214" fill="none" stroke="#36183b" stroke-width="6" stroke-linecap="round"/>
      <!-- Thorny Armored Shell Halves -->
      <path d="M 52 138 C 52 68 158 58 176 124 C 186 168 154 202 98 196 C 68 192 52 168 52 138 Z" fill="url(#${p}_sp)" stroke="#11180b" stroke-width="2.8"/>
      <!-- Outer Shell Thorns -->
      <polygon points="94,74 102,46 116,72" fill="#4f6632" stroke="#11180b" stroke-width="2"/>
      <polygon points="140,80 162,58 158,92" fill="#4f6632" stroke="#11180b" stroke-width="2"/>
      <polygon points="172,126 198,120 176,144" fill="#4f6632" stroke="#11180b" stroke-width="2"/>
      <!-- Split Fanged Hungry Maw Facing Left -->
      <path d="M 52 118 L 116 138 L 54 168 C 44 150 44 132 52 118 Z" fill="#4d1226" stroke="#16060c" stroke-width="2.4"/>
      <polygon points="56,124 72,134 60,138" fill="#f0e8d8"/>
      <polygon points="74,130 88,138 78,142" fill="#f0e8d8"/>
      <polygon points="58,160 74,152 66,164" fill="#f0e8d8"/>
      <circle cx="96" cy="108" r="6" fill="#ffdc54" stroke="#160c08" stroke-width="1.5"/>
    `, 66);
  }

  if (key === 'SNAKE_PLANT') {
    return wrapMonster(p, 'm-snake-plant', label, `
      <linearGradient id="${p}_vn" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#589e48"/><stop offset="100%" stop-color="#1d3d19"/>
      </linearGradient>
      <linearGradient id="${p}_hd" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#a8428c"/><stop offset="100%" stop-color="#45123b"/>
      </linearGradient>
    `, `
      <!-- Coiled Thorny Vine Base -->
      <ellipse cx="122" cy="198" rx="54" ry="20" fill="url(#${p}_vn)" stroke="#0f1f0d" stroke-width="2.4"/>
      <path d="M 116 194 C 134 156 102 128 74 96" fill="none" stroke="url(#${p}_vn)" stroke-width="14" stroke-linecap="round"/>
      <path d="M 124 194 C 156 156 158 110 128 72" fill="none" stroke="url(#${p}_vn)" stroke-width="12" stroke-linecap="round"/>
      <path d="M 106 194 C 84 166 76 152 56 144" fill="none" stroke="url(#${p}_vn)" stroke-width="11" stroke-linecap="round"/>
      <!-- 3 Snapping Fanged Carnivorous Serpent Heads -->
      <g>
        <path d="M 78 92 C 54 74 34 86 38 106 L 74 108 Z" fill="url(#${p}_hd)" stroke="#180714" stroke-width="2.2"/>
        <polygon points="44,98 54,104 48,106" fill="#fff2d6"/>
        <circle cx="62" cy="90" r="3.5" fill="#ffe159"/>
      </g>
      <g>
        <path d="M 134 68 C 110 46 86 58 92 80 L 128 84 Z" fill="url(#${p}_hd)" stroke="#180714" stroke-width="2.2"/>
        <polygon points="98,72 108,78 102,80" fill="#fff2d6"/>
        <circle cx="116" cy="64" r="3.5" fill="#ffe159"/>
      </g>
      <g>
        <path d="M 62 142 C 38 132 24 148 34 164 L 64 158 Z" fill="url(#${p}_hd)" stroke="#180714" stroke-width="2.2"/>
        <circle cx="48" cy="144" r="3" fill="#ffe159"/>
      </g>
    `, 66);
  }

  if (key === 'SNECKO') {
    return wrapMonster(p, 'm-snecko', label, `
      <linearGradient id="${p}_sn" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#65c954"/><stop offset="55%" stop-color="#297532"/><stop offset="100%" stop-color="#103618"/>
      </linearGradient>
    `, `
      <!-- Coiled Emerald Serpent Tail -->
      <path d="M 164 202 C 194 196 196 164 162 158 C 116 150 94 176 118 198 C 142 214 178 212 192 198" fill="none" stroke="url(#${p}_sn)" stroke-width="24" stroke-linecap="round"/>
      <path d="M 122 184 C 110 134 128 82 96 64" fill="none" stroke="url(#${p}_sn)" stroke-width="26" stroke-linecap="round"/>
      <!-- Flared Cobra Hood -->
      <path d="M 76 74 C 66 44 122 36 144 68 C 154 96 138 124 114 122 C 92 120 82 102 76 74 Z" fill="url(#${p}_sn)" stroke="#0d2110" stroke-width="2.6"/>
      <path d="M 102 74 Q 124 84 122 114" fill="none" stroke="#f0c854" stroke-width="3"/>
      <!-- Serpent Head Facing Left -->
      <path d="M 42 74 C 48 54 94 48 106 72 L 94 94 L 46 88 Z" fill="url(#${p}_sn)" stroke="#0d2110" stroke-width="2.4" stroke-linejoin="round"/>
      <!-- Hypnotic Spiraling Confused Eye -->
      <circle cx="72" cy="70" r="11" fill="#f0c854" stroke="#160a1f" stroke-width="1.8"/>
      <circle cx="72" cy="70" r="6.5" fill="none" stroke="#9e38ff" stroke-width="2.2" stroke-dasharray="12 4"/>
      <circle cx="72" cy="70" r="2.6" fill="#ff3864"/>
      <!-- Forked Tongue -->
      <path d="M 46 84 L 24 88 L 16 82 M 24 88 L 16 94" fill="none" stroke="#ff4252" stroke-width="2.4" stroke-linecap="round"/>
    `, 68);
  }

  if (key === 'CENTURION') {
    return wrapMonster(p, 'm-centurion', label, `
      <linearGradient id="${p}_br" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#e0b25c"/><stop offset="52%" stop-color="#8c6228"/><stop offset="100%" stop-color="#36220c"/>
      </linearGradient>
    `, `
      <!-- Armored Legs -->
      <path d="M 92 166 L 84 216 L 104 216 L 110 174 M 132 166 L 140 216 L 158 216 L 148 168" fill="url(#${p}_br)" stroke="#180e06" stroke-width="2.4"/>
      <!-- Bronze Cuirass & Crimson Tunic -->
      <path d="M 86 92 L 150 92 L 154 170 L 84 170 Z" fill="url(#${p}_br)" stroke="#180e06" stroke-width="2.5"/>
      <path d="M 86 154 L 152 154 L 156 184 L 82 184 Z" fill="#9c1e22" stroke="#180608" stroke-width="2"/>
      <!-- Crimson Plumed Roman Crest & Helmet -->
      <path d="M 96 42 C 110 16 146 20 154 50 L 132 54 L 104 54 Z" fill="#c92428" stroke="#1c0608" stroke-width="2"/>
      <path d="M 94 54 C 96 36 138 36 140 54 L 138 90 L 96 90 Z" fill="url(#${p}_br)" stroke="#180e06" stroke-width="2.4"/>
      <rect x="98" y="66" width="28" height="8" rx="2" fill="#140c08"/>
      <circle cx="106" cy="70" r="2.6" fill="#ffe178"/>
      <!-- Spiked War Mace (Right Hand) -->
      <line x1="154" y1="126" x2="184" y2="76" stroke="#5e3a1e" stroke-width="5"/>
      <circle cx="186" cy="72" r="14" fill="#6b7585" stroke="#12161f" stroke-width="2.2"/>
      <!-- Towering Scutum Tower Shield (Left Side) -->
      <path d="M 42 94 L 94 94 L 90 198 L 66 212 L 42 198 Z" fill="#8f1c20" stroke="#e0b25c" stroke-width="3.2" stroke-linejoin="round"/>
      <polygon points="68,122 80,152 68,182 56,152" fill="#f0c45c" stroke="#241406" stroke-width="1.6"/>
    `, 66);
  }

  if (key === 'MYSTIC') {
    return wrapMonster(p, 'm-mystic', label, `
      <linearGradient id="${p}_wh" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#f2ecdf"/><stop offset="55%" stop-color="#b8ae9e"/><stop offset="100%" stop-color="#5e554a"/>
      </linearGradient>
    `, `
      <!-- Radiant Sun Staff -->
      <line x1="60" y1="54" x2="68" y2="216" stroke="#c9953b" stroke-width="5"/>
      <circle cx="60" cy="48" r="18" fill="#ffe478" opacity="0.32"/>
      <path d="M 48 48 A 13 13 0 1 1 70 56 A 9 9 0 1 0 48 48 Z" fill="#ffe066" stroke="#2e1b06" stroke-width="1.6"/>
      <!-- White & Gold Arcane Robes -->
      <path d="M 88 92 L 142 92 L 160 216 L 76 216 Z" fill="url(#${p}_wh)" stroke="#1c1814" stroke-width="2.4" stroke-linejoin="round"/>
      <path d="M 106 94 L 124 94 L 128 214 L 102 214 Z" fill="#d9a441" opacity="0.78"/>
      <!-- Hooded Healer Head -->
      <path d="M 88 68 C 90 36 140 36 142 68 L 144 96 L 86 96 Z" fill="url(#${p}_wh)" stroke="#1c1814" stroke-width="2.4"/>
      <ellipse cx="110" cy="74" rx="16" ry="15" fill="#1c1624"/>
      <circle cx="104" cy="72" r="3.4" fill="#7df2ff"/>
      <circle cx="116" cy="72" r="3.4" fill="#7df2ff"/>
    `, 56);
  }

  if (key === 'BOOK_OF_STABBING') {
    return wrapMonster(p, 'm-book', label, `
      <linearGradient id="${p}_bk" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#8c2626"/><stop offset="100%" stop-color="#36090e"/>
      </linearGradient>
    `, `
      <!-- Open Floating Leather Grimoire -->
      <path d="M 68 62 L 122 76 L 122 184 L 64 170 Z" fill="url(#${p}_bk)" stroke="#160608" stroke-width="2.6" stroke-linejoin="round"/>
      <path d="M 122 76 L 178 58 L 182 166 L 122 184 Z" fill="url(#${p}_bk)" stroke="#160608" stroke-width="2.6" stroke-linejoin="round"/>
      <!-- Fluttering Pages with Blood & Teeth -->
      <path d="M 74 70 L 120 82 L 120 176 L 72 164 Z" fill="#efe2c8" stroke="#241812" stroke-width="1.6"/>
      <path d="M 124 82 L 170 66 L 174 160 L 124 176 Z" fill="#e6d6b8" stroke="#241812" stroke-width="1.6"/>
      <polygon points="88,100 108,106 94,116" fill="#b5161c"/>
      <polygon points="154,96 134,104 148,114" fill="#b5161c"/>
      <!-- Spectral Thrusting Hand & Bloodied Dagger -->
      <path d="M 118 128 L 56 124 L 62 142 L 120 144 Z" fill="#7c42a8" stroke="#180826" stroke-width="2"/>
      <polygon points="58,124 14,132 58,140" fill="#dbe3ed" stroke="#12141a" stroke-width="2"/>
      <polygon points="28,130 14,132 32,136" fill="#d92020"/>
      <line x1="60" y1="116" x2="60" y2="148" stroke="#e0b24c" stroke-width="4" stroke-linecap="round"/>
    `, 60);
  }

  if (key === 'BRONZE_AUTOMATON' || key === 'BRONZE_ORB') {
    if (key === 'BRONZE_ORB') {
      return wrapMonster(p, 'm-bronze-orb', label, `
        <radialGradient id="${p}_bo" cx="40%" cy="35%" r="65%">
          <stop offset="0%" stop-color="#f2c86b"/><stop offset="55%" stop-color="#9e6c24"/><stop offset="100%" stop-color="#36220a"/>
        </radialGradient>
      `, `
        <ellipse cx="110" cy="126" rx="64" ry="18" transform="rotate(-24 110 126)" fill="none" stroke="#f0c45c" stroke-width="3"/>
        <circle cx="110" cy="126" r="42" fill="url(#${p}_bo)" stroke="#1c1106" stroke-width="2.6"/>
        <circle cx="98" cy="126" r="15" fill="#1a0d08" stroke="#f5d478" stroke-width="2"/>
        <circle cx="96" cy="126" r="8" fill="#ff5e1a"/>
        <circle cx="94" cy="124" r="3" fill="#fff4b8"/>
      `, 48);
    }
    return wrapMonster(p, 'm-bronze-automaton', label, `
      <linearGradient id="${p}_ba" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#f0c464"/><stop offset="50%" stop-color="#9c6b26"/><stop offset="100%" stop-color="#38220a"/>
      </linearGradient>
    `, `
      <!-- Massive Piston Legs -->
      <rect x="74" y="162" width="28" height="54" rx="4" fill="url(#${p}_ba)" stroke="#180e04" stroke-width="2.5"/>
      <rect x="118" y="162" width="28" height="54" rx="4" fill="url(#${p}_ba)" stroke="#180e04" stroke-width="2.5"/>
      <!-- Colossal Bronze Furnace Chest -->
      <polygon points="56,64 164,64 154,166 66,166" fill="url(#${p}_ba)" stroke="#180e04" stroke-width="2.8" stroke-linejoin="round"/>
      <!-- Glowing Furnace Core -->
      <circle cx="110" cy="114" r="24" fill="#210e06" stroke="#ffe184" stroke-width="2.2"/>
      <circle cx="110" cy="114" r="15" fill="#ff741c"/>
      <circle cx="110" cy="114" r="7" fill="#fff5b8"/>
      <!-- Piston Fists -->
      <rect x="24" y="88" width="32" height="72" rx="6" fill="url(#${p}_ba)" stroke="#180e04" stroke-width="2.5"/>
      <rect x="164" y="88" width="32" height="72" rx="6" fill="url(#${p}_ba)" stroke="#180e04" stroke-width="2.5"/>
      <!-- Crowned Automaton Head -->
      <polygon points="86,64 94,30 126,30 134,64" fill="url(#${p}_ba)" stroke="#180e04" stroke-width="2.4"/>
      <rect x="94" y="42" width="32" height="9" rx="2" fill="#180a04"/>
      <rect x="98" y="44" width="24" height="5" fill="#ff5414"/>
    `, 78);
  }

  if (key === 'THE_CHAMP') {
    return wrapMonster(p, 'm-champ', label, `
      <linearGradient id="${p}_st" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#c2ccd9"/><stop offset="50%" stop-color="#5d6675"/><stop offset="100%" stop-color="#20242e"/>
      </linearGradient>
    `, `
      <!-- Flowing Crimson Champion Cape -->
      <path d="M 118 74 L 188 106 L 194 214 L 146 206 L 122 184 Z" fill="#9c181e" stroke="#1c0608" stroke-width="2.4"/>
      <!-- Heavy Plate Legs & Torso -->
      <path d="M 86 160 L 76 216 L 100 216 L 108 168 M 126 160 L 138 216 L 160 216 L 146 164" fill="url(#${p}_st)" stroke="#12141a" stroke-width="2.5"/>
      <path d="M 74 78 L 154 78 L 150 162 L 80 162 Z" fill="url(#${p}_st)" stroke="#12141a" stroke-width="2.6"/>
      <rect x="80" y="142" width="70" height="14" fill="#d9a441" stroke="#1c1106" stroke-width="1.8"/>
      <!-- Crowned Gladiator Helm -->
      <polygon points="92,46 98,22 108,38 116,18 124,38 134,22 140,46" fill="#f5c654" stroke="#1c1106" stroke-width="1.8"/>
      <path d="M 92 46 L 140 46 L 136 80 L 96 80 Z" fill="url(#${p}_st)" stroke="#12141a" stroke-width="2.4"/>
      <rect x="98" y="56" width="32" height="8" fill="#101218"/>
      <circle cx="106" cy="60" r="2.6" fill="#ffe166"/>
      <circle cx="122" cy="60" r="2.6" fill="#ffe166"/>
      <!-- Colossal Broadsword Held Left -->
      <polygon points="62,138 22,42 36,28 48,46 78,134" fill="#e0e8f2" stroke="#101218" stroke-width="2.4" stroke-linejoin="round"/>
      <line x1="50" y1="138" x2="88" y2="124" stroke="#f0c45c" stroke-width="6" stroke-linecap="round"/>
    `, 74);
  }

  if (key === 'THE_COLLECTOR' || key === 'TORCH_HEAD') {
    const isTorch = key === 'TORCH_HEAD';
    if (isTorch) {
      return wrapMonster(p, 'm-torch-head', label, `
        <linearGradient id="${p}_tf" x1="0%" y1="100%" x2="0%" y2="0%">
          <stop offset="0%" stop-color="#22c968"/><stop offset="55%" stop-color="#a8ff54"/><stop offset="100%" stop-color="#fff8b8"/>
        </linearGradient>
      `, `
        <path d="M 88 108 L 132 108 L 144 212 L 76 212 Z" fill="#2c2438" stroke="#110c18" stroke-width="2.4"/>
        <path d="M 86 92 Q 78 44 110 18 Q 142 44 134 92 Z" fill="url(#${p}_tf)"/>
        <circle cx="110" cy="84" r="22" fill="#e6dcc8" stroke="#1a1412" stroke-width="2.2"/>
        <circle cx="102" cy="82" r="4.5" fill="#1c0d14"/>
        <circle cx="118" cy="82" r="4.5" fill="#1c0d14"/>
        <circle cx="102" cy="82" r="2" fill="#8cff66"/>
        <circle cx="118" cy="82" r="2" fill="#8cff66"/>
      `, 48);
    }
    return wrapMonster(p, 'm-collector', label, `
      <linearGradient id="${p}_cl" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#5c287a"/><stop offset="55%" stop-color="#2b103d"/><stop offset="100%" stop-color="#11051c"/>
      </linearGradient>
    `, `
      <!-- Floating Emerald Soul-Flame Staff -->
      <line x1="48" y1="54" x2="58" y2="216" stroke="#45324a" stroke-width="5"/>
      <path d="M 32 58 Q 48 16 64 58 Q 48 72 32 58 Z" fill="#42f598" stroke="#0c3820" stroke-width="1.8"/>
      <circle cx="48" cy="48" r="7" fill="#e6fff2"/>
      <!-- Towering Necromancer Robes -->
      <path d="M 78 86 L 146 86 L 174 216 L 142 204 L 112 218 L 86 204 L 58 214 Z" fill="url(#${p}_cl)" stroke="#0e0417" stroke-width="2.6" stroke-linejoin="round"/>
      <polygon points="84,88 140,88 156,118 68,118" fill="#d9a441" stroke="#1c1106" stroke-width="2"/>
      <!-- Crowned Skull Visage -->
      <path d="M 84 62 C 88 26 136 26 140 62 L 136 92 L 88 92 Z" fill="url(#${p}_cl)" stroke="#0e0417" stroke-width="2.4"/>
      <circle cx="112" cy="68" r="18" fill="#e8dfd0" stroke="#180e14" stroke-width="2"/>
      <circle cx="105" cy="66" r="4" fill="#42f598"/>
      <circle cx="119" cy="66" r="4" fill="#42f598"/>
      <!-- Floating Spirit Skull Minion -->
      <circle cx="168" cy="84" r="12" fill="#42f598" fill-opacity="0.32"/>
      <circle cx="168" cy="84" r="7" fill="#d6ffe8" stroke="#0e2b1c" stroke-width="1.4"/>
    `, 68);
  }

  if (key === 'SPHERIC_GUARDIAN') {
    return wrapMonster(p, 'm-spheric', label, `
      <radialGradient id="${p}_sg" cx="42%" cy="34%" r="65%">
        <stop offset="0%" stop-color="#9ca6b5"/><stop offset="55%" stop-color="#4e5869"/><stop offset="100%" stop-color="#1b202b"/>
      </radialGradient>
    `, `
      <ellipse cx="110" cy="126" rx="76" ry="22" transform="rotate(-18 110 126)" fill="none" stroke="#64b8ff" stroke-width="3" stroke-dasharray="18 8"/>
      <ellipse cx="110" cy="126" rx="76" ry="22" transform="rotate(18 110 126)" fill="none" stroke="#f0c45c" stroke-width="2.5" stroke-dasharray="14 8"/>
      <circle cx="110" cy="126" r="48" fill="url(#${p}_sg)" stroke="#10141c" stroke-width="2.8"/>
      <circle cx="96" cy="126" r="16" fill="#131926" stroke="#f0c45c" stroke-width="2"/>
      <circle cx="94" cy="126" r="8" fill="#68d4ff"/>
    `, 62);
  }

  if (key === 'BEAR' || key === 'POINTY' || key === 'ROMEO') {
    const isBear = key === 'BEAR';
    const isRomeo = key === 'ROMEO';
    return wrapMonster(p, 'm-bandit', label, `
      <linearGradient id="${p}_bd" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="${isBear ? '#5e4438' : isRomeo ? '#7a2c4a' : '#4a4e5c'}"/><stop offset="100%" stop-color="#1c1418"/>
      </linearGradient>
    `, `
      <path d="M 86 164 L 78 214 L 98 214 L 106 172 M 126 164 L 136 214 L 156 214 L 144 166" fill="#221c24" stroke="#100a0e" stroke-width="2.3"/>
      <path d="M ${isBear ? 68 : 82} 96 L ${isBear ? 156 : 142} 96 L ${isBear ? 160 : 146} 170 L ${isBear ? 72 : 84} 170 Z" fill="url(#${p}_bd)" stroke="#100a0e" stroke-width="2.5"/>
      <circle cx="112" cy="72" r="22" fill="#d9c2ae" stroke="#180e0a" stroke-width="2.2"/>
      <!-- Iconic Red Mask -->
      <path d="M 90 68 L 132 68 L 128 84 L 94 84 Z" fill="#c92424" stroke="#1c0608" stroke-width="1.6"/>
      <circle cx="102" cy="74" r="3" fill="#ffe680"/>
      <circle cx="118" cy="74" r="3" fill="#ffe680"/>
      ${isRomeo ? `<path d="M 84 56 L 142 56 L 126 34 L 98 36 Z" fill="#3a1c2e" stroke="#12080e" stroke-width="2"/><path d="M 124 44 Q 150 22 162 34" fill="none" stroke="#ff5e42" stroke-width="4" stroke-linecap="round"/>` : ''}
      <polygon points="74,132 34,124 48,140 76,144" fill="#d0dae6" stroke="#12141a" stroke-width="1.8"/>
    `, 60);
  }

  return null;
}
