// ==========================================================================
// room_interactive.js — Interactive Out-of-Combat Room Renderer (Play Mode)
// Renders Neow, Events, Match & Keep, Campfire, Treasure, Rewards,
// Boss Relics, Merchant's Shop, and Card Select screens with click actions.
// ==========================================================================

import { getActBackdropSvg } from "./assets/backdrops.js";
import { getMapNodeSvg, getRelicSvg, getPotionSvg } from "./assets/icons.js";
import { createCardElement } from "./battle_view.js";
import { getTheme } from "./themes/theme_manager.js";
import { getSolarpunkLandscapeUrl } from "./themes/solarpunk_theme.js";
import { getHd2dStageUrl, setHd2dAct } from "./themes/solarpunk_hd2d.js";

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

const KIND_ROOM_ICON = {
  EVENT_SCREEN: "EVENT",
  REST_ROOM: "REST",
  TREASURE_ROOM: "TREASURE",
  REWARDS: "MONSTER",
  BOSS_RELIC_REWARDS: "BOSS",
  SHOP_ROOM: "SHOP",
  CARD_SELECT: "EVENT",
};

const REST_ICON = {
  REST: "🔥",
  SMITH: "⚒",
  RECALL: "🔑",
  LIFT: "💪",
  TOKE: "💨",
  DIG: "⛏",
  SKIP: "➜",
};

