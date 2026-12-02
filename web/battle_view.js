// ==========================================================================
// battle_view.js — 2D Combat Arena, Fanned SVG Hand & Shared Card Renderer
// ==========================================================================

import { getActBackdropSvg } from "./assets/backdrops.js";
import { getIroncladSvg, getMonsterSvg } from "./assets/sprites.js";
import { getIntentSvg, getStatusSvg, getHudIcon } from "./assets/icons.js";
import { getTheme } from "./themes/theme_manager.js";
import {
  getSolarpunkLandscapeUrl,
  getAlchemistPixelSvg,
  getSolarpunkMachineSvg,
  createSolarpunkCardElement,
} from "./themes/solarpunk_theme.js";
import {
  getHd2dStageUrl,
  setHd2dAct,
  triggerHd2dCombatBurst,
} from "./themes/solarpunk_hd2d.js";
import { solarpunkAudio } from "./themes/audio.js";
import {
  showPopupAtElement,
  showSlashAtElement,
  showShieldRingAtElement,
  showPlayedCardArc,
  showTurnBanner,
  triggerScreenShake,
  triggerSpriteAnim,
  trackTimeout,
} from "./fx.js";

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function formatCardCost(cost) {
  if (cost === -1) return "X";
  if (cost === -2 || cost === -3 || cost === null || cost === undefined) return "—";
  return String(cost);
}

function fallbackSymbolForCard(card) {
  const t = (card.type || "").toUpperCase();
  if (t === "CURSE") return "☠";
  if (t === "STATUS") {
    const id = (card.enum_id || "").toUpperCase();
    if (id.includes("BURN")) return "🔥";
    if (id.includes("SLIM")) return "💧";
    if (id.includes("VOID")) return "✦";
    if (id.includes("DAZED")) return "💫";
    return "🩸";
  }
  if (t === "ATTACK") return "⚔";
  if (t === "SKILL") return "🛡";
  if (t === "POWER") return "⚡";
  return "◆";
}

function fallbackDescForCard(card) {
  const id = (card.enum_id || "").toUpperCase();
  if (id === "WOUND") return "Unplayable.";
  if (id === "DAZED") return "Unplayable. Ethereal.";
  if (id === "BURN") return "Unplayable. End of turn: take 2 dmg.";
  if (id === "SLIMED") return "Exhaust.";
  if (id === "VOID") return "Unplayable. Ethereal. Lose 1 Energy on draw.";
  if (id === "ASCENDERS_BANE") return "Unplayable. Ethereal. Cannot be removed.";
  if ((card.type || "").toUpperCase() === "CURSE") return "Curse card.";
  return `${card.rarity || ""} ${card.type || "Card"}`.trim();
}

/**
 * Shared Card DOM builder used across combat hand, FX played-card arc,
 * reward/shop screens, deck inspector modal, and run-end summary gallery.
 */
export function createCardElement(card, manifestMap, options = {}) {
  if (getTheme() === "solarpunk") {
    return createSolarpunkCardElement(card, manifestMap, options);
  }
  const { showLiveCost = false, extraClass = "" } = options;
  const enumId = (card?.enum_id || "").toUpperCase();
  const displayName = `${card?.name || enumId || "Card"}${card?.upgraded ? "+" : ""}`;
  const manifestEntry = manifestMap ? manifestMap.get(enumId) : null;

  const wrapper = document.createElement("div");
  wrapper.className = `spire-card${card?.upgraded ? " is-upgraded" : ""}${extraClass ? ` ${extraClass}` : ""}`;
  wrapper.dataset.enumId = enumId;
  wrapper.dataset.tooltipTitle = displayName;
  wrapper.dataset.tooltipBody = manifestEntry
    ? `${manifestEntry.rarity} ${manifestEntry.type} · ${manifestEntry.description}${card?.upgraded && manifestEntry.upgrade_note ? ` (Upgraded: ${manifestEntry.upgrade_note})` : ""}`
    : fallbackDescForCard(card || {});

  if (manifestEntry) {
    const img = document.createElement("img");
    img.src = `/cards/${enumId.toLowerCase()}.svg`;
    img.alt = displayName;
    img.draggable = false;
    wrapper.appendChild(img);

    if (showLiveCost && typeof card?.cost === "number") {
      const baseCostStr = card.upgraded ? manifestEntry.upgraded_cost : manifestEntry.cost;
      const baseCostNum = baseCostStr === "X" ? -1 : Number(baseCostStr);
      if (!Number.isNaN(baseCostNum) && card.cost !== baseCostNum && card.cost >= -1) {
        const badge = document.createElement("span");
        badge.className = "card-cost-override";
        badge.textContent = formatCardCost(card.cost);
        wrapper.appendChild(badge);
      }
    }
  } else {
    const typeSlug = (card?.type || "status").toLowerCase();
    const fb = document.createElement("div");
    fb.className = `fallback-card type-${typeSlug}`;
    fb.innerHTML = `
      <div class="fallback-card-top">
        <span class="fallback-cost">${escapeHtml(formatCardCost(card?.cost))}</span>
        <span class="fallback-type">${escapeHtml(card?.type || "CARD")}</span>
      </div>
      <div class="fallback-art" aria-hidden="true">${fallbackSymbolForCard(card || {})}</div>
      <div>
        <div class="fallback-name">${escapeHtml(displayName)}</div>
        <div class="fallback-desc">${escapeHtml(fallbackDescForCard(card || {}))}</div>
      </div>
    `;
    wrapper.appendChild(fb);
  }

  if (card?.upgraded) {
    const plus = document.createElement("span");
    plus.className = "card-upgrade-badge";
    plus.textContent = "+";
    plus.setAttribute("aria-hidden", "true");
    wrapper.appendChild(plus);
  }

  return wrapper;
}

