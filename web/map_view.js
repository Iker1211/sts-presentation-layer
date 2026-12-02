// ==========================================================================
// map_view.js — 2D Illustrated Slay the Spire DAG Map Renderer
// Renders Act 1–4 Spire maps from trace.maps with visited trail & Ironclad token
// ==========================================================================

import { getMapNodeSvg } from "./assets/icons.js";
import { getTheme } from "./themes/theme_manager.js";
import { getHd2dStageUrl } from "./themes/solarpunk_hd2d.js";

const ACT_NAMES = {
  1: "ACT I — EXORDIUM",
  2: "ACT II — THE CITY",
  3: "ACT III — THE BEYOND",
  4: "ACT IV — THE ENDING",
};

const SOLARPUNK_ACT_NAMES = {
  1: "ACT I — BRASS CITADEL",
  2: "ACT II — CINDER CALDERA",
  3: "ACT III — AETHER ZENITH",
  4: "ACT IV — SOLAR HEART",
};

const ROOM_LABELS = {
  MONSTER: "Enemy",
  ELITE: "Elite",
  REST: "Rest Site",
  SHOP: "Merchant",
  EVENT: "Unknown Event",
  TREASURE: "Treasure",
  BOSS: "Act Boss",
};

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function stripOuterSvg(svgStr) {
  if (!svgStr) return "";
  const match = svgStr.match(/<svg[^>]*>([\s\S]*?)<\/svg>/i);
  if (!match) return svgStr;
  const vbMatch = svgStr.match(/viewBox="([^"]+)"/i);
  const viewBox = vbMatch ? vbMatch[1] : "0 0 40 40";
  return { inner: match[1], viewBox };
}

function deterministicJitter(x, y, act) {
  const seed = (x * 73 + y * 137 + act * 31) % 97;
  const dx = ((seed % 11) - 5) * 2.1;
  const dy = (((seed * 3) % 9) - 4) * 1.1;
  return { dx, dy };
}