export function renderInteractiveRoom(
  container,
  { roomUi, state, manifestMap, busy = false, onGameAction, onMatchKeep },
) {
  if (!container || !roomUi) return;

  const act = state?.act || 1;
  const floor = state?.floor ?? 0;
  const kind = roomUi.kind || "EVENT_SCREEN";
  const isSolarpunk = getTheme() === "solarpunk";
  if (isSolarpunk) {
    setHd2dAct(act, false);
  }

  const backdropHtml = isSolarpunk
    ? `<div class="sp-hd2d-stage-wrap">
         <img class="sp-horizon-vista" src="${escapeHtml(getSolarpunkLandscapeUrl(act, floor))}" alt="" aria-hidden="true" />
         <img class="sp-hd2d-stage-img" src="${escapeHtml(getHd2dStageUrl(act, false))}" alt="Solarpunk HD-2D sanctuary" />
         <div class="sp-tiltshift-top"></div>
         <div class="sp-tiltshift-bottom"></div>
       </div>`
    : getActBackdropSvg(act);

  const emblemSvg = getMapNodeSvg(KIND_ROOM_ICON[kind] || "EVENT");
  const kicker = `${kind.replace(/_/g, " ")} · ACT ${act} FLOOR ${floor}`;
  const title = roomUi.title || kind.replace(/_/g, " ");

  const chamber = document.createElement("div");
  const slug =
    kind === "EVENT_SCREEN" && roomUi.is_neow
      ? "neow"
      : kind.toLowerCase().replace(/_screen|_room|_rewards/g, "");
  chamber.className = `room-chamber room-type-${slug} is-interactive-room`;

  chamber.innerHTML = `
    <div class="room-header">
      <div class="room-emblem">${emblemSvg}</div>
      <div>
        <div class="room-kicker">${escapeHtml(kicker)}</div>
        <h2 class="room-title">${escapeHtml(title)}</h2>
      </div>
      <div class="room-player-badge">YOUR CHOICE</div>
    </div>
  `;

  // ------------------------------------------------------------------
  // 1. EVENT_SCREEN (Neow, Standard Events, Match & Keep)
  // ------------------------------------------------------------------
  if (kind === "EVENT_SCREEN") {
    if (roomUi.is_match_keep) {
      const info = document.createElement("div");
      info.className = "play-room-prompt";
      info.textContent = `Pick 2 cards to flip and match (${roomUi.attempts_remaining ?? 0} attempts remaining)`;
      chamber.appendChild(info);

      const selected = [];
      const grid = document.createElement("div");
      grid.className = "match-keep-grid";

      for (const cell of roomUi.grid || []) {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = `match-keep-cell state-${cell.state}`;
        btn.disabled = busy || cell.state === "matched";

        if (cell.state === "matched") {
          btn.innerHTML = `<span class="mk-label">MATCHED</span>`;
        } else if (cell.state === "revealed" && cell.card) {
          btn.appendChild(createCardElement(cell.card, manifestMap));
        } else {
          btn.innerHTML = `<span class="mk-back">?</span><span class="mk-idx">#${cell.idx + 1}</span>`;
        }

        if (cell.state !== "matched") {
          btn.addEventListener("click", () => {
            if (busy) return;
            const pos = selected.indexOf(cell.idx);
            if (pos >= 0) {
              selected.splice(pos, 1);
              btn.classList.remove("is-selected");
              return;
            }
            selected.push(cell.idx);
            btn.classList.add("is-selected");
            if (selected.length === 2) {
              onMatchKeep(selected[0], selected[1]);
            }
          });
        }
        grid.appendChild(btn);
      }
      chamber.appendChild(grid);
    } else {
      const list = document.createElement("div");
      list.className = "room-choices-list interactive-choices";
      for (const opt of roomUi.options || []) {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "room-choice-item interactive-choice-btn";
        btn.disabled = busy || opt.valid === false;
        btn.dataset.actionBits = String(opt.bits);
        btn.innerHTML = `
          <span class="choice-text">${escapeHtml(opt.label)}</span>
          <span class="choice-arrow" aria-hidden="true">→</span>
        `;
        btn.addEventListener("click", () => {
          if (!busy) onGameAction(opt.bits);
        });
        list.appendChild(btn);
      }
      chamber.appendChild(list);
    }
  }

  // ------------------------------------------------------------------
  // 2. REST_ROOM (Campfire)
  // ------------------------------------------------------------------
  else if (kind === "REST_ROOM") {
    const cf = document.createElement("div");
    cf.className = "campfire-visual";
    cf.innerHTML = `<div class="campfire-flame">${getMapNodeSvg("REST")}</div>`;
    chamber.appendChild(cf);

    const grid = document.createElement("div");
    grid.className = "rest-options-grid";
    for (const opt of roomUi.options || []) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `rest-option-btn rest-id-${(opt.id || "").toLowerCase()}`;
      btn.disabled = busy;
      btn.dataset.actionBits = String(opt.bits);
      btn.innerHTML = `
        <span class="rest-opt-icon">${REST_ICON[opt.id] || "✦"}</span>
        <span class="rest-opt-label">${escapeHtml(opt.label)}</span>
        <span class="rest-opt-desc">${escapeHtml(opt.desc || "")}</span>
      `;
      btn.addEventListener("click", () => {
        if (!busy) onGameAction(opt.bits);
      });
      grid.appendChild(btn);
    }
    chamber.appendChild(grid);
  }

  // ------------------------------------------------------------------
  // 3. TREASURE_ROOM
  // ------------------------------------------------------------------
  else if (kind === "TREASURE_ROOM") {
    const list = document.createElement("div");
    list.className = "room-choices-list interactive-choices";
    for (const opt of roomUi.options || []) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "room-choice-item interactive-choice-btn";
      btn.disabled = busy;
      btn.dataset.actionBits = String(opt.bits);
      btn.innerHTML = `
        <div>
          <div class="choice-text">${escapeHtml(opt.label)}</div>
          ${opt.desc ? `<div class="choice-sub">${escapeHtml(opt.desc)}</div>` : ""}
        </div>
        <span class="choice-arrow" aria-hidden="true">→</span>
      `;
      btn.addEventListener("click", () => {
        if (!busy) onGameAction(opt.bits);
      });
      list.appendChild(btn);
    }
    chamber.appendChild(list);
  }

  // ------------------------------------------------------------------
  // 4. REWARDS (Gold, Relics, Potions, Keys, Card Picks, Proceed)
  // ------------------------------------------------------------------
  else if (kind === "REWARDS") {
    const lootBar = document.createElement("div");
    lootBar.className = "rewards-loot-row";

    for (const g of roomUi.gold_rewards || []) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "reward-pill-btn reward-gold";
      btn.disabled = busy;
      btn.dataset.actionBits = String(g.bits);
      btn.innerHTML = `<span class="reward-pill-icon">🪙</span><span>+${g.amount} Gold</span>`;
      btn.addEventListener("click", () => !busy && onGameAction(g.bits));
      lootBar.appendChild(btn);
    }

    for (const r of roomUi.relic_rewards || []) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "reward-pill-btn reward-relic";
      btn.disabled = busy;
      btn.dataset.actionBits = String(r.bits);
      btn.innerHTML = `
        ${getRelicSvg(r.id, r.name)}
        <span>${escapeHtml(r.name || r.id)}${r.loses_sapphire_key ? " (forfeits Sapphire Key)" : ""}</span>
      `;
      btn.addEventListener("click", () => !busy && onGameAction(r.bits));
      lootBar.appendChild(btn);
    }

    for (const p of roomUi.potion_rewards || []) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `reward-pill-btn reward-potion${p.belt_full ? " is-warn" : ""}`;
      btn.disabled = busy || p.belt_full;
      btn.dataset.actionBits = String(p.bits);
      btn.title = p.belt_full ? "Potion belt is full — discard a potion from the top HUD first" : `Take ${p.name}`;
      btn.innerHTML = `
        ${getPotionSvg(p.id, p.name)}
        <span>${escapeHtml(p.name || p.id)}${p.belt_full ? " (Belt Full)" : ""}</span>
      `;
      btn.addEventListener("click", () => !busy && !p.belt_full && onGameAction(p.bits));
      lootBar.appendChild(btn);
    }

    if (roomUi.emerald_key_bits !== null && roomUi.emerald_key_bits !== undefined) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "reward-pill-btn reward-key";
      btn.disabled = busy;
      btn.innerHTML = `<span>🔑</span><span>Take Emerald Key</span>`;
      btn.addEventListener("click", () => !busy && onGameAction(roomUi.emerald_key_bits));
      lootBar.appendChild(btn);
    }

    if (roomUi.sapphire_key_bits !== null && roomUi.sapphire_key_bits !== undefined) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "reward-pill-btn reward-key";
      btn.disabled = busy;
      btn.innerHTML = `<span>🔑</span><span>Take Sapphire Key (forfeits Relic)</span>`;
      btn.addEventListener("click", () => !busy && onGameAction(roomUi.sapphire_key_bits));
      lootBar.appendChild(btn);
    }

    if (lootBar.children.length > 0) {
      chamber.appendChild(lootBar);
    }

    // Card reward pickers
    for (const cr of roomUi.card_rewards || []) {
      const block = document.createElement("div");
      block.className = "reward-card-block";

      const hdr = document.createElement("div");
      hdr.className = "reward-card-block-hdr";
      hdr.innerHTML = `<span>Choose a Card to Add to Your Deck</span>`;

      const skipBtn = document.createElement("button");
      skipBtn.type = "button";
      skipBtn.className = "btn-ghost btn-sm";
      skipBtn.disabled = busy;
      skipBtn.textContent = cr.singing_bowl ? "Singing Bowl (+2 Max HP)" : "Skip Card";
      skipBtn.addEventListener("click", () => !busy && onGameAction(cr.skip_bits));
      hdr.appendChild(skipBtn);
      block.appendChild(hdr);

      const row = document.createElement("div");
      row.className = "room-cards-row";
      for (const opt of cr.cards || []) {
        const wrap = document.createElement("button");
        wrap.type = "button";
        wrap.className = "room-card-option interactive-card-pick";
        wrap.disabled = busy;
        wrap.dataset.actionBits = String(opt.bits);
        wrap.appendChild(createCardElement(opt.card, manifestMap));
        wrap.addEventListener("click", () => !busy && onGameAction(opt.bits));
        row.appendChild(wrap);
      }
      block.appendChild(row);
      chamber.appendChild(block);
    }

    const footer = document.createElement("div");
    footer.className = "room-footer-actions";
    const proceedBtn = document.createElement("button");
    proceedBtn.type = "button";
    proceedBtn.id = "btn-room-proceed";
    proceedBtn.className = roomUi.has_remaining ? "btn-secondary" : "btn-primary-fire";
    proceedBtn.disabled = busy;
    proceedBtn.textContent = roomUi.has_remaining ? "Skip Remaining & Proceed →" : "Proceed to Map →";
    proceedBtn.addEventListener("click", () => !busy && onGameAction(roomUi.proceed_bits));
    footer.appendChild(proceedBtn);
    chamber.appendChild(footer);
  }

  // ------------------------------------------------------------------
  // 5. BOSS_RELIC_REWARDS
  // ------------------------------------------------------------------
  else if (kind === "BOSS_RELIC_REWARDS") {
    const prompt = document.createElement("div");
    prompt.className = "play-room-prompt";
    prompt.textContent = "Choose a Boss Relic to empower your climb:";
    chamber.appendChild(prompt);

    const row = document.createElement("div");
    row.className = "room-relics-row";
    for (const r of roomUi.relics || []) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "room-relic-card interactive-relic-pick";
      btn.disabled = busy;
      btn.dataset.actionBits = String(r.bits);
      btn.innerHTML = `
        ${getRelicSvg(r.id, r.name)}
        <div class="room-relic-name">${escapeHtml(r.name || r.id)}</div>
      `;
      btn.addEventListener("click", () => !busy && onGameAction(r.bits));
      row.appendChild(btn);
    }
    chamber.appendChild(row);

    const footer = document.createElement("div");
    footer.className = "room-footer-actions";
    const skipBtn = document.createElement("button");
    skipBtn.type = "button";
    skipBtn.className = "btn-ghost";
    skipBtn.disabled = busy;
    skipBtn.textContent = "Skip Boss Relic →";
    skipBtn.addEventListener("click", () => !busy && onGameAction(roomUi.skip_bits));
    footer.appendChild(skipBtn);
    chamber.appendChild(footer);
  }

  // ------------------------------------------------------------------
  // 6. SHOP_ROOM
  // ------------------------------------------------------------------
  else if (kind === "SHOP_ROOM") {
    const goldBanner = document.createElement("div");
    goldBanner.className = "play-room-prompt shop-gold-banner";
    goldBanner.innerHTML = `<span>Click any affordable item to purchase</span><strong style="color: var(--gold-bright);">🪙 ${state?.gold ?? 0} Gold</strong>`;
    chamber.appendChild(goldBanner);

    // Cards shelf
    const cardsRow = document.createElement("div");
    cardsRow.className = "room-cards-row shop-cards-row";
    for (const item of roomUi.cards || []) {
      if (item.sold) continue;
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `room-card-option interactive-card-pick${item.affordable ? "" : " is-unaffordable"}`;
      btn.disabled = busy || !item.affordable;
      btn.dataset.actionBits = String(item.bits);
      btn.appendChild(createCardElement(item.card, manifestMap));
      const priceEl = document.createElement("span");
      priceEl.className = `meta-chip shop-price${item.affordable ? "" : " too-expensive"}`;
      priceEl.textContent = `${item.price}g`;
      btn.appendChild(priceEl);
      btn.addEventListener("click", () => !busy && item.affordable && onGameAction(item.bits));
      cardsRow.appendChild(btn);
    }
    if (cardsRow.children.length > 0) chamber.appendChild(cardsRow);

    // Relics, Potions, Card Remove row
    const goodsRow = document.createElement("div");
    goodsRow.className = "room-relics-row shop-goods-row";

    for (const r of roomUi.relics || []) {
      if (r.sold) continue;
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `room-relic-card interactive-relic-pick${r.affordable ? "" : " is-unaffordable"}`;
      btn.disabled = busy || !r.affordable;
      btn.dataset.actionBits = String(r.bits);
      btn.innerHTML = `
        ${getRelicSvg(r.id, r.name)}
        <div class="room-relic-name">${escapeHtml(r.name || r.id)}</div>
        <span class="meta-chip shop-price${r.affordable ? "" : " too-expensive"}">${r.price}g</span>
      `;
      btn.addEventListener("click", () => !busy && r.affordable && onGameAction(r.bits));
      goodsRow.appendChild(btn);
    }

    for (const p of roomUi.potions || []) {
      if (p.sold) continue;
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `room-relic-card interactive-relic-pick${p.affordable ? "" : " is-unaffordable"}`;
      btn.disabled = busy || !p.affordable;
      btn.dataset.actionBits = String(p.bits);
      btn.title = p.belt_full ? "Potion belt full" : `Buy ${p.name}`;
      btn.innerHTML = `
        ${getPotionSvg(p.id, p.name)}
        <div class="room-relic-name">${escapeHtml(p.name || p.id)}</div>
        <span class="meta-chip shop-price${p.affordable ? "" : " too-expensive"}">${p.price}g${p.belt_full ? " (Full)" : ""}</span>
      `;
      btn.addEventListener("click", () => !busy && p.affordable && onGameAction(p.bits));
      goodsRow.appendChild(btn);
    }

    if (roomUi.remove && roomUi.remove.available) {
      const rem = roomUi.remove;
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `room-relic-card interactive-relic-pick shop-remove-card${rem.affordable ? "" : " is-unaffordable"}`;
      btn.disabled = busy || !rem.affordable;
      btn.dataset.actionBits = String(rem.bits);
      btn.innerHTML = `
        <div style="font-size: 28px; line-height: 1;">🔥</div>
        <div class="room-relic-name">Card Removal</div>
        <span class="meta-chip shop-price${rem.affordable ? "" : " too-expensive"}">${rem.price}g</span>
      `;
      btn.addEventListener("click", () => !busy && rem.affordable && onGameAction(rem.bits));
      goodsRow.appendChild(btn);
    }

    if (goodsRow.children.length > 0) chamber.appendChild(goodsRow);

    const footer = document.createElement("div");
    footer.className = "room-footer-actions";
    const leaveBtn = document.createElement("button");
    leaveBtn.type = "button";
    leaveBtn.id = "btn-room-proceed";
    leaveBtn.className = "btn-primary-fire";
    leaveBtn.disabled = busy;
    leaveBtn.textContent = "Leave Shop →";
    leaveBtn.addEventListener("click", () => !busy && onGameAction(roomUi.leave_bits));
    footer.appendChild(leaveBtn);
    chamber.appendChild(footer);
  }

  // ------------------------------------------------------------------
  // 7. CARD_SELECT (Out of Combat: Smith, Remove, Transform, Obtain, etc.)
  // ------------------------------------------------------------------
  else if (kind === "CARD_SELECT") {
    const prompt = document.createElement("div");
    prompt.className = "play-room-prompt";
    const prog =
      (roomUi.to_select_count || 1) > 1
        ? ` (${roomUi.selected_count || 0} / ${roomUi.to_select_count} selected)`
        : "";
    prompt.textContent = `${roomUi.title || "Choose a card"}${prog}`;
    chamber.appendChild(prompt);

    const grid = document.createElement("div");
    grid.className = "room-cards-row card-select-grid";
    for (const item of roomUi.cards || []) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "room-card-option interactive-card-pick";
      btn.disabled = busy;
      btn.dataset.actionBits = String(item.bits);
      btn.appendChild(createCardElement(item.card, manifestMap));
      btn.addEventListener("click", () => !busy && onGameAction(item.bits));
      grid.appendChild(btn);
    }
    chamber.appendChild(grid);
  }

  container.innerHTML = `<div class="room-backdrop">${backdropHtml}</div>`;
  container.appendChild(chamber);
}