function classifyIntent(intent) {
  const s = (intent || "").toUpperCase();
  if (s.includes("ATTACK")) return "intent-attack";
  if (s.includes("DEFEND")) return "intent-defend";
  if (s.includes("DEBUFF")) return "intent-debuff";
  if (s.includes("BUFF")) return "intent-buff";
  return "";
}

function formatIntentText(monster) {
  const intent = (monster.intent || "").toUpperCase();
  const dmg = Number(monster.intent_dmg || 0);
  const hits = Number(monster.intent_hits || 0);
  if (intent.includes("ATTACK") && dmg > 0) {
    return hits > 1 ? `${dmg}×${hits}` : `${dmg}`;
  }
  if (intent === "SLEEP") return "Zzz";
  if (intent === "STUNNED") return "Stun";
  if (intent === "ESCAPE") return "Flee";
  return "";
}

function renderStatusChipsHtml(powers) {
  if (!Array.isArray(powers) || powers.length === 0) return "";
  return powers
    .map((p) => {
      const cls = p.is_debuff ? "is-debuff" : "is-buff";
      const icon = getStatusSvg(p.id || p.name);
      const amt = p.amount !== undefined && p.amount !== null ? p.amount : "";
      return `
        <span class="status-chip ${cls}" data-tooltip-title="${escapeHtml(p.name || p.id)}" data-tooltip-body="${p.is_debuff ? "Debuff" : "Power"} · Amount: ${escapeHtml(amt)}">
          ${icon}
          <span>${escapeHtml(amt)}</span>
        </span>
      `;
    })
    .join("");
}

export class BattleView {
  constructor(container, { manifestMap, onInspectPile }) {
    this.container = container;
    this.manifestMap = manifestMap;
    this.onInspectPile = onInspectPile;
    this.currentAct = null;
    this.currentFloor = 1;
    this.currentTheme = null;
    this.mounted = false;
    this.enemySignature = "";
    this.lastTurnShown = -1;
    this.interactiveCallbacks = {};
    this.interactiveState = {
      interactive: false,
      busy: false,
      selectedCardIdx: null,
      selectedPotion: null,
      validTargetMap: new Map(),
      endTurnBits: null,
    };
  }

  reset() {
    this.mounted = false;
    this.currentAct = null;
    this.currentFloor = 1;
    this.currentTheme = null;
    this.enemySignature = "";
    this.lastTurnShown = -1;
    this.interactiveState.validTargetMap = new Map();
    if (this.container) {
      this.container.innerHTML = "";
    }
  }