export function renderSpireMap(container, {
  mapData,
  act = 1,
  visitedCoords = [],
  currentCoord = null,
  prevCoord = null,
  showLegend = true,
  isPeek = false,
  selectableNodes = [],
  onSelectNode = null,
}) {
  if (!container) return;

  if (!mapData || !Array.isArray(mapData.nodes) || mapData.nodes.length === 0) {
    container.innerHTML = `
      <div class="map-banner">
        <h2 class="map-banner-title">${ACT_NAMES[act] || `ACT ${act}`}</h2>
        <span class="map-banner-sub">Awaiting Spire map data...</span>
      </div>
    `;
    return;
  }

  const rawNodes = mapData.nodes;
  const rawEdges = Array.isArray(mapData.edges) ? mapData.edges : [];

  // Determine whether a BOSS node is already present (e.g., Act 4) or implicit above maxY
  const hasBossNode = rawNodes.some((n) => n.room === "BOSS");
  let maxY = 0;
  for (const n of rawNodes) {
    if (n.y > maxY) maxY = n.y;
  }

  const bossY = hasBossNode
    ? rawNodes.find((n) => n.room === "BOSS").y
    : maxY + 1;

  const nodes = rawNodes.slice();
  const edges = rawEdges.slice();

  if (!hasBossNode) {
    nodes.push({ x: 3, y: bossY, room: "BOSS", has_emerald_key: false });
    for (const n of rawNodes) {
      if (n.y === maxY) {
        edges.push([n.x, n.y, 3, bossY]);
      }
    }
  }

  // Coordinate mapping inside SVG 780 x 650
  const svgW = 780;
  const svgH = 650;
  const padLeft = 112;
  const padRight = 68;
  const padTop = 64;
  const padBottom = 42;
  const cols = 7; // x = 0..6
  const rows = Math.max(bossY, 1);

  const posMap = new Map();
  function nodeKey(x, y) {
    return `${x},${y}`;
  }

  function computePos(x, y, isBoss = false) {
    const tY = rows > 0 ? y / rows : 0;
    const baseY = svgH - padBottom - tY * (svgH - padTop - padBottom);
    if (isBoss) {
      return { cx: padLeft + (svgW - padLeft - padRight) * 0.5, cy: padTop - 4 };
    }
    const baseX = padLeft + (x / (cols - 1)) * (svgW - padLeft - padRight);
    const { dx, dy } = deterministicJitter(x, y, act);
    return { cx: baseX + dx, cy: baseY + dy };
  }

  for (const n of nodes) {
    const pos = computePos(n.x, n.y, n.room === "BOSS");
    posMap.set(nodeKey(n.x, n.y), { ...n, ...pos });
  }

  // Build visited node & edge sets
  const visitedSet = new Set();
  const visitedEdgeSet = new Set();
  for (let i = 0; i < visitedCoords.length; i++) {
    const c = visitedCoords[i];
    visitedSet.add(nodeKey(c.x, c.y));
    if (i > 0) {
      const p = visitedCoords[i - 1];
      visitedEdgeSet.add(`${p.x},${p.y}->${c.x},${c.y}`);
    }
  }

  const activeEdgeKey =
    prevCoord && currentCoord
      ? `${prevCoord.x},${prevCoord.y}->${currentCoord.x},${currentCoord.y}`
      : null;

  const currentKey = currentCoord ? nodeKey(currentCoord.x, currentCoord.y) : null;

  // Render SVG layers
  const floorLabelLines = [];
  const floorOffset = act === 1 ? 1 : act === 2 ? 18 : act === 3 ? 35 : 52;
  for (let y = 0; y <= bossY; y++) {
    const tY = rows > 0 ? y / rows : 0;
    const labelY = y === bossY ? padTop - 4 : svgH - padBottom - tY * (svgH - padTop - padBottom);
    const isCurRow = currentCoord && currentCoord.y === y;
    const text = y === bossY ? "BOSS" : `F${floorOffset + y}`;
    floorLabelLines.push(
      `<line x1="72" y1="${labelY.toFixed(1)}" x2="${svgW - 36}" y2="${labelY.toFixed(1)}" stroke="rgba(214,173,118,0.06)" stroke-width="1"/>`,
      `<text x="24" y="${(labelY + 4).toFixed(1)}" class="map-floor-label${isCurRow ? " current" : ""}">${text}</text>`
    );
  }

  const edgeLines = [];
  for (const [x1, y1, x2, y2] of edges) {
    const a = posMap.get(nodeKey(x1, y1));
    const b = posMap.get(nodeKey(x2, y2));
    if (!a || !b) continue;
    const eKey = `${x1},${y1}->${x2},${y2}`;
    const isActive = eKey === activeEdgeKey;
    const isVisited = visitedEdgeSet.has(eKey);
    const midX = (a.cx + b.cx) * 0.5;
    const midY = (a.cy + b.cy) * 0.5;
    const ctrlX = midX + (a.cx - b.cx) * 0.08;
    const cls = isActive ? "map-edge active-step" : isVisited ? "map-edge visited" : "map-edge";
    edgeLines.push(
      `<path class="${cls}" d="M ${a.cx.toFixed(1)} ${a.cy.toFixed(1)} Q ${ctrlX.toFixed(1)} ${midY.toFixed(1)} ${b.cx.toFixed(1)} ${b.cy.toFixed(1)}"/>`
    );
  }

  const selectableMap = new Map();
  for (const sn of selectableNodes || []) {
    selectableMap.set(nodeKey(sn.x, sn.y), sn);
  }
  const hasSelectable = selectableMap.size > 0 && typeof onSelectNode === "function" && !isPeek;

  const nodeEls = [];
  for (const n of posMap.values()) {
    const k = nodeKey(n.x, n.y);
    const isBoss = n.room === "BOSS";
    const isCurrent = k === currentKey;
    const isVisited = visitedSet.has(k);
    const selectableInfo = hasSelectable ? selectableMap.get(k) : null;
    const isSelectable = Boolean(selectableInfo);
    const r = isBoss ? 27 : 15;
    const iconSize = isBoss ? 36 : 21;
    const parsed = stripOuterSvg(getMapNodeSvg(n.room));

    const classes = ["map-node-group"];
    if (isBoss) classes.push("boss");
    if (isVisited) classes.push("visited");
    if (isCurrent) classes.push("current");
    if (isSelectable) classes.push("selectable");

    const emeraldRing = n.has_emerald_key
      ? `<circle cx="${n.cx.toFixed(1)}" cy="${n.cy.toFixed(1)}" r="${r + 5}" fill="none" stroke="#47e083" stroke-width="2" stroke-dasharray="4 3" opacity="0.9"/>`
      : "";

    const pulseRing = isCurrent
      ? `<circle class="map-node-pulse" cx="${n.cx.toFixed(1)}" cy="${n.cy.toFixed(1)}" r="${r + 4}"/>`
      : isSelectable
        ? `<circle class="map-node-selectable-pulse" cx="${n.cx.toFixed(1)}" cy="${n.cy.toFixed(1)}" r="${r + 5}"/>`
        : "";

    const title = `${ROOM_LABELS[n.room] || n.room}${n.has_emerald_key ? " (Burning Elite)" : ""}${isBoss && mapData.boss_name ? `: ${mapData.boss_name}` : ""}`;
    const bodyText = isSelectable
      ? `Click to enter · Floor ${floorOffset + n.y} · Col ${n.x + 1}`
      : `Floor ${floorOffset + n.y} · Col ${n.x + 1}`;
    const selectAttrs = isSelectable
      ? ` data-select-key="${escapeHtml(k)}" role="button" tabindex="0"`
      : "";

    nodeEls.push(`
      <g class="${classes.join(" ")}"${selectAttrs} data-tooltip-title="${escapeHtml(title)}" data-tooltip-body="${escapeHtml(bodyText)}">
        ${emeraldRing}
        ${pulseRing}
        <circle class="map-node-ring" cx="${n.cx.toFixed(1)}" cy="${n.cy.toFixed(1)}" r="${r}"/>
        <svg x="${(n.cx - iconSize / 2).toFixed(1)}" y="${(n.cy - iconSize / 2).toFixed(1)}" width="${iconSize}" height="${iconSize}" viewBox="${parsed.viewBox || "0 0 40 40"}">
          ${parsed.inner || ""}
        </svg>
      </g>
    `);
  }

  const isSolarpunk = getTheme() === "solarpunk";
  const actNames = isSolarpunk ? SOLARPUNK_ACT_NAMES : ACT_NAMES;

  // Animated hero token positioned at prevCoord (then transitions to currentCoord)
  let tokenMarkup = "";
  const curPos = currentKey ? posMap.get(currentKey) : null;
  const prevPos = prevCoord ? posMap.get(nodeKey(prevCoord.x, prevCoord.y)) : null;
  const startPos = prevPos || curPos;

  if (curPos) {
    tokenMarkup = isSolarpunk
      ? `
      <g id="map-ironclad-token" class="map-ironclad-token" style="transform: translate(${startPos.cx.toFixed(1)}px, ${startPos.cy.toFixed(1)}px)">
        <circle cx="0" cy="0" r="14" fill="#122730" stroke="#efbf4c" stroke-width="2.4"/>
        <circle cx="0" cy="0" r="9" fill="#1b3f45" stroke="#b9f2a6" stroke-width="1.2"/>
        <path d="M0 -8 L2.4 -2.4 L8 0 L2.4 2.4 L0 8 L-2.4 2.4 L-8 0 L-2.4 -2.4 Z" fill="#efbf4c" stroke="#070b10" stroke-width="1"/>
        <circle cx="0" cy="0" r="2.2" fill="#f6e7c6"/>
      </g>
    `
      : `
      <g id="map-ironclad-token" class="map-ironclad-token" style="transform: translate(${startPos.cx.toFixed(1)}px, ${startPos.cy.toFixed(1)}px)">
        <circle cx="0" cy="0" r="14" fill="#7d1715" stroke="#ffe082" stroke-width="2.4"/>
        <path d="M-8 -5 L-11 -13 L-4 -9 L0 -12 L4 -9 L11 -13 L8 -5 Z" fill="#f5c96e" stroke="#2d100c" stroke-width="1"/>
        <circle cx="-4" cy="-1" r="1.8" fill="#ffe484"/>
        <circle cx="4" cy="-1" r="1.8" fill="#ffe484"/>
        <path d="M-5 5 Q0 9 5 5" fill="none" stroke="#ff9d5c" stroke-width="1.8" stroke-linecap="round"/>
      </g>
    `;
  }

  const legendHtml = showLegend
    ? `
      <div class="map-legend">
        <span class="map-legend-item">${getMapNodeSvg("MONSTER")} Enemy</span>
        <span class="map-legend-item">${getMapNodeSvg("ELITE")} Elite</span>
        <span class="map-legend-item">${getMapNodeSvg("REST")} Rest</span>
        <span class="map-legend-item">${getMapNodeSvg("SHOP")} Shop</span>
        <span class="map-legend-item">${getMapNodeSvg("EVENT")} Event</span>
        <span class="map-legend-item">${getMapNodeSvg("TREASURE")} Chest</span>
        <span class="map-legend-item">${getMapNodeSvg("BOSS")} Boss</span>
      </div>
    `
    : "";

  const bannerRightText = hasSelectable
    ? "Choose a glowing node to ascend"
    : currentCoord
      ? `Climbing to Floor ${floorOffset + currentCoord.y} (${escapeHtml(ROOM_LABELS[currentCoord.room] || currentCoord.room)})`
      : "Spire Overview";

  const headerHtml = isPeek
    ? ""
    : `
      <div class="map-banner">
        <div>
          <h2 class="map-banner-title">${actNames[act] || `ACT ${act}`}</h2>
          <div class="map-banner-sub">Act Boss: <strong>${escapeHtml(mapData.boss_name || mapData.boss || "Unknown")}</strong></div>
        </div>
        <div class="map-banner-sub${hasSelectable ? " map-choose-prompt" : ""}">${bannerRightText}</div>
      </div>
    `;

  const mapBackdropHtml = isSolarpunk
    ? `<img class="sp-map-bg-img" src="${escapeHtml(getHd2dStageUrl(act, false))}" alt="Solarpunk HD-2D act map backdrop" />`
    : "";

  container.innerHTML = `
    ${headerHtml}
    <div class="map-scroll-frame">
      <div class="map-parchment">
        ${mapBackdropHtml}
        <svg class="map-svg" viewBox="0 0 ${svgW} ${svgH}" preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <radialGradient id="mapVignette_${act}_${isPeek ? 1 : 0}" cx="50%" cy="50%" r="70%">
              <stop offset="0%" stop-color="#3a2c24" stop-opacity="0.22"/>
              <stop offset="100%" stop-color="#0b0808" stop-opacity="0.65"/>
            </radialGradient>
          </defs>
          <rect x="0" y="0" width="${svgW}" height="${svgH}" fill="url(#mapVignette_${act}_${isPeek ? 1 : 0})"/>
          <g class="map-grid-lines">${floorLabelLines.join("")}</g>
          <g class="map-edges">${edgeLines.join("")}</g>
          <g class="map-nodes">${nodeEls.join("")}</g>
          ${tokenMarkup}
        </svg>
        ${legendHtml}
      </div>
    </div>
  `;

  if (hasSelectable) {
    const clickableEls = container.querySelectorAll(".map-node-group.selectable[data-select-key]");
    clickableEls.forEach((el) => {
      const key = el.getAttribute("data-select-key");
      const info = selectableMap.get(key);
      if (!info) return;
      el.addEventListener("click", () => onSelectNode(info));
      el.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          onSelectNode(info);
        }
      });
    });
  }

  // Animate Ironclad token smoothly from prevPos -> curPos on next animation frame
  if (curPos && prevPos && (prevPos.cx !== curPos.cx || prevPos.cy !== curPos.cy)) {
    const token = container.querySelector("#map-ironclad-token");
    if (token) {
      requestAnimationFrame(() => {
        requestAnimationFrame(() => {
          token.style.transform = `translate(${curPos.cx.toFixed(1)}px, ${curPos.cy.toFixed(1)}px)`;
        });
      });
    }
  }
}
