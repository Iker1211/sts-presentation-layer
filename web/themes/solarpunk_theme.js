// ==========================================================================
// themes/solarpunk_theme.js — Solarpunk Alquemy 8-Bit Presentation Renderer
// Solarpunk Alquemy augmented 8-bit theme & HD-2D sprite/card system
// ==========================================================================

export const SOLARPUNK_PALETTE = {
  ink: "#070b10",
  ink2: "#0d151c",
  deep: "#122730",
  tealD: "#1b3f45",
  teal: "#2e6b67",
  jade: "#4b9473",
  moss: "#79c37c",
  glass: "#b9f2a6",
  cream: "#f6e7c6",
  brassD: "#4a3521",
  brass: "#a3753f",
  gold: "#efbf4c",
  amber: "#ff9a3c",
  copper: "#c26a48",
  rust: "#7c3f33",
  plum: "#7c5488",
  violet: "#b57ad4",
  ice: "#8fd3e8",
  red: "#e0524a",
  attack: "#ff9a3c",
  skill: "#6fd3b0",
  power: "#b57ad4",
  curse: "#8b6a5c",
};

const TITLE_BG = "03_sunken_sunclock_cathedral";
const BG_POOLS = [
  [
    "14_honeycomb_brass_citadel",
    "09_clockwork_bamboo_gorge",
    "01_dandelion_spore_canyon",
    "06_magnetic_blossom_monoliths",
    "13_windmill_shipwreck_gorge",
    "19_origami_solar_valley",
    "02_obsidian_tide_organ_cliffs",
  ],
  [
    "16_lava_glass_fern_caldera",
    "10_sulfur_rainbow_terraces",
    "04_petrified_titan_spine",
    "05_glassblower_mirage_oasis",
    "07_saltflat_mirror_observatory",
    "15_prismatic_ice_prism",
  ],
  [
    "20_aether_inverted_waterfall",
    "11_eclipse_bloom_zenith",
    "18_tidallock_twilight_ridge",
    "12_kelp_cathedral_trench",
    "08_coral_sky_reef_lagoon",
    "17_shattered_moon_greenhouse",
  ],
];

export function getSolarpunkLandscapeUrl(act = 1, floor = 0, isTitle = false) {
  if (isTitle) {
    return `/assets/solarpunk/landscapes/${TITLE_BG}.png`;
  }
  const poolIdx = Math.max(0, Math.min(2, (Number(act) || 1) - 1));
  const pool = BG_POOLS[poolIdx];
  const f = Math.abs(Math.floor(Number(floor) || 0));
  const name = pool[f % pool.length];
  return `/assets/solarpunk/landscapes/${name}.png`;
}

// --------------------------------------------------------------------------
// Pixel Icon Port (px.gd::draw_icon)
// --------------------------------------------------------------------------

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function polyStr(pts, r = 13, dx = 0, dy = 0) {
  return pts
    .map(([px, py]) => `${Math.round(px * r + dx)},${Math.round(py * r + dy)}`)
    .join(" ");
}

