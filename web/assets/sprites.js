// Dark-Fantasy 2D SVG Character & Monster Sprites for Slay the Spire Viewer
// Exports: getIroncladSvg(), getMonsterSvg(monsterName, monsterId)

import { renderAct1Monster } from './monsters_act1.js';
import { renderAct2Monster } from './monsters_act2.js';
import { renderAct34Monster, renderFallbackMonster } from './monsters_act34.js';

let _spriteUid = 0;

function nextId(prefix) {
  _spriteUid += 1;
  return `${prefix}_${_spriteUid}`;
}

function esc(str) {
  return String(str || '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function normalizeMonsterKey(monsterName, monsterId) {
  const candidates = [monsterId, monsterName].filter(Boolean);
  for (const raw of candidates) {
    const k = String(raw)
      .trim()
      .toUpperCase()
      .replace(/[()]/g, ' ')
      .replace(/[^A-Z0-9]+/g, '_')
      .replace(/^_+|_+$/g, '');

    if (!k) continue;

    // Direct exact matches & smart aliases
    const aliases = {
      GUARDIAN: 'THE_GUARDIAN',
      CHAMP: 'THE_CHAMP',
      COLLECTOR: 'THE_COLLECTOR',
      MAW: 'THE_MAW',
      HEART: 'CORRUPT_HEART',
      THE_HEART: 'CORRUPT_HEART',
      DONU_AND_DECA: 'DONU',
      LOUSE: 'RED_LOUSE',
      LOUSE_RED: 'RED_LOUSE',
      LOUSE_GREEN: 'GREEN_LOUSE',
      SLAVER_BLUE: 'BLUE_SLAVER',
      SLAVER_RED: 'RED_SLAVER',
      SLAVER: 'BLUE_SLAVER',
      ACID_SLIME: 'ACID_SLIME_M',
      SPIKE_SLIME: 'SPIKE_SLIME_M',
      GREMLIN: 'MAD_GREMLIN',
      MYSTIC_HEALER: 'MYSTIC',
      AUTOMATON: 'BRONZE_AUTOMATON',
      STABBING_BOOK: 'BOOK_OF_STABBING',
      SHELLED: 'SHELLED_PARASITE',
      SHIELD: 'SPIRE_SHIELD',
      SPEAR: 'SPIRE_SPEAR',
    };
    if (aliases[k]) return aliases[k];
    if (k.startsWith('ACID_SLIME_LARGE')) return 'ACID_SLIME_L';
    if (k.startsWith('ACID_SLIME_MEDIUM')) return 'ACID_SLIME_M';
    if (k.startsWith('ACID_SLIME_SMALL')) return 'ACID_SLIME_S';
    if (k.startsWith('SPIKE_SLIME_LARGE')) return 'SPIKE_SLIME_L';
    if (k.startsWith('SPIKE_SLIME_MEDIUM')) return 'SPIKE_SLIME_M';
    if (k.startsWith('SPIKE_SLIME_SMALL')) return 'SPIKE_SLIME_S';
    return k;
  }
  return 'UNKNOWN_MONSTER';
}

/**
 * Returns the heroic dark-fantasy 2D Ironclad warrior SVG (viewBox="0 0 220 260", facing right)
 * with animatable <g> groups: aura, cape, body, head, sword-arm.
 * Uses unique per-call gradient IDs so multiple instances never collide in the DOM.
 * @returns {string}
 */
export function getIroncladSvg() {
  const p = nextId('ic');
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 260" class="hero-svg ironclad-svg" role="img" aria-label="The Ironclad">
  <defs>
    <radialGradient id="${p}_aura_glow" cx="46%" cy="54%" r="52%">
      <stop offset="0%" stop-color="#ff641c" stop-opacity="0.45"/>
      <stop offset="55%" stop-color="#a81612" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#2a0506" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="${p}_shadow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#080405" stop-opacity="0.72"/>
      <stop offset="70%" stop-color="#080405" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#080405" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="${p}_cape_main" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#b5201e"/>
      <stop offset="48%" stop-color="#7a1114"/>
      <stop offset="100%" stop-color="#350609"/>
    </linearGradient>
    <linearGradient id="${p}_cape_inner" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#5a0a0d"/>
      <stop offset="100%" stop-color="#210305"/>
    </linearGradient>
    <linearGradient id="${p}_steel" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#9ca6b5"/>
      <stop offset="42%" stop-color="#596270"/>
      <stop offset="78%" stop-color="#2d333d"/>
      <stop offset="100%" stop-color="#171a21"/>
    </linearGradient>
    <linearGradient id="${p}_steel_dark" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#5e6673"/>
      <stop offset="55%" stop-color="#2a2f38"/>
      <stop offset="100%" stop-color="#13161c"/>
    </linearGradient>
    <linearGradient id="${p}_crimson_plate" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#c93628"/>
      <stop offset="50%" stop-color="#7a1715"/>
      <stop offset="100%" stop-color="#34090a"/>
    </linearGradient>
    <linearGradient id="${p}_gold_trim" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f7d27a"/>
      <stop offset="50%" stop-color="#b37828"/>
      <stop offset="100%" stop-color="#4e2d0c"/>
    </linearGradient>
    <linearGradient id="${p}_horn" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1a1216"/>
      <stop offset="58%" stop-color="#4a3a40"/>
      <stop offset="100%" stop-color="#d4c0b4"/>
    </linearGradient>
    <linearGradient id="${p}_blade" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e3ebf5"/>
      <stop offset="35%" stop-color="#8b97a8"/>
      <stop offset="70%" stop-color="#414957"/>
      <stop offset="100%" stop-color="#1d222b"/>
    </linearGradient>
    <linearGradient id="${p}_fire_core" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ff3b0a"/>
      <stop offset="45%" stop-color="#ff8c1a"/>
      <stop offset="82%" stop-color="#ffe066"/>
      <stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>
    <radialGradient id="${p}_eye_glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="45%" stop-color="#ffe066"/>
      <stop offset="100%" stop-color="#ff4800" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <ellipse cx="104" cy="240" rx="68" ry="13" fill="url(#${p}_shadow)"/>

  <g class="aura part-aura" data-part="aura">
    <ellipse cx="100" cy="136" rx="84" ry="96" fill="url(#${p}_aura_glow)"/>
    <path d="M 34 218 Q 28 176 48 152 Q 42 184 54 206 Z" fill="#ff5414" opacity="0.28"/>
    <path d="M 162 214 Q 178 168 160 132 Q 186 160 176 208 Z" fill="#ff6a1c" opacity="0.24"/>
    <circle cx="42" cy="142" r="2.6" fill="#ffcf54" opacity="0.85"/>
    <circle cx="56" cy="96" r="2.1" fill="#ff7424" opacity="0.8"/>
    <circle cx="154" cy="78" r="2.5" fill="#ffe175" opacity="0.9"/>
    <circle cx="182" cy="122" r="2" fill="#ff5a14" opacity="0.78"/>
    <circle cx="136" cy="48" r="1.9" fill="#ffba3b" opacity="0.8"/>
    <circle cx="64" cy="198" r="2.2" fill="#ff681a" opacity="0.72"/>
  </g>

  <g class="cape part-cape" data-part="cape">
    <path d="M 88 92 C 56 96 32 132 18 194 L 30 220 L 42 206 L 52 228 L 66 208 L 78 224 L 94 200 L 106 106 Z" fill="url(#${p}_cape_main)" stroke="#140608" stroke-width="2.4" stroke-linejoin="round"/>
    <path d="M 86 102 C 62 114 44 150 34 202 L 50 218 L 64 198 L 78 212 L 92 188 Z" fill="url(#${p}_cape_inner)" opacity="0.72"/>
    <path d="M 84 106 C 64 128 50 162 42 204" fill="none" stroke="#e04a34" stroke-width="1.5" stroke-opacity="0.55"/>
    <path d="M 74 118 C 56 144 38 176 28 206" fill="none" stroke="#2c0507" stroke-width="2.2" stroke-opacity="0.7"/>
    <path d="M 28 216 L 34 218 L 42 206 L 52 226" fill="none" stroke="#ff6b21" stroke-width="1.4" stroke-opacity="0.7"/>
  </g>

  <g class="body part-body" data-part="body">
    <path d="M 82 170 L 70 212 L 62 234 L 84 236 L 92 212 L 98 176 Z" fill="url(#${p}_steel_dark)" stroke="#101218" stroke-width="2.2" stroke-linejoin="round"/>
    <polygon points="72,196 89,194 90,210 69,212" fill="url(#${p}_steel)" stroke="#101218" stroke-width="1.6"/>
    <path d="M 62 224 L 86 226 L 96 238 L 60 238 Z" fill="url(#${p}_steel)" stroke="#101218" stroke-width="2" stroke-linejoin="round"/>
    <polygon points="94,234 102,237 92,239" fill="#b4becb" stroke="#101218" stroke-width="1"/>
    <path d="M 104 168 L 118 206 L 122 234 L 146 236 L 138 204 L 122 164 Z" fill="url(#${p}_steel_dark)" stroke="#101218" stroke-width="2.2" stroke-linejoin="round"/>
    <polygon points="110,192 132,188 136,204 114,208" fill="url(#${p}_steel)" stroke="#101218" stroke-width="1.8" stroke-linejoin="round"/>
    <polygon points="132,192 144,194 134,201" fill="#cfd8e3" stroke="#101218" stroke-width="1.2"/>
    <path d="M 118 224 L 146 224 L 158 238 L 116 238 Z" fill="url(#${p}_steel)" stroke="#101218" stroke-width="2.1" stroke-linejoin="round"/>
    <path d="M 122 229 L 148 231" stroke="url(#${p}_gold_trim)" stroke-width="2"/>
    <path d="M 78 154 L 128 154 L 134 186 L 112 194 L 96 184 L 74 190 Z" fill="url(#${p}_crimson_plate)" stroke="#140708" stroke-width="2" stroke-linejoin="round"/>
    <path d="M 96 156 L 96 184 M 112 156 L 112 194" stroke="#140708" stroke-width="1.8"/>
    <path d="M 80 184 L 94 180 M 99 180 L 110 188 M 115 188 L 131 182" stroke="url(#${p}_gold_trim)" stroke-width="1.6"/>
    <path d="M 74 96 L 128 96 L 132 146 L 106 160 L 76 148 Z" fill="url(#${p}_steel)" stroke="#101218" stroke-width="2.4" stroke-linejoin="round"/>
    <path d="M 86 102 L 122 102 L 124 136 L 106 149 L 86 138 Z" fill="url(#${p}_crimson_plate)" stroke="#180809" stroke-width="1.8" stroke-linejoin="round"/>
    <polygon points="106,108 115,122 106,138 97,122" fill="url(#${p}_gold_trim)" stroke="#1b0c06" stroke-width="1.3"/>
    <polygon points="106,114 110,122 106,131 102,122" fill="url(#${p}_fire_core)"/>
    <path d="M 82 114 L 92 118 M 82 126 L 92 130 M 120 116 L 129 114 M 120 128 L 129 126" stroke="#c0cad6" stroke-width="1.8" stroke-linecap="round"/>
    <rect x="74" y="144" width="58" height="14" rx="3" fill="#2a1614" stroke="#100808" stroke-width="2"/>
    <rect x="97" y="142" width="18" height="18" rx="3" fill="url(#${p}_gold_trim)" stroke="#160a06" stroke-width="1.6"/>
    <circle cx="106" cy="151" r="3.2" fill="#ff6a1c" stroke="#2a0a06" stroke-width="1"/>
    <path d="M 74 106 L 56 134 L 64 156 L 82 152 L 82 128 Z" fill="url(#${p}_steel_dark)" stroke="#101218" stroke-width="2" stroke-linejoin="round"/>
    <path d="M 58 144 L 78 142 L 80 162 L 60 164 Z" fill="url(#${p}_steel)" stroke="#101218" stroke-width="1.8" stroke-linejoin="round"/>
    <line x1="60" y1="152" x2="78" y2="151" stroke="url(#${p}_gold_trim)" stroke-width="1.8"/>
    <g>
      <path d="M 56 106 C 54 84 74 74 92 84 L 90 112 C 74 116 62 114 56 106 Z" fill="url(#${p}_steel)" stroke="#101218" stroke-width="2.2" stroke-linejoin="round"/>
      <path d="M 60 98 C 70 92 80 92 88 96" fill="none" stroke="url(#${p}_gold_trim)" stroke-width="2"/>
      <polygon points="62,86 44,68 72,80" fill="url(#${p}_steel)" stroke="#101218" stroke-width="1.6"/>
      <polygon points="72,80 62,58 82,78" fill="#aeb8c4" stroke="#101218" stroke-width="1.6"/>
      <circle cx="70" cy="103" r="2.2" fill="#d8e0ea" stroke="#101218" stroke-width="1"/>
      <circle cx="82" cy="104" r="2.2" fill="#d8e0ea" stroke="#101218" stroke-width="1"/>
    </g>
    <g>
      <path d="M 116 84 C 136 78 152 92 148 112 C 136 118 122 116 114 108 Z" fill="url(#${p}_steel)" stroke="#101218" stroke-width="2.2" stroke-linejoin="round"/>
      <path d="M 118 96 C 128 92 138 94 146 102" fill="none" stroke="url(#${p}_gold_trim)" stroke-width="2"/>
      <polygon points="134,84 154,64 144,92" fill="#b4becb" stroke="#101218" stroke-width="1.6"/>
      <circle cx="128" cy="104" r="2.2" fill="#d8e0ea" stroke="#101218" stroke-width="1"/>
      <circle cx="139" cy="106" r="2.2" fill="#d8e0ea" stroke="#101218" stroke-width="1"/>
    </g>
  </g>

  <g class="head part-head" data-part="head">
    <path d="M 88 86 L 122 86 L 118 98 L 92 98 Z" fill="url(#${p}_steel_dark)" stroke="#101218" stroke-width="1.8"/>
    <path d="M 92 60 C 70 50 56 30 66 12 C 74 28 84 40 100 48 Z" fill="url(#${p}_horn)" stroke="#101218" stroke-width="2" stroke-linejoin="round"/>
    <path d="M 74 34 Q 80 40 86 38" fill="none" stroke="#140c0f" stroke-width="1.4" opacity="0.7"/>
    <path d="M 84 62 C 84 40 116 36 128 54 L 132 76 L 120 92 L 94 92 L 84 78 Z" fill="url(#${p}_steel)" stroke="#101218" stroke-width="2.3" stroke-linejoin="round"/>
    <path d="M 98 44 C 82 28 60 28 46 42 C 64 40 78 44 92 54 Z" fill="url(#${p}_crimson_plate)" stroke="#140608" stroke-width="1.8"/>
    <path d="M 102 52 L 132 58 L 134 74 L 120 88 L 100 84 Z" fill="url(#${p}_steel_dark)" stroke="#101218" stroke-width="1.8"/>
    <path d="M 100 58 L 133 63 L 131 69 L 102 65 Z" fill="#0d0405"/>
    <circle cx="114" cy="64" r="7" fill="url(#${p}_eye_glow)"/>
    <circle cx="127" cy="66" r="6" fill="url(#${p}_eye_glow)"/>
    <polygon points="108,62 119,65 113,67" fill="#fff7c2"/>
    <polygon points="122,64 131,66 126,68" fill="#fff7c2"/>
    <path d="M 102 53 L 118 46 L 131 58" fill="none" stroke="url(#${p}_gold_trim)" stroke-width="2.2" stroke-linecap="round"/>
    <path d="M 106 76 L 128 79 M 108 82 L 124 84" stroke="#8e99a8" stroke-width="1.5" stroke-linecap="round"/>
    <path d="M 114 54 C 128 42 146 28 148 8 C 138 24 126 34 106 46 Z" fill="url(#${p}_horn)" stroke="#101218" stroke-width="2" stroke-linejoin="round"/>
    <path d="M 134 28 Q 130 34 124 34" fill="none" stroke="#140c0f" stroke-width="1.4" opacity="0.7"/>
  </g>

  <g class="sword-arm part-sword-arm" data-part="sword-arm">
    <path d="M 148 118 Q 178 80 202 36 Q 214 58 206 86 Q 216 96 196 124 Q 176 144 152 144 Z" fill="#ff5412" opacity="0.32"/>
    <path d="M 154 116 Q 182 82 204 44 Q 204 72 192 98 Q 174 126 154 134 Z" fill="url(#${p}_fire_core)" opacity="0.46"/>
    <polygon points="120,164 138,144 146,150 128,170" fill="#3a1912" stroke="#100808" stroke-width="1.8"/>
    <circle cx="122" cy="168" r="6" fill="url(#${p}_gold_trim)" stroke="#120906" stroke-width="1.8"/>
    <circle cx="122" cy="168" r="2.2" fill="#ff681a"/>
    <polygon points="142,138 198,42 212,26 208,52 158,150" fill="url(#${p}_blade)" stroke="#101218" stroke-width="2.3" stroke-linejoin="round"/>
    <polygon points="198,42 212,26 208,52 158,150 151,144" fill="#dfe8f2" opacity="0.32"/>
    <path d="M 150 140 L 201 44" stroke="#ff520d" stroke-width="4.2" stroke-linecap="round"/>
    <path d="M 152 136 L 199 48" stroke="#fff3a8" stroke-width="1.6" stroke-linecap="round"/>
    <polygon points="154,116 148,108 160,106" fill="#232833" stroke="#101218" stroke-width="1.2"/>
    <polygon points="164,138 172,136 168,128" fill="#232833" stroke="#101218" stroke-width="1.2"/>
    <path d="M 128 128 L 146 138 L 166 154 L 158 162 L 142 150 L 124 140 Z" fill="url(#${p}_gold_trim)" stroke="#140906" stroke-width="2" stroke-linejoin="round"/>
    <polygon points="145,141 151,146 144,151 139,145" fill="#ff5e14" stroke="#fff0a6" stroke-width="1"/>
    <path d="M 124 108 L 142 132 L 136 154 L 118 144 L 114 116 Z" fill="url(#${p}_steel_dark)" stroke="#101218" stroke-width="2" stroke-linejoin="round"/>
    <path d="M 124 138 L 144 144 L 142 162 L 122 156 Z" fill="url(#${p}_steel)" stroke="#101218" stroke-width="2" stroke-linejoin="round"/>
    <path d="M 126 146 L 142 150 M 125 151 L 141 155" stroke="#101218" stroke-width="1.4"/>
    <circle cx="135" cy="142" r="2.2" fill="#f7d27a"/>
    <circle cx="206" cy="40" r="2.8" fill="#fff4b8"/>
    <circle cx="192" cy="70" r="2.2" fill="#ff9e2c"/>
    <circle cx="212" cy="64" r="1.9" fill="#ff5414"/>
    <circle cx="178" cy="108" r="2.3" fill="#ffe169"/>
  </g>
</svg>`;
}

/**
 * Returns a bespoke, recognizable dark-fantasy 2D SVG sprite (viewBox="0 0 220 240", facing left)
 * for any Slay the Spire monster (Acts 1-4 + deterministic fallback).
 * @param {string} monsterName
 * @param {string} [monsterId]
 * @returns {string}
 */
export function getMonsterSvg(monsterName, monsterId) {
  const key = normalizeMonsterKey(monsterName, monsterId);
  const label = esc(monsterName || monsterId || 'Spire Monster');
  const p = nextId('m');

  return (
    renderAct1Monster(key, p, label) ||
    renderAct2Monster(key, p, label) ||
    renderAct34Monster(key, p, label) ||
    renderFallbackMonster(key, p, label)
  );
}

if (typeof window !== 'undefined') {
  window.STSAssets = window.STSAssets || {};
  window.STSAssets.getIroncladSvg = getIroncladSvg;
  window.STSAssets.getMonsterSvg = getMonsterSvg;
}