  ensureMounted(act, floor = 1) {
    const theme = getTheme();
    if (this.mounted && this.currentAct === act && this.currentTheme === theme) {
      if (theme === "solarpunk") {
        setHd2dAct(act, false);
        if (this.currentFloor !== floor) {
          this.currentFloor = floor;
          const img = this.container.querySelector(".battle-backdrop img.sp-horizon-vista");
          if (img) {
            img.src = getSolarpunkLandscapeUrl(act, floor);
          }
        }
      }
      return;
    }
    this.currentAct = act;
    this.currentFloor = floor;
    this.currentTheme = theme;
    this.mounted = true;
    this.enemySignature = "";

    const isSolarpunk = theme === "solarpunk";
    if (isSolarpunk) {
      setHd2dAct(act, false);
    }
    const backdropHtml = isSolarpunk
      ? `<div class="sp-hd2d-stage-wrap">
           <img class="sp-horizon-vista" src="${escapeHtml(getSolarpunkLandscapeUrl(act, floor))}" alt="" aria-hidden="true" />
           <img class="sp-hd2d-stage-img" src="${escapeHtml(getHd2dStageUrl(act, false))}" alt="Solarpunk HD-2D battle arena" />
           <div class="sp-tiltshift-top"></div>
           <div class="sp-tiltshift-bottom"></div>
         </div>`
      : getActBackdropSvg(act);
    const heroSpriteHtml = isSolarpunk ? getAlchemistPixelSvg() : getIroncladSvg();
    const heroLabel = isSolarpunk ? "Alchemist" : "Ironclad";
    const energyLabel = isSolarpunk ? "SOL" : "ENERGY";

    this.container.innerHTML = `
      <div class="battle-backdrop">${backdropHtml}</div>

      <div class="battle-header-strip">
        <div class="encounter-plate">
          <span class="encounter-name" id="battle-encounter-name">Combat</span>
          <span class="encounter-turn" id="battle-turn-text">TURN 1</span>
        </div>
        <div class="target-hint-banner hidden" id="target-hint-banner">
          <span id="target-hint-text">Select a target enemy</span>
          <button type="button" class="btn-cancel-target" id="btn-cancel-target">Cancel (Esc)</button>
        </div>
      </div>

      <div class="battle-stage">
        <div class="actor-side-player">
          <div class="actor-card" id="actor-player">
            <div class="sprite-wrap player-sprite-wrap" id="sprite-player">
              ${heroSpriteHtml}
            </div>
            <div class="actor-bars">
              <div class="actor-name">${heroLabel}</div>
              <div class="actor-hp-row">
                <div class="actor-block-badge hidden" id="player-block-badge">0</div>
                <div class="actor-hp-bar" id="player-hp-bar">
                  <div class="actor-hp-fill" id="player-hp-fill" style="width: 100%"></div>
                  <span class="actor-hp-text" id="player-hp-text">80 / 80</span>
                </div>
              </div>
              <div class="actor-statuses" id="player-statuses"></div>
            </div>
          </div>
        </div>

        <div class="actor-side-enemies" id="enemies-stage"></div>
      </div>

      <div class="battle-tray">
        <div class="tray-left">
          <div class="energy-orb" id="energy-orb" title="Energy">
            <span class="energy-value" id="energy-value">3/3</span>
            <span class="energy-label">${energyLabel}</span>
          </div>
          <button type="button" class="pile-badge" id="btn-draw-pile" title="Draw Pile">
            ${getHudIcon("draw")}
            <span class="pile-count" id="draw-pile-count">0</span>
            <span class="pile-label">DRAW</span>
          </button>
        </div>

        <div class="hand-zone">
          <div class="hand-fan" id="hand-fan"></div>
        </div>

        <div class="tray-right">
          <button type="button" class="btn-end-turn hidden" id="btn-end-turn" title="End Turn (E)">
            End Turn
          </button>
          <button type="button" class="pile-badge pile-exhaust hidden" id="btn-exhaust-pile" title="Exhaust Pile">
            ${getHudIcon("exhaust")}
            <span class="pile-count" id="exhaust-pile-count">0</span>
            <span class="pile-label">EXHAUST</span>
          </button>
          <button type="button" class="pile-badge" id="btn-discard-pile" title="Discard Pile">
            ${getHudIcon("discard")}
            <span class="pile-count" id="discard-pile-count">0</span>
            <span class="pile-label">DISCARD</span>
          </button>
        </div>
      </div>

      <div class="battle-card-select-overlay hidden" id="battle-card-select" role="dialog" aria-modal="true"></div>
    `;

    const drawBtn = this.container.querySelector("#btn-draw-pile");
    const discardBtn = this.container.querySelector("#btn-discard-pile");
    const exhaustBtn = this.container.querySelector("#btn-exhaust-pile");
    if (this.onInspectPile) {
      drawBtn?.addEventListener("click", () => this.onInspectPile("draw"));
      discardBtn?.addEventListener("click", () => this.onInspectPile("discard"));
      exhaustBtn?.addEventListener("click", () => this.onInspectPile("exhaust"));
    }

    const endTurnBtn = this.container.querySelector("#btn-end-turn");
    endTurnBtn?.addEventListener("click", () => {
      if (this.interactiveState.interactive && !this.interactiveState.busy) {
        this.interactiveCallbacks.onEndTurn?.();
      }
    });

    const cancelTargetBtn = this.container.querySelector("#btn-cancel-target");
    cancelTargetBtn?.addEventListener("click", () => {
      this.interactiveCallbacks.onCancelTarget?.();
    });

    this.container.addEventListener("contextmenu", (e) => {
      if (
        this.interactiveState.interactive &&
        (this.interactiveState.selectedCardIdx !== null || this.interactiveState.selectedPotion !== null)
      ) {
        e.preventDefault();
        this.interactiveCallbacks.onCancelTarget?.();
      }
    });
  }

  renderState({
    act = 1,
    floor = 1,
    encounterName = "Combat",
    turn = 1,
    player,
    monsters = [],
    interactive = false,
    busy = false,
    selectedCardIdx = null,
    selectedPotion = null,
    cardSelect = null,
    endTurnBits = null,
    callbacks = {},
  }) {
    this.ensureMounted(act, floor);
    this.interactiveCallbacks = callbacks || {};

    // Build valid target map if a targeted card or potion is currently selected
    const validTargetMap = new Map();
    let targetLabel = "";
    if (interactive && !busy) {
      if (selectedPotion && Array.isArray(selectedPotion.valid_targets)) {
        for (const t of selectedPotion.valid_targets) {
          validTargetMap.set(Number(t.idx), t.bits);
        }
        targetLabel = `Choose target for ${selectedPotion.name || "Potion"}`;
      } else if (selectedCardIdx !== null && player && Array.isArray(player.hand)) {
        const selCard = player.hand[selectedCardIdx];
        if (selCard && Array.isArray(selCard.valid_targets)) {
          for (const t of selCard.valid_targets) {
            validTargetMap.set(Number(t.idx), t.bits);
          }
          targetLabel = `Choose target for ${selCard.name || "Card"}${selCard.upgraded ? "+" : ""}`;
        }
      }
    }

    this.interactiveState = {
      interactive: Boolean(interactive),
      busy: Boolean(busy),
      selectedCardIdx,
      selectedPotion,
      validTargetMap,
      endTurnBits,
    };

    const encEl = this.container.querySelector("#battle-encounter-name");
    const turnEl = this.container.querySelector("#battle-turn-text");
    if (encEl) encEl.textContent = encounterName || "Combat";
    if (turnEl) turnEl.textContent = `TURN ${turn || 1}`;

    const hintBanner = this.container.querySelector("#target-hint-banner");
    const hintText = this.container.querySelector("#target-hint-text");
    const isTargeting = validTargetMap.size > 0;
    if (hintBanner) hintBanner.classList.toggle("hidden", !isTargeting);
    if (hintText && isTargeting) hintText.textContent = targetLabel;

    const endTurnBtn = this.container.querySelector("#btn-end-turn");
    if (endTurnBtn) {
      endTurnBtn.classList.toggle("hidden", !interactive);
      endTurnBtn.disabled = Boolean(busy || cardSelect || endTurnBits === null || endTurnBits === undefined);
    }

    if (player) {
      this.updatePlayer(player);
      this.updateHand(player.hand || []);
    }

    this.updateEnemies(monsters);
    this.renderCardSelect(interactive ? cardSelect : null, busy);
  }