function iconLayer(kind, tint, dark, dx = 0, dy = 0, isShadow = false) {
  const r = 12.5;
  const hi = isShadow ? tint : "#fff4d2";
  const mid = isShadow ? tint : "#d7a75a";
  switch (kind) {
    case "sun": {
      let rays = "";
      for (let i = 0; i < 8; i++) {
        const a = (i * Math.PI * 2) / 8;
        const x1 = Math.round(Math.cos(a) * r * 0.66 + dx);
        const y1 = Math.round(Math.sin(a) * r * 0.66 + dy);
        const x2 = Math.round(Math.cos(a) * r + dx);
        const y2 = Math.round(Math.sin(a) * r + dy);
        rays += `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${tint}" stroke-width="2.4"/>`;
      }
      return `${rays}
        <circle cx="${dx}" cy="${dy}" r="7.5" fill="${dark}" stroke="${tint}" stroke-width="1.6"/>
        <circle cx="${dx}" cy="${dy}" r="5.2" fill="${tint}"/>
        <rect x="${dx - 3}" y="${dy - 3}" width="3" height="3" fill="${hi}" opacity="0.8"/>`;
    }
    case "leaf":
      return `
        <polygon points="${polyStr([[0, -1], [0.66, -0.42], [0.6, 0.36], [0, 0.96], [-0.56, 0.34], [-0.64, -0.4]], r, dx, dy)}" fill="${dark}" stroke="${tint}" stroke-width="1.4"/>
        <polygon points="${polyStr([[0, -0.82], [0.48, -0.32], [0.42, 0.28], [0, 0.78], [-0.4, 0.26], [-0.46, -0.3]], r, dx, dy)}" fill="${tint}"/>
        <line x1="${dx}" y1="${dy - 8}" x2="${dx}" y2="${dy + 10}" stroke="${dark}" stroke-width="1.8"/>
        <line x1="${dx}" y1="${dy}" x2="${dx + 4}" y2="${dy - 4}" stroke="${dark}" stroke-width="1.6"/>
        <rect x="${dx - 3}" y="${dy - 5}" width="2" height="2" fill="${hi}" opacity="0.85"/>`;
    case "vial":
      return `
        <polygon points="${polyStr([[-0.28, -1], [0.28, -1], [0.28, -0.44], [0.76, 0.42], [0.54, 0.94], [-0.54, 0.94], [-0.76, 0.42], [-0.28, -0.44]], r, dx, dy)}" fill="${dark}" stroke="${tint}" stroke-width="1.8"/>
        <polygon points="${polyStr([[-0.56, 0.24], [0.56, 0.24], [0.48, 0.84], [-0.48, 0.84]], r, dx, dy)}" fill="${tint}"/>
        <rect x="${dx - 5}" y="${dy - 14}" width="10" height="3" fill="${mid}"/>
        <rect x="${dx - 4}" y="${dy + 2}" width="8" height="2" fill="${hi}" opacity="0.65"/>
        <rect x="${dx + 1}" y="${dy + 6}" width="2" height="2" fill="${hi}"/>`;
    case "gear": {
      const pts = [];
      const teeth = 8;
      for (let i = 0; i < teeth * 4; i++) {
        const a = (i * Math.PI * 2) / (teeth * 4);
        const rr = i % 4 < 2 ? r : r * 0.72;
        pts.push([Math.round(Math.cos(a) * rr + dx), Math.round(Math.sin(a) * rr + dy)]);
      }
      return `
        <polygon points="${pts.map((p) => p.join(",")).join(" ")}" fill="${tint}" stroke="${dark}" stroke-width="1"/>
        <circle cx="${dx}" cy="${dy}" r="5.5" fill="${dark}" stroke="${mid}" stroke-width="1.2"/>
        <circle cx="${dx}" cy="${dy}" r="2.4" fill="${hi}" opacity="0.75"/>`;
    }
    case "bolt":
      return `
        <polygon points="${polyStr([[0.22, -1], [-0.56, 0.14], [-0.04, 0.14], [-0.24, 1], [0.62, -0.18], [0.06, -0.18]], r, dx, dy)}" fill="${tint}" stroke="${dark}" stroke-width="1.2"/>
        <polygon points="${polyStr([[0.12, -0.7], [-0.28, 0.04], [0.04, 0.04], [-0.06, 0.55], [0.28, -0.06]], r, dx, dy)}" fill="${hi}" opacity="0.7"/>`;
    case "shield":
      return `
        <polygon points="${polyStr([[-0.82, -0.88], [0.82, -0.88], [0.76, 0.24], [0, 1], [-0.76, 0.24]], r, dx, dy)}" fill="${dark}" stroke="${tint}" stroke-width="2"/>
        <polygon points="${polyStr([[-0.52, -0.58], [0.52, -0.58], [0.46, 0.16], [0, 0.66], [-0.46, 0.16]], r, dx, dy)}" fill="${tint}"/>
        <rect x="${dx - 4}" y="${dy - 6}" width="3" height="6" fill="${hi}" opacity="0.65"/>`;
    case "flame":
      return `
        <polygon points="${polyStr([[0, -1], [0.52, -0.22], [0.64, 0.38], [0, 0.98], [-0.64, 0.38], [-0.46, -0.32], [-0.16, 0.1]], r, dx, dy)}" fill="${tint}" stroke="${dark}" stroke-width="1"/>
        <polygon points="${polyStr([[0, -0.42], [0.34, 0.26], [0, 0.82], [-0.34, 0.26]], r, dx, dy)}" fill="${hi}"/>
        <rect x="${dx - 1}" y="${dy + 2}" width="2" height="4" fill="#ffffff" opacity="${isShadow ? 0 : 0.85}"/>`;
    case "drop":
      return `
        <polygon points="${polyStr([[0, -1], [0.58, 0.16], [0.44, 0.7], [0, 0.98], [-0.44, 0.7], [-0.58, 0.16]], r, dx, dy)}" fill="${tint}" stroke="${dark}" stroke-width="1"/>
        <rect x="${dx - 4}" y="${dy + 1}" width="2" height="4" fill="${hi}" opacity="0.8"/>`;
    case "star":
      return `
        <polygon points="${polyStr([[0, -1], [0.24, -0.24], [1, 0], [0.24, 0.24], [0, 1], [-0.24, 0.24], [-1, 0], [-0.24, -0.24]], r, dx, dy)}" fill="${tint}" stroke="${dark}" stroke-width="1"/>
        <polygon points="${polyStr([[0, -0.45], [0.18, 0], [0, 0.45], [-0.18, 0]], r, dx, dy)}" fill="${hi}"/>`;
    case "eye":
      return `
        <polygon points="${polyStr([[-1, 0], [-0.5, -0.58], [0, -0.72], [0.5, -0.58], [1, 0], [0.5, 0.58], [0, 0.72], [-0.5, 0.58]], r, dx, dy)}" fill="${dark}" stroke="${tint}" stroke-width="1.8"/>
        <circle cx="${dx}" cy="${dy}" r="5.5" fill="${tint}"/>
        <circle cx="${dx}" cy="${dy}" r="2.7" fill="${dark}"/>
        <rect x="${dx - 2}" y="${dy - 2}" width="2" height="2" fill="${hi}"/>`;
    case "sword":
      return `
        <polygon points="${polyStr([[0.08, -1], [0.34, -0.68], [0.34, 0.34], [-0.14, 0.34], [-0.14, -0.68]], r, dx, dy)}" fill="${tint}" stroke="${dark}" stroke-width="1"/>
        <rect x="${dx}" y="${dy - 8}" width="2" height="10" fill="${hi}" opacity="0.75"/>
        <rect x="${dx - 7}" y="${dy + 4}" width="14" height="3" fill="${mid}"/>
        <rect x="${dx - 1}" y="${dy + 7}" width="3" height="5" fill="${mid}"/>
        <rect x="${dx - 1}" y="${dy + 11}" width="3" height="2" fill="${tint}"/>`;
    case "greataxe":
      return `
        <rect x="${dx - 1}" y="${dy - 11}" width="3" height="23" fill="${mid}" stroke="${dark}" stroke-width="1"/>
        <polygon points="${polyStr([[-0.1, -0.66], [-0.88, -0.92], [-0.94, -0.1], [-0.1, -0.18]], r, dx, dy)}" fill="${tint}" stroke="${dark}" stroke-width="1"/>
        <polygon points="${polyStr([[0.18, -0.66], [0.92, -0.92], [0.96, -0.1], [0.18, -0.18]], r, dx, dy)}" fill="${tint}" stroke="${dark}" stroke-width="1"/>
        <rect x="${dx - 10}" y="${dy - 8}" width="2" height="6" fill="${hi}" opacity="0.8"/>
        <rect x="${dx + 9}" y="${dy - 8}" width="2" height="6" fill="${hi}" opacity="0.8"/>`;
    case "hammer":
      return `
        <rect x="${dx - 1}" y="${dy - 4}" width="3" height="16" fill="${mid}" stroke="${dark}" stroke-width="1"/>
        <rect x="${dx - 10}" y="${dy - 10}" width="20" height="8" fill="${tint}" stroke="${dark}" stroke-width="1.2"/>
        <rect x="${dx - 9}" y="${dy - 9}" width="18" height="2" fill="${hi}" opacity="0.78"/>
        <rect x="${dx - 10}" y="${dy - 4}" width="20" height="2" fill="${mid}"/>`;
    case "crown":
      return `
        <polygon points="${polyStr([[-0.86, 0.56], [-0.94, -0.45], [-0.4, 0.04], [0, -0.78], [0.4, 0.04], [0.94, -0.45], [0.86, 0.56]], r, dx, dy)}" fill="${tint}" stroke="${dark}" stroke-width="1.2"/>
        <rect x="${dx - 10}" y="${dy + 7}" width="20" height="3" fill="${mid}" stroke="${dark}" stroke-width="1"/>
        <rect x="${dx - 1}" y="${dy - 1}" width="3" height="3" fill="${hi}"/>
        <rect x="${dx - 7}" y="${dy + 2}" width="2" height="2" fill="${hi}" opacity="0.8"/>
        <rect x="${dx + 6}" y="${dy + 2}" width="2" height="2" fill="${hi}" opacity="0.8"/>`;
    case "rock":
      return `
        <polygon points="${polyStr([[-0.9, 0.72], [-0.72, -0.12], [-0.3, -0.62], [0.12, -0.92], [0.62, -0.42], [0.88, 0.22], [0.72, 0.74]], r, dx, dy)}" fill="${tint}" stroke="${dark}" stroke-width="1"/>
        <line x1="${dx - 5}" y1="${dy + 3}" x2="${dx + 2}" y2="${dy - 4}" stroke="${dark}" stroke-width="2"/>
        <rect x="${dx - 2}" y="${dy - 8}" width="3" height="2" fill="${hi}" opacity="0.5"/>`;
    case "skull":
      return `
        <circle cx="${dx}" cy="${dy - 2}" r="8.2" fill="${tint}" stroke="${dark}" stroke-width="1.2"/>
        <rect x="${dx - 4}" y="${dy + 4}" width="8" height="6" fill="${tint}" stroke="${dark}" stroke-width="1"/>
        <rect x="${dx - 5}" y="${dy - 4}" width="3" height="3" fill="${dark}"/>
        <rect x="${dx + 2}" y="${dy - 4}" width="3" height="3" fill="${dark}"/>
        <rect x="${dx - 3}" y="${dy + 7}" width="6" height="1" fill="${dark}"/>
        <rect x="${dx - 5}" y="${dy - 8}" width="3" height="2" fill="${hi}" opacity="0.6"/>`;
    default:
      return `<circle cx="${dx}" cy="${dy}" r="9" fill="${tint}"/>`;
  }
}

export function getSolarpunkIconSvg(kind, tint = "#ff9a3c", dark = "#09131a") {
  return `
    <svg viewBox="-18 -18 36 36" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges">
      <circle cx="0" cy="0" r="14" fill="${tint}" opacity="0.14"/>
      <g opacity="0.9">${iconLayer(kind, "#05090c", "#05090c", 1.5, 1.5, true)}</g>
      <g>${iconLayer(kind, tint, dark, 0, 0, false)}</g>
    </svg>
  `;
}

