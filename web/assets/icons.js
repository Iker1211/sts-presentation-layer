// Dark-Fantasy 2D SVG Icon Helpers for Slay the Spire Viewer
// Exports: getIntentSvg, getStatusSvg, getMapNodeSvg, getRelicSvg, getPotionSvg, getHudIcon

let _iconUid = 0;

function uid(tag) {
  _iconUid += 1;
  return `ic_${tag}_${_iconUid}`;
}

function norm(val) {
  return String(val || '')
    .trim()
    .toUpperCase()
    .replace(/[^A-Z0-9]+/g, '_')
    .replace(/^_+|_+$/g, '');
}

function esc(str) {
  return String(str || '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function hashStr(str) {
  let h = 2166136261;
  for (let i = 0; i < str.length; i += 1) {
    h ^= str.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

function swordPath(fill, stroke = '#14090a') {
  return `<g>
    <polygon points="31,7 33,9 18,26 14,22" fill="${fill}" stroke="${stroke}" stroke-width="1.6" stroke-linejoin="round"/>
    <line x1="29" y1="10" x2="17" y2="23" stroke="#fff4d6" stroke-width="1.2" stroke-linecap="round"/>
    <path d="M 11 18 L 22 29 L 19 31 L 9 21 Z" fill="#e6b85c" stroke="${stroke}" stroke-width="1.4" stroke-linejoin="round"/>
    <line x1="13" y1="26" x2="8" y2="31" stroke="#6e3620" stroke-width="3.2" stroke-linecap="round"/>
    <circle cx="7.5" cy="31.5" r="2.5" fill="#e6b85c" stroke="${stroke}" stroke-width="1.2"/>
  </g>`;
}

function shieldGlyph(cx, cy, scale, gradId) {
  return `<g transform="translate(${cx},${cy}) scale(${scale})">
    <path d="M 0 -13 L 11 -9 L 10 2 C 9 8 4 12 0 14 C -4 12 -9 8 -10 2 L -11 -9 Z" fill="url(#${gradId})" stroke="#0f1520" stroke-width="1.8" stroke-linejoin="round"/>
    <path d="M 0 -9 L 7 -6 L 6 1 C 5 6 2 8 0 10 C -2 8 -5 6 -6 1 L -7 -6 Z" fill="none" stroke="#b9e2ff" stroke-width="1.1" stroke-opacity="0.7"/>
  </g>`;
}

/**
 * Returns a crisp 40x40 SVG intent badge for a monster intent type.
 * Supports: ATTACK, ATTACK_BUFF, ATTACK_DEBUFF, ATTACK_DEFEND, DEFEND,
 * DEFEND_BUFF, DEFEND_DEBUFF, BUFF, DEBUFF, STRONG_DEBUFF, SLEEP, STUN, ESCAPE, MAGIC, UNKNOWN.
 * @param {string} intentType
 * @returns {string}
 */
export function getIntentSvg(intentType) {
  const k = norm(intentType);
  const p = uid('int');

  const isAtk = k.includes('ATTACK') || k === 'DMG' || k === 'STRIKE';
  const isDef = k.includes('DEFEND') || k.includes('BLOCK');
  const isBuf = k.includes('BUFF');
  const isDeb = k.includes('DEBUFF') || k.includes('HEX') || k.includes('CURSE');
  const isStrongDeb = k.includes('STRONG_DEBUFF');
  const isSleep = k.includes('SLEEP') || k === 'ASLEEP';
  const isStun = k.includes('STUN');
  const isEscape = k.includes('ESCAPE') || k.includes('FLEE');

  if (isAtk && isDef) {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" class="svg-icon intent-icon intent-attack-defend" role="img" aria-label="Attack and Defend">
      <defs>
        <linearGradient id="${p}_sw" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#ffe0a6"/><stop offset="50%" stop-color="#ff5e2b"/><stop offset="100%" stop-color="#a81212"/></linearGradient>
        <linearGradient id="${p}_sh" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" stop-color="#7fd0ff"/><stop offset="100%" stop-color="#225e9c"/></linearGradient>
      </defs>
      ${swordPath(`url(#${p}_sw)`)}
      ${shieldGlyph(28, 26, 0.72, `${p}_sh`)}
    </svg>`;
  }

  if (isAtk && isBuf) {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" class="svg-icon intent-icon intent-attack-buff" role="img" aria-label="Attack and Buff">
      <defs>
        <linearGradient id="${p}_sw" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#ffe6a8"/><stop offset="50%" stop-color="#ff6a26"/><stop offset="100%" stop-color="#b51414"/></linearGradient>
      </defs>
      ${swordPath(`url(#${p}_sw)`)}
      <polygon points="29,18 35,25 31.5,25 31.5,33 26.5,33 26.5,25 23,25" fill="#52e396" stroke="#0c2618" stroke-width="1.4" stroke-linejoin="round"/>
    </svg>`;
  }

  if (isAtk && isDeb) {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" class="svg-icon intent-icon intent-attack-debuff" role="img" aria-label="Attack and Debuff">
      <defs>
        <linearGradient id="${p}_sw" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#ffe2a3"/><stop offset="50%" stop-color="#ff5324"/><stop offset="100%" stop-color="#9e0e14"/></linearGradient>
      </defs>
      ${swordPath(`url(#${p}_sw)`)}
      <polygon points="29,18 35,23 32,32 26,32 23,23" fill="#b95cff" stroke="#220a38" stroke-width="1.4" stroke-linejoin="round"/>
      <circle cx="29" cy="25" r="2.2" fill="#f5d6ff"/>
    </svg>`;
  }

  if (isAtk) {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" class="svg-icon intent-icon intent-attack" role="img" aria-label="Attack">
      <defs>
        <radialGradient id="${p}_gl" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#ff5a1f" stop-opacity="0.45"/><stop offset="100%" stop-color="#ff2400" stop-opacity="0"/></radialGradient>
        <linearGradient id="${p}_sw" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#fff0c2"/><stop offset="45%" stop-color="#ff6b26"/><stop offset="100%" stop-color="#b51414"/></linearGradient>
      </defs>
      <circle cx="20" cy="20" r="17" fill="url(#${p}_gl)"/>
      ${swordPath(`url(#${p}_sw)`)}
    </svg>`;
  }

  if (isDef && isBuf) {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" class="svg-icon intent-icon intent-defend-buff" role="img" aria-label="Defend and Buff">
      <defs>
        <linearGradient id="${p}_sh" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" stop-color="#8cd6ff"/><stop offset="100%" stop-color="#1f5b99"/></linearGradient>
      </defs>
      ${shieldGlyph(17, 20, 1.0, `${p}_sh`)}
      <polygon points="30,14 36,21 32.5,21 32.5,30 27.5,30 27.5,21 24,21" fill="#52e396" stroke="#0c2618" stroke-width="1.4" stroke-linejoin="round"/>
    </svg>`;
  }

  if (isDef && isDeb) {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" class="svg-icon intent-icon intent-defend-debuff" role="img" aria-label="Defend and Debuff">
      <defs>
        <linearGradient id="${p}_sh" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" stop-color="#8cd6ff"/><stop offset="100%" stop-color="#1f5b99"/></linearGradient>
      </defs>
      ${shieldGlyph(17, 20, 1.0, `${p}_sh`)}
      <polygon points="30,17 36,22 33,31 27,31 24,22" fill="#b95cff" stroke="#220a38" stroke-width="1.4" stroke-linejoin="round"/>
    </svg>`;
  }

  if (isDef) {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" class="svg-icon intent-icon intent-defend" role="img" aria-label="Defend">
      <defs>
        <radialGradient id="${p}_gl" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#4bb8ff" stop-opacity="0.38"/><stop offset="100%" stop-color="#104075" stop-opacity="0"/></radialGradient>
        <linearGradient id="${p}_sh" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" stop-color="#9adfff"/><stop offset="52%" stop-color="#3c8cd6"/><stop offset="100%" stop-color="#194275"/></linearGradient>
      </defs>
      <circle cx="20" cy="20" r="17" fill="url(#${p}_gl)"/>
      ${shieldGlyph(20, 20, 1.15, `${p}_sh`)}
    </svg>`;
  }

  if (isBuf) {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" class="svg-icon intent-icon intent-buff" role="img" aria-label="Buff">
      <defs>
        <linearGradient id="${p}_bf" x1="0%" y1="100%" x2="0%" y2="0%"><stop offset="0%" stop-color="#168c4c"/><stop offset="55%" stop-color="#48e08e"/><stop offset="100%" stop-color="#d4ffe6"/></linearGradient>
      </defs>
      <circle cx="20" cy="20" r="16" fill="#103824" fill-opacity="0.55" stroke="#44d987" stroke-width="1.4"/>
      <polygon points="20,7 31,19 25,19 25,32 15,32 15,19 9,19" fill="url(#${p}_bf)" stroke="#092114" stroke-width="1.7" stroke-linejoin="round"/>
      <circle cx="11" cy="11" r="1.8" fill="#c9ffe0"/>
      <circle cx="30" cy="11" r="1.6" fill="#c9ffe0"/>
    </svg>`;
  }

  if (isDeb) {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" class="svg-icon intent-icon intent-debuff" role="img" aria-label="Debuff">
      <defs>
        <radialGradient id="${p}_db" cx="50%" cy="45%" r="55%"><stop offset="0%" stop-color="#f2b8ff"/><stop offset="48%" stop-color="#a542f5"/><stop offset="100%" stop-color="#3e0e6e"/></radialGradient>
      </defs>
      <polygon points="20,5 33,13 33,27 20,35 7,27 7,13" fill="url(#${p}_db)" stroke="#1a052e" stroke-width="1.8" stroke-linejoin="round"/>
      <polygon points="20,10 28,15 28,25 20,30 12,25 12,15" fill="none" stroke="#f7dcff" stroke-width="1.2" stroke-opacity="0.8"/>
      ${isStrongDeb
        ? `<path d="M 15 16 L 25 24 M 25 16 L 15 24" stroke="#fff2a6" stroke-width="2.6" stroke-linecap="round"/>`
        : `<circle cx="20" cy="20" r="4" fill="#1c0630" stroke="#f5d4ff" stroke-width="1.3"/>`}
    </svg>`;
  }

  if (isSleep) {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" class="svg-icon intent-icon intent-sleep" role="img" aria-label="Asleep">
      <circle cx="20" cy="20" r="16" fill="#17223b" fill-opacity="0.7" stroke="#6aa5e8" stroke-width="1.5"/>
      <path d="M 10 20 L 18 20 L 10 29 L 18 29" fill="none" stroke="#9cd0ff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 21 11 L 29 11 L 21 19 L 29 19" fill="none" stroke="#d4ecff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>`;
  }

  if (isStun) {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" class="svg-icon intent-icon intent-stun" role="img" aria-label="Stunned">
      <ellipse cx="20" cy="20" rx="14" ry="7" transform="rotate(-22 20 20)" fill="none" stroke="#ffd859" stroke-width="2"/>
      <ellipse cx="20" cy="20" rx="14" ry="7" transform="rotate(22 20 20)" fill="none" stroke="#ff9f38" stroke-width="1.8"/>
      <polygon points="20,8 22,14 28,14 23,18 25,24 20,20 15,24 17,18 12,14 18,14" fill="#fff1a6" stroke="#361c06" stroke-width="1.2"/>
    </svg>`;
  }

  if (isEscape) {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" class="svg-icon intent-icon intent-escape" role="img" aria-label="Escape">
      <circle cx="20" cy="20" r="16" fill="#2c241b" fill-opacity="0.72" stroke="#d9a452" stroke-width="1.5"/>
      <path d="M 10 24 Q 18 14 28 16 M 24 11 L 31 16 L 24 22" fill="none" stroke="#ffe194" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
      <line x1="10" y1="29" x2="22" y2="29" stroke="#d9a452" stroke-width="2" stroke-dasharray="3 3"/>
    </svg>`;
  }

  // UNKNOWN / MAGIC fallback
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" class="svg-icon intent-icon intent-unknown" role="img" aria-label="Unknown Intent">
    <circle cx="20" cy="20" r="16" fill="#261c2e" fill-opacity="0.78" stroke="#c8945e" stroke-width="1.6"/>
    <path d="M 15 15 C 15 11 25 11 25 16 C 25 19 20 20 20 24" fill="none" stroke="#ffe19c" stroke-width="3" stroke-linecap="round"/>
    <circle cx="20" cy="29.5" r="2.2" fill="#ffe19c"/>
  </svg>`;
}

/**
 * Returns a crisp 32x32 SVG badge for a Slay the Spire status / power effect.
 * @param {string} statusName
 * @returns {string}
 */
export function getStatusSvg(statusName) {
  const k = norm(statusName);
  const label = esc(statusName || 'Status');

  const wrap = (bg, border, inner) =>
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="svg-icon status-icon" role="img" aria-label="${label}">
      <rect x="2" y="2" width="28" height="28" rx="7" fill="${bg}" stroke="${border}" stroke-width="1.8"/>
      ${inner}
    </svg>`;

  if (k.includes('VULNERABLE')) {
    return wrap('#421114', '#ff6442', `
      <path d="M 16 6 L 25 10 L 24 18 C 23 22 19 25 16 26 C 13 25 9 22 8 18 L 7 10 Z" fill="#c93628" stroke="#180506" stroke-width="1.4"/>
      <path d="M 17 7 L 14 14 L 18 16 L 14 25" fill="none" stroke="#fff099" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
    `);
  }
  if (k.includes('WEAK')) {
    return wrap('#2a2414', '#d9a441', `
      <path d="M 23 8 L 16 15 M 14 17 L 9 22" stroke="#c4ccd6" stroke-width="3" stroke-linecap="round"/>
      <path d="M 14 12 L 19 19" stroke="#ff7c38" stroke-width="2" stroke-linecap="round"/>
      <line x1="11" y1="18" x2="15" y2="22" stroke="#e0b253" stroke-width="2"/>
    `);
  }
  if (k.includes('FRAIL')) {
    return wrap('#2e1a28', '#d96ba8', `
      <polygon points="8,10 15,8 14,17 9,20" fill="#8292a6" stroke="#151018" stroke-width="1.3"/>
      <polygon points="18,9 24,11 23,22 17,24" fill="#5e6b7d" stroke="#151018" stroke-width="1.3"/>
      <path d="M 15 12 L 18 16 L 15 21" fill="none" stroke="#ffb8df" stroke-width="1.8"/>
    `);
  }
  if (k === 'STRENGTH' || k.includes('LOSE_STRENGTH') || k.includes('GENERIC_STRENGTH')) {
    const isLose = k.includes('LOSE');
    return wrap(isLose ? '#331a18' : '#4a1410', isLose ? '#c46a54' : '#ff7b29', `
      <polygon points="16,6 25,16 20,16 20,25 12,25 12,16 7,16" fill="${isLose ? '#b85c48' : '#ff551c'}" stroke="#1c0605" stroke-width="1.4" stroke-linejoin="round"/>
      <polygon points="16,10 20,15 16,15" fill="#ffe680"/>
    `);
  }
  if (k === 'DEXTERITY' || k.includes('LOSE_DEXTERITY')) {
    return wrap('#123625', '#4ce08f', `
      <path d="M 9 22 C 11 14 17 9 24 8 C 23 15 18 21 11 23 Z" fill="#4ce08f" stroke="#0b1f14" stroke-width="1.4"/>
      <path d="M 10 22 L 21 11" stroke="#d8ffea" stroke-width="1.4"/>
    `);
  }
  if (k.includes('METALLICIZE') || k.includes('PLATED_ARMOR')) {
    return wrap('#1e2838', '#8cb4d9', `
      <polygon points="7,12 16,7 25,12 25,21 16,26 7,21" fill="#7c8ea3" stroke="#10151f" stroke-width="1.5"/>
      <polygon points="16,7 25,12 16,16 7,12" fill="#c7d8eb" opacity="0.6"/>
      <line x1="16" y1="16" x2="16" y2="26" stroke="#222c3b" stroke-width="1.5"/>
    `);
  }
  if (k.includes('RITUAL') || k.includes('CURIOSITY')) {
    return wrap('#271240', '#b86bff', `
      <circle cx="16" cy="16" r="9" fill="none" stroke="#d296ff" stroke-width="2" stroke-dasharray="10 4"/>
      <polygon points="16,9 22,19 10,19" fill="#9c42f5" stroke="#f2d6ff" stroke-width="1.2"/>
      <circle cx="16" cy="16" r="2.2" fill="#fff2a6"/>
    `);
  }
  if (k.includes('CURL_UP') || k.includes('MALLEABLE')) {
    return wrap('#2b2416', '#d4a657', `
      <path d="M 22 20 C 24 14 20 8 14 9 C 9 10 7 16 10 21 C 13 25 19 24 20 19 C 20 15 16 13 13 15" fill="none" stroke="#f0c873" stroke-width="2.6" stroke-linecap="round"/>
    `);
  }
  if (k.includes('THORNS') || k.includes('SHARP_HIDE')) {
    return wrap('#381414', '#e85b3f', `
      <polygon points="7,24 12,10 16,24" fill="#ff7342" stroke="#1a0808" stroke-width="1.3"/>
      <polygon points="13,24 18,7 22,24" fill="#ffb866" stroke="#1a0808" stroke-width="1.3"/>
      <polygon points="19,24 24,12 26,24" fill="#d94426" stroke="#1a0808" stroke-width="1.3"/>
    `);
  }
  if (k.includes('BARRICADE') || k.includes('BLUR') || k.includes('BUFFER')) {
    return wrap('#162a42', '#64b8ff', `
      <path d="M 7 11 L 11 11 L 11 14 L 14 14 L 14 11 L 18 11 L 18 14 L 21 14 L 21 11 L 25 11 L 25 24 L 7 24 Z" fill="#68b8f5" stroke="#0d1a2b" stroke-width="1.4" stroke-linejoin="round"/>
      <rect x="13.5" y="18" width="5" height="6" rx="2" fill="#102238"/>
    `);
  }
  if (k.includes('DEMON_FORM') || k.includes('BRUTALITY') || k.includes('BERSERK')) {
    return wrap('#42090c', '#ff5e1a', `
      <path d="M 10 15 C 6 12 6 7 9 6 C 9 9 11 11 13 12" fill="none" stroke="#ff9e38" stroke-width="2.2" stroke-linecap="round"/>
      <path d="M 22 15 C 26 12 26 7 23 6 C 23 9 21 11 19 12" fill="none" stroke="#ff9e38" stroke-width="2.2" stroke-linecap="round"/>
      <path d="M 10 13 L 22 13 L 20 24 L 16 26 L 12 24 Z" fill="#c91f16" stroke="#1a0406" stroke-width="1.4"/>
      <circle cx="13.5" cy="17.5" r="1.7" fill="#fff29c"/>
      <circle cx="18.5" cy="17.5" r="1.7" fill="#fff29c"/>
    `);
  }
  if (k.includes('CORRUPTION') || k.includes('DARK_EMBRACE') || k.includes('HEX')) {
    return wrap('#240d33', '#b94dff', `
      <path d="M 16 6 C 21 11 24 16 22 22 C 20 25 12 25 10 22 C 8 16 11 11 16 6 Z" fill="#9a32f0" stroke="#180424" stroke-width="1.4"/>
      <path d="M 16 12 C 19 15 19 20 16 22 C 13 20 13 15 16 12 Z" fill="#f3c4ff"/>
    `);
  }
  if (k.includes('FLAME_BARRIER') || k.includes('COMBUST') || k.includes('FIRE_BREATHING')) {
    return wrap('#451708', '#ff8c24', `
      <path d="M 16 6 Q 23 13 22 20 Q 19 25 16 25 Q 13 25 10 20 Q 9 13 16 6 Z" fill="#ff5e14" stroke="#210804" stroke-width="1.3"/>
      <path d="M 16 12 Q 19 16 19 21 Q 16 23 13 21 Q 13 16 16 12 Z" fill="#ffe678"/>
    `);
  }
  if (k.includes('ENRAGE') || k.includes('ANGRY') || k.includes('RAGE') || k.includes('RUPTURE')) {
    return wrap('#4a0b10', '#ff3d3d', `
      <polygon points="7,12 15,15 12,19 8,16" fill="#ffef8a"/>
      <polygon points="25,12 17,15 20,19 24,16" fill="#ffef8a"/>
      <path d="M 9 23 L 13 20 L 16 23 L 19 20 L 23 23" fill="none" stroke="#ff6b52" stroke-width="2" stroke-linecap="round"/>
    `);
  }
  if (k.includes('SPORE_CLOUD') || k.includes('POISON')) {
    return wrap('#17331b', '#6be05c', `
      <path d="M 8 16 C 8 9 24 9 24 16 Z" fill="#a055e8" stroke="#170a24" stroke-width="1.4"/>
      <rect x="13.5" y="16" width="5" height="9" rx="2" fill="#d8cbb8" stroke="#170a24" stroke-width="1.2"/>
      <circle cx="13" cy="13" r="1.6" fill="#9bff8c"/>
      <circle cx="19" cy="13" r="1.4" fill="#9bff8c"/>
    `);
  }
  if (k.includes('ARTIFACT')) {
    return wrap('#362912', '#f0c456', `
      <polygon points="16,6 24,10 24,22 16,26 8,22 8,10" fill="#e6b647" stroke="#241706" stroke-width="1.4"/>
      <circle cx="16" cy="16" r="4" fill="#fff3c4" stroke="#5c3a0d" stroke-width="1.2"/>
    `);
  }
  if (k.includes('REGEN') || k.includes('REGROW')) {
    return wrap('#123828', '#52e89d', `
      <rect x="13" y="7" width="6" height="18" rx="1.5" fill="#5cf0a1" stroke="#0a2417" stroke-width="1.2"/>
      <rect x="7" y="13" width="18" height="6" rx="1.5" fill="#5cf0a1" stroke="#0a2417" stroke-width="1.2"/>
    `);
  }
  if (k.includes('INTANGIBLE') || k.includes('FADING')) {
    return wrap('#1e2236', '#a8c2ff', `
      <path d="M 10 24 L 10 14 C 10 8 22 8 22 14 L 22 24 L 19 21 L 16 24 L 13 21 Z" fill="#c7dbff" fill-opacity="0.82" stroke="#12182b" stroke-width="1.4"/>
      <circle cx="14" cy="14.5" r="1.5" fill="#1b2238"/>
      <circle cx="18" cy="14.5" r="1.5" fill="#1b2238"/>
    `);
  }
  if (k.includes('BEAT_OF_DEATH') || k.includes('INVINCIBLE')) {
    return wrap('#420914', '#ff4057', `
      <path d="M 16 24 C 10 19 7 15 8 11 C 9 8 13 8 16 11 C 19 8 23 8 24 11 C 25 15 22 19 16 24 Z" fill="#e82038" stroke="#1f0308" stroke-width="1.4"/>
      <path d="M 11 16 L 14 16 L 15.5 13 L 17.5 19 L 19 16 L 21 16" fill="none" stroke="#fff2b2" stroke-width="1.5" stroke-linecap="round"/>
    `);
  }
  if (k.includes('FLIGHT')) {
    return wrap('#1a283d', '#82c8ff', `
      <path d="M 7 19 Q 12 9 25 9 Q 21 16 15 18 Q 20 19 22 22 Q 14 23 7 19 Z" fill="#a8dcff" stroke="#101a2b" stroke-width="1.4"/>
    `);
  }
  if (k.includes('TIME_WARP') || k.includes('SLOW')) {
    return wrap('#241c38', '#c78cff', `
      <circle cx="16" cy="16" r="9.5" fill="#2f224f" stroke="#e0b5ff" stroke-width="1.6"/>
      <path d="M 16 10 L 16 16 L 21 18" fill="none" stroke="#ffe184" stroke-width="2" stroke-linecap="round"/>
    `);
  }
  if (k.includes('ASLEEP')) {
    return wrap('#18243d', '#7cb8f5', `
      <path d="M 10 12 L 17 12 L 10 20 L 17 20" fill="none" stroke="#b5dcff" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 18 17 L 23 17 L 18 23 L 23 23" fill="none" stroke="#7cb8f5" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    `);
  }
  if (k.includes('FEEL_NO_PAIN') || k.includes('JUGGERNAUT') || k.includes('EVOLVE')) {
    return wrap('#1f2d40', '#70c4ff', `
      <polygon points="16,6 25,16 16,26 7,16" fill="#4aa4eb" stroke="#0d1826" stroke-width="1.4"/>
      <polygon points="16,10 21,16 16,22 11,16" fill="#c7e8ff"/>
    `);
  }
  if (k.includes('DOUBLE_TAP') || k.includes('VIGOR') || k.includes('PEN_NIB')) {
    return wrap('#421c0c', '#ff9f38', `
      <path d="M 9 22 L 19 9 M 14 23 L 24 10" stroke="#ffd873" stroke-width="2.6" stroke-linecap="round"/>
    `);
  }
  if (k.includes('MODE_SHIFT') || k.includes('SHIFTING') || k.includes('REACTIVE') || k.includes('CONFUSED')) {
    return wrap('#2e2036', '#e08cff', `
      <path d="M 10 14 A 7 7 0 0 1 22 12 M 22 18 A 7 7 0 0 1 10 20" fill="none" stroke="#f2b8ff" stroke-width="2.2" stroke-linecap="round"/>
      <polygon points="22,8 24,14 18,13" fill="#ffe17d"/>
      <polygon points="10,24 8,18 14,19" fill="#ffe17d"/>
    `);
  }

  // Deterministic clean dark-fantasy badge fallback
  const h = hashStr(k || 'STATUS');
  const palettes = [
    ['#381a1c', '#e66c54', '#ffd0b8'],
    ['#192b3d', '#64b5f6', '#d6eeff'],
    ['#29193d', '#b774ff', '#ecd9ff'],
    ['#193626', '#56d98c', '#d4ffe6'],
    ['#382c16', '#e6b85c', '#fff0c4'],
  ];
  const [bg, border, fg] = palettes[h % palettes.length];
  const initials = (statusName || 'ST')
    .replace(/[^A-Za-z0-9 ]+/g, ' ')
    .trim()
    .split(/\s+/)
    .map((w) => w[0] || '')
    .join('')
    .slice(0, 2)
    .toUpperCase() || 'ST';

  return wrap(bg, border, `
    <polygon points="16,5 25,16 16,27 7,16" fill="${border}" fill-opacity="0.22" stroke="${border}" stroke-width="1.1"/>
    <text x="16" y="20" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="800" fill="${fg}">${esc(initials)}</text>
  `);
}

/**
 * Returns a crisp 44x44 hand-inked dark-fantasy Spire map node SVG icon.
 * Supports: MONSTER, ELITE, REST, SHOP, EVENT, TREASURE, BOSS, BOSS_TREASURE.
 * @param {string} roomType
 * @returns {string}
 */
export function getMapNodeSvg(roomType) {
  const k = norm(roomType);
  const p = uid('map');

  if (k === 'ELITE') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" class="svg-icon map-node-icon map-elite" role="img" aria-label="Elite Room">
      <defs>
        <radialGradient id="${p}_g" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#ff4824" stop-opacity="0.45"/><stop offset="100%" stop-color="#400508" stop-opacity="0"/></radialGradient>
      </defs>
      <circle cx="22" cy="22" r="20" fill="url(#${p}_g)"/>
      <!-- Curved Demon Horns -->
      <path d="M 14 16 C 6 12 4 5 8 3 C 9 8 12 10 17 12 Z" fill="#c93628" stroke="#140708" stroke-width="1.6" stroke-linejoin="round"/>
      <path d="M 30 16 C 38 12 40 5 36 3 C 35 8 32 10 27 12 Z" fill="#c93628" stroke="#140708" stroke-width="1.6" stroke-linejoin="round"/>
      <!-- Horned Skull -->
      <path d="M 12 20 C 12 11 32 11 32 20 C 32 25 29 28 27 30 L 27 36 L 17 36 L 17 30 C 15 28 12 25 12 20 Z" fill="#eadfce" stroke="#170b0a" stroke-width="2" stroke-linejoin="round"/>
      <polygon points="15,20 20,22 16,25" fill="#d9261c"/>
      <polygon points="29,20 24,22 28,25" fill="#d9261c"/>
      <polygon points="22,25 20.5,28.5 23.5,28.5" fill="#1a0d0d"/>
      <line x1="20" y1="32" x2="20" y2="36" stroke="#1a0d0d" stroke-width="1.6"/>
      <line x1="24" y1="32" x2="24" y2="36" stroke="#1a0d0d" stroke-width="1.6"/>
    </svg>`;
  }

  if (k === 'REST' || k === 'CAMPFIRE') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" class="svg-icon map-node-icon map-rest" role="img" aria-label="Rest Site">
      <defs>
        <radialGradient id="${p}_f" cx="50%" cy="55%" r="50%"><stop offset="0%" stop-color="#ffaa2b" stop-opacity="0.42"/><stop offset="100%" stop-color="#ff3800" stop-opacity="0"/></radialGradient>
      </defs>
      <circle cx="22" cy="22" r="19" fill="url(#${p}_f)"/>
      <!-- Crossed Firewood Logs -->
      <rect x="8" y="30" width="28" height="5" rx="2" transform="rotate(14 22 32)" fill="#7d4a26" stroke="#1c0d06" stroke-width="1.6"/>
      <rect x="8" y="30" width="28" height="5" rx="2" transform="rotate(-14 22 32)" fill="#965b30" stroke="#1c0d06" stroke-width="1.6"/>
      <!-- Crackling Campfire Flame -->
      <path d="M 22 7 C 29 14 33 21 30 28 C 28 31 16 31 14 28 C 11 21 15 15 18 12 C 18 15 20 15 22 7 Z" fill="#ff5e14" stroke="#240905" stroke-width="1.7" stroke-linejoin="round"/>
      <path d="M 22 14 C 26 19 27 24 25 28 C 23 30 21 30 19 28 C 17 24 19 19 22 14 Z" fill="#ffe46b"/>
    </svg>`;
  }

  if (k === 'SHOP' || k === 'MERCHANT') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" class="svg-icon map-node-icon map-shop" role="img" aria-label="Merchant Shop">
      <path d="M 16 10 L 28 10 L 25 16 L 19 16 Z" fill="#9c6b32" stroke="#1b1008" stroke-width="1.7" stroke-linejoin="round"/>
      <path d="M 17 16 C 10 20 9 32 15 36 L 29 36 C 35 32 34 20 27 16 Z" fill="#c7903c" stroke="#1b1008" stroke-width="1.9" stroke-linejoin="round"/>
      <rect x="16" y="14.5" width="12" height="3.2" rx="1.5" fill="#f7d472" stroke="#1b1008" stroke-width="1.3"/>
      <text x="22" y="31" text-anchor="middle" font-family="Georgia, serif" font-size="14" font-weight="900" fill="#fff2b5" stroke="#361e06" stroke-width="0.8">$</text>
    </svg>`;
  }

  if (k === 'EVENT' || k === 'UNKNOWN') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" class="svg-icon map-node-icon map-event" role="img" aria-label="Unknown Event">
      <circle cx="22" cy="22" r="17" fill="#1e1530" fill-opacity="0.72" stroke="#b983f5" stroke-width="1.8"/>
      <path d="M 16 16 C 16 10 28 10 28 16 C 28 20 22 21 22 26" fill="none" stroke="#f0d6ff" stroke-width="3.6" stroke-linecap="round"/>
      <circle cx="22" cy="32" r="2.6" fill="#ffd97d"/>
    </svg>`;
  }

  if (k === 'TREASURE' || k === 'BOSS_TREASURE') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" class="svg-icon map-node-icon map-treasure" role="img" aria-label="Treasure Room">
      <path d="M 9 19 C 9 12 35 12 35 19 Z" fill="#9c5c28" stroke="#1c0d06" stroke-width="1.8"/>
      <rect x="9" y="19" width="26" height="16" rx="2" fill="#7a421a" stroke="#1c0d06" stroke-width="1.8"/>
      <line x1="9" y1="22" x2="35" y2="22" stroke="#f2c45a" stroke-width="2.4"/>
      <line x1="15" y1="14" x2="15" y2="35" stroke="#e0b24c" stroke-width="2.2"/>
      <line x1="29" y1="14" x2="29" y2="35" stroke="#e0b24c" stroke-width="2.2"/>
      <rect x="19" y="20" width="6" height="7" rx="1.5" fill="#ffe17d" stroke="#241306" stroke-width="1.4"/>
    </svg>`;
  }

  if (k === 'BOSS') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" class="svg-icon map-node-icon map-boss" role="img" aria-label="Act Boss">
      <defs>
        <radialGradient id="${p}_b" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#ff3814" stop-opacity="0.6"/><stop offset="100%" stop-color="#2b0306" stop-opacity="0"/></radialGradient>
      </defs>
      <circle cx="22" cy="22" r="21" fill="url(#${p}_b)"/>
      <!-- Boss Crown -->
      <polygon points="10,15 13,5 19,12 22,4 25,12 31,5 34,15" fill="#f5c654" stroke="#1c0c04" stroke-width="1.6" stroke-linejoin="round"/>
      <!-- Menacing Demon Skull -->
      <path d="M 10 21 C 10 13 34 13 34 21 C 34 27 30 31 28 33 L 28 39 L 16 39 L 16 33 C 14 31 10 27 10 21 Z" fill="#f0e2cf" stroke="#170608" stroke-width="2" stroke-linejoin="round"/>
      <polygon points="14,21 20,24 15,27" fill="#ff2e1a"/>
      <polygon points="30,21 24,24 29,27" fill="#ff2e1a"/>
      <circle cx="17" cy="23.5" r="1.2" fill="#fff5b8"/>
      <circle cx="27" cy="23.5" r="1.2" fill="#fff5b8"/>
      <line x1="19" y1="34" x2="19" y2="39" stroke="#170608" stroke-width="1.6"/>
      <line x1="22" y1="34" x2="22" y2="39" stroke="#170608" stroke-width="1.6"/>
      <line x1="25" y1="34" x2="25" y2="39" stroke="#170608" stroke-width="1.6"/>
    </svg>`;
  }

  // Default: MONSTER (Skull)
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44" class="svg-icon map-node-icon map-monster" role="img" aria-label="Monster Room">
    <path d="M 12 20 C 12 10 32 10 32 20 C 32 25 29 28 27 30 L 27 36 L 17 36 L 17 30 C 15 28 12 25 12 20 Z" fill="#dfd4c5" stroke="#1a1210" stroke-width="2" stroke-linejoin="round"/>
    <circle cx="17.5" cy="21" r="3" fill="#1c1212"/>
    <circle cx="26.5" cy="21" r="3" fill="#1c1212"/>
    <polygon points="22,25 20.5,28.5 23.5,28.5" fill="#1c1212"/>
    <line x1="20" y1="32" x2="20" y2="36" stroke="#1c1212" stroke-width="1.5"/>
    <line x1="24" y1="32" x2="24" y2="36" stroke="#1c1212" stroke-width="1.5"/>
  </svg>`;
}

/**
 * Returns a crisp 40x40 dark-fantasy miniature SVG emblem for a Relic.
 * @param {string} relicId
 * @param {string} [relicName]
 * @returns {string}
 */
export function getRelicSvg(relicId, relicName) {
  const k = norm(relicId || relicName);
  const label = esc(relicName || relicId || 'Relic');
  const p = uid('rel');

  const frame = (ringColor, inner) =>
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" class="svg-icon relic-icon" role="img" aria-label="${label}">
      <circle cx="20" cy="20" r="18" fill="#171014" stroke="${ringColor}" stroke-width="1.6"/>
      ${inner}
    </svg>`;

  if (k.includes('BURNING_BLOOD') || k.includes('BLACK_BLOOD')) {
    const isBlack = k.includes('BLACK');
    return frame(isBlack ? '#d438ff' : '#ff6b26', `
      <defs>
        <radialGradient id="${p}_bl" cx="42%" cy="38%" r="58%">
          <stop offset="0%" stop-color="${isBlack ? '#ff78f0' : '#ffe678'}"/>
          <stop offset="45%" stop-color="${isBlack ? '#8a149e' : '#e82c1a'}"/>
          <stop offset="100%" stop-color="${isBlack ? '#1f0326' : '#590608'}"/>
        </radialGradient>
      </defs>
      <path d="M 20 6 Q 28 14 29 22 C 29 28 25 33 20 33 C 15 33 11 28 11 22 Q 12 14 20 6 Z" fill="url(#${p}_bl)" stroke="#140406" stroke-width="1.8"/>
      <path d="M 16 14 Q 20 8 24 14" fill="none" stroke="${isBlack ? '#ffb8ff' : '#fff0a6'}" stroke-width="1.5"/>
      <circle cx="17" cy="22" r="2.2" fill="#ffffff" opacity="0.45"/>
    `);
  }

  if (k.includes('SNECKO_EYE')) {
    return frame('#65e05e', `
      <ellipse cx="20" cy="20" rx="13" ry="9" fill="#5ce04c" stroke="#0c240c" stroke-width="1.8"/>
      <ellipse cx="20" cy="20" rx="3.2" ry="8" fill="#12091c"/>
      <circle cx="16" cy="17" r="2" fill="#fff7b8" opacity="0.8"/>
    `);
  }

  if (k.includes('VAJRA') || k.includes('GIRYA') || k.includes('SHURIKEN') || k.includes('KUNAI')) {
    return frame('#f0be4f', `
      <polygon points="20,6 24,15 34,20 24,25 20,34 16,25 6,20 16,15" fill="#d4dee8" stroke="#141820" stroke-width="1.6" stroke-linejoin="round"/>
      <circle cx="20" cy="20" r="3.5" fill="#ff7426" stroke="#1c0a06" stroke-width="1.2"/>
    `);
  }

  if (k.includes('ANCHOR') || k.includes('HORN_CLEAT') || k.includes('CAPTAINS_WHEEL') || k.includes('ORICHALCUM')) {
    return frame('#6bb8f5', `
      <circle cx="20" cy="11" r="3" fill="none" stroke="#9ad4ff" stroke-width="2"/>
      <line x1="20" y1="14" x2="20" y2="30" stroke="#9ad4ff" stroke-width="2.6"/>
      <line x1="13" y1="18" x2="27" y2="18" stroke="#9ad4ff" stroke-width="2.2"/>
      <path d="M 11 25 C 12 31 28 31 29 25" fill="none" stroke="#68b0eb" stroke-width="2.6" stroke-linecap="round"/>
    `);
  }

  if (k.includes('LANTERN') || k.includes('COFFEE_DRIPPER') || k.includes('FUSION_HAMMER') || k.includes('SOZU') || k.includes('PHILOSOPHERS_STONE')) {
    return frame('#ffae38', `
      <rect x="13" y="13" width="14" height="16" rx="3" fill="#ff9e26" stroke="#241206" stroke-width="1.6"/>
      <rect x="16" y="16" width="8" height="10" rx="2" fill="#fff2a6"/>
      <path d="M 15 13 C 15 8 25 8 25 13" fill="none" stroke="#d4a048" stroke-width="2"/>
      <line x1="11" y1="29" x2="29" y2="29" stroke="#8c6228" stroke-width="2.6" stroke-linecap="round"/>
    `);
  }

  if (k.includes('SKULL') || k.includes('MARBLES') || k.includes('CURSED_KEY') || k.includes('MARK_OF_PAIN')) {
    return frame('#e84a3c', `
      <path d="M 13 18 C 13 10 27 10 27 18 C 27 23 24 25 23 27 L 23 31 L 17 31 L 17 27 C 16 25 13 23 13 18 Z" fill="#c92e24" stroke="#180506" stroke-width="1.6"/>
      <circle cx="17" cy="19" r="2.1" fill="#ffe680"/>
      <circle cx="23" cy="19" r="2.1" fill="#ffe680"/>
    `);
  }

  if (k.includes('BAG') || k.includes('POUCH') || k.includes('GOLD') || k.includes('COIN') || k.includes('MAW_BANK')) {
    return frame('#f2c85b', `
      <path d="M 15 11 L 25 11 L 23 16 L 17 16 Z" fill="#8f5d2c" stroke="#1c1006" stroke-width="1.5"/>
      <path d="M 16 16 C 10 19 10 29 15 32 L 25 32 C 30 29 30 19 24 16 Z" fill="#d9a441" stroke="#1c1006" stroke-width="1.6"/>
      <circle cx="20" cy="24" r="3.5" fill="#fff0a6"/>
    `);
  }

  if (k.includes('PYRAMID') || k.includes('RUNIC') || k.includes('DOME')) {
    return frame('#c78cff', `
      <polygon points="20,7 32,29 8,29" fill="#d4a64a" stroke="#1f1406" stroke-width="1.8" stroke-linejoin="round"/>
      <circle cx="20" cy="22" r="3.5" fill="#9c42f5" stroke="#fff2b8" stroke-width="1.2"/>
    `);
  }

  if (k.includes('BRANCH') || k.includes('TORII') || k.includes('BONE') || k.includes('FEATHER')) {
    return frame('#d98c4a', `
      <path d="M 12 31 C 16 24 18 18 26 9 M 18 21 L 27 18 M 17 16 L 11 12" fill="none" stroke="#c98b4e" stroke-width="3" stroke-linecap="round"/>
      <circle cx="27" cy="9" r="2.4" fill="#6be072"/>
      <circle cx="28" cy="18" r="2" fill="#6be072"/>
    `);
  }

  // Deterministic dark-fantasy relic emblem generator (amulet/orb/gem/blade/chalice)
  const h = hashStr(k || 'RELIC');
  const colors = [
    ['#ff7038', '#ffcf70'],
    ['#6bb8ff', '#cceaff'],
    ['#c47aff', '#f0d6ff'],
    ['#52e08d', '#cfffe3'],
    ['#f0c052', '#fff2ba'],
    ['#ff5268', '#ffc4cc'],
  ];
  const [c1, c2] = colors[h % colors.length];
  const shape = h % 4;
  let glyph = '';
  if (shape === 0) {
    glyph = `<polygon points="20,7 31,20 20,33 9,20" fill="${c1}" stroke="#12090d" stroke-width="1.8"/>
             <polygon points="20,12 26,20 20,28 14,20" fill="${c2}" opacity="0.72"/>`;
  } else if (shape === 1) {
    glyph = `<circle cx="20" cy="20" r="10" fill="${c1}" stroke="#12090d" stroke-width="1.8"/>
             <circle cx="17" cy="16" r="3.2" fill="${c2}" opacity="0.8"/>`;
  } else if (shape === 2) {
    glyph = `<polygon points="20,7 24,16 33,17 26,23 28,32 20,27 12,32 14,23 7,17 16,16" fill="${c1}" stroke="#12090d" stroke-width="1.6" stroke-linejoin="round"/>
             <circle cx="20" cy="20" r="3" fill="${c2}"/>`;
  } else {
    glyph = `<path d="M 12 11 L 28 11 L 25 22 L 20 26 L 15 22 Z" fill="${c1}" stroke="#12090d" stroke-width="1.6"/>
             <line x1="20" y1="26" x2="20" y2="32" stroke="${c2}" stroke-width="2.4"/>
             <line x1="14" y1="32" x2="26" y2="32" stroke="${c2}" stroke-width="2.4" stroke-linecap="round"/>`;
  }
  return frame(c1, glyph);
}

/**
 * Returns a crisp 36x36 alchemical potion flask SVG icon.
 * @param {string} potionId
 * @param {string} [potionName]
 * @returns {string}
 */
export function getPotionSvg(potionId, potionName) {
  const k = norm(potionId || potionName);
  const label = esc(potionName || potionId || 'Potion');
  const p = uid('pot');

  if (!k || k === 'EMPTY' || k === 'EMPTY_POTION_SLOT' || k === 'NONE' || k === 'INVALID') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" class="svg-icon potion-icon potion-empty" role="img" aria-label="Empty Potion Slot">
      <path d="M 15 7 L 21 7 L 21 12 L 27 21 C 29 25 26 30 21 30 L 15 30 C 10 30 7 25 9 21 L 15 12 Z" fill="none" stroke="#5c6470" stroke-width="1.6" stroke-dasharray="3 2"/>
    </svg>`;
  }

  let topCol = '#ff9d3b';
  let botCol = '#c92418';
  let shape = 'round';

  if (k.includes('FIRE') || k.includes('EXPLOSIVE') || k.includes('STRENGTH') || k.includes('STEROID') || k.includes('ATTACK')) {
    topCol = '#ffcf54'; botCol = '#d92818'; shape = 'round';
  } else if (k.includes('BLOOD') || k.includes('REGEN') || k.includes('HEART') || k.includes('FRUIT')) {
    topCol = '#ff6b7c'; botCol = '#a80d22'; shape = 'heart';
  } else if (k.includes('BLOCK') || k.includes('DEXTERITY') || k.includes('STEEL') || k.includes('SPEED') || k.includes('SKILL')) {
    topCol = '#85d6ff'; botCol = '#1c5ca8'; shape = 'conical';
  } else if (k.includes('ENERGY') || k.includes('ANCIENT') || k.includes('FAIRY') || k.includes('BLESSING') || k.includes('BRONZE')) {
    topCol = '#fff08a'; botCol = '#d98a14'; shape = 'star';
  } else if (k.includes('POISON') || k.includes('SNECKO') || k.includes('SWIFT') || k.includes('GAMBLER')) {
    topCol = '#9eff78'; botCol = '#1e8532'; shape = 'conical';
  } else if (k.includes('FEAR') || k.includes('WEAK') || k.includes('CULTIST') || k.includes('CHAOS') || k.includes('DUPLICATION') || k.includes('POWER') || k.includes('SMOKE') || k.includes('ENTROPIC')) {
    topCol = '#e09eff'; botCol = '#681db5'; shape = 'round';
  } else {
    const h = hashStr(k);
    const pal = [
      ['#ffad54', '#c92e18'],
      ['#78d4ff', '#1e5ba6'],
      ['#a0ff78', '#228738'],
      ['#df9eff', '#6f22b8'],
      ['#ffe875', '#c97e12'],
    ][h % 5];
    topCol = pal[0];
    botCol = pal[1];
    shape = ['round', 'conical', 'star'][h % 3];
  }

  let body = '';
  if (shape === 'conical') {
    body = `
      <path d="M 15 11 L 21 11 L 28 28 C 29 30 27 31 25 31 L 11 31 C 9 31 7 30 8 28 Z" fill="url(#${p}_lq)" stroke="#140d12" stroke-width="1.8" stroke-linejoin="round"/>
      <line x1="12" y1="22" x2="24" y2="22" stroke="#ffffff" stroke-opacity="0.35" stroke-width="1.2"/>
    `;
  } else if (shape === 'heart') {
    body = `
      <path d="M 18 31 C 10 26 7 21 9 16 C 11 12 16 12 18 15 C 20 12 25 12 27 16 C 29 21 26 26 18 31 Z" fill="url(#${p}_lq)" stroke="#140d12" stroke-width="1.8" stroke-linejoin="round"/>
    `;
  } else if (shape === 'star') {
    body = `
      <polygon points="18,11 23,17 29,21 24,26 25,31 18,29 11,31 12,26 7,21 13,17" fill="url(#${p}_lq)" stroke="#140d12" stroke-width="1.7" stroke-linejoin="round"/>
    `;
  } else {
    body = `
      <circle cx="18" cy="22.5" r="9.5" fill="url(#${p}_lq)" stroke="#140d12" stroke-width="1.8"/>
    `;
  }

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" class="svg-icon potion-icon" role="img" aria-label="${label}">
    <defs>
      <linearGradient id="${p}_lq" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" stop-color="${topCol}"/>
        <stop offset="100%" stop-color="${botCol}"/>
      </linearGradient>
    </defs>
    <!-- Cork & Bottle Neck -->
    <rect x="15" y="4" width="6" height="4" rx="1" fill="#b57a44" stroke="#1a0e08" stroke-width="1.3"/>
    <rect x="14" y="8" width="8" height="4.5" rx="1.2" fill="#9eb2c4" stroke="#140d12" stroke-width="1.4"/>
    ${body}
    <!-- Glass Specular Highlight -->
    <ellipse cx="14.5" cy="20" rx="1.8" ry="3.4" transform="rotate(-18 14.5 20)" fill="#ffffff" opacity="0.55"/>
  </svg>`;
}

/**
 * Returns a crisp 32x32 HUD icon SVG.
 * Supports: heart, shield, gold, energy, draw, discard, exhaust, floor, ascension, turn, key.
 * @param {string} name
 * @returns {string}
 */
export function getHudIcon(name) {
  const k = norm(name);
  const p = uid('hud');

  if (k === 'HEART' || k === 'HP' || k === 'HEALTH') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="svg-icon hud-icon hud-heart" role="img" aria-label="Health">
      <defs><radialGradient id="${p}_h" cx="38%" cy="32%" r="68%"><stop offset="0%" stop-color="#ff7878"/><stop offset="50%" stop-color="#d92128"/><stop offset="100%" stop-color="#6e0910"/></radialGradient></defs>
      <path d="M 16 27 C 8 21 4 16 5 11 C 6 6.5 11.5 6 16 10.5 C 20.5 6 26 6.5 27 11 C 28 16 24 21 16 27 Z" fill="url(#${p}_h)" stroke="#1b0507" stroke-width="1.8" stroke-linejoin="round"/>
      <ellipse cx="11" cy="11.5" rx="2.2" ry="1.3" transform="rotate(-25 11 11.5)" fill="#ffffff" opacity="0.55"/>
    </svg>`;
  }

  if (k === 'SHIELD' || k === 'BLOCK') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="svg-icon hud-icon hud-shield" role="img" aria-label="Block">
      <defs><linearGradient id="${p}_s" x1="0%" y1="0%" x2="0%" y2="100%"><stop offset="0%" stop-color="#9adfff"/><stop offset="52%" stop-color="#3c8cd6"/><stop offset="100%" stop-color="#194070"/></linearGradient></defs>
      <path d="M 16 4 L 26 8 L 25 17 C 24 22.5 20 26 16 28 C 12 26 8 22.5 7 17 L 6 8 Z" fill="url(#${p}_s)" stroke="#0d1826" stroke-width="1.8" stroke-linejoin="round"/>
      <path d="M 16 7.5 L 22.5 10 L 21.8 16.5 C 21 20.5 18 23 16 24.5" fill="none" stroke="#d4f1ff" stroke-width="1.3" stroke-opacity="0.75"/>
    </svg>`;
  }

  if (k === 'GOLD' || k === 'COIN' || k === 'COINS') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="svg-icon hud-icon hud-gold" role="img" aria-label="Gold">
      <defs><radialGradient id="${p}_g" cx="35%" cy="32%" r="65%"><stop offset="0%" stop-color="#fff4ad"/><stop offset="52%" stop-color="#f0b63a"/><stop offset="100%" stop-color="#8c5412"/></radialGradient></defs>
      <circle cx="16" cy="16" r="11.5" fill="url(#${p}_g)" stroke="#261404" stroke-width="1.8"/>
      <circle cx="16" cy="16" r="8" fill="none" stroke="#fff2b0" stroke-width="1.2" stroke-opacity="0.7"/>
      <polygon points="16,10 19.5,16 16,22 12.5,16" fill="#fff4bd" stroke="#6b3e0a" stroke-width="1"/>
    </svg>`;
  }

  if (k === 'ENERGY' || k === 'ORB') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="svg-icon hud-icon hud-energy" role="img" aria-label="Energy">
      <defs><radialGradient id="${p}_e" cx="36%" cy="32%" r="68%"><stop offset="0%" stop-color="#fff4b5"/><stop offset="38%" stop-color="#ff7721"/><stop offset="78%" stop-color="#b51c12"/><stop offset="100%" stop-color="#4d0605"/></radialGradient></defs>
      <circle cx="16" cy="16" r="12.5" fill="url(#${p}_e)" stroke="#f2c47d" stroke-width="1.8"/>
      <path d="M 16 7 Q 21 12 20 18 Q 18 22 16 23 Q 13 21 12 17 Q 12 12 16 7 Z" fill="#fff2ad" opacity="0.82"/>
    </svg>`;
  }

  if (k === 'DRAW' || k === 'DECK') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="svg-icon hud-icon hud-draw" role="img" aria-label="Draw Pile">
      <rect x="6" y="8" width="14" height="19" rx="2.5" fill="#4f1616" stroke="#170708" stroke-width="1.5"/>
      <rect x="10" y="5" width="15" height="20" rx="2.5" fill="#9c2820" stroke="#f0be6e" stroke-width="1.5"/>
      <polygon points="17.5,10 21,15 17.5,20 14,15" fill="#ffe18c"/>
    </svg>`;
  }

  if (k === 'DISCARD') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="svg-icon hud-icon hud-discard" role="img" aria-label="Discard Pile">
      <rect x="7" y="7" width="14" height="19" rx="2.5" transform="rotate(-12 14 16)" fill="#453b42" stroke="#140f12" stroke-width="1.5"/>
      <rect x="11" y="7" width="14" height="19" rx="2.5" transform="rotate(8 18 16)" fill="#6e2c2a" stroke="#c98d73" stroke-width="1.5"/>
      <path d="M 14 15 L 22 15 M 19 12 L 22 15 L 19 18" fill="none" stroke="#ffd89c" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>`;
  }

  if (k === 'EXHAUST') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="svg-icon hud-icon hud-exhaust" role="img" aria-label="Exhaust Pile">
      <rect x="9" y="6" width="14" height="19" rx="2.5" fill="#2b2129" stroke="#9e64c4" stroke-width="1.5"/>
      <path d="M 12 24 Q 16 14 21 10 Q 22 18 20 25 Z" fill="#ff6624" opacity="0.88"/>
      <path d="M 14 24 Q 17 18 19 15 Q 20 20 18 24 Z" fill="#ffe678"/>
    </svg>`;
  }

  if (k === 'FLOOR' || k === 'MAP' || k === 'SPIRE') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="svg-icon hud-icon hud-floor" role="img" aria-label="Floor">
      <path d="M 8 25 L 13 25 L 13 20 L 18 20 L 18 15 L 23 15 L 23 10 L 26 10" fill="none" stroke="#f0c873" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="10,9 14,5 18,9 15,9 15,15 13,15 13,9" fill="#9cd4ff"/>
    </svg>`;
  }

  if (k === 'KEY' || k === 'EMERALD_KEY') {
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="svg-icon hud-icon hud-key" role="img" aria-label="Key">
      <circle cx="11" cy="16" r="5" fill="none" stroke="#52e894" stroke-width="2.4"/>
      <path d="M 16 16 L 27 16 M 22 16 L 22 20 M 26 16 L 26 21" stroke="#52e894" stroke-width="2.4" stroke-linecap="round"/>
    </svg>`;
  }

  // Fallback generic emblem
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="svg-icon hud-icon" role="img" aria-label="${esc(name || 'Icon')}">
    <polygon points="16,4 27,16 16,28 5,16" fill="#d9a441" stroke="#1c1006" stroke-width="1.8"/>
    <circle cx="16" cy="16" r="4" fill="#fff2b5"/>
  </svg>`;
}

if (typeof window !== 'undefined') {
  window.STSAssets = window.STSAssets || {};
  Object.assign(window.STSAssets, {
    getIntentSvg,
    getStatusSvg,
    getMapNodeSvg,
    getRelicSvg,
    getPotionSvg,
    getHudIcon,
  });
}