  updatePlayer(player) {
    const hp = Math.max(0, Number(player.hp ?? 0));
    const maxHp = Math.max(1, Number(player.max_hp ?? 80));
    const pct = Math.max(0, Math.min(100, (hp / maxHp) * 100));
    const block = Math.max(0, Number(player.block ?? 0));

    const hpFill = this.container.querySelector("#player-hp-fill");
    const hpText = this.container.querySelector("#player-hp-text");
    const hpBar = this.container.querySelector("#player-hp-bar");
    const blockBadge = this.container.querySelector("#player-block-badge");
    const statusWrap = this.container.querySelector("#player-statuses");
    const actorEl = this.container.querySelector("#actor-player");

    if (hpFill) hpFill.style.width = `${pct.toFixed(1)}%`;
    if (hpText) hpText.textContent = `${hp} / ${maxHp}`;
    if (hpBar) hpBar.classList.toggle("has-block", block > 0);
    if (blockBadge) {
      blockBadge.textContent = String(block);
      blockBadge.classList.toggle("hidden", block <= 0);
    }
    if (statusWrap) statusWrap.innerHTML = renderStatusChipsHtml(player.powers);
    if (actorEl) actorEl.classList.toggle("is-dead", hp <= 0);

    // Energy Orb & Pile counters
    const energy = Number(player.energy ?? 0);
    const maxEnergy = Number(player.max_energy ?? 3);
    const orb = this.container.querySelector("#energy-orb");
    const energyVal = this.container.querySelector("#energy-value");
    if (energyVal) energyVal.textContent = `${energy}/${maxEnergy}`;
    if (orb) orb.classList.toggle("energy-empty", energy <= 0);

    const drawCount = this.container.querySelector("#draw-pile-count");
    const discardCount = this.container.querySelector("#discard-pile-count");
    const exhaustCount = this.container.querySelector("#exhaust-pile-count");
    const exhaustBtn = this.container.querySelector("#btn-exhaust-pile");

    if (drawCount) drawCount.textContent = String(player.draw_count ?? 0);
    if (discardCount) discardCount.textContent = String(player.discard_count ?? 0);
    const ex = Number(player.exhaust_count ?? 0);
    if (exhaustCount) exhaustCount.textContent = String(ex);
    if (exhaustBtn) exhaustBtn.classList.toggle("hidden", ex <= 0);
  }

  updateEnemies(monsters) {
    const stage = this.container.querySelector("#enemies-stage");
    if (!stage) return;

    const list = Array.isArray(monsters) ? monsters : [];
    const sig = list.map((m) => `${m.idx}:${m.id || m.name}`).join("|");
    stage.classList.toggle("enemies-dense", list.length >= 4);

    if (sig !== this.enemySignature) {
      this.enemySignature = sig;
      stage.innerHTML = list
        .map((m) => {
          return `
            <div class="actor-card enemy-slot" data-monster-idx="${m.idx}">
              <div class="enemy-target-reticle" aria-hidden="true">⌖ TARGET</div>
              <div class="enemy-intent" data-role="intent"></div>
              <div class="sprite-wrap enemy-sprite-wrap" data-role="sprite">
                ${getTheme() === "solarpunk" ? getSolarpunkMachineSvg(m.name, m.id, m.idx) : getMonsterSvg(m.name, m.id)}
              </div>
              <div class="actor-bars">
                <div class="actor-name">${escapeHtml(m.name || m.id || "Monster")}</div>
                <div class="actor-hp-row">
                  <div class="actor-block-badge hidden" data-role="block">0</div>
                  <div class="actor-hp-bar" data-role="hp-bar">
                    <div class="actor-hp-fill" data-role="hp-fill" style="width: 100%"></div>
                    <span class="actor-hp-text" data-role="hp-text">0 / 0</span>
                  </div>
                </div>
                <div class="actor-statuses" data-role="statuses"></div>
              </div>
            </div>
          `;
        })
        .join("");

      stage.querySelectorAll(".enemy-slot").forEach((slotEl) => {
        slotEl.addEventListener("click", () => {
          const midx = Number(slotEl.dataset.monsterIdx);
          if (!this.interactiveState.interactive || this.interactiveState.busy) return;
          const bits = this.interactiveState.validTargetMap.get(midx);
          if (bits !== undefined) {
            this.interactiveCallbacks.onBattleAction?.(bits);
          }
        });
      });
    }

    const { validTargetMap } = this.interactiveState;

    for (const m of list) {
      const slot = stage.querySelector(`.enemy-slot[data-monster-idx="${m.idx}"]`);
      if (!slot) continue;

      const hp = Math.max(0, Number(m.hp ?? 0));
      const maxHp = Math.max(1, Number(m.max_hp ?? 1));
      const pct = Math.max(0, Math.min(100, (hp / maxHp) * 100));
      const block = Math.max(0, Number(m.block ?? 0));
      const alive = m.alive !== false && hp > 0;
      const isValidTarget = alive && validTargetMap.has(Number(m.idx));

      slot.classList.toggle("is-dead", !alive);
      slot.classList.toggle("is-valid-target", isValidTarget);

      const hpFill = slot.querySelector('[data-role="hp-fill"]');
      const hpText = slot.querySelector('[data-role="hp-text"]');
      const hpBar = slot.querySelector('[data-role="hp-bar"]');
      const blockBadge = slot.querySelector('[data-role="block"]');
      const statusWrap = slot.querySelector('[data-role="statuses"]');
      const intentEl = slot.querySelector('[data-role="intent"]');

      if (hpFill) hpFill.style.width = `${pct.toFixed(1)}%`;
      if (hpText) hpText.textContent = `${hp} / ${maxHp}`;
      if (hpBar) hpBar.classList.toggle("has-block", block > 0);
      if (blockBadge) {
        blockBadge.textContent = String(block);
        blockBadge.classList.toggle("hidden", block <= 0 || !alive);
      }
      if (statusWrap) statusWrap.innerHTML = alive ? renderStatusChipsHtml(m.powers) : "";

      if (intentEl) {
        if (!alive) {
          intentEl.classList.add("hidden");
        } else {
          intentEl.classList.remove("hidden");
          const intentClass = classifyIntent(m.intent);
          intentEl.className = `enemy-intent ${intentClass}`;
          const intentText = formatIntentText(m);
          const intentLabel = m.move_name ? `${m.move_name} (${m.intent})` : (m.intent || "Intent");
          intentEl.dataset.tooltipTitle = `${m.name || "Enemy"} Intent`;
          intentEl.dataset.tooltipBody = intentText ? `${intentLabel} — ${intentText} dmg` : intentLabel;
          intentEl.innerHTML = `
            <span class="intent-icon">${getIntentSvg(m.intent || "UNKNOWN")}</span>
            ${intentText ? `<span class="intent-text">${escapeHtml(intentText)}</span>` : ""}
          `;
        }
      }
    }
  }