export function pickSolarpunkCardIcon(card) {
  const id = String(card?.enum_id || "").toUpperCase();
  const type = String(card?.type || "").toUpperCase();

  if (
    id === "BLUDGEON" ||
    id === "HEAVY_BLADE" ||
    id === "CLEAVE" ||
    id === "CARNAGE" ||
    id === "SEVER_SOUL" ||
    id === "WHIRLWIND" ||
    id === "REAPER"
  ) {
    return "greataxe";
  }
  if (
    id.includes("STRIKE") ||
    id === "CLASH" ||
    id === "HEADBUTT" ||
    id === "PUMMEL" ||
    id === "SWORD_BOOMERANG" ||
    id === "POMMEL_STRIKE"
  ) {
    return "sword";
  }
  if (
    id === "ARMAMENTS" ||
    id === "METALLICIZE" ||
    id === "JUGGERNAUT" ||
    id === "BARRICADE" ||
    id === "ENTRENCH" ||
    id === "BODY_SLAM" ||
    id === "SEARING_BLOW"
  ) {
    return "hammer";
  }
  if (
    id.includes("DEFEND") ||
    id === "IRON_WAVE" ||
    id === "SHRUG_IT_OFF" ||
    id === "GHOSTLY_ARMOR" ||
    id === "POWER_THROUGH" ||
    id === "SENTINEL" ||
    id === "TRUE_GRIT"
  ) {
    return "shield";
  }
  if (
    id === "IMPERVIOUS" ||
    id === "LIMIT_BREAK" ||
    id === "APOTHEOSIS" ||
    id === "DEMON_FORM" ||
    id === "OFFERING"
  ) {
    return "crown";
  }
  if (
    id === "IMMOLATE" ||
    id === "COMBUST" ||
    id === "FLAME_BARRIER" ||
    id === "INFLAME" ||
    id === "FIEND_FIRE" ||
    id === "FIRE_BREATHING" ||
    id === "BURNING_PACT" ||
    id === "BURN" ||
    id === "ANGER"
  ) {
    return "flame";
  }
  if (
    id === "BLOODLETTING" ||
    id === "HEMOKINESIS" ||
    id === "BLOOD_FOR_BLOOD" ||
    id === "RUPTURE"
  ) {
    return "drop";
  }
  if (
    id === "BERSERK" ||
    id === "SPOT_WEAKNESS" ||
    id === "SEEING_RED" ||
    id === "BATTLE_TRANCE"
  ) {
    return "eye";
  }
  if (
    id === "THUNDERCLAP" ||
    id === "SHOCKWAVE" ||
    id === "UPPERCUT" ||
    id === "DROPKICK" ||
    id === "RECKLESS_CHARGE" ||
    id === "CLOTHESLINE" ||
    id === "BASH"
  ) {
    return "bolt";
  }
  if (
    id === "DUAL_WIELD" ||
    id === "DOUBLE_TAP" ||
    id === "RAMPAGE"
  ) {
    return "gear";
  }
  if (
    id === "FEED" ||
    id === "CORRUPTION" ||
    id === "DARK_EMBRACE" ||
    id === "EXHUME" ||
    id === "FEEL_NO_PAIN" ||
    id === "INTIMIDATE" ||
    id === "DISARM"
  ) {
    return "skull";
  }
  if (id === "FLEX" || id === "EVOLVE" || id === "SECOND_WIND" || id === "RAGE") {
    return "leaf";
  }
  if (id === "WARCRY" || id === "HAVOC" || id === "INFERNAL_BLADE" || id === "BRUTALITY") {
    return "vial";
  }
  if (type === "CURSE" || id === "WOUND" || id === "DAZED" || id === "SLIMED" || id === "VOID") {
    return id === "ASCENDERS_BANE" || type === "CURSE" ? "skull" : "rock";
  }
  if (type === "ATTACK") return "sun";
  if (type === "SKILL") return "vial";
  if (type === "POWER") return "star";
  return "rock";
}

// --------------------------------------------------------------------------
// Solarpunk Pixel Card Builder (card_view.gd port)
// --------------------------------------------------------------------------

function formatCost(cost) {
  if (cost === -1) return "X";
  if (cost === -2 || cost === -3 || cost === null || cost === undefined) return "—";
  return String(cost);
}

function rarityPipsCount(rarity) {
  const r = String(rarity || "").toUpperCase();
  if (r === "RARE") return 3;
  if (r === "UNCOMMON") return 2;
  if (r === "COMMON") return 1;
  return 0;
}

function typeShortTag(type) {
  const t = String(type || "").toUpperCase();
  if (t === "ATTACK") return "ATK";
  if (t === "SKILL") return "SKL";
  if (t === "POWER") return "PWR";
  if (t === "STATUS") return "STS";
  if (t === "CURSE") return "JNK";
  return "CRD";
}

function fallbackDesc(card) {
  const id = String(card?.enum_id || "").toUpperCase();
  if (id === "WOUND") return "Unplayable.";
  if (id === "DAZED") return "Unplayable. Ethereal.";
  if (id === "BURN") return "Unplayable. End of turn: 2 dmg.";
  if (id === "SLIMED") return "Exhaust.";
  if (id === "VOID") return "Unplayable. Ethereal. -1 Sol.";
  if (id === "ASCENDERS_BANE") return "Unplayable. Ethereal.";
  if ((card?.type || "").toUpperCase() === "CURSE") return "Curse card.";
  return `${card?.rarity || ""} ${card?.type || "Formula"}`.trim();
}

export function createSolarpunkCardElement(card, manifestMap, options = {}) {
  const { showLiveCost = false, extraClass = "" } = options;
  const enumId = String(card?.enum_id || "").toUpperCase();
  const baseName = String(card?.name || enumId || "Formula");
  const displayName = `${baseName}${card?.upgraded ? "+" : ""}`;
  const manifestEntry = manifestMap ? manifestMap.get(enumId) : null;

  const typeUpper = String(card?.type || manifestEntry?.type || "SKILL").toUpperCase();
  const kindSlug =
    typeUpper === "ATTACK"
      ? "attack"
      : typeUpper === "POWER"
        ? "power"
        : typeUpper === "CURSE" || typeUpper === "STATUS"
          ? "curse"
          : "skill";

  const accentMap = {
    attack: "#ff9a3c",
    skill: "#6fd3b0",
    power: "#b57ad4",
    curse: "#8b6a5c",
  };
  const accentCol = accentMap[kindSlug];
  const iconKind = pickSolarpunkCardIcon(card);
  const desc = manifestEntry ? manifestEntry.description : fallbackDesc(card);
  const costVal = card?.cost;
  const costText = formatCost(costVal);

  let costModified = false;
  if (showLiveCost && manifestEntry && typeof costVal === "number") {
    const baseCostStr = card.upgraded ? manifestEntry.upgraded_cost : manifestEntry.cost;
    const baseCostNum = baseCostStr === "X" ? -1 : Number(baseCostStr);
    if (!Number.isNaN(baseCostNum) && costVal !== baseCostNum && costVal >= -1) {
      costModified = true;
    }
  }

  const wrapper = document.createElement("div");
  wrapper.className = `spire-card sp-card-wrap${card?.upgraded ? " is-upgraded" : ""}${extraClass ? ` ${extraClass}` : ""}`;
  wrapper.dataset.enumId = enumId;
  wrapper.dataset.tooltipTitle = displayName;
  wrapper.dataset.tooltipBody = manifestEntry
    ? `${manifestEntry.rarity} ${manifestEntry.type} · ${manifestEntry.description}${card?.upgraded && manifestEntry.upgrade_note ? ` (Upgraded: ${manifestEntry.upgrade_note})` : ""}`
    : desc;

  const pips = rarityPipsCount(card?.rarity || manifestEntry?.rarity);
  const pipHtml = Array.from({ length: pips }, () => `<span class="sp-rarity-pip"></span>`).join("");

  const spCard = document.createElement("div");
  spCard.className = `sp-card sp-kind-${kindSlug}${card?.upgraded ? " is-upgraded" : ""}`;
  const nameCls = displayName.length > 10 ? "sp-card-name is-long-name" : "sp-card-name";
  const descCls =
    desc.length > 82
      ? "sp-card-desc is-very-long-desc"
      : desc.length > 52
        ? "sp-card-desc is-long-desc"
        : "sp-card-desc";

  spCard.innerHTML = `
    <div class="sp-cost-gem${costModified ? " is-cost-mod" : ""}${costVal < 0 ? " is-special-cost" : ""}">
      <span>${escapeHtml(costText)}</span>
    </div>
    <div class="sp-card-inner">
      <div class="sp-card-header">
        <span class="${nameCls}">${escapeHtml(displayName.toUpperCase())}</span>
      </div>
      <div class="sp-card-art">
        ${getSolarpunkIconSvg(iconKind, accentCol, "#09131a")}
      </div>
      <div class="${descCls}">${escapeHtml(desc)}</div>
      <div class="sp-card-footer">
        <div class="sp-rarity-pips">${pipHtml}</div>
        <span class="sp-kind-tag">${typeShortTag(typeUpper)}</span>
      </div>
    </div>
  `;

  wrapper.appendChild(spCard);

  if (card?.upgraded) {
    const plus = document.createElement("span");
    plus.className = "card-upgrade-badge";
    plus.textContent = "+";
    plus.setAttribute("aria-hidden", "true");
    wrapper.appendChild(plus);
  }

  return wrapper;
}

