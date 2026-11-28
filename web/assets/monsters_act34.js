// Bespoke Act 3 & Act 4 Slay the Spire Enemy & Boss SVG Sprites (viewBox="0 0 220 240", facing left)
// Plus Smart Deterministic Dark-Fantasy Spire Monster Fallback Generator
import { wrapMonster } from './monsters_act1.js';

function hashStr(str) {
  let h = 2166136261;
  for (let i = 0; i < str.length; i += 1) {
    h ^= str.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

export function renderAct34Monster(key, p, label) {
  if (key === 'ORB_WALKER') {
    return wrapMonster(p, 'm-orb-walker', label, `
      <radialGradient id="${p}_ow" cx="42%" cy="38%" r="58%">
        <stop offset="0%" stop-color="#fff4b8"/><stop offset="45%" stop-color="#ff8c24"/><stop offset="100%" stop-color="#9e1c0a"/>
      </radialGradient>
    `, `
      <!-- Mechanical Obsidian Tripod Legs -->
      <path d="M 82 138 L 48 186 L 56 218 M 110 144 L 110 218 M 138 138 L 172 186 L 164 218" fill="none" stroke="#363c4a" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 82 138 L 48 186 L 56 218 M 110 144 L 110 218 M 138 138 L 172 186 L 164 218" fill="none" stroke="#8592a6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Blazing Glass Orb Chassis -->
      <circle cx="110" cy="106" r="46" fill="#232836" stroke="#10121a" stroke-width="2.8"/>
      <circle cx="104" cy="106" r="32" fill="url(#${p}_ow)" stroke="#f0c45c" stroke-width="2.4"/>
      <ellipse cx="96" cy="106" rx="10" ry="18" fill="#1c0806"/>
      <circle cx="94" cy="102" r="4" fill="#fff7cc"/>
    `, 66);
  }

  if (key === 'GIANT_HEAD') {
    return wrapMonster(p, 'm-giant-head', label, `
      <linearGradient id="${p}_gh" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#7c828f"/><stop offset="52%" stop-color="#454a54"/><stop offset="100%" stop-color="#1b1e24"/>
      </linearGradient>
    `, `
      <!-- Colossal Weathered Floating Stone Monolith Head -->
      <path d="M 52 54 C 66 22 156 22 172 58 L 178 164 L 154 202 L 72 202 L 46 160 Z" fill="url(#${p}_gh)" stroke="#101218" stroke-width="3" stroke-linejoin="round"/>
      <!-- Heavy Chiseled Brow & Nose -->
      <path d="M 56 88 L 154 88 L 146 106 L 62 106 Z" fill="#2e323b" stroke="#101218" stroke-width="2"/>
      <polygon points="88,104 106,104 100,148 80,144" fill="#5e6470" stroke="#101218" stroke-width="2"/>
      <!-- Glowing Crimson Stone Fissures & Eyes -->
      <polygon points="62,110 82,114 68,124" fill="#ff4824"/>
      <polygon points="128,110 108,114 122,124" fill="#ff4824"/>
      <path d="M 142 42 L 130 74 L 148 92 M 58 148 L 76 164 L 68 192" fill="none" stroke="#ff5e1c" stroke-width="2.6" stroke-linecap="round"/>
      <!-- Grim Chiseled Mouth -->
      <path d="M 74 172 L 136 172" stroke="#14161c" stroke-width="5" stroke-linecap="round"/>
    `, 74);
  }

  if (key === 'NEMESIS') {
    return wrapMonster(p, 'm-nemesis', label, `
      <linearGradient id="${p}_nm" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" stop-color="#2c2438"/><stop offset="55%" stop-color="#140f1c"/><stop offset="100%" stop-color="#07050a"/>
      </linearGradient>
    `, `
      <!-- Colossal Spectral Scythe -->
      <line x1="66" y1="36" x2="96" y2="214" stroke="#362c42" stroke-width="5"/>
      <path d="M 68 38 C 24 44 12 84 26 116 C 32 88 52 72 78 66 Z" fill="#c8d8eb" stroke="#10141c" stroke-width="2.4" stroke-linejoin="round"/>
      <path d="M 62 46 C 32 54 22 80 28 102" fill="none" stroke="#78e8ff" stroke-width="2"/>
      <!-- Flowing Ethereal Reaper Cloak -->
      <path d="M 92 78 L 154 78 L 182 212 L 152 194 L 130 216 L 106 196 L 82 214 Z" fill="url(#${p}_nm)" stroke="#06040a" stroke-width="2.6" stroke-linejoin="round"/>
      <!-- Hood & Pale Glowing Skull Mask -->
      <path d="M 88 64 C 92 26 146 26 150 64 L 152 94 L 86 94 Z" fill="url(#${p}_nm)" stroke="#06040a" stroke-width="2.5"/>
      <path d="M 98 56 C 98 40 134 40 134 56 L 130 82 L 116 90 L 102 82 Z" fill="#ebe6dc" stroke="#140e18" stroke-width="2"/>
      <polygon points="104,64 114,68 106,72" fill="#ff3842"/>
      <polygon points="128,64 118,68 126,72" fill="#ff3842"/>
    `, 66);
  }

  if (key === 'REPTOMANCER' || key === 'DAGGER') {
    if (key === 'DAGGER') {
      return wrapMonster(p, 'm-dagger', label, `
        <linearGradient id="${p}_dg" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#f0f5fa"/><stop offset="55%" stop-color="#8b97a8"/><stop offset="100%" stop-color="#2c3340"/>
        </linearGradient>
      `, `
        <ellipse cx="110" cy="118" rx="48" ry="56" fill="#b94dff" opacity="0.22"/>
        <polygon points="44,126 142,84 156,104 68,144" fill="url(#${p}_dg)" stroke="#12141c" stroke-width="2.4" stroke-linejoin="round"/>
        <line x1="138" y1="74" x2="164" y2="114" stroke="#f0c45c" stroke-width="6" stroke-linecap="round"/>
        <line x1="152" y1="92" x2="182" y2="80" stroke="#5e2428" stroke-width="7" stroke-linecap="round"/>
        <circle cx="184" cy="79" r="5" fill="#ff4824"/>
      `, 42);
    }
    return wrapMonster(p, 'm-reptomancer', label, `
      <linearGradient id="${p}_rp" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#2e8c7a"/><stop offset="55%" stop-color="#174d4a"/><stop offset="100%" stop-color="#092124"/>
      </linearGradient>
    `, `
      <!-- Hovering Cursed Daggers -->
      <polygon points="34,88 70,74 74,84 40,96" fill="#d9e4f0" stroke="#10141c" stroke-width="1.6"/>
      <polygon points="154,68 190,56 194,66 160,78" fill="#d9e4f0" stroke="#10141c" stroke-width="1.6"/>
      <!-- Serpent-Priestess Ceremonial Robes & Coiled Tail -->
      <path d="M 86 92 L 144 92 L 166 206 C 142 218 96 218 72 204 Z" fill="url(#${p}_rp)" stroke="#09181a" stroke-width="2.6"/>
      <path d="M 102 96 L 128 96 L 134 206 L 96 206 Z" fill="#d9a441" opacity="0.52"/>
      <!-- Cobra Hood Headdress -->
      <path d="M 78 66 C 84 30 144 30 150 66 L 144 94 L 84 94 Z" fill="url(#${p}_rp)" stroke="#f0c45c" stroke-width="2.2"/>
      <circle cx="104" cy="68" r="4.5" fill="#ffe159"/>
      <circle cx="122" cy="68" r="4.5" fill="#ffe159"/>
    `, 62);
  }

  if (key === 'DARKLING' || key === 'THE_MAW' || key === 'WRITHING_MASS' || key === 'SPIRE_GROWTH') {
    const isGrowth = key === 'SPIRE_GROWTH';
    const isMass = key === 'WRITHING_MASS';
    const c1 = isGrowth ? '#9c2d3b' : isMass ? '#7c329e' : '#362e47';
    const c2 = isGrowth ? '#3d1019' : isMass ? '#2b0d3d' : '#120e1c';
    return wrapMonster(p, 'm-eldritch', label, `
      <radialGradient id="${p}_el" cx="46%" cy="40%" r="62%">
        <stop offset="0%" stop-color="${c1}"/><stop offset="100%" stop-color="${c2}"/>
      </radialGradient>
    `, `
      <!-- Writhing Tentacles / Roots -->
      <path d="M 76 172 Q 36 154 26 124 M 80 188 Q 38 196 28 214 M 148 164 Q 186 144 194 112 M 146 188 Q 182 198 192 214" fill="none" stroke="${c1}" stroke-width="10" stroke-linecap="round"/>
      <!-- Aberration Core Mass -->
      <path d="M 54 156 C 46 92 86 58 124 64 C 168 70 184 126 174 176 C 154 206 78 206 54 156 Z" fill="url(#${p}_el)" stroke="#0c0712" stroke-width="2.8"/>
      <!-- Multiple Glowing Eyes -->
      <circle cx="84" cy="108" r="8" fill="#ffe159" stroke="#140812" stroke-width="1.6"/>
      <circle cx="116" cy="96" r="6" fill="#ff5e38" stroke="#140812" stroke-width="1.4"/>
      <circle cx="142" cy="118" r="7" fill="#ffe159" stroke="#140812" stroke-width="1.6"/>
      <circle cx="82" cy="108" r="3" fill="#12060c"/>
      <circle cx="140" cy="118" r="2.8" fill="#12060c"/>
      <!-- Jagged Fanged Maw -->
      <path d="M 66 150 Q 106 178 148 148 Q 106 164 66 150 Z" fill="#16040a"/>
      <polygon points="78,154 86,166 94,156" fill="#f0e8d8"/>
      <polygon points="104,158 112,170 120,158" fill="#f0e8d8"/>
      <polygon points="128,154 134,164 140,152" fill="#f0e8d8"/>
    `, 72);
  }

  if (key === 'EXPLODER' || key === 'REPULSOR' || key === 'SPIKER') {
    const isExp = key === 'EXPLODER';
    const isSpk = key === 'SPIKER';
    const core = isExp ? '#ff5414' : isSpk ? '#c93852' : '#52c8ff';
    return wrapMonster(p, 'm-shape', label, `
      <linearGradient id="${p}_shg" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#8c7a5c"/><stop offset="100%" stop-color="#2c241b"/>
      </linearGradient>
    `, `
      ${isSpk ? `<polygon points="110,36 122,74 98,74"/><polygon points="110,204 122,166 98,166"/><polygon points="32,120 70,108 70,132"/><polygon points="188,120 150,108 150,132"/>`.replace(/<polygon/g, '<polygon fill="#d0dae6" stroke="#12141a" stroke-width="2"') : ''}
      <polygon points="110,56 166,120 110,184 54,120" fill="url(#${p}_shg)" stroke="#140e08" stroke-width="2.8" stroke-linejoin="round"/>
      <circle cx="110" cy="120" r="24" fill="${core}" stroke="#fff0b5" stroke-width="2"/>
      <circle cx="106" cy="120" r="9" fill="#ffffff" opacity="0.8"/>
    `, 54);
  }

  if (key === 'TRANSIENT') {
    return wrapMonster(p, 'm-transient', label, `
      <linearGradient id="${p}_tr" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" stop-color="#a8b8d4" stop-opacity="0.92"/><stop offset="65%" stop-color="#45506b" stop-opacity="0.72"/><stop offset="100%" stop-color="#171b29" stop-opacity="0.1"/>
      </linearGradient>
    `, `
      <!-- Colossal Fading Spectral Stone Titan -->
      <path d="M 60 88 C 68 38 152 38 160 88 L 178 188 L 146 212 L 116 190 L 86 214 L 46 186 Z" fill="url(#${p}_tr)" stroke="#182036" stroke-width="2.5"/>
      <circle cx="94" cy="96" r="10" fill="#0d1221"/>
      <circle cx="126" cy="96" r="10" fill="#0d1221"/>
      <circle cx="94" cy="96" r="4.5" fill="#9ce8ff"/>
      <circle cx="126" cy="96" r="4.5" fill="#9ce8ff"/>
      <path d="M 88 134 Q 110 154 132 134" fill="none" stroke="#0d1221" stroke-width="5" stroke-linecap="round"/>
    `, 72);
  }

  if (key === 'TIME_EATER') {
    return wrapMonster(p, 'm-time-eater', label, `
      <linearGradient id="${p}_te" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#4e599c"/><stop offset="52%" stop-color="#272c5e"/><stop offset="100%" stop-color="#11122b"/>
      </linearGradient>
    `, `
      <!-- Giant Pocket-Watch Clockwork Staff -->
      <line x1="48" y1="68" x2="62" y2="216" stroke="#8f6b32" stroke-width="6"/>
      <circle cx="48" cy="64" r="24" fill="#2c2440" stroke="#f0c45c" stroke-width="3.2"/>
      <path d="M 48 48 L 48 64 L 60 70" fill="none" stroke="#ffe184" stroke-width="2.6" stroke-linecap="round"/>
      <!-- Hulking Hooded Slug-Sorcerer Body -->
      <path d="M 76 74 C 86 34 152 34 164 78 L 188 194 C 166 220 90 222 68 198 Z" fill="url(#${p}_te)" stroke="#0d0e1c" stroke-width="2.8" stroke-linejoin="round"/>
      <!-- Slug-Sorcerer Face Under Hood -->
      <ellipse cx="108" cy="86" rx="26" ry="22" fill="#467a6e" stroke="#0d1c1a" stroke-width="2"/>
      <circle cx="96" cy="84" r="5" fill="#ffe166"/>
      <circle cx="116" cy="84" r="5" fill="#ffe166"/>
      <!-- Gold Clockwork Sash -->
      <path d="M 78 134 Q 124 148 172 134" fill="none" stroke="#f0c45c" stroke-width="4"/>
      <circle cx="122" cy="144" r="10" fill="#f0c45c" stroke="#241606" stroke-width="2"/>
    `, 78);
  }

  if (key === 'AWAKENED_ONE') {
    return wrapMonster(p, 'm-awakened-one', label, `
      <linearGradient id="${p}_ao" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#3c4663"/><stop offset="55%" stop-color="#1c2136"/><stop offset="100%" stop-color="#0b0d17"/>
      </linearGradient>
    `, `
      <!-- Massive Spiked Obsidian Wings -->
      <path d="M 96 106 L 18 32 L 38 82 L 16 104 L 58 132 L 88 136 Z" fill="url(#${p}_ao)" stroke="#090b12" stroke-width="2.6" stroke-linejoin="round"/>
      <path d="M 126 106 L 204 32 L 184 82 L 206 104 L 164 132 L 134 136 Z" fill="url(#${p}_ao)" stroke="#090b12" stroke-width="2.6" stroke-linejoin="round"/>
      <!-- Towering Crow-God Body -->
      <path d="M 80 86 L 144 86 L 154 208 L 124 196 L 112 214 L 96 196 L 70 208 Z" fill="url(#${p}_ao)" stroke="#090b12" stroke-width="2.6"/>
      <!-- Ritual Dagger Piercing Chest -->
      <polygon points="104,132 138,118 144,128 110,144" fill="#d9e4f0" stroke="#10141c" stroke-width="1.8"/>
      <circle cx="112" cy="136" r="10" fill="#42f5d4" opacity="0.45"/>
      <!-- Horned Crow-God Head & Third Eye -->
      <circle cx="112" cy="64" r="24" fill="url(#${p}_ao)" stroke="#090b12" stroke-width="2.4"/>
      <path d="M 90 62 L 56 72 L 90 80 Z" fill="#e8dcc8" stroke="#14100c" stroke-width="2"/>
      <circle cx="98" cy="60" r="4.5" fill="#42f5d4"/>
      <circle cx="112" cy="48" r="5" fill="#7df2ff" stroke="#ffffff" stroke-width="1"/>
    `, 74);
  }

  if (key === 'DONU' || key === 'DECA') {
    const isDonu = key === 'DONU';
    if (isDonu) {
      return wrapMonster(p, 'm-donu', label, `
        <linearGradient id="${p}_dn" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#f5c65c"/><stop offset="55%" stop-color="#b87624"/><stop offset="100%" stop-color="#4d2b0c"/>
        </linearGradient>
      `, `
        <!-- Circular Ancient Ring-Golem Legs & Arms -->
        <path d="M 84 166 L 76 216 M 136 166 L 144 216 M 54 126 L 26 108 M 166 126 L 194 108" stroke="#784c18" stroke-width="12" stroke-linecap="round"/>
        <!-- Giant Golden Donut Monolith -->
        <path fill-rule="evenodd" d="M 110 42 A 68 68 0 1 0 110 178 A 68 68 0 1 0 110 42 Z M 110 82 A 28 28 0 1 1 110 138 A 28 28 0 1 1 110 82 Z" fill="url(#${p}_dn)" stroke="#241304" stroke-width="3"/>
        <circle cx="82" cy="84" r="6" fill="#ff4824"/>
        <circle cx="138" cy="84" r="6" fill="#ff4824"/>
      `, 68);
    }
    return wrapMonster(p, 'm-deca', label, `
      <linearGradient id="${p}_dc" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#8ab8d9"/><stop offset="55%" stop-color="#3c668c"/><stop offset="100%" stop-color="#172b40"/>
      </linearGradient>
    `, `
      <path d="M 86 168 L 78 216 M 134 168 L 142 216 M 52 124 L 26 142 M 168 124 L 194 142" stroke="#2a4866" stroke-width="12" stroke-linecap="round"/>
      <!-- Angular Octagonal Shield-Golem -->
      <polygon points="110,36 168,78 168,154 110,192 52,154 52,78" fill="url(#${p}_dc)" stroke="#0e1a29" stroke-width="3" stroke-linejoin="round"/>
      <polygon points="110,64 142,92 142,140 110,164 78,140 78,92" fill="#1e3652" stroke="#b5e0ff" stroke-width="1.8"/>
      <circle cx="94" cy="112" r="5.5" fill="#7df2ff"/>
      <circle cx="126" cy="112" r="5.5" fill="#7df2ff"/>
    `, 68);
  }

  if (key === 'SPIRE_SHIELD' || key === 'SPIRE_SPEAR') {
    const isShield = key === 'SPIRE_SHIELD';
    return wrapMonster(p, isShield ? 'm-spire-shield' : 'm-spire-spear', label, `
      <linearGradient id="${p}_sp4" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="#5c4654"/><stop offset="50%" stop-color="#261922"/><stop offset="100%" stop-color="#0e080d"/>
      </linearGradient>
    `, isShield ? `
      <path d="M 48 48 L 172 48 L 164 156 L 110 206 L 56 156 Z" fill="url(#${p}_sp4)" stroke="#ff4824" stroke-width="2.8" stroke-linejoin="round"/>
      <polygon points="110,74 142,118 110,168 78,118" fill="#8c141c" stroke="#f0c45c" stroke-width="2"/>
      <circle cx="110" cy="118" r="14" fill="#ff541c"/>
      <circle cx="110" cy="118" r="6" fill="#fff4b8"/>
    ` : `
      <line x1="36" y1="54" x2="184" y2="196" stroke="#d9a441" stroke-width="7" stroke-linecap="round"/>
      <polygon points="20,38 78,66 52,92" fill="#e0e8f2" stroke="#14080a" stroke-width="2.4"/>
      <polygon points="62,56 96,38 82,78" fill="#c92424" stroke="#14080a" stroke-width="2"/>
      <polygon points="44,74 28,108 68,94" fill="#c92424" stroke="#14080a" stroke-width="2"/>
      <circle cx="64" cy="80" r="12" fill="#ff5e1c" stroke="#fff0a6" stroke-width="2"/>
    `, 62);
  }

  if (key === 'CORRUPT_HEART') {
    return wrapMonster(p, 'm-corrupt-heart', label, `
      <radialGradient id="${p}_ht" cx="46%" cy="42%" r="58%">
        <stop offset="0%" stop-color="#ff5e42"/><stop offset="45%" stop-color="#b51220"/><stop offset="100%" stop-color="#36040a"/>
      </radialGradient>
      <radialGradient id="${p}_hg" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stop-color="#ff3814" stop-opacity="0.5"/><stop offset="100%" stop-color="#2b0306" stop-opacity="0"/>
      </radialGradient>
    `, `
      <circle cx="110" cy="120" r="96" fill="url(#${p}_hg)"/>
      <!-- Throbbing Dark Arteries & Tendrils -->
      <path d="M 76 62 C 58 28 36 22 24 14 M 114 48 C 118 22 126 12 138 6 M 148 64 C 172 36 188 26 202 18" fill="none" stroke="#6b0d1a" stroke-width="12" stroke-linecap="round"/>
      <path d="M 72 178 C 52 198 34 210 22 222 M 148 178 C 168 198 186 210 198 222" fill="none" stroke="#540a14" stroke-width="10" stroke-linecap="round"/>
      <!-- Colossal Biomechanical Heart of the Spire -->
      <path d="M 110 202 C 56 166 36 120 46 82 C 56 46 92 48 110 72 C 128 48 164 46 174 82 C 184 120 164 166 110 202 Z" fill="url(#${p}_ht)" stroke="#160306" stroke-width="3.2" stroke-linejoin="round"/>
      <!-- Obsidian Ribbed Armor Bands -->
      <path d="M 52 106 Q 110 124 168 106 M 62 142 Q 110 158 158 142" fill="none" stroke="#240d14" stroke-width="6"/>
      <!-- Glowing Infernal Veins & Pulsing Core -->
      <path d="M 110 74 L 110 184 M 76 92 L 110 122 L 144 92 M 80 148 L 110 122 L 140 148" fill="none" stroke="#ff9d3b" stroke-width="3" stroke-linecap="round"/>
      <polygon points="110,98 128,122 110,148 92,122" fill="#ffe166" stroke="#ff3814" stroke-width="2.4"/>
      <circle cx="110" cy="122" r="7" fill="#ffffff"/>
    `, 82);
  }

  return null;
}

/**
 * Deterministic dark-fantasy Spire Monster fallback generator for any unrecognized monster ID.
 */
export function renderFallbackMonster(key, p, label) {
  const h = hashStr(key || 'SPIRE_MONSTER');
  const palettes = [
    ['#b83a34', '#5c1418', '#220608', '#ffe166'],
    ['#6e4bb8', '#331d63', '#120926', '#7df2ff'],
    ['#4ca65e', '#1e542c', '#0b2112', '#d4ff66'],
    ['#c98a3b', '#6b4214', '#261606', '#ffea80'],
    ['#4a7ea8', '#1f3d5c', '#0c1826', '#9ce8ff'],
  ];
  const [c1, c2, c3, eye] = palettes[h % palettes.length];
  const arch = h % 3;

  let body = '';
  if (arch === 0) {
    // Horned Spire Brute
    body = `
      <path d="M 84 166 L 74 214 L 96 214 L 106 172 M 126 166 L 138 214 L 160 214 L 146 170" fill="${c2}" stroke="#100a10" stroke-width="2.4"/>
      <path d="M 68 88 L 154 88 L 148 168 L 74 168 Z" fill="url(#${p}_fb)" stroke="#100a10" stroke-width="2.6" stroke-linejoin="round"/>
      <path d="M 88 54 C 72 38 68 20 80 14 C 84 26 92 36 102 44 Z" fill="#e6d8c3" stroke="#120c0a" stroke-width="2"/>
      <path d="M 134 54 C 150 38 154 20 142 14 C 138 26 130 36 120 44 Z" fill="#e6d8c3" stroke="#120c0a" stroke-width="2"/>
      <circle cx="110" cy="68" r="24" fill="url(#${p}_fb)" stroke="#100a10" stroke-width="2.4"/>
      <polygon points="94,64 106,68 96,72" fill="${eye}"/>
      <polygon points="124,64 112,68 122,72" fill="${eye}"/>
    `;
  } else if (arch === 1) {
    // Floating Arcane Monolith
    body = `
      <ellipse cx="110" cy="118" rx="68" ry="20" transform="rotate(-16 110 118)" fill="none" stroke="${eye}" stroke-width="2.2" stroke-dasharray="14 8"/>
      <polygon points="110,28 160,118 110,196 60,118" fill="url(#${p}_fb)" stroke="#100a12" stroke-width="2.8" stroke-linejoin="round"/>
      <circle cx="104" cy="116" r="16" fill="#120a18" stroke="${eye}" stroke-width="2"/>
      <circle cx="102" cy="116" r="7" fill="${eye}"/>
    `;
  } else {
    // Winged Spire Stalker
    body = `
      <path d="M 94 110 L 28 54 L 46 98 L 28 118 L 86 136 Z" fill="${c2}" stroke="#0e0812" stroke-width="2.4"/>
      <path d="M 126 110 L 192 54 L 174 98 L 192 118 L 134 136 Z" fill="${c2}" stroke="#0e0812" stroke-width="2.4"/>
      <ellipse cx="110" cy="134" rx="36" ry="48" fill="url(#${p}_fb)" stroke="#0e0812" stroke-width="2.6"/>
      <circle cx="96" cy="112" r="6" fill="${eye}"/>
      <circle cx="118" cy="112" r="6" fill="${eye}"/>
      <path d="M 92 138 L 102 146 L 110 138 L 118 146 L 128 138" fill="none" stroke="#f0e8d8" stroke-width="2.2"/>
    `;
  }

  return wrapMonster(p, 'm-fallback', label, `
    <linearGradient id="${p}_fb" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="${c1}"/><stop offset="55%" stop-color="${c2}"/><stop offset="100%" stop-color="${c3}"/>
    </linearGradient>
  `, body, 64);
}