  updateHand(hand) {
    const fan = this.container.querySelector("#hand-fan");
    if (!fan) return;
    fan.innerHTML = "";

    const cards = Array.isArray(hand) ? hand : [];
    const n = cards.length;
    if (n === 0) return;

    // Responsive card sizing & overlap based on hand size (1..10) and viewport height
    const shortVp = window.innerHeight < 760;
    const cardW = shortVp
      ? (n <= 5 ? 104 : n <= 7 ? 94 : 84)
      : (n <= 5 ? 120 : n <= 7 ? 108 : 96);
    const overlap = shortVp
      ? (n <= 4 ? 8 : n === 5 ? -8 : n <= 7 ? -20 : -30)
      : (n <= 4 ? 10 : n === 5 ? -6 : n <= 7 ? -20 : -32);
    const maxAngle = Math.min(13, n * 2.0);
    const { interactive, busy, selectedCardIdx } = this.interactiveState;

    cards.forEach((card, idx) => {
      const el = createCardElement(card, this.manifestMap, { showLiveCost: true });
      const norm = n === 1 ? 0 : (idx / (n - 1)) * 2 - 1; // -1..+1
      const rot = norm * maxAngle;
      const archY = Math.abs(norm) * Math.abs(norm) * (n <= 4 ? 4 : 9);

      el.style.setProperty("--card-w", `${cardW}px`);
      el.style.setProperty("--card-overlap", `${overlap}px`);
      el.style.setProperty("--fan-rot", `${rot.toFixed(2)}deg`);
      el.style.setProperty("--fan-y", `${archY.toFixed(1)}px`);
      el.style.zIndex = String(idx + 1);

      if (interactive) {
        const handIdx = typeof card.hand_idx === "number" ? card.hand_idx : idx;
        const canPlay = Boolean(card.playable) && !busy;
        el.dataset.handIdx = String(handIdx);
        el.classList.toggle("is-playable", canPlay);
        el.classList.toggle("is-unplayable", !canPlay);
        el.classList.toggle("is-selected-card", selectedCardIdx === handIdx);

        if (canPlay) {
          el.setAttribute("role", "button");
          el.setAttribute("tabindex", "0");
          const trigger = () => {
            if (this.interactiveState.busy) return;
            if (!card.requires_target) {
              if (card.action_bits !== undefined) {
                this.interactiveCallbacks.onBattleAction?.(card.action_bits);
              }
            } else {
              const targets = card.valid_targets || [];
              if (this.interactiveState.selectedCardIdx === handIdx) {
                if (targets.length === 1) {
                  this.interactiveCallbacks.onBattleAction?.(targets[0].bits);
                } else {
                  this.interactiveCallbacks.onCancelTarget?.();
                }
              } else {
                this.interactiveCallbacks.onSelectCard?.(handIdx);
              }
            }
          };
          el.addEventListener("click", trigger);
          el.addEventListener("keydown", (e) => {
            if (e.key === "Enter" || e.key === " ") {
              e.preventDefault();
              trigger();
            }
          });
        }
      }

      fan.appendChild(el);
    });
  }