// --------------------------------------------------------------------------
// Overgrown Stone Terrace SVG (terrace.gd port)
// --------------------------------------------------------------------------

export function getSolarpunkTerraceSvg() {
  const wallBlocks = [];
  for (let i = 0; i < 30; i++) {
    const x = -8 + i * 22;
    const top = Math.round(6 - Math.abs(Math.sin(i * 0.9)) * 3);
    const col = i % 2 === 0 ? "#26281f" : "#212319";
    wallBlocks.push(
      `<rect x="${x}" y="${top}" width="22" height="${20 - top}" fill="${col}"/>`,
      `<rect x="${x}" y="${top}" width="22" height="1" fill="#585340"/>`,
      `<rect x="${x}" y="${top + 1}" width="1" height="${18 - top}" fill="#14150f"/>`
    );
  }

  // Brass inlay rivets along back edge
  const rivets = [];
  for (let rx = 12; rx < 640; rx += 44) {
    rivets.push(`<rect x="${rx}" y="11" width="2" height="2" fill="#d9a441" opacity="0.45"/>`);
  }

  // Boulders & moss tufts along terrace ridge
  const boulders = [];
  for (let k = 0; k < 8; k++) {
    const bx = Math.round(24 + k * 82 + Math.sin(k * 2.9) * 16);
    const bw = Math.round(24 + Math.abs(Math.sin(k * 1.3)) * 18);
    const bh = Math.round(8 + Math.abs(Math.sin(k * 2.2)) * 6);
    boulders.push(
      `<polygon points="${bx - bw / 2},12 ${bx - bw / 3},${12 - bh * 0.6} ${bx},${12 - bh} ${bx + bw * 0.3},${12 - bh * 0.7} ${bx + bw / 2},12" fill="#2e2d24" stroke="#8a7c5a" stroke-width="1"/>`,
      `<rect x="${bx - 5}" y="${12 - bh}" width="10" height="2" fill="#3f7a40"/>`,
      `<rect x="${bx - 2}" y="${10 - bh}" width="4" height="2" fill="#6fbb4f"/>`
    );
  }

  // Perspective horizontal stone slabs
  const slabs = [];
  let y = 14;
  let step = 3.6;
  let band = 0;
  const stonePalette = ["#4c4838", "#434032", "#3b392c", "#323226", "#2a2b20", "#25261c", "#212319"];
  while (y < 164) {
    const k = Math.min(1, (y - 14) / 150);
    const palIdx = Math.min(stonePalette.length - 1, Math.floor(k * stonePalette.length));
    const fill = stonePalette[palIdx];
    const h = Math.ceil(step + 1);
    slabs.push(`<rect x="0" y="${Math.round(y)}" width="640" height="${h}" fill="${fill}"/>`);
    if (band % 2 === 1) {
      slabs.push(`<rect x="0" y="${Math.round(y)}" width="640" height="${h}" fill="#000000" opacity="0.10"/>`);
    }
    slabs.push(`<rect x="0" y="${Math.round(y)}" width="640" height="1" fill="#9e8f66" opacity="0.14"/>`);
    slabs.push(`<rect x="0" y="${Math.round(y + step)}" width="640" height="1" fill="#050806" opacity="0.45"/>`);
    y += step;
    step *= 1.24;
    band += 1;
  }

  // Radiating floor joints from VP (320, -76)
  const joints = [];
  const vpY = -74;
  for (let k = -7; k <= 7; k++) {
    const xb = 320 + k * 92;
    const sTop = (14 - vpY) / (164 - vpY);
    const x1 = Math.round(320 + (xb - 320) * sTop);
    const x2 = Math.round(xb);
    joints.push(`<line x1="${x1}" y1="14" x2="${x2}" y2="164" stroke="#060807" stroke-opacity="0.48" stroke-width="1.2"/>`);
  }

  // Creeping moss & pink petals
  const dressing = [];
  for (let i = 0; i < 42; i++) {
    const mx = Math.round(Math.abs(Math.sin(i * 7.31)) * 632);
    const my = Math.round(18 + Math.abs(Math.sin(i * 3.17)) * 136);
    const w = 3 + (i % 4);
    dressing.push(`<rect x="${mx}" y="${my}" width="${w}" height="2" fill="#2c5a34" opacity="0.8"/>`);
    if (i % 2 === 0) {
      dressing.push(`<rect x="${mx + 1}" y="${my - 1}" width="2" height="1" fill="#6fbb4f" opacity="0.75"/>`);
    }
  }
  for (let i = 0; i < 24; i++) {
    const px = Math.round(Math.abs(Math.sin(i * 12.98)) * 632);
    const py = Math.round(20 + Math.abs(Math.sin(i * 4.71)) * 136);
    dressing.push(`<rect x="${px}" y="${py}" width="${2 + (i % 2)}" height="1.5" fill="#e79bc4" opacity="0.55"/>`);
  }

  return `
    <svg viewBox="0 0 640 164" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges">
      <g>${slabs.join("")}</g>
      <g>${joints.join("")}</g>
      <rect x="0" y="14" width="640" height="10" fill="#ffd98a" opacity="0.06"/>
      <g>${wallBlocks.join("")}</g>
      <rect x="0" y="12" width="640" height="1.5" fill="#d9a441" opacity="0.32"/>
      <g>${rivets.join("")}</g>
      <g>${boulders.join("")}</g>
      <g>${dressing.join("")}</g>
      <!-- Warm ground pool under automata & alchemist -->
      <ellipse cx="180" cy="42" rx="68" ry="11" fill="#7fe3c8" opacity="0.07"/>
      <ellipse cx="470" cy="42" rx="88" ry="13" fill="#ffcf78" opacity="0.07"/>
      <!-- Foreground corner stones -->
      <polygon points="-4,164 -2,134 10,124 28,128 46,118 68,128 94,142 112,164" fill="#33322a" stroke="#8a7c5a" stroke-width="1"/>
      <polygon points="18,164 28,148 44,142 62,148 78,164" fill="#26261f" stroke="#615c47" stroke-width="1"/>
      <polygon points="582,164 600,144 622,134 642,142 642,164" fill="#2b2b22" stroke="#756a4f" stroke-width="1"/>
      <rect x="22" y="124" width="6" height="2" fill="#3f7a40"/>
      <rect x="24" y="122" width="2" height="2" fill="#e79bc4"/>
    </svg>
  `;
}

// --------------------------------------------------------------------------
// The Last Alchemist Pixel Sprite (facing right, animatable groups)
// --------------------------------------------------------------------------