  renderCardSelect(cardSelect, busy = false) {
    const overlay = this.container.querySelector("#battle-card-select");
    if (!overlay) return;
    if (!cardSelect) {
      overlay.classList.add("hidden");
      overlay.innerHTML = "";
      return;
    }

    overlay.classList.remove("hidden");
    overlay.innerHTML = "";

    const panel = document.createElement("div");
    panel.className = "battle-card-select-panel";

    const title = document.createElement("h3");
    title.className = "battle-cs-title";
    title.textContent = cardSelect.prompt || "Choose a Card";
    panel.appendChild(title);

    const row = document.createElement("div");
    row.className = "room-cards-row battle-cs-row";

    if (cardSelect.mode === "multi") {
      const pickedSet = new Set();
      const maxPick = cardSelect.can_pick_any ? 10 : Math.max(1, Number(cardSelect.pick_count || 1));

      const confirmBtn = document.createElement("button");
      confirmBtn.type = "button";
      confirmBtn.className = "btn-primary-fire";
      const syncConfirm = () => {
        const cnt = pickedSet.size;
        confirmBtn.textContent = `Confirm Selection (${cnt})`;
        confirmBtn.disabled = busy || (!cardSelect.can_pick_zero && cnt === 0);
      };

      for (const opt of cardSelect.options || []) {
        const wrap = document.createElement("button");
        wrap.type = "button";
        wrap.className = "room-card-option interactive-card-pick";
        wrap.disabled = busy;
        wrap.appendChild(createCardElement(opt.card, this.manifestMap, { showLiveCost: true }));
        wrap.addEventListener("click", () => {
          if (busy) return;
          if (pickedSet.has(opt.idx)) {
            pickedSet.delete(opt.idx);
            wrap.classList.remove("is-picked");
          } else if (pickedSet.size < maxPick) {
            pickedSet.add(opt.idx);
            wrap.classList.add("is-picked");
          }
          syncConfirm();
        });
        row.appendChild(wrap);
      }

      panel.appendChild(row);
      const actions = document.createElement("div");
      actions.className = "battle-cs-actions";
      syncConfirm();
      confirmBtn.addEventListener("click", () => {
        if (!busy) {
          this.interactiveCallbacks.onBattleMultiSelect?.(Array.from(pickedSet).sort((a, b) => a - b));
        }
      });
      actions.appendChild(confirmBtn);
      panel.appendChild(actions);
    } else {
      for (const opt of cardSelect.options || []) {
        const wrap = document.createElement("button");
        wrap.type = "button";
        wrap.className = "room-card-option interactive-card-pick";
        wrap.disabled = busy;
        wrap.dataset.actionBits = String(opt.bits);
        wrap.appendChild(createCardElement(opt.card, this.manifestMap, { showLiveCost: true }));
        wrap.addEventListener("click", () => {
          if (!busy) this.interactiveCallbacks.onBattleAction?.(opt.bits);
        });
        row.appendChild(wrap);
      }
      panel.appendChild(row);

      if (cardSelect.skip_bits !== null && cardSelect.skip_bits !== undefined) {
        const actions = document.createElement("div");
        actions.className = "battle-cs-actions";
        const skipBtn = document.createElement("button");
        skipBtn.type = "button";
        skipBtn.className = "btn-secondary";
        skipBtn.disabled = busy;
        skipBtn.textContent = "Skip";
        skipBtn.addEventListener("click", () => {
          if (!busy) this.interactiveCallbacks.onBattleAction?.(cardSelect.skip_bits);
        });
        actions.appendChild(skipBtn);
        panel.appendChild(actions);
      }
    }

    overlay.appendChild(panel);
  }

  getPlayerSprite() {
    return this.container.querySelector("#sprite-player");
  }

  getEnemySlot(monsterIdx) {
    return this.container.querySelector(`.enemy-slot[data-monster-idx="${monsterIdx}"]`);
  }

  getEnemySprite(monsterIdx) {
    const slot = this.getEnemySlot(monsterIdx);
    return slot ? slot.querySelector('[data-role="sprite"]') : null;
  }

  playTurnStartFx(event, speed = 1) {
    const turn = Number(event.turn || 1);
    showTurnBanner(`PLAYER TURN ${turn}`, `Energy ${event.player?.energy ?? 3}/${event.player?.max_energy ?? 3}`, false, speed);
    const orb = this.container.querySelector("#energy-orb");
    if (orb) {
      orb.classList.remove("energy-pulse");
      void orb.offsetWidth;
      orb.classList.add("energy-pulse");
    }
  }

  playCardPlayFx(event, prevMonsters = [], speed = 1) {
    const playerSprite = this.getPlayerSprite();
    const card = event.card;
    const dmgDealt = Number(event.dmg_dealt || 0);
    const blockGained = Number(event.block_gained || 0);
    const hpDelta = Number(event.hp_delta || 0);
    const targetIdx = typeof event.target_idx === "number" ? event.target_idx : -1;

    // Arc the played card SVG into center view
    if (card) {
      const fxCard = createCardElement(card, this.manifestMap, { showLiveCost: false });
      showPlayedCardArc(fxCard, speed);
    }

    // Pulse energy orb
    const orb = this.container.querySelector("#energy-orb");
    if (orb) {
      orb.classList.remove("energy-pulse");
      void orb.offsetWidth;
      orb.classList.add("energy-pulse");
    }

    // Determine which enemies took damage by diffing prevMonsters vs current event.monsters
    const prevByIdx = new Map((prevMonsters || []).map((m) => [m.idx, m]));
    const damagedSlots = [];
    for (const m of event.monsters || []) {
      const prev = prevByIdx.get(m.idx);
      if (prev) {
        const hpLost = Math.max(0, (prev.hp || 0) - (m.hp || 0));
        const blkLost = Math.max(0, (prev.block || 0) - (m.block || 0));
        const totalHit = hpLost + blkLost;
        if (totalHit > 0) {
          damagedSlots.push({ idx: m.idx, hpLost, blkLost, totalHit });
        }
      }
    }

    const isAttack = (card?.type || "").toUpperCase() === "ATTACK" || dmgDealt > 0;
    if (isAttack && playerSprite) {
      triggerSpriteAnim(playerSprite, "anim-attack-right", 440);
    } else if (blockGained > 0 && playerSprite) {
      triggerSpriteAnim(playerSprite, "anim-block", 440);
    } else if (playerSprite) {
      triggerSpriteAnim(playerSprite, "anim-buff", 460);
    }

    // Target visual feedback
    if (damagedSlots.length > 0) {
      for (const hit of damagedSlots) {
        const enemySprite = this.getEnemySprite(hit.idx);
        const slot = this.getEnemySlot(hit.idx);
        if (slot) {
          slot.classList.add("is-targeted");
          trackTimeout(() => slot.classList.remove("is-targeted"), 460);
        }
        if (enemySprite) {
          triggerSpriteAnim(enemySprite, "anim-hit", 400);
          showSlashAtElement(enemySprite, "#ff7847", speed);
          if (hit.hpLost > 0) {
            showPopupAtElement(enemySprite, `-${hit.hpLost}`, "damage", -10, speed);
          } else if (hit.blkLost > 0) {
            showPopupAtElement(enemySprite, `BLOCKED (${hit.blkLost})`, "block", -10, speed);
          }
        }
      }
      if (dmgDealt >= 12) {
        triggerScreenShake();
      }
    } else if (targetIdx >= 0) {
      const enemySprite = this.getEnemySprite(targetIdx);
      if (enemySprite && dmgDealt > 0) {
        triggerSpriteAnim(enemySprite, "anim-hit", 400);
        showSlashAtElement(enemySprite, "#ff7847", speed);
        showPopupAtElement(enemySprite, `-${dmgDealt}`, "damage", -10, speed);
      } else if (enemySprite && card) {
        showPopupAtElement(enemySprite, card.name || "Effect", "debuff", -12, speed);
      }
    }

    if (blockGained > 0 && playerSprite) {
      showShieldRingAtElement(playerSprite, speed);
      showPopupAtElement(playerSprite, `+${blockGained} Block`, "block", -14, speed);
    }

    if (hpDelta > 0 && playerSprite) {
      showPopupAtElement(playerSprite, `+${hpDelta} HP`, "heal", 16, speed);
    } else if (hpDelta < 0 && playerSprite) {
      triggerSpriteAnim(playerSprite, "anim-hit", 380);
      showPopupAtElement(playerSprite, `${hpDelta} HP`, "damage", 16, speed);
    }

    const killedEnemy = (event.monsters || []).some(
      (m) => (prevByIdx.get(m.idx)?.hp || 0) > 0 && (m.hp || 0) <= 0,
    );
    const burstEl =
      damagedSlots.length > 0
        ? this.getEnemySprite(damagedSlots[0].idx)
        : targetIdx >= 0
          ? this.getEnemySprite(targetIdx)
          : playerSprite;
    if (killedEnemy) {
      solarpunkAudio.playSfx("death");
      if (getTheme() === "solarpunk") triggerHd2dCombatBurst("death", { el: burstEl });
    } else if (dmgDealt >= 12) {
      solarpunkAudio.playSfx("heavy");
      if (getTheme() === "solarpunk") triggerHd2dCombatBurst("heavy", { el: burstEl });
    } else if (dmgDealt > 0 || isAttack) {
      solarpunkAudio.playSfx("hit");
      if (getTheme() === "solarpunk") triggerHd2dCombatBurst("attack", { el: burstEl });
    } else if (blockGained > 0) {
      solarpunkAudio.playSfx("block");
      if (getTheme() === "solarpunk") triggerHd2dCombatBurst("block", { el: playerSprite });
    } else if (hpDelta > 0) {
      solarpunkAudio.playSfx("play");
      if (getTheme() === "solarpunk") triggerHd2dCombatBurst("heal", { el: playerSprite });
    } else {
      solarpunkAudio.playSfx("play");
      if (getTheme() === "solarpunk") triggerHd2dCombatBurst("buff", { el: playerSprite });
    }
  }