export function getAlchemistPixelSvg() {
  return `
    <svg viewBox="0 0 180 220" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges">
      <!-- Grounded Terrace Contact Shadow & Emerald Rim -->
      <ellipse cx="90" cy="198" rx="46" ry="7" fill="#030709" opacity="0.62"/>
      <ellipse cx="90" cy="197" rx="34" ry="4" fill="#4b9473" opacity="0.22"/>

      <g class="aura" data-part="aura">
        <circle cx="94" cy="112" r="72" fill="#4b9473" opacity="0.11"/>
        <circle cx="136" cy="54" r="28" fill="#b9f2a6" opacity="0.18"/>
      </g>

      <!-- Flowing Teal Alchemist Cloak & Embroidered Hem -->
      <g class="cape sp-cloak-sway" data-part="cape" style="transform-origin: 62px 84px">
        <polygon points="62,74 26,96 18,170 58,170 68,116" fill="#05090c"/>
        <polygon points="60,78 30,98 24,164 54,164 64,116" fill="#122730"/>
        <polygon points="56,82 36,100 31,154 50,154 60,116" fill="#1b3f45"/>
        <polygon points="48,88 38,104 35,142 46,142" fill="#2c5d58"/>
        <rect x="24" y="158" width="30" height="4" fill="#a3753f"/>
        <rect x="26" y="159" width="26" height="1.5" fill="#efbf4c"/>
      </g>

      <!-- Armored Boots, Greaves, Tunic, Brass Pauldrons & Potion Bandolier -->
      <g class="body" data-part="body">
        <!-- Boots with knee rivets -->
        <rect x="64" y="160" width="18" height="37" fill="#05090c"/>
        <rect x="66" y="162" width="14" height="33" fill="#2e2427"/>
        <rect x="67" y="163" width="4" height="22" fill="#4c3d40"/>
        <rect x="64" y="187" width="22" height="10" fill="#4a3521"/>
        <rect x="66" y="187" width="18" height="2" fill="#a3753f"/>
        <rect x="94" y="160" width="18" height="37" fill="#05090c"/>
        <rect x="96" y="162" width="14" height="33" fill="#2e2427"/>
        <rect x="97" y="163" width="4" height="22" fill="#4c3d40"/>
        <rect x="94" y="187" width="22" height="10" fill="#4a3521"/>
        <rect x="96" y="187" width="18" height="2" fill="#a3753f"/>
        <rect x="66" y="168" width="14" height="3" fill="#a3753f"/>
        <rect x="96" y="168" width="14" height="3" fill="#a3753f"/>

        <!-- Jade Alchemist Coat & Brass Lapels -->
        <rect x="58" y="76" width="58" height="88" fill="#05090c"/>
        <rect x="61" y="79" width="52" height="82" fill="#1b3f45"/>
        <rect x="66" y="82" width="42" height="58" fill="#2e6b67"/>
        <rect x="69" y="84" width="14" height="44" fill="#3e847b" opacity="0.65"/>
        <rect x="85" y="82" width="3" height="50" fill="#122730"/>
        <rect x="61" y="128" width="52" height="8" fill="#4a3521"/>
        <rect x="81" y="125" width="14" height="14" fill="#05090c"/>
        <rect x="83" y="127" width="10" height="10" fill="#efbf4c"/>
        <rect x="86" y="130" width="4" height="4" fill="#b9f2a6"/>

        <!-- Diagonal Potion Vial Bandolier with Corks & Glass Highlights -->
        <polygon points="62,84 70,80 112,124 104,128" fill="#4a3521" stroke="#05090c" stroke-width="1"/>
        <rect x="72" y="86" width="7" height="12" fill="#05090c"/>
        <rect x="73" y="88" width="5" height="9" fill="#ff9a3c"/>
        <rect x="74" y="89" width="1.5" height="5" fill="#fff2b8"/>
        <rect x="84" y="98" width="7" height="12" fill="#05090c"/>
        <rect x="85" y="100" width="5" height="9" fill="#b9f2a6"/>
        <rect x="86" y="101" width="1.5" height="5" fill="#ffffff"/>
        <rect x="96" y="110" width="7" height="12" fill="#05090c"/>
        <rect x="97" y="112" width="5" height="9" fill="#8fd3e8"/>
        <rect x="98" y="113" width="1.5" height="5" fill="#ffffff"/>

        <!-- Brass Shoulder Pauldrons -->
        <rect x="50" y="72" width="22" height="19" fill="#05090c"/>
        <rect x="52" y="74" width="18" height="15" fill="#a3753f"/>
        <rect x="52" y="74" width="18" height="3" fill="#efbf4c"/>
        <rect x="52" y="86" width="18" height="2" fill="#4a3521"/>
        <rect x="100" y="72" width="22" height="19" fill="#05090c"/>
        <rect x="102" y="74" width="18" height="15" fill="#a3753f"/>
        <rect x="102" y="74" width="18" height="3" fill="#efbf4c"/>
        <rect x="102" y="86" width="18" height="2" fill="#4a3521"/>
      </g>

      <!-- Hooded Alchemist Head, Layered Folds & Glowing Brass Goggles -->
      <g class="head" data-part="head">
        <polygon points="64,34 86,18 111,32 115,74 62,74" fill="#05090c"/>
        <polygon points="68,36 86,23 107,34 111,72 66,72" fill="#2e6b67"/>
        <polygon points="72,40 86,27 102,38 104,70 70,70" fill="#4b9473"/>
        <polygon points="82,25 94,30 84,35 76,32" fill="#79c37c" opacity="0.55"/>
        <!-- Face shadow -->
        <rect x="76" y="42" width="28" height="26" fill="#070b10"/>
        <!-- Brass Goggles -->
        <rect x="74" y="46" width="32" height="12" fill="#a3753f" stroke="#05090c" stroke-width="1"/>
        <rect x="78" y="48" width="10" height="8" fill="#05090c"/>
        <rect x="92" y="48" width="10" height="8" fill="#05090c"/>
        <rect x="80" y="50" width="6" height="4" fill="#b9f2a6"/>
        <rect x="94" y="50" width="6" height="4" fill="#b9f2a6"/>
        <rect x="81" y="50" width="2" height="2" fill="#ffffff"/>
        <rect x="95" y="50" width="2" height="2" fill="#ffffff"/>
        <!-- Terracotta Scarf & trailing ribbons -->
        <rect x="70" y="64" width="40" height="10" fill="#c26a48" stroke="#05090c" stroke-width="1"/>
        <polygon points="70,66 54,74 52,82 70,74" fill="#c26a48" stroke="#05090c" stroke-width="1"/>
        <rect x="72" y="65" width="36" height="2" fill="#efbf4c"/>
      </g>

      <!-- Solar Alembic Staff with Pulsing Orb & Orbital Ring -->
      <g class="sword-arm" data-part="sword-arm">
        <rect x="114" y="96" width="14" height="12" fill="#a3753f" stroke="#05090c" stroke-width="2"/>
        <rect x="132" y="68" width="8" height="125" fill="#05090c"/>
        <rect x="134" y="70" width="4" height="121" fill="#a3753f"/>
        <rect x="134" y="70" width="2" height="121" fill="#efbf4c"/>
        <!-- Brass Sun Cage & Glowing Pulsing Orb -->
        <rect x="122" y="40" width="28" height="28" fill="#05090c"/>
        <rect x="124" y="42" width="24" height="24" fill="#4a3521"/>
        <rect x="127" y="45" width="18" height="18" fill="#122730"/>
        <g class="sp-orb-pulse" style="transform-origin: 136px 54px">
          <circle cx="136" cy="54" r="10" fill="#b9f2a6" opacity="0.28"/>
          <circle cx="136" cy="54" r="7" fill="#b9f2a6"/>
          <circle cx="136" cy="54" r="4" fill="#efbf4c"/>
          <rect x="133" y="50" width="3" height="3" fill="#ffffff"/>
        </g>
        <!-- Crown tip -->
        <polygon points="136,24 143,38 129,38" fill="#efbf4c" stroke="#05090c" stroke-width="2"/>
      </g>
    </svg>
  `;
}

// --------------------------------------------------------------------------
// Procedural Pixel Automata Sprites (6 Distinct Archetypes)
// --------------------------------------------------------------------------

const MACHINE_PALETTES = [
  { brass: "#a3753f", dark: "#4a3521", light: "#d7a75a", glass: "#4b9473", eye: "#ffb347" }, // Classic Brass Sentry
  { brass: "#b5623f", dark: "#55291f", light: "#e08a5a", glass: "#e0703a", eye: "#ff7a3c" }, // Cinder Forge
  { brass: "#c9a04a", dark: "#5d4520", light: "#f0d27a", glass: "#b57ad4", eye: "#f2e6ff" }, // Aether Core
  { brass: "#5a8c82", dark: "#1b3f45", light: "#8fd3b8", glass: "#b9f2a6", eye: "#ffcf5c" }, // Verdigris Automaton
  { brass: "#7c6b8e", dark: "#32263f", light: "#b59cd4", glass: "#8fd3e8", eye: "#ff8c5c" }, // Obsidian Coil
  { brass: "#8d6245", dark: "#3f271c", light: "#c89566", glass: "#e6b85c", eye: "#9ef0a2" }, // Copper Arachnid
];

const BOSS_IDS = new Set([
  "HEXAGHOST",
  "SLIME_BOSS",
  "THE_GUARDIAN",
  "BRONZE_AUTOMATON",
  "THE_COLLECTOR",
  "THE_CHAMP",
  "AWAKENED_ONE",
  "TIME_EATER",
  "DONU",
  "DECA",
  "CORRUPT_HEART",
]);

const FORGE_IDS = new Set([
  "GREMLIN_NOB",
  "LAGAVULIN",
  "BOOK_OF_STABBING",
  "GIANT_HEAD",
  "NEMESIS",
  "TASKMASTER",
  "BLUE_SLAVER",
  "RED_SLAVER",
  "CHOSEN",
  "REPTOMANCER",
  "SHELLED_PARASITE",
]);

const WISP_IDS = new Set([
  "CULTIST",
  "MYSTIC",
  "DARKLING",
  "FUNGI_BEAST",
  "BYRD",
  "SPHERIC_GUARDIAN",
  "CENTURION",
]);

const CRAWLER_IDS = new Set([
  "JAW_WORM",
  "RED_LOUSE",
  "GREEN_LOUSE",
  "MAD_GREMLIN",
  "SNEAKY_GREMLIN",
  "FAT_GREMLIN",
  "SHIELD_GREMLIN",
  "GREMLIN_WIZARD",
  "LOOTER",
  "MUGGER",
  "ACID_SLIME_S",
  "ACID_SLIME_M",
  "ACID_SLIME_L",
  "SPIKE_SLIME_S",
  "SPIKE_SLIME_M",
  "SPIKE_SLIME_L",
  "SPIRE_GROWTH",
  "MAW",
]);

const OBELISK_IDS = new Set([
  "SENTRY",
  "HEALER",
  "SNECKO",
  "WRITHING_MASS",
  "EXPLODER",
  "REPULSOR",
  "SPIKER",
  "ORB_WALKER",
  "TRANSIENT",
  "BRONZE_ORB",
]);