  playPotionUseFx(event, prevMonsters = [], speed = 1) {
    const playerSprite = this.getPlayerSprite();
    const dmgDealt = Number(event.dmg_dealt || 0);
    const blockGained = Number(event.block_gained || 0);
    const hpDelta = Number(event.hp_delta || 0);

    if (playerSprite) {
      showPopupAtElement(playerSprite, `🧪 ${event.potion_name || "Potion"}`, "buff", -42, speed);
    }

    const prevByIdx = new Map((prevMonsters || []).map((m) => [m.idx, m]));
    const damagedSlots = [];
    for (const m of event.monsters || []) {
      const prev = prevByIdx.get(m.idx);
      if (prev) {
        const hpLost = Math.max(0, (prev.hp || 0) - (m.hp || 0));
        const blkLost = Math.max(0, (prev.block || 0) - (m.block || 0));
        const totalHit = hpLost + blkLost;
        if (totalHit > 0) {
          damagedSlots.push({ idx: m.idx, hpLost, blkLost });
        }
      }
    }

    if (damagedSlots.length > 0) {
      for (const hit of damagedSlots) {
        const enemySprite = this.getEnemySprite(hit.idx);
        const slot = this.getEnemySlot(hit.idx);
        if (slot) {
          slot.classList.add("is-targeted");
          trackTimeout(() => slot.classList.remove("is-targeted"), 460);
        }
        if (enemySprite) {
          triggerSpriteAnim(enemySprite, "anim-hit", 400);
          showSlashAtElement(enemySprite, "#ff9933", speed);
          if (hit.hpLost > 0) {
            showPopupAtElement(enemySprite, `-${hit.hpLost}`, "damage", -6, speed);
          } else if (hit.blkLost > 0) {
            showPopupAtElement(enemySprite, `BLOCKED (${hit.blkLost})`, "block", -6, speed);
          }
        }
      }
      if (dmgDealt >= 12) triggerScreenShake();
    } else if (dmgDealt > 0) {
      const targetIdx = typeof event.target_idx === "number" ? event.target_idx : -1;
      const targetSprite = targetIdx >= 0 ? this.getEnemySprite(targetIdx) : null;
      if (targetSprite) {
        triggerSpriteAnim(targetSprite, "anim-hit", 400);
        showSlashAtElement(targetSprite, "#ff9933", speed);
        showPopupAtElement(targetSprite, `-${dmgDealt}`, "damage", -6, speed);
      }
      if (dmgDealt >= 12) triggerScreenShake();
    }

    if (blockGained > 0 && playerSprite) {
      showShieldRingAtElement(playerSprite, speed);
      showPopupAtElement(playerSprite, `+${blockGained} Block`, "block", 4, speed);
    }
    if (hpDelta > 0 && playerSprite) {
      showPopupAtElement(playerSprite, `+${hpDelta} HP`, "heal", 18, speed);
    }
    solarpunkAudio.playSfx("charge");
    if (getTheme() === "solarpunk") {
      const potionEl =
        dmgDealt > 0
          ? (typeof event.target_idx === "number" ? this.getEnemySprite(event.target_idx) : null) ||
            (damagedSlots.length > 0 ? this.getEnemySprite(damagedSlots[0].idx) : null) ||
            playerSprite
          : playerSprite;
      triggerHd2dCombatBurst(dmgDealt > 0 ? "attack" : blockGained > 0 ? "block" : "heal", { el: potionEl });
    }
  }

  playMonsterTurnFx(event, isFirstEnemyInTurn = false, speed = 1) {
    if (isFirstEnemyInTurn) {
      showTurnBanner("ENEMY TURN", event.monster_name || "", true, speed);
    }

    const enemySprite = this.getEnemySprite(event.monster_idx);
    const playerSprite = this.getPlayerSprite();
    const dmg = Number(event.dmg_to_player || 0);
    const blocked = Number(event.blocked_dmg || 0);
    const intent = (event.intent || "").toUpperCase();

    if (dmg > 0 || blocked > 0 || intent.includes("ATTACK")) {
      if (enemySprite) {
        triggerSpriteAnim(enemySprite, "anim-attack-left", 440);
      }
      if (playerSprite) {
        showSlashAtElement(playerSprite, "#e64635", speed);
        if (dmg > 0) {
          triggerSpriteAnim(playerSprite, "anim-hit", 400);
          showPopupAtElement(playerSprite, `-${dmg}`, "damage", -12, speed);
          if (dmg >= 10) triggerScreenShake();
        }
        if (blocked > 0) {
          showShieldRingAtElement(playerSprite, speed);
          showPopupAtElement(playerSprite, `Blocked ${blocked}`, "block", dmg > 0 ? 22 : -10, speed);
        }
      }
    } else if (enemySprite) {
      const label = event.move_name || intent || "Action";
      if (intent.includes("DEFEND")) {
        triggerSpriteAnim(enemySprite, "anim-block", 440);
        showShieldRingAtElement(enemySprite, speed);
        showPopupAtElement(enemySprite, label, "block", -14, speed);
      } else if (intent.includes("DEBUFF")) {
        triggerSpriteAnim(enemySprite, "anim-buff", 440);
        if (playerSprite) {
          showPopupAtElement(playerSprite, label, "debuff", -16, speed);
        }
      } else {
        triggerSpriteAnim(enemySprite, "anim-buff", 440);
        showPopupAtElement(enemySprite, label, "buff", -14, speed);
      }
    }

    if (dmg > 0) {
      solarpunkAudio.playSfx("hurt");
      if (getTheme() === "solarpunk") {
        triggerHd2dCombatBurst(dmg >= 10 ? "heavy" : "enemy_attack", { el: playerSprite });
      }
    } else if (blocked > 0 || intent.includes("DEFEND")) {
      solarpunkAudio.playSfx("block");
      if (getTheme() === "solarpunk") {
        triggerHd2dCombatBurst("block", { el: blocked > 0 ? playerSprite : enemySprite });
      }
    } else if (intent.includes("DEBUFF")) {
      solarpunkAudio.playSfx("deny");
      if (getTheme() === "solarpunk") {
        triggerHd2dCombatBurst("debuff", { el: playerSprite });
      }
    } else {
      solarpunkAudio.playSfx("charge");
      if (getTheme() === "solarpunk") {
        triggerHd2dCombatBurst("buff", { el: enemySprite });
      }
    }
  }
}