function hashStr(s) {
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

function gearPoly(cx, cy, r, teeth) {
  const pts = [];
  for (let i = 0; i < teeth * 4; i++) {
    const a = (Math.PI * 2 * i) / (teeth * 4);
    const rr = i % 4 < 2 ? r : r * 0.72;
    pts.push(`${Math.round(cx + Math.cos(a) * rr)},${Math.round(cy + Math.sin(a) * rr)}`);
  }
  return pts.join(" ");
}

function beamRect(x, y, w, h, base, light, dark, ink = "#05090c") {
  return `
    <rect x="${x - 1}" y="${y - 1}" width="${w + 2}" height="${h + 2}" fill="${ink}"/>
    <rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${base}"/>
    <rect x="${x}" y="${y}" width="${w}" height="1" fill="${light}"/>
    <rect x="${x}" y="${y}" width="1" height="${h}" fill="${light}"/>
    <rect x="${x}" y="${y + h - 1}" width="${w}" height="1" fill="${dark}"/>
    <rect x="${x + w - 1}" y="${y}" width="1" height="${h}" fill="${dark}"/>
  `;
}

export function getSolarpunkMachineSvg(monsterName = "", monsterId = "", slotIdx = 0) {
  const id = String(monsterId || monsterName || "SENTRY").toUpperCase();
  const ink = "#05090c";

  let variant = "sentry";
  let pal;

  if (BOSS_IDS.has(id)) {
    variant = "core";
    pal = MACHINE_PALETTES[2];
  } else if (FORGE_IDS.has(id)) {
    variant = "forge";
    pal = MACHINE_PALETTES[1];
  } else if (WISP_IDS.has(id)) {
    variant = "wisp";
    pal = MACHINE_PALETTES[4];
  } else if (CRAWLER_IDS.has(id)) {
    variant = "crawler";
    pal = MACHINE_PALETTES[5];
  } else if (OBELISK_IDS.has(id)) {
    variant = "obelisk";
    pal = MACHINE_PALETTES[3];
  } else {
    const idx = (hashStr(id) + (Number(slotIdx) || 0)) % MACHINE_PALETTES.length;
    pal = MACHINE_PALETTES[idx === 2 ? 0 : idx];
  }

  // Archetype 3: Hovering Arcane Gyro-Wisp
  if (variant === "wisp") {
    return `
      <svg viewBox="-44 -78 88 84" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges" data-sp-machine="wisp">
        <ellipse cx="2" cy="1" rx="22" ry="3.2" fill="#030608" opacity="0.48"/>
        <ellipse cx="0" cy="-6" rx="14" ry="2.2" fill="${pal.glass}" opacity="0.22"/>
        <circle cx="0" cy="-42" r="24" fill="none" stroke="${pal.light}" stroke-opacity="0.45" stroke-width="1.3"/>
        <g class="sp-gear-cw" style="transform-origin: 0px -42px">
          <polygon points="${gearPoly(0, -42, 20, 10)}" fill="none" stroke="${pal.brass}" stroke-width="1.8"/>
          <rect x="21" y="-44" width="4" height="4" fill="${pal.eye}" stroke="${ink}" stroke-width="1"/>
          <rect x="-25" y="-44" width="4" height="4" fill="${pal.eye}" stroke="${ink}" stroke-width="1"/>
        </g>
        <!-- Hanging Repulsor Fin -->
        <polygon points="-7,-22 0,-9 7,-22" fill="${pal.dark}" stroke="${ink}" stroke-width="1.2"/>
        <rect x="-2" y="-20" width="4" height="6" fill="${pal.glass}"/>
        <!-- Wing Pylons -->
        ${beamRect(-25, -52, 9, 18, pal.dark, pal.brass, ink)}
        <rect x="-22" y="-49" width="3" height="12" fill="${pal.glass}"/>
        ${beamRect(16, -52, 9, 18, pal.dark, pal.brass, ink)}
        <rect x="19" y="-49" width="3" height="12" fill="${pal.glass}"/>
        <!-- Main Gyro Sphere & Lens -->
        <polygon points="-14,-54 -8,-60 8,-60 14,-54 14,-30 8,-24 -8,-24 -14,-30" fill="${pal.brass}" stroke="${ink}" stroke-width="1.5"/>
        <rect x="-10" y="-54" width="20" height="24" fill="#0a1216" stroke="${pal.light}" stroke-width="1"/>
        <circle cx="0" cy="-42" r="7.5" fill="${pal.eye}" opacity="0.3"/>
        <circle cx="0" cy="-42" r="5" fill="${pal.eye}" stroke="${ink}" stroke-width="1"/>
        <rect x="-2" y="-44" width="2.5" height="2.5" fill="#ffffff"/>
        <!-- Crown Antenna -->
        <rect x="-1" y="-71" width="2" height="11" fill="${pal.light}"/>
        <circle cx="0" cy="-72" r="3" fill="${pal.eye}"/>
      </svg>
    `;
  }

  // Archetype 4: Clockwork Arachnid / Jaw-Crawler
  if (variant === "crawler") {
    return `
      <svg viewBox="-44 -78 88 84" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges" data-sp-machine="crawler">
        <ellipse cx="2" cy="2" rx="32" ry="3.6" fill="#030608" opacity="0.52"/>
        <!-- Articulated Quad Legs -->
        <polygon points="-16,-22 -32,-26 -36,-3 -31,-3 -27,-21 -14,-18" fill="${pal.brass}" stroke="${ink}" stroke-width="1.2"/>
        <polygon points="-10,-18 -20,-20 -24,-2 -19,-2 -16,-15 -8,-14" fill="${pal.dark}" stroke="${ink}" stroke-width="1.2"/>
        <polygon points="16,-22 32,-26 36,-3 31,-3 27,-21 14,-18" fill="${pal.brass}" stroke="${ink}" stroke-width="1.2"/>
        <polygon points="10,-18 20,-20 24,-2 19,-2 16,-15 8,-14" fill="${pal.dark}" stroke="${ink}" stroke-width="1.2"/>
        <!-- Dorsal Boiler Tank -->
        ${beamRect(-14, -44, 28, 12, pal.dark, pal.brass, ink)}
        <rect x="-10" y="-42" width="20" height="6" fill="${pal.glass}"/>
        <rect x="-8" y="-41" width="16" height="2" fill="#fff3c4" opacity="0.6"/>
        <g class="sp-gear-ccw" style="transform-origin: 18px -40px">
          <polygon points="${gearPoly(18, -40, 6, 7)}" fill="${pal.light}"/>
          <circle cx="18" cy="-40" r="2" fill="${ink}"/>
        </g>
        <!-- Armored Carapace & Twin Mandibles -->
        ${beamRect(-21, -34, 42, 18, pal.brass, pal.light, pal.dark)}
        <rect x="-15" y="-31" width="30" height="8" fill="#091012"/>
        <circle cx="-6" cy="-27" r="3" fill="${pal.eye}"/>
        <circle cx="6" cy="-27" r="3" fill="${pal.eye}"/>
        <rect x="-7" y="-28" width="1.5" height="1.5" fill="#ffffff"/>
        <rect x="5" y="-28" width="1.5" height="1.5" fill="#ffffff"/>
        <!-- Brass Mandible Pincers -->
        <polygon points="-16,-16 -24,-8 -14,-5 -10,-14" fill="${pal.light}" stroke="${ink}" stroke-width="1.2"/>
        <polygon points="16,-16 24,-8 14,-5 10,-14" fill="${pal.light}" stroke="${ink}" stroke-width="1.2"/>
      </svg>
    `;
  }

  // Archetype 5: Floating Solar Monolith / Obelisk Turret
  if (variant === "obelisk") {
    return `
      <svg viewBox="-44 -78 88 84" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges" data-sp-machine="obelisk">
        <ellipse cx="2" cy="2" rx="24" ry="3.2" fill="#030608" opacity="0.5"/>
        <!-- Orbiting Brass Ring -->
        <ellipse cx="0" cy="-34" rx="28" ry="8" fill="none" stroke="${pal.light}" stroke-opacity="0.7" stroke-width="2"/>
        <!-- Stepped Monolith Spire -->
        <polygon points="-18,-8 -12,-58 0,-70 12,-58 18,-8" fill="${pal.dark}" stroke="${ink}" stroke-width="1.5"/>
        <polygon points="-14,-11 -9,-54 0,-64 9,-54 14,-11" fill="${pal.brass}"/>
        <polygon points="-8,-14 -6,-50 0,-56 6,-50 8,-14" fill="#091215" stroke="${ink}" stroke-width="1"/>
        <!-- Levitating Energy Crystal -->
        <polygon points="0,-51 6,-36 0,-21 -6,-36" fill="${pal.glass}" stroke="${ink}" stroke-width="1"/>
        <polygon points="0,-46 3,-36 0,-26 -3,-36" fill="${pal.eye}"/>
        <rect x="-1" y="-42" width="2" height="4" fill="#ffffff"/>
        <!-- Side Fin Gears -->
        <g class="sp-gear-cw" style="transform-origin: -20px -34px">
          <polygon points="${gearPoly(-20, -34, 6, 8)}" fill="${pal.light}"/>
          <circle cx="-20" cy="-34" r="2" fill="${ink}"/>
        </g>
        <g class="sp-gear-ccw" style="transform-origin: 20px -34px">
          <polygon points="${gearPoly(20, -34, 6, 8)}" fill="${pal.light}"/>
          <circle cx="20" cy="-34" r="2" fill="${ink}"/>
        </g>
        <!-- Pedestal Float Base -->
        ${beamRect(-14, -7, 28, 5, pal.brass, pal.light, pal.dark)}
      </svg>
    `;
  }

  // Archetypes 1 (Core Boss), 2 (Forge Juggernaut), and 6 (Classic Brass Sentry)
  const bossHalo =
    variant === "core"
      ? `
        <circle cx="0" cy="-44" r="31" fill="none" stroke="${pal.light}" stroke-opacity="0.45" stroke-width="1.3"/>
        <circle cx="0" cy="-44" r="35" fill="none" stroke="${pal.glass}" stroke-opacity="0.28" stroke-width="1"/>
        <g class="sp-gear-cw" style="transform-origin: 0px -44px">
          <rect x="29" y="-46" width="4" height="4" fill="${pal.light}"/>
          <rect x="-33" y="-46" width="4" height="4" fill="${pal.light}"/>
          <rect x="-2" y="-77" width="4" height="4" fill="${pal.light}"/>
          <rect x="-2" y="-14" width="4" height="4" fill="${pal.light}"/>
        </g>
      `
      : "";

  const chestInner =
    variant === "forge"
      ? `
        <rect x="-6" y="-37" width="12" height="2" fill="#5a2418"/>
        <rect x="-6" y="-37" width="12" height="1" fill="${pal.eye}"/>
        <rect x="-6" y="-32" width="12" height="2" fill="#5a2418"/>
        <rect x="-6" y="-32" width="12" height="1" fill="${pal.eye}"/>
        <rect x="-6" y="-27" width="12" height="2" fill="#5a2418"/>
        <rect x="-6" y="-27" width="12" height="1" fill="${pal.eye}"/>
      `
      : variant === "core"
        ? `
          <rect x="-7" y="-34" width="14" height="13" fill="${pal.glass}" opacity="0.72"/>
          <polygon points="0,-38 5,-30 0,-22 -5,-30" fill="${pal.glass}"/>
          <polygon points="0,-34 2,-30 0,-26 -2,-30" fill="#ffffff" opacity="0.88"/>
        `
        : `
          <rect x="-7" y="-34" width="14" height="13" fill="${pal.glass}" opacity="0.85"/>
          <rect x="-7" y="-34" width="14" height="1.5" fill="#b9f2a6"/>
          <rect x="-4" y="-27" width="1.5" height="1.5" fill="#ffffff" opacity="0.85"/>
          <rect x="2" y="-30" width="1.5" height="1.5" fill="#ffffff" opacity="0.85"/>
        `;

  const crownOrChimneys =
    variant === "forge"
      ? `
        ${beamRect(-20, -66, 6, 12, pal.dark, pal.brass, ink)}
        <rect x="-19" y="-66" width="4" height="2" fill="#7c3f33"/>
        <rect x="-19" y="-67" width="4" height="1.5" fill="${pal.eye}"/>
        ${beamRect(14, -66, 6, 12, pal.dark, pal.brass, ink)}
        <rect x="15" y="-66" width="4" height="2" fill="#7c3f33"/>
        <rect x="15" y="-67" width="4" height="1.5" fill="${pal.eye}"/>
      `
      : `
        <rect x="-1" y="-62" width="2" height="6" fill="${pal.brass}"/>
        <circle cx="0" cy="-64" r="3" fill="${pal.eye}" opacity="0.38"/>
        <circle cx="0" cy="-64" r="2" fill="${pal.eye}"/>
        <rect x="-1" y="-65" width="1" height="1" fill="#ffffff"/>
      `;

  return `
    <svg viewBox="-44 -78 88 84" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges" data-sp-machine="${variant}">
      <ellipse cx="4" cy="2" rx="28" ry="3.4" fill="#030608" opacity="0.5"/>
      ${bossHalo}

      <!-- Plinth & Feet -->
      ${beamRect(-25, -6, 50, 6, pal.dark, pal.brass, ink)}
      ${beamRect(-22, -11, 44, 5, pal.brass, pal.light, pal.dark)}
      ${beamRect(-19, -15, 10, 4, pal.dark, pal.brass, pal.dark)}
      ${beamRect(9, -15, 10, 4, pal.dark, pal.brass, pal.dark)}

      <!-- Torso & Ribs -->
      ${beamRect(-17, -45, 34, 31, pal.brass, pal.light, pal.dark)}
      <rect x="-15" y="-41" width="30" height="1" fill="${pal.dark}"/>
      <rect x="-15" y="-35" width="30" height="1" fill="${pal.dark}"/>
      <rect x="-15" y="-29" width="30" height="1" fill="${pal.dark}"/>
      <rect x="-15" y="-23" width="30" height="1" fill="${pal.dark}"/>

      <!-- Side Glass Tanks -->
      ${beamRect(-15, -42, 4, 20, pal.dark, pal.brass, ink)}
      <rect x="-14" y="-38" width="2" height="12" fill="${pal.glass}"/>
      ${beamRect(11, -42, 4, 20, pal.dark, pal.brass, ink)}
      <rect x="12" y="-38" width="2" height="12" fill="${pal.glass}"/>

      <!-- Chest Window -->
      ${beamRect(-10, -42, 20, 24, pal.dark, pal.brass, ink)}
      <rect x="-7" y="-39" width="14" height="18" fill="#0b1417"/>
      ${chestInner}
      <rect x="-11" y="-41" width="2" height="2" fill="${pal.light}"/>
      <rect x="9" y="-41" width="2" height="2" fill="${pal.light}"/>
      <rect x="-11" y="-21" width="2" height="2" fill="${pal.light}"/>
      <rect x="9" y="-21" width="2" height="2" fill="${pal.light}"/>

      <!-- Shoulders, Spikes & Arms -->
      ${beamRect(-29, -46, 13, 12, pal.brass, pal.light, pal.dark)}
      ${beamRect(16, -46, 13, 12, pal.brass, pal.light, pal.dark)}
      <polygon points="-28,-46 -22,-55 -16,-46" fill="${pal.brass}" stroke="${ink}" stroke-width="1"/>
      <polygon points="16,-46 22,-55 28,-46" fill="${pal.brass}" stroke="${ink}" stroke-width="1"/>

      ${beamRect(-24, -35, 4, 17, pal.dark, pal.brass, ink)}
      ${beamRect(-25, -20, 6, 5, pal.brass, pal.light, pal.dark)}
      ${beamRect(-24.5, -15, 5, 9, pal.dark, pal.brass, ink)}
      ${beamRect(20, -35, 4, 17, pal.dark, pal.brass, ink)}
      ${beamRect(19, -20, 6, 5, pal.brass, pal.light, pal.dark)}
      ${beamRect(19.5, -15, 5, 9, pal.dark, pal.brass, ink)}

      <!-- Rotating Shoulder & Waist Gears -->
      <g class="sp-gear-cw" style="transform-origin: -22px -40px">
        <polygon points="${gearPoly(-22, -40, 6, 8)}" fill="${pal.light}"/>
        <circle cx="-22" cy="-40" r="2.2" fill="${pal.dark}"/>
      </g>
      <g class="sp-gear-ccw" style="transform-origin: 22px -40px">
        <polygon points="${gearPoly(22, -40, 6, 8)}" fill="${pal.light}"/>
        <circle cx="22" cy="-40" r="2.2" fill="${pal.dark}"/>
      </g>
      <g class="sp-gear-cw" style="transform-origin: 0px -18px">
        <polygon points="${gearPoly(0, -18, 4, 6)}" fill="${pal.brass}"/>
        <circle cx="0" cy="-18" r="1.4" fill="${ink}"/>
      </g>

      <!-- Neck & Domed Head with Glowing Cyclops Eye -->
      ${beamRect(-7, -51, 14, 7, pal.dark, pal.brass, ink)}
      <polygon points="-13,-46 -11,-52 -6,-56 0,-57 6,-56 11,-52 13,-46" fill="${pal.brass}" stroke="${ink}" stroke-width="1.2"/>
      <rect x="-10" y="-55" width="20" height="9" fill="#091114"/>
      <rect x="-9" y="-58" width="18" height="1.5" fill="${pal.light}"/>
      <circle cx="0" cy="-51" r="6.5" fill="${pal.eye}" opacity="0.22"/>
      <circle cx="0" cy="-51" r="4.8" fill="${pal.dark}"/>
      <circle cx="0" cy="-51" r="3.4" fill="${pal.eye}"/>
      <rect x="-2" y="-53" width="2" height="2" fill="#ffffff"/>

      ${crownOrChimneys}
    </svg>
  `;
}

// --------------------------------------------------------------------------
// Sun-Motes Particle Canvas (motes.gd port)
// --------------------------------------------------------------------------

let motesRafId = null;
let motesCanvasRef = null;
let motesList = [];
let motesTime = 0;

function ensureMotesInit(w, h) {
  if (motesList.length > 0) return;
  for (let i = 0; i < 36; i++) {
    motesList.push({
      x: Math.random() * Math.max(640, w),
      y: Math.random() * Math.max(360, h),
      sp: 10 + Math.random() * 24,
      ph: Math.random() * Math.PI * 2,
      r: Math.random() > 0.3 ? 2 : 3,
      c: Math.random() > 0.45 ? "#efbf4c" : "#b9f2a6",
    });
  }
}

export function startMotes(canvas) {
  if (!canvas) return;
  stopMotes();
  motesCanvasRef = canvas;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;

  let lastTs = performance.now();
  const step = (now) => {
    if (motesCanvasRef !== canvas) return;
    const dt = Math.min(0.05, Math.max(0.001, (now - lastTs) / 1000));
    lastTs = now;
    motesTime += dt;

    const w = canvas.clientWidth || 1280;
    const h = canvas.clientHeight || 720;
    if (canvas.width !== w || canvas.height !== h) {
      canvas.width = w;
      canvas.height = h;
    }
    ensureMotesInit(w, h);

    ctx.clearRect(0, 0, w, h);
    for (const m of motesList) {
      m.y -= m.sp * dt;
      m.x += Math.sin(motesTime * 0.7 + m.ph) * 9 * dt;
      if (m.y < -6) {
        m.y = h + 4;
        m.x = Math.random() * w;
      }
      if (m.x < -6) m.x = w + 4;
      if (m.x > w + 6) m.x = -4;

      const alpha = 0.16 + 0.28 * (0.5 + Math.sin(motesTime * 2 + m.ph) * 0.5);
      ctx.globalAlpha = alpha;
      ctx.fillStyle = m.c;
      ctx.fillRect(Math.round(m.x), Math.round(m.y), m.r, m.r);
    }
    ctx.globalAlpha = 1;
    motesRafId = window.requestAnimationFrame(step);
  };

  motesRafId = window.requestAnimationFrame(step);
}

export function stopMotes() {
  if (motesRafId !== null) {
    window.cancelAnimationFrame(motesRafId);
    motesRafId = null;
  }
  if (motesCanvasRef) {
    const ctx = motesCanvasRef.getContext("2d");
    if (ctx) {
      ctx.clearRect(0, 0, motesCanvasRef.width, motesCanvasRef.height);
    }
    motesCanvasRef = null;
  }
}
