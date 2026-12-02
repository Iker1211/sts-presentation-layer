// ==========================================================================
// app.js — Slay the Spire 2D Simulation Viewer Orchestrator & Playback Engine
// ==========================================================================

import { getActBackdropSvg } from "./assets/backdrops.js";
import { getIroncladSvg } from "./assets/sprites.js";
import {
  getMapNodeSvg,
  getRelicSvg,
  getPotionSvg,
  getHudIcon,
} from "./assets/icons.js";
import { renderSpireMap } from "./map_view.js";
import { BattleView, createCardElement } from "./battle_view.js";
import { clearFx } from "./fx.js";
import { GameClient } from "./game_client.js";
import { renderInteractiveRoom } from "./room_interactive.js";
import {
  initTheme,
  getTheme,
  getThemeMeta,
  setTheme,
  onThemeChange,
} from "./themes/theme_manager.js";
import {
  getAlchemistPixelSvg,
  getSolarpunkLandscapeUrl,
} from "./themes/solarpunk_theme.js";
import {
  getHd2dStageUrl,
  setHd2dAct,
  startHd2dAtmosphere,
  stopHd2dAtmosphere,
  bindHd2dParallax,
  unbindHd2dParallax,
} from "./themes/solarpunk_hd2d.js";
import { solarpunkAudio } from "./themes/audio.js";

const ACT_ROMAN = { 1: "I", 2: "II", 3: "III", 4: "IV" };
const ACT_TITLES = {
  1: "EXORDIUM",
  2: "THE CITY",
  3: "THE BEYOND",
  4: "THE ENDING",
};
const SOLARPUNK_ACT_TITLES = {
  1: "BRASS CITADEL",
  2: "CINDER CALDERA",
  3: "AETHER ZENITH",
  4: "SOLAR HEART",
};

const BASE_EVENT_DELAY_MS = {
  run_start: 900,
  act_start: 1150,
  map_move: 1150,
  neow: 1350,
  event: 1350,
  campfire: 1350,
  shop: 1300,
  treasure: 1250,
  card_reward: 1400,
  boss_relic: 1450,
  battle_start: 1050,
  turn_start: 950,
  card_play: 1050,
  potion_use: 950,
  monster_turn: 950,
  battle_end: 1100,
  run_end: 0,
};

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function formatEventCaption(ev) {
  switch (ev.type) {
    case "run_start":
      return `Ascension begins — Ironclad enters the Spire (${ev.hp}/${ev.max_hp} HP, ${ev.gold}g)`;
    case "act_start":
      return `Act ${ev.act} (${ACT_TITLES[ev.act] || ""}) — Boss: ${ev.boss_name || ev.boss}`;
    case "map_move":
      return `Floor ${ev.floor} · Moving to ${ev.room} node (col ${(ev.x ?? 0) + 1})`;
    case "neow":
      return `Neow's Blessing: ${ev.choice_text || ev.picked_item || "Blessing received"}`;
    case "event":
      return `Event (${ev.title || ev.event_id || "Unknown"}): ${ev.choice_text || ev.picked_item || ""}`;
    case "campfire":
      return `Rest Site: ${ev.choice_text || ev.action || "Rested"}`;
    case "shop":
      return `Shop: ${ev.choice_text || ev.picked_item || "Visited merchant"}`;
    case "treasure":
      return `Treasure: ${ev.choice_text || ev.picked_item || "Opened chest"}`;
    case "card_reward":
      return `Rewards: ${ev.choice_text || (ev.skipped ? "Skipped card" : ev.picked_item || "Collected")}`;
    case "boss_relic":
      return `Boss Chest: ${ev.choice_text || ev.picked_item || "Relic chosen"}`;
    case "battle_start":
      return `Floor ${ev.floor} · Battle begins vs ${ev.encounter_name || ev.encounter}`;
    case "turn_start":
      return `Turn ${ev.turn} · Drew ${(ev.player?.hand || []).length} cards (${ev.player?.energy ?? 3} Energy)`;
    case "card_play": {
      const cname = `${ev.card?.name || ev.card?.enum_id || "Card"}${ev.card?.upgraded ? "+" : ""}`;
      const details = [];
      if (ev.dmg_dealt > 0) details.push(`${ev.dmg_dealt} dmg`);
      if (ev.block_gained > 0) details.push(`+${ev.block_gained} Block`);
      if (ev.hp_delta > 0) details.push(`+${ev.hp_delta} HP`);
      if (ev.hp_delta < 0) details.push(`${ev.hp_delta} HP`);
      return `Turn ${ev.turn} · Plays ${cname}${details.length ? ` (${details.join(", ")})` : ""}`;
    }
    case "potion_use":
      return `Turn ${ev.turn} · Uses ${ev.potion_name || ev.potion_id}`;
    case "monster_turn": {
      const mname = ev.monster_name || ev.monster_id || "Enemy";
      const move = ev.move_name ? ` (${ev.move_name})` : "";
      if (ev.dmg_to_player > 0 && ev.blocked_dmg > 0) {
        return `Enemy Turn · ${mname}${move} deals ${ev.dmg_to_player} HP (${ev.blocked_dmg} blocked)`;
      }
      if (ev.dmg_to_player > 0) {
        return `Enemy Turn · ${mname}${move} hits Ironclad for ${ev.dmg_to_player} dmg`;
      }
      if (ev.blocked_dmg > 0) {
        return `Enemy Turn · ${mname}${move} blocked (${ev.blocked_dmg} absorbed)`;
      }
      return `Enemy Turn · ${mname} uses ${ev.move_name || ev.intent || "action"}`;
    }
    case "battle_end":
      return `Battle ${ev.outcome || "Ended"} vs ${ev.encounter_name || ev.encounter} in ${ev.turns || 1} turns (${ev.hp}/${ev.max_hp} HP)`;
    case "run_end":
      return `Run Complete — ${ev.outcome} on Act ${ev.final_act} Floor ${ev.final_floor}`;
    default:
      return ev.type || "Event";
  }
}

class SpireViewerApp {
  constructor() {
    this.client = new GameClient();
    this.manifestMap = new Map();
    this.mode = "watch"; // "watch" | "play"

    // Watch (Emulation) state
    this.trace = null;
    this.derivedStates = [];
    this.currentIdx = -1;
    this.isPlaying = false;
    this.speed = 1;
    this.playTimer = null;
    this.runGeneration = 0;
    this.fetchAbort = null;
    this.lastRunConfig = { seed: "", ascension: 0, agent: "simple", sims: 200 };

    // Interactive Play state
    this.playSessionId = null;
    this.playState = null;
    this.playBusy = false;
    this.playSelectedCardIdx = null;
    this.playSelectedPotion = null;
    this.playLogEvents = [];
    this.activePileKind = "deck";

    // DOM refs
    this.els = {
      hudCrestSigil: document.getElementById("hud-crest-sigil"),
      hudCrestName: document.getElementById("hud-crest-name"),
      themePills: Array.from(document.querySelectorAll(".theme-pill")),
      btnToggleAudio: document.getElementById("btn-toggle-audio"),
      audioIcon: document.getElementById("audio-icon"),
      audioLabel: document.getElementById("audio-label"),
      motesCanvas: document.getElementById("motes-canvas"),

      hudIconHeart: document.getElementById("hud-icon-heart"),
      hudIconGold: document.getElementById("hud-icon-gold"),
      hudHpFill: document.getElementById("hud-hp-fill"),
      hudHpText: document.getElementById("hud-hp-text"),
      hudGoldText: document.getElementById("hud-gold-text"),
      hudPotions: document.getElementById("hud-potions"),
      hudActText: document.getElementById("hud-act-text"),
      hudFloorText: document.getElementById("hud-floor-text"),
      hudRoomPill: document.getElementById("hud-room-pill"),
      hudSeedChip: document.getElementById("hud-seed-chip"),
      hudAgentChip: document.getElementById("hud-agent-chip"),
      hudDeckCount: document.getElementById("hud-deck-count"),
      relicList: document.getElementById("relic-list"),

      viewMap: document.getElementById("view-map"),
      viewBattle: document.getElementById("view-battle"),
      viewRoom: document.getElementById("view-room"),

      launchOverlay: document.getElementById("launch-overlay"),
      launchThemeBg: document.getElementById("launch-theme-bg"),
      launchEmblem: document.getElementById("launch-emblem"),
      launchKicker: document.getElementById("launch-kicker"),
      launchTitle: document.getElementById("launch-title"),
      launchSubtitle: document.getElementById("launch-subtitle"),
      launchForm: document.getElementById("launch-form"),
      launchError: document.getElementById("launch-error"),
      inputSeed: document.getElementById("input-seed"),
      inputAscension: document.getElementById("input-ascension"),
      inputAgent: document.getElementById("input-agent"),
      inputTheme: document.getElementById("input-theme"),
      inputSims: document.getElementById("input-sims"),
      fieldSims: document.getElementById("field-sims"),
      btnRandomSeed: document.getElementById("btn-random-seed"),
      btnPlayRun: document.getElementById("btn-play-run"),
      btnPlayLabel: document.getElementById("btn-play-label"),
      btnStartRun: document.getElementById("btn-start-run"),
      btnStartLabel: document.getElementById("btn-start-label"),
      btnCancelLaunch: document.getElementById("btn-cancel-launch"),

      runEndOverlay: document.getElementById("run-end-overlay"),
      runEndBanner: document.getElementById("run-end-banner"),
      runEndKicker: document.getElementById("run-end-kicker"),
      runEndTitle: document.getElementById("run-end-title"),
      runEndSubtitle: document.getElementById("run-end-subtitle"),
      runEndStats: document.getElementById("run-end-stats"),
      runEndRelics: document.getElementById("run-end-relics"),
      runEndDeckCount: document.getElementById("run-end-deck-count"),
      runEndDeckGrid: document.getElementById("run-end-deck-grid"),
      endInputSeed: document.getElementById("end-input-seed"),
      endInputAscension: document.getElementById("end-input-ascension"),
      endInputAgent: document.getElementById("end-input-agent"),
      btnEndPlayRun: document.getElementById("btn-end-play-run"),
      btnEndNewRun: document.getElementById("btn-end-new-run"),
      btnEndReplay: document.getElementById("btn-end-replay"),
      btnEndInspect: document.getElementById("btn-end-inspect"),

      btnViewMap: document.getElementById("btn-view-map"),
      btnViewDeck: document.getElementById("btn-view-deck"),
      btnToggleLog: document.getElementById("btn-toggle-log"),
      btnOpenLaunch: document.getElementById("btn-open-launch"),

      logDrawer: document.getElementById("log-drawer"),
      btnCloseLog: document.getElementById("btn-close-log"),
      logList: document.getElementById("log-list"),

      pbWatchControls: document.getElementById("pb-watch-controls"),
      playStatusBar: document.getElementById("play-status-bar"),
      playStatusText: document.getElementById("play-status-text"),

      btnPbRestart: document.getElementById("btn-pb-restart"),
      btnPbPrev: document.getElementById("btn-pb-prev"),
      btnPbPlay: document.getElementById("btn-pb-play"),
      btnPbNext: document.getElementById("btn-pb-next"),
      pbCaption: document.getElementById("pb-caption"),
      pbCounter: document.getElementById("pb-counter"),
      pbScrubber: document.getElementById("pb-scrubber"),
      speedPills: Array.from(document.querySelectorAll(".speed-pill")),

      deckModal: document.getElementById("deck-modal"),
      deckModalTitle: document.getElementById("deck-modal-title"),
      deckModalGrid: document.getElementById("deck-modal-grid"),
      btnCloseDeck: document.getElementById("btn-close-deck"),

      mapPeekOverlay: document.getElementById("map-peek-overlay"),
      mapPeekTitle: document.getElementById("map-peek-title"),
      mapPeekBody: document.getElementById("map-peek-body"),
      btnCloseMapPeek: document.getElementById("btn-close-map-peek"),

      tooltip: document.getElementById("tooltip"),
    };

    this.battleView = new BattleView(this.els.viewBattle, {
      manifestMap: this.manifestMap,
      onInspectPile: (kind) => this.openDeckModal(kind || "deck"),
    });
  }

  async init() {
    initTheme();
    this.mountStaticIcons();
    this.bindEvents();
    this.bindTooltips();
    this.applyThemeUi(getTheme());
    onThemeChange((theme) => this.handleThemeChanged(theme));
    await this.loadManifest();
    this.handleQueryParams();
  }

  mountStaticIcons() {
    if (this.els.hudIconHeart) this.els.hudIconHeart.innerHTML = getHudIcon("heart");
    if (this.els.hudIconGold) this.els.hudIconGold.innerHTML = getHudIcon("gold");
    if (this.els.launchEmblem) {
      this.els.launchEmblem.innerHTML =
        getTheme() === "solarpunk" ? getAlchemistPixelSvg() : getIroncladSvg();
    }
  }

  syncAudioButton() {
    if (!this.els.btnToggleAudio) return;
    const on = solarpunkAudio.isEnabled();
    if (this.els.audioIcon) this.els.audioIcon.textContent = on ? "🔊" : "🔇";
    if (this.els.audioLabel) this.els.audioLabel.textContent = on ? "Sound On" : "Muted";
    this.els.btnToggleAudio.setAttribute("aria-pressed", String(on));
  }

  applyThemeUi(theme) {
    const meta = getThemeMeta(theme);
    const isSolarpunk = meta.id === "solarpunk";

    document.title = isSolarpunk
      ? "Solarpunk Alquemy — 2D Simulation Viewer"
      : "Slay the Spire — 2D Simulation Viewer";

    if (this.els.hudCrestSigil) this.els.hudCrestSigil.textContent = isSolarpunk ? "☀" : "⚔";
    if (this.els.hudCrestName) this.els.hudCrestName.textContent = meta.heroName;

    for (const pill of this.els.themePills) {
      pill.classList.toggle("active", pill.dataset.themeChoice === meta.id);
    }
    if (this.els.inputTheme) {
      this.els.inputTheme.value = meta.id;
    }

    if (this.els.btnToggleAudio) {
      this.els.btnToggleAudio.classList.toggle("hidden", !isSolarpunk);
    }

    if (this.els.launchEmblem) {
      this.els.launchEmblem.innerHTML = isSolarpunk ? getAlchemistPixelSvg() : getIroncladSvg();
    }
    if (this.els.launchThemeBg) {
      this.els.launchThemeBg.innerHTML = isSolarpunk
        ? `<div class="sp-hd2d-stage-wrap">
             <img class="sp-horizon-vista" src="${escapeHtml(getSolarpunkLandscapeUrl(1, 0, true))}" alt="" aria-hidden="true" />
             <img class="sp-hd2d-stage-img sp-launch-bg-img" src="${escapeHtml(getHd2dStageUrl(1, true))}" alt="Sunken Sunclock Cathedral HD-2D" />
             <div class="sp-tiltshift-top"></div>
             <div class="sp-tiltshift-bottom"></div>
           </div>`
        : "";
    }
    if (this.els.launchKicker) this.els.launchKicker.textContent = meta.kicker;
    if (this.els.launchTitle) this.els.launchTitle.textContent = meta.title;
    if (this.els.launchSubtitle) this.els.launchSubtitle.textContent = meta.subtitle;
    if (this.els.btnStartLabel && !this.els.btnStartRun?.disabled) {
      this.els.btnStartLabel.textContent = isSolarpunk ? "Ignite Aether" : "Begin Ascension";
    }
    if (this.els.btnPlayLabel && !this.els.btnPlayRun?.disabled) {
      this.els.btnPlayLabel.textContent = isSolarpunk ? "☀ Play Alchemist" : "⚔ Play Run";
    }
    const hasActiveRun = this.mode === "play" ? Boolean(this.playState) : Boolean(this.trace);
    if (!hasActiveRun && this.els.pbCaption) {
      this.els.pbCaption.textContent = isSolarpunk
        ? "Ready — Play Alchemist or click Ignite Aether to watch AI"
        : "Ready — Play a Run or click Begin Ascension to watch AI";
    }
    if (!hasActiveRun && this.els.hudActText) {
      this.els.hudActText.textContent = isSolarpunk
        ? "ACT I · BRASS CITADEL"
        : "ACT I · EXORDIUM";
    }

    if (this.els.motesCanvas) {
      this.els.motesCanvas.classList.toggle("hidden", !isSolarpunk);
      const stageHost = document.getElementById("stage-container");
      if (isSolarpunk) {
        const isLaunchVisible = this.els.launchOverlay && !this.els.launchOverlay.classList.contains("hidden");
        const activeAct =
          this.mode === "play"
            ? (this.playState?.state?.act || 1)
            : (this.trace && this.currentIdx >= 0 ? (this.derivedStates[this.currentIdx]?.act || 1) : 1);
        setHd2dAct(activeAct, Boolean(isLaunchVisible || !hasActiveRun));
        startHd2dAtmosphere(this.els.motesCanvas);
        bindHd2dParallax(stageHost);
      } else {
        stopHd2dAtmosphere();
        unbindHd2dParallax();
      }
    }

    solarpunkAudio.setThemeActive(isSolarpunk);
    this.syncAudioButton();
  }

  handleThemeChanged(theme) {
    this.applyThemeUi(theme);

    if (this.mode === "play" && this.playState) {
      this.battleView.reset();
      const wasRunEndHidden = this.els.runEndOverlay.classList.contains("hidden");
      this.renderPlaySnapshot(this.playState);
      if (!wasRunEndHidden && this.playState.screen === "RUN_END") {
        this.renderPlayRunEndOverlay(this.playState);
      }
      if (!this.els.deckModal.classList.contains("hidden")) {
        this.openDeckModal(this.activePileKind || "deck");
      }
      if (!this.els.mapPeekOverlay.classList.contains("hidden")) {
        this.openMapPeek();
      }
      return;
    }

    if (!this.trace || this.currentIdx < 0) return;

    this.battleView.reset();
    const ev = this.trace.events[this.currentIdx];
    const wasRunEndHidden = this.els.runEndOverlay.classList.contains("hidden");

    if (ev?.type === "run_end" && this.currentIdx > 0) {
      const savedIdx = this.currentIdx;
      this.jumpToEvent(savedIdx - 1, false);
      this.currentIdx = savedIdx;
      const endSt = this.derivedStates[savedIdx];
      this.renderHud(endSt);
      this.els.pbScrubber.value = String(savedIdx);
      this.els.pbCounter.textContent = `${savedIdx + 1} / ${this.trace.events.length}`;
      this.els.pbCaption.textContent = endSt.caption;
      this.updateLogHighlight(savedIdx);
      if (!wasRunEndHidden) {
        this.renderRunEndOverlay(ev, endSt);
      }
    } else {
      this.jumpToEvent(this.currentIdx, false);
    }

    if (!this.els.deckModal.classList.contains("hidden")) {
      this.openDeckModal("deck");
    }
    if (!this.els.mapPeekOverlay.classList.contains("hidden")) {
      this.openMapPeek();
    }
  }

  async loadManifest() {
    try {
      const data = await this.client.fetchManifest();
      const cards = Array.isArray(data.cards) ? data.cards : [];
      for (const c of cards) {
        if (c.enum_id) {
          this.manifestMap.set(String(c.enum_id).toUpperCase(), c);
        }
      }
    } catch (err) {
      console.warn("Could not load /api/manifest; card fallbacks will be used:", err);
    }
  }

  handleQueryParams() {
    const params = new URLSearchParams(window.location.search);
    const seed = params.get("seed") || "";
    const asc = params.get("ascension");
    const agent = params.get("agent");
    const sims = params.get("sims");
    const speed = params.get("speed");
    const autostart = params.get("autostart");
    const mode = params.get("mode");

    if (seed) this.els.inputSeed.value = seed;
    if (asc !== null && !Number.isNaN(Number(asc))) {
      this.els.inputAscension.value = String(Math.max(0, Math.min(20, Number(asc))));
    }
    if (agent === "simple" || agent === "mcts") {
      this.els.inputAgent.value = agent;
      this.els.fieldSims.classList.toggle("hidden", agent !== "mcts");
    }
    if (sims && !Number.isNaN(Number(sims))) {
      this.els.inputSims.value = String(Number(sims));
    }
    if (speed && [0.5, 1, 2, 4, 8].includes(Number(speed))) {
      this.setSpeed(Number(speed));
    }

    if (autostart === "1" || autostart === "true") {
      if (mode === "play") {
        this.startPlayRun({
          seed: this.els.inputSeed.value.trim(),
          ascension: Number(this.els.inputAscension.value) || 0,
        });
      } else {
        this.startNewSimulation({
          seed: this.els.inputSeed.value.trim(),
          ascension: Number(this.els.inputAscension.value) || 0,
          agent: this.els.inputAgent.value || "simple",
          sims: Number(this.els.inputSims.value) || 200,
        });
      }
    }
  }

  setMode(mode) {
    this.mode = mode === "play" ? "play" : "watch";
    const isPlay = this.mode === "play";
    if (this.els.pbWatchControls) {
      this.els.pbWatchControls.classList.toggle("hidden", isPlay);
    }
    if (this.els.playStatusBar) {
      this.els.playStatusBar.classList.toggle("hidden", !isPlay);
    }
    document.body.classList.toggle("mode-play", isPlay);
    document.body.classList.toggle("mode-watch", !isPlay);
  }

  bindEvents() {
    for (const pill of this.els.themePills) {
      pill.addEventListener("click", () => {
        const chosen = pill.dataset.themeChoice;
        if (chosen) setTheme(chosen);
      });
    }

    if (this.els.inputTheme) {
      this.els.inputTheme.addEventListener("change", () => {
        setTheme(this.els.inputTheme.value);
      });
    }

    if (this.els.btnToggleAudio) {
      this.els.btnToggleAudio.addEventListener("click", () => {
        solarpunkAudio.toggle();
        this.syncAudioButton();
      });
    }

    this.els.inputAgent.addEventListener("change", () => {
      const isMcts = this.els.inputAgent.value === "mcts";
      this.els.fieldSims.classList.toggle("hidden", !isMcts);
    });

    this.els.btnRandomSeed.addEventListener("click", () => {
      const rnd = Math.floor(Math.random() * 900000000000) + 100000000000;
      this.els.inputSeed.value = String(rnd);
    });

    if (this.els.btnPlayRun) {
      this.els.btnPlayRun.addEventListener("click", () => {
        this.startPlayRun({
          seed: this.els.inputSeed.value.trim(),
          ascension: Number(this.els.inputAscension.value) || 0,
        });
      });
    }

    this.els.launchForm.addEventListener("submit", (e) => {
      e.preventDefault();
      this.startNewSimulation({
        seed: this.els.inputSeed.value.trim(),
        ascension: Number(this.els.inputAscension.value) || 0,
        agent: this.els.inputAgent.value || "simple",
        sims: Number(this.els.inputSims.value) || 200,
      });
    });

    this.els.btnCancelLaunch.addEventListener("click", () => {
      this.els.launchOverlay.classList.add("hidden");
      if (getTheme() === "solarpunk") {
        const act =
          this.mode === "play"
            ? (this.playState?.state?.act || 1)
            : (this.trace && this.currentIdx >= 0 ? (this.derivedStates[this.currentIdx]?.act || 1) : 1);
        setHd2dAct(act, false);
      }
    });

    this.els.btnOpenLaunch.addEventListener("click", () => {
      this.pause();
      this.els.runEndOverlay.classList.add("hidden");
      const canResume = this.mode === "play" ? Boolean(this.playState) : Boolean(this.trace);
      this.els.btnCancelLaunch.classList.toggle("hidden", !canResume);
      this.els.launchOverlay.classList.remove("hidden");
      if (getTheme() === "solarpunk") {
        setHd2dAct(1, true);
      }
    });

    if (this.els.btnEndPlayRun) {
      this.els.btnEndPlayRun.addEventListener("click", () => {
        this.startPlayRun({
          seed: this.els.endInputSeed.value.trim(),
          ascension: Number(this.els.endInputAscension.value) || 0,
        });
      });
    }

    this.els.btnEndNewRun.addEventListener("click", () => {
      this.startNewSimulation({
        seed: this.els.endInputSeed.value.trim(),
        ascension: Number(this.els.endInputAscension.value) || 0,
        agent: this.els.endInputAgent.value || "simple",
        sims: this.lastRunConfig.sims || 200,
      });
    });

    this.els.btnEndReplay.addEventListener("click", () => {
      if (this.mode === "play" && this.playState) {
        // Watch AI play the exact seed the user just finished!
        this.startNewSimulation({
          seed: String(this.playState.meta?.seed ?? ""),
          ascension: Number(this.playState.meta?.ascension ?? 0),
          agent: this.els.endInputAgent.value || "simple",
          sims: this.lastRunConfig.sims || 200,
        });
        return;
      }
      if (!this.trace) return;
      this.els.runEndOverlay.classList.add("hidden");
      this.jumpToEvent(0, false);
      this.play();
    });

    this.els.btnEndInspect.addEventListener("click", () => {
      this.els.runEndOverlay.classList.add("hidden");
    });

    // HUD buttons
    this.els.btnViewDeck.addEventListener("click", () => this.openDeckModal("deck"));
    this.els.btnCloseDeck.addEventListener("click", () => this.closeDeckModal());
    this.els.deckModal.addEventListener("click", (e) => {
      if (e.target === this.els.deckModal) this.closeDeckModal();
    });

    this.els.btnViewMap.addEventListener("click", () => this.openMapPeek());
    this.els.btnCloseMapPeek.addEventListener("click", () => this.closeMapPeek());
    this.els.mapPeekOverlay.addEventListener("click", (e) => {
      if (e.target === this.els.mapPeekOverlay) this.closeMapPeek();
    });

    this.els.btnToggleLog.addEventListener("click", () => {
      const collapsed = this.els.logDrawer.classList.toggle("collapsed");
      if (!collapsed && this.mode === "watch" && this.currentIdx >= 0) {
        requestAnimationFrame(() => this.scrollActiveLogIntoView(true));
      }
    });
    this.els.btnCloseLog.addEventListener("click", () => {
      this.els.logDrawer.classList.add("collapsed");
    });

    // Playback controls
    this.els.btnPbPlay.addEventListener("click", () => {
      if (this.isPlaying) {
        this.pause();
      } else {
        if (this.trace && this.currentIdx >= this.trace.events.length - 1) {
          this.els.runEndOverlay.classList.add("hidden");
          this.jumpToEvent(0, false);
        }
        this.play();
      }
    });

    this.els.btnPbNext.addEventListener("click", () => {
      this.pause();
      if (!this.trace) return;
      const next = Math.min(this.trace.events.length - 1, this.currentIdx + 1);
      this.jumpToEvent(next, true);
    });

    this.els.btnPbPrev.addEventListener("click", () => {
      this.pause();
      if (!this.trace) return;
      this.els.runEndOverlay.classList.add("hidden");
      const prev = Math.max(0, this.currentIdx - 1);
      this.jumpToEvent(prev, false);
    });

    this.els.btnPbRestart.addEventListener("click", () => {
      this.pause();
      if (!this.trace) return;
      this.els.runEndOverlay.classList.add("hidden");
      this.jumpToEvent(0, false);
      this.play();
    });

    this.els.pbScrubber.addEventListener("input", () => {
      this.pause();
      if (!this.trace) return;
      const idx = Number(this.els.pbScrubber.value);
      this.els.runEndOverlay.classList.add("hidden");
      this.jumpToEvent(idx, false);
    });

    this.els.speedPills.forEach((pill) => {
      pill.addEventListener("click", () => {
        const s = Number(pill.dataset.speed);
        if (s > 0) this.setSpeed(s);
      });
    });

    // Keyboard shortcuts (both Play Mode and Watch Mode)
    window.addEventListener("keydown", (e) => {
      const tag = (e.target?.tagName || "").toUpperCase();
      if (tag === "INPUT" || tag === "SELECT" || tag === "TEXTAREA") return;

      if (e.code === "Escape") {
        if (this.mode === "play" && (this.playSelectedCardIdx !== null || this.playSelectedPotion !== null)) {
          this.cancelPlayTargeting();
          return;
        }
        this.closeDeckModal();
        this.closeMapPeek();
        return;
      }

      if (!this.els.launchOverlay.classList.contains("hidden")) return;

      if (this.mode === "play") {
        if (!this.playState) return;
        if (e.key === "d" || e.key === "D") {
          this.els.deckModal.classList.contains("hidden")
            ? this.openDeckModal("deck")
            : this.closeDeckModal();
          return;
        }
        if (e.key === "m" || e.key === "M") {
          this.els.mapPeekOverlay.classList.contains("hidden")
            ? this.openMapPeek()
            : this.closeMapPeek();
          return;
        }
        if (e.key === "l" || e.key === "L") {
          this.els.logDrawer.classList.toggle("collapsed");
          return;
        }
        if (
          !this.playBusy &&
          this.playState.screen === "BATTLE" &&
          this.playState.battle &&
          this.playState.battle.input_state === "PLAYER_NORMAL" &&
          this.els.deckModal.classList.contains("hidden") &&
          this.els.mapPeekOverlay.classList.contains("hidden")
        ) {
          if (e.key === "e" || e.key === "E") {
            e.preventDefault();
            this.dispatchPlayAction({ cmd: "battle_action", bits: this.playState.battle.end_turn_bits });
            return;
          }
          if (/^[0-9]$/.test(e.key)) {
            const idx = e.key === "0" ? 9 : Number(e.key) - 1;
            const hand = this.playState.battle.player?.hand || [];
            const card = hand[idx];
            if (card && card.playable) {
              e.preventDefault();
              if (!card.requires_target && card.action_bits !== undefined) {
                this.dispatchPlayAction({ cmd: "battle_action", bits: card.action_bits });
              } else if (card.requires_target) {
                const targets = card.valid_targets || [];
                if (this.playSelectedCardIdx === card.hand_idx && targets.length === 1) {
                  this.dispatchPlayAction({ cmd: "battle_action", bits: targets[0].bits });
                } else {
                  this.selectPlayCard(card.hand_idx);
                }
              }
            }
          }
        }
        return;
      }

      if (!this.trace) return;

      if (e.code === "Space") {
        e.preventDefault();
        this.els.btnPbPlay.click();
      } else if (e.code === "ArrowRight") {
        e.preventDefault();
        this.els.btnPbNext.click();
      } else if (e.code === "ArrowLeft") {
        e.preventDefault();
        this.els.btnPbPrev.click();
      } else if (e.key === "d" || e.key === "D") {
        this.els.deckModal.classList.contains("hidden")
          ? this.openDeckModal("deck")
          : this.closeDeckModal();
      } else if (e.key === "m" || e.key === "M") {
        this.els.mapPeekOverlay.classList.contains("hidden")
          ? this.openMapPeek()
          : this.closeMapPeek();
      } else if (e.key === "l" || e.key === "L") {
        const collapsed = this.els.logDrawer.classList.toggle("collapsed");
        if (!collapsed && this.currentIdx >= 0) {
          requestAnimationFrame(() => this.scrollActiveLogIntoView(true));
        }
      }
    });

    // Re-layout fanned combat hand cleanly when viewport dimensions change
    let resizeTimer = null;
    window.addEventListener("resize", () => {
      if (resizeTimer) clearTimeout(resizeTimer);
      resizeTimer = setTimeout(() => {
        if (this.mode === "play" && this.playState?.screen === "BATTLE" && this.playState.battle) {
          this.battleView.updateHand(this.playState.battle.player?.hand || []);
        } else if (this.currentIdx >= 0 && this.derivedStates[this.currentIdx]?.inBattle) {
          const hand = this.derivedStates[this.currentIdx].battlePlayer?.hand || [];
          this.battleView.updateHand(hand);
        }
      }, 80);
    });
  }

  bindTooltips() {
    const tip = this.els.tooltip;
    let activeEl = null;

    const positionTip = (e) => {
      const pad = 14;
      const rect = tip.getBoundingClientRect();
      let left = e.clientX + pad;
      let top = e.clientY + pad;
      if (left + rect.width > window.innerWidth - 10) {
        left = Math.max(10, e.clientX - rect.width - pad);
      }
      if (top + rect.height > window.innerHeight - 10) {
        top = Math.max(10, e.clientY - rect.height - pad);
      }
      tip.style.left = `${left}px`;
      tip.style.top = `${top}px`;
    };

    document.addEventListener("mouseover", (e) => {
      const target = e.target?.closest?.("[data-tooltip-title]");
      if (!target) {
        if (activeEl) {
          activeEl = null;
          tip.classList.add("hidden");
        }
        return;
      }
      activeEl = target;
      const title = target.dataset.tooltipTitle || "";
      const body = target.dataset.tooltipBody || "";
      tip.innerHTML = `<strong>${escapeHtml(title)}</strong>${body ? `<div>${escapeHtml(body)}</div>` : ""}`;
      tip.classList.remove("hidden");
      positionTip(e);
    });

    document.addEventListener("mousemove", (e) => {
      if (activeEl && !tip.classList.contains("hidden")) {
        positionTip(e);
      }
    });

    document.addEventListener("mouseout", (e) => {
      if (activeEl && !e.relatedTarget?.closest?.("[data-tooltip-title]")) {
        activeEl = null;
        tip.classList.add("hidden");
      }
    });
  }

  setSpeed(newSpeed) {
    this.speed = newSpeed;
    for (const pill of this.els.speedPills) {
      pill.classList.toggle("active", Number(pill.dataset.speed) === newSpeed);
    }
    if (this.isPlaying) {
      this.scheduleNextTick();
    }
  }

  async closeActivePlaySession() {
    if (this.playSessionId) {
      const sid = this.playSessionId;
      this.playSessionId = null;
      await this.client.endInteractiveSession(sid);
    }
    this.playState = null;
    this.playBusy = false;
    this.playSelectedCardIdx = null;
    this.playSelectedPotion = null;
    this.playLogEvents = [];
  }

  async startNewSimulation(config) {
    this.pause();
    clearFx();
    await this.closeActivePlaySession();
    this.setMode("watch");
    this.runGeneration += 1;
    const myGen = this.runGeneration;

    if (this.fetchAbort) {
      this.fetchAbort.abort();
    }
    this.fetchAbort = new AbortController();

    this.lastRunConfig = { ...config };
    this.els.launchError.classList.add("hidden");
    this.els.btnStartRun.disabled = true;
    if (this.els.btnPlayRun) this.els.btnPlayRun.disabled = true;
    this.els.btnEndNewRun.disabled = true;
    this.els.btnStartLabel.textContent = "Simulating in sts_lightspeed...";
    this.els.pbCaption.textContent = "Running headless sts_lightspeed simulation...";

    try {
      const data = await this.client.runEmulation(config, this.fetchAbort.signal);
      if (myGen !== this.runGeneration) return;

      if (!data.events || !Array.isArray(data.events) || data.events.length === 0) {
        throw new Error("Engine returned an empty run trace.");
      }

      this.loadTrace(data);
      this.els.launchOverlay.classList.add("hidden");
      this.els.runEndOverlay.classList.add("hidden");
      this.jumpToEvent(0, true);
      this.play();
    } catch (err) {
      if (err.name === "AbortError") return;
      this.els.runEndOverlay.classList.add("hidden");
      this.els.inputSeed.value = config.seed ?? "";
      this.els.inputAscension.value = String(Number(config.ascension) || 0);
      const ag = config.agent === "mcts" ? "mcts" : "simple";
      this.els.inputAgent.value = ag;
      this.els.fieldSims.classList.toggle("hidden", ag !== "mcts");
      if (config.sims) this.els.inputSims.value = String(config.sims);
      this.els.btnCancelLaunch.classList.toggle("hidden", !this.trace);
      this.els.launchError.textContent = `Failed to run simulation: ${err.message}`;
      this.els.launchError.classList.remove("hidden");
      this.els.launchOverlay.classList.remove("hidden");
      if (getTheme() === "solarpunk") {
        setHd2dAct(1, true);
      }
      this.els.pbCaption.textContent = "Simulation error — try again";
    } finally {
      if (myGen === this.runGeneration) {
        this.els.btnStartRun.disabled = false;
        if (this.els.btnPlayRun) this.els.btnPlayRun.disabled = false;
        this.els.btnEndNewRun.disabled = false;
        this.els.btnStartLabel.textContent =
          getTheme() === "solarpunk" ? "Ignite Aether" : "Begin Ascension";
      }
    }
  }

  loadTrace(trace) {
    this.trace = trace;
    this.battleView.reset();
    this.derivedStates = this.precomputeStates(trace);
    this.currentIdx = -1;

    // Enable controls
    const maxIdx = Math.max(0, trace.events.length - 1);
    this.els.pbScrubber.max = String(maxIdx);
    this.els.pbScrubber.value = "0";
    this.els.pbScrubber.disabled = false;
    this.els.btnPbPlay.disabled = false;
    this.els.btnPbNext.disabled = false;
    this.els.btnPbPrev.disabled = false;
    this.els.btnPbRestart.disabled = false;
    this.els.btnViewDeck.disabled = false;
    this.els.btnViewMap.disabled = false;

    // Update static meta chips
    const meta = trace.meta || {};
    this.els.hudSeedChip.textContent = `SEED ${meta.seed_str || meta.seed || "—"}`;
    const agentLabel = meta.agent === "mcts" ? `MCTS(${meta.sims || 200})` : "SimpleAgent";
    this.els.hudAgentChip.textContent = `A${meta.ascension ?? 0} · ${agentLabel}`;

    // Sync end-screen next-run defaults
    this.els.endInputSeed.value = "";
    this.els.endInputAscension.value = String(meta.ascension ?? 0);
    this.els.endInputAgent.value = meta.agent === "mcts" ? "mcts" : "simple";

    this.buildRunLog(trace.events);
  }

  precomputeStates(trace) {
    const events = trace.events || [];
    const states = [];

    let act = 1;
    let floor = 0;
    let room = "START";
    let encounterName = "";
    let turn = 1;
    let hp = 80;
    let maxHp = 80;
    let gold = 99;
    let potionCapacity = 3;
    let deck = [];
    let relics = [];
    let potions = [];
    let inBattle = false;
    let battlePlayer = null;
    let battleMonsters = [];
    const visitedByAct = new Map(); // act -> Array<{x,y,room,floor}>
    let lastCoord = null;
    let prevEventType = null;

    for (let i = 0; i < events.length; i++) {
      const ev = events[i];
      if (typeof ev.act === "number") act = ev.act;
      if (typeof ev.floor === "number") floor = ev.floor;

      if (ev.type === "act_start") {
        room = "MAP";
        inBattle = false;
        lastCoord = null;
        if (!visitedByAct.has(act)) visitedByAct.set(act, []);
      }

      if (ev.type === "map_move") {
        room = ev.room || "MONSTER";
        inBattle = false;
        const list = visitedByAct.get(act) ? visitedByAct.get(act).slice() : [];
        const coord = { x: ev.x, y: ev.y, room: ev.room, floor: ev.floor };
        const prev = list.length > 0 ? list[list.length - 1] : null;
        list.push(coord);
        visitedByAct.set(act, list);
        lastCoord = { current: coord, prev };
      }

      if (typeof ev.hp === "number") hp = ev.hp;
      if (typeof ev.max_hp === "number") maxHp = ev.max_hp;
      if (typeof ev.gold === "number") gold = ev.gold;
      if (typeof ev.potion_capacity === "number") potionCapacity = ev.potion_capacity;
      if (Array.isArray(ev.deck)) deck = ev.deck;
      if (Array.isArray(ev.relics)) relics = ev.relics;
      if (Array.isArray(ev.potions)) potions = ev.potions;

      if (ev.player) {
        if (typeof ev.player.hp === "number") hp = ev.player.hp;
        if (typeof ev.player.max_hp === "number") maxHp = ev.player.max_hp;
        if (typeof ev.player.gold === "number") gold = ev.player.gold;
        if (typeof ev.player.potion_capacity === "number") potionCapacity = ev.player.potion_capacity;
        if (Array.isArray(ev.player.relics)) relics = ev.player.relics;
        if (Array.isArray(ev.player.potions)) potions = ev.player.potions;
        battlePlayer = ev.player;
      }

      if (Array.isArray(ev.monsters)) {
        battleMonsters = ev.monsters;
      }

      if (ev.type === "battle_start") {
        inBattle = true;
        room = ev.room || room;
        encounterName = ev.encounter_name || ev.encounter || "Combat";
        turn = 1;
      } else if (ev.type === "turn_start" || ev.type === "card_play" || ev.type === "potion_use" || ev.type === "monster_turn") {
        inBattle = true;
        if (typeof ev.turn === "number") turn = ev.turn;
      } else if (ev.type === "battle_end") {
        inBattle = true;
        if (typeof ev.turns === "number") turn = ev.turns;
      } else if (
        ev.type === "neow" ||
        ev.type === "event" ||
        ev.type === "campfire" ||
        ev.type === "shop" ||
        ev.type === "treasure" ||
        ev.type === "card_reward" ||
        ev.type === "boss_relic"
      ) {
        inBattle = false;
        room = ev.type.toUpperCase();
      }

      const visitedSnapshot = visitedByAct.get(act) ? visitedByAct.get(act).slice() : [];
      const curCoord = visitedSnapshot.length > 0 ? visitedSnapshot[visitedSnapshot.length - 1] : null;
      const prevCoord =
        ev.type === "map_move" && lastCoord
          ? lastCoord.prev
          : visitedSnapshot.length > 1
            ? visitedSnapshot[visitedSnapshot.length - 2]
            : null;

      states.push({
        idx: i,
        act,
        floor,
        room,
        encounterName,
        turn,
        hp,
        maxHp,
        gold,
        potionCapacity,
        deck,
        relics,
        potions,
        inBattle,
        battlePlayer,
        battleMonsters,
        visitedCoords: visitedSnapshot,
        currentCoord: curCoord,
        prevCoord,
        isFirstMonsterTurn: ev.type === "monster_turn" && prevEventType !== "monster_turn",
        caption: formatEventCaption(ev),
      });

      prevEventType = ev.type;
    }

    return states;
  }

  buildRunLog(events) {
    const frag = document.createDocumentFragment();
    events.forEach((ev, idx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `log-entry kind-${ev.type}`;
      btn.dataset.idx = String(idx);
      btn.innerHTML = `
        <span class="log-idx">#${idx + 1}</span>
        <span class="log-type-dot" aria-hidden="true"></span>
        <span>${escapeHtml(this.derivedStates[idx]?.caption || ev.type)}</span>
      `;
      btn.addEventListener("click", () => {
        this.pause();
        this.els.runEndOverlay.classList.add("hidden");
        this.jumpToEvent(idx, false);
      });
      frag.appendChild(btn);
    });
    this.els.logList.innerHTML = "";
    this.els.logList.appendChild(frag);
  }

  scrollActiveLogIntoView(instant = false) {
    const active = this.els.logList.children[this.currentIdx];
    if (active && !this.els.logDrawer.classList.contains("collapsed")) {
      active.scrollIntoView({ block: "center", behavior: instant ? "auto" : "smooth" });
    }
  }

  updateLogHighlight(idx) {
    const entries = this.els.logList.children;
    for (let i = 0; i < entries.length; i++) {
      const el = entries[i];
      el.classList.toggle("is-current", i === idx);
      el.classList.toggle("is-future", i > idx);
    }
    const active = entries[idx];
    if (active && !this.els.logDrawer.classList.contains("collapsed")) {
      active.scrollIntoView({ block: "nearest", behavior: "smooth" });
    }
  }

  play() {
    if (!this.trace || this.trace.events.length === 0) return;
    if (this.currentIdx >= this.trace.events.length - 1) {
      // Never auto-restart past run_end
      this.pause();
      return;
    }
    this.isPlaying = true;
    this.els.btnPbPlay.textContent = "⏸";
    this.scheduleNextTick();
  }

  pause() {
    this.isPlaying = false;
    if (this.playTimer !== null) {
      clearTimeout(this.playTimer);
      this.playTimer = null;
    }
    this.els.btnPbPlay.textContent = "▶";
  }

  scheduleNextTick() {
    if (!this.isPlaying || !this.trace) return;
    if (this.playTimer !== null) {
      clearTimeout(this.playTimer);
      this.playTimer = null;
    }

    const ev = this.trace.events[this.currentIdx];
    if (!ev || ev.type === "run_end" || this.currentIdx >= this.trace.events.length - 1) {
      this.pause();
      return;
    }

    const baseDelay = BASE_EVENT_DELAY_MS[ev.type] ?? 950;
    const delay = Math.max(110, Math.round(baseDelay / this.speed));
    const gen = this.runGeneration;

    this.playTimer = setTimeout(() => {
      this.playTimer = null;
      if (gen !== this.runGeneration || !this.isPlaying) return;
      const nextIdx = this.currentIdx + 1;
      if (nextIdx >= this.trace.events.length) {
        this.pause();
        return;
      }
      this.jumpToEvent(nextIdx, true);
      if (this.trace.events[nextIdx]?.type === "run_end" || nextIdx >= this.trace.events.length - 1) {
        this.pause();
      } else {
        this.scheduleNextTick();
      }
    }, delay);
  }

  getMapForAct(act) {
    if (!this.trace || !Array.isArray(this.trace.maps)) return null;
    return this.trace.maps.find((m) => Number(m.act) === Number(act)) || this.trace.maps[0] || null;
  }

  showView(which) {
    this.els.viewMap.classList.toggle("hidden", which !== "map");
    this.els.viewBattle.classList.toggle("hidden", which !== "battle");
    this.els.viewRoom.classList.toggle("hidden", which !== "room");
  }

  jumpToEvent(idx, withFx = true) {
    if (!this.trace || !this.derivedStates[idx]) return;
    const prevState = this.currentIdx >= 0 ? this.derivedStates[this.currentIdx] : null;
    this.currentIdx = idx;

    const ev = this.trace.events[idx];
    const st = this.derivedStates[idx];

    if (!withFx) {
      clearFx();
    }

    // Update Top HUD & Relic Shelf
    this.renderHud(st);

    // Update Playback Bar
    this.els.pbScrubber.value = String(idx);
    this.els.pbCounter.textContent = `${idx + 1} / ${this.trace.events.length}`;
    this.els.pbCaption.textContent = st.caption;
    this.updateLogHighlight(idx);

    // Route event to the proper 2D Stage View
    switch (ev.type) {
      case "run_start":
      case "act_start":
      case "map_move": {
        this.showView("map");
        const mapData = this.getMapForAct(st.act);
        renderSpireMap(this.els.viewMap, {
          mapData,
          act: st.act,
          visitedCoords: st.visitedCoords,
          currentCoord: st.currentCoord,
          prevCoord: ev.type === "map_move" ? st.prevCoord : null,
          showLegend: true,
        });
        break;
      }

      case "battle_start":
      case "turn_start":
      case "card_play":
      case "potion_use":
      case "monster_turn":
      case "battle_end": {
        this.showView("battle");
        if (ev.type === "battle_start") {
          this.battleView.enemySignature = "";
        }
        this.battleView.renderState({
          act: st.act,
          floor: st.floor,
          encounterName: st.encounterName,
          turn: st.turn,
          player: st.battlePlayer,
          monsters: st.battleMonsters,
        });

        if (withFx) {
          if (ev.type === "turn_start") {
            this.battleView.playTurnStartFx(ev, this.speed);
          } else if (ev.type === "card_play") {
            this.battleView.playCardPlayFx(ev, prevState?.battleMonsters || [], this.speed);
          } else if (ev.type === "potion_use") {
            this.battleView.playPotionUseFx(ev, prevState?.battleMonsters || [], this.speed);
          } else if (ev.type === "monster_turn") {
            this.battleView.playMonsterTurnFx(ev, st.isFirstMonsterTurn, this.speed);
          }
        }
        break;
      }

      case "neow":
      case "event":
      case "campfire":
      case "shop":
      case "treasure":
      case "card_reward":
      case "boss_relic": {
        this.showView("room");
        this.renderRoomView(ev, st);
        break;
      }

      case "run_end": {
        // Keep last stage visible behind the Run Complete Summary Overlay and STOP playback!
        this.pause();
        this.renderRunEndOverlay(ev, st);
        break;
      }

      default:
        break;
    }
  }

  renderHud(st) {
    const pct = Math.max(0, Math.min(100, (st.hp / Math.max(1, st.maxHp)) * 100));
    this.els.hudHpFill.style.width = `${pct.toFixed(1)}%`;
    this.els.hudHpText.textContent = `${st.hp} / ${st.maxHp}`;
    this.els.hudGoldText.textContent = String(st.gold ?? 0);

    const actTitles = getTheme() === "solarpunk" ? SOLARPUNK_ACT_TITLES : ACT_TITLES;
    this.els.hudActText.textContent = `ACT ${ACT_ROMAN[st.act] || st.act} · ${actTitles[st.act] || ""}`;
    solarpunkAudio.setAct(st.act);
    if (getTheme() === "solarpunk") {
      const isLaunchOpen = this.els.launchOverlay && !this.els.launchOverlay.classList.contains("hidden");
      if (!isLaunchOpen) {
        setHd2dAct(st.act, false);
      }
    }
    this.els.hudFloorText.textContent = `FLOOR ${st.floor}`;
    this.els.hudRoomPill.textContent = String(st.room || "SPIRE").replace(/_/g, " ");
    this.els.hudDeckCount.textContent = String((st.deck || []).length);

    // Potions belt
    const cap = Math.max(1, Number(st.potionCapacity ?? 3));
    const slotMap = new Map();
    for (const p of st.potions || []) {
      slotMap.set(Number(p.slot ?? 0), p);
    }
    let potionsHtml = "";
    for (let s = 0; s < cap; s++) {
      const pot = slotMap.get(s);
      if (pot) {
        potionsHtml += `
          <div class="potion-slot filled" data-tooltip-title="${escapeHtml(pot.name || pot.id)}" data-tooltip-body="Potion Slot ${s + 1}">
            ${getPotionSvg(pot.id, pot.name)}
          </div>
        `;
      } else {
        potionsHtml += `<div class="potion-slot empty" title="Empty Potion Slot"></div>`;
      }
    }
    this.els.hudPotions.innerHTML = potionsHtml;

    // Relic shelf
    const relics = st.relics || [];
    this.els.relicList.innerHTML = relics
      .map((r) => {
        const hasCounter = typeof r.counter === "number" && r.counter >= 0;
        return `
          <div class="relic-item" data-tooltip-title="${escapeHtml(r.name || r.id)}" data-tooltip-body="${hasCounter ? `Counter: ${r.counter}` : "Relic"}">
            ${getRelicSvg(r.id, r.name)}
            ${hasCounter ? `<span class="relic-counter">${r.counter}</span>` : ""}
          </div>
        `;
      })
      .join("");
  }

  renderRoomView(ev, st) {
    const typeRoomMap = {
      neow: "EVENT",
      event: "EVENT",
      campfire: "REST",
      shop: "SHOP",
      treasure: "TREASURE",
      card_reward: "MONSTER",
      boss_relic: "BOSS",
    };

    const emblemSvg = getMapNodeSvg(typeRoomMap[ev.type] || "EVENT");
    const kicker = `${ev.type.replace(/_/g, " ").toUpperCase()} · ACT ${st.act} FLOOR ${st.floor}`;
    const title = ev.title || ev.type.replace(/_/g, " ");

    const chamber = document.createElement("div");
    chamber.className = `room-chamber room-type-${ev.type}`;

    chamber.innerHTML = `
      <div class="room-header">
        <div class="room-emblem">${emblemSvg}</div>
        <div>
          <div class="room-kicker">${escapeHtml(kicker)}</div>
          <h2 class="room-title">${escapeHtml(title)}</h2>
        </div>
      </div>

      <div class="room-decision-banner">
        <div>
          <div class="room-decision-label">AI DECISION</div>
          <div class="room-decision-text">${escapeHtml(ev.choice_text || ev.picked_item || "Continued")}</div>
        </div>
        ${ev.gold_gained ? `<span class="meta-chip" style="color: var(--gold-bright); font-size: 13px;">+${ev.gold_gained} Gold</span>` : ""}
        ${ev.gold_spent ? `<span class="meta-chip" style="color: #ff9c8a; font-size: 13px;">-${ev.gold_spent} Gold</span>` : ""}
        ${ev.hp_delta ? `<span class="meta-chip" style="color: ${ev.hp_delta > 0 ? "#5ef29b" : "#ff7a6b"}; font-size: 13px;">${ev.hp_delta > 0 ? "+" : ""}${ev.hp_delta} HP</span>` : ""}
      </div>
    `;

    // Campfire special visual
    if (ev.type === "campfire") {
      const cf = document.createElement("div");
      cf.className = "campfire-visual";
      cf.innerHTML = `<div class="campfire-flame">${getMapNodeSvg("REST")}</div>`;
      if (ev.picked_card) {
        const opt = document.createElement("div");
        opt.className = "room-card-option is-picked";
        opt.innerHTML = `<span class="picked-ribbon${ev.action === "TOKE" ? " is-removed" : ""}">${ev.action === "TOKE" ? "REMOVED" : "UPGRADED"}</span>`;
        opt.appendChild(createCardElement(ev.picked_card, this.manifestMap));
        cf.appendChild(opt);
      }
      chamber.appendChild(cf);
    }

    // Shop card removal callout
    const isShopRemove =
      ev.type === "shop" &&
      (/^remove\b/i.test(ev.picked_item || "") || /^removed\b/i.test(ev.choice_text || ""));
    if (isShopRemove && ev.picked_card) {
      const removedRow = document.createElement("div");
      removedRow.className = "room-cards-row";
      const opt = document.createElement("div");
      opt.className = "room-card-option is-picked";
      opt.innerHTML = `<span class="picked-ribbon is-removed">REMOVED</span>`;
      opt.appendChild(createCardElement(ev.picked_card, this.manifestMap));
      removedRow.appendChild(opt);
      chamber.appendChild(removedRow);
    }

    // Neow offered options list
    if (Array.isArray(ev.offered_options) && ev.offered_options.length > 0) {
      const list = document.createElement("div");
      list.className = "room-choices-list";
      const choiceLower = (ev.choice_text || "").toLowerCase();
      const pickedLower = (ev.picked_item || "").toLowerCase();
      for (const optText of ev.offered_options) {
        const optLower = optText.toLowerCase();
        const isPicked =
          (choiceLower && optLower === choiceLower) ||
          (pickedLower && optLower === pickedLower);
        const item = document.createElement("div");
        item.className = `room-choice-item${isPicked ? " is-picked" : ""}`;
        item.innerHTML = `
          <span>${escapeHtml(optText)}</span>
          ${isPicked ? `<span class="meta-chip" style="color: var(--gold-bright); border-color: var(--gold);">CHOSEN</span>` : ""}
        `;
        list.appendChild(item);
      }
      chamber.appendChild(list);
    }

    // Offered Cards (Card Rewards, Shop, Neow/Event card choices — skip redundant full-deck list on Campfire)
    if (ev.type !== "campfire" && Array.isArray(ev.offered_cards) && ev.offered_cards.length > 0) {
      const row = document.createElement("div");
      row.className = "room-cards-row";
      const pickedEnum = ev.picked_card?.enum_id || "";
      const pickedName = (ev.picked_item || "").toLowerCase();
      let matchedCard = false;

      ev.offered_cards.forEach((card) => {
        let isPicked = false;
        if (!isShopRemove && !ev.skipped && !matchedCard) {
          isPicked =
            (pickedEnum && card.enum_id === pickedEnum && Boolean(card.upgraded) === Boolean(ev.picked_card?.upgraded)) ||
            (pickedName && (card.name || "").toLowerCase() === pickedName);
          if (isPicked) matchedCard = true;
        }

        const opt = document.createElement("div");
        const dimClass = isShopRemove
          ? ""
          : ev.skipped || pickedEnum || pickedName
            ? " is-dimmed"
            : "";
        opt.className = `room-card-option${isPicked ? " is-picked" : dimClass}`;
        if (isPicked) {
          opt.innerHTML = `<span class="picked-ribbon">AI PICKED</span>`;
        }
        opt.appendChild(createCardElement(card, this.manifestMap));
        if (typeof card.price === "number") {
          const priceEl = document.createElement("span");
          priceEl.className = "meta-chip";
          priceEl.style.color = "var(--gold-bright)";
          priceEl.textContent = `${card.price}g`;
          opt.appendChild(priceEl);
        }
        row.appendChild(opt);
      });

      chamber.appendChild(row);
    }

    // Offered Relics (Boss Relic, Treasure, Shop, Neow/Event)
    if (Array.isArray(ev.offered_relics) && ev.offered_relics.length > 0) {
      const row = document.createElement("div");
      row.className = "room-relics-row";
      const pickedRelicId = ev.picked_relic?.id || "";
      const pickedName = (ev.picked_item || "").toLowerCase();

      for (const r of ev.offered_relics) {
        const isPicked =
          (pickedRelicId && r.id === pickedRelicId) ||
          (pickedName && (r.name || "").toLowerCase() === pickedName) ||
          ev.type === "treasure";

        const card = document.createElement("div");
        card.className = `room-relic-card${isPicked ? " is-picked" : ""}`;
        card.innerHTML = `
          ${isPicked ? `<span class="picked-ribbon">${ev.type === "treasure" ? "OBTAINED" : "AI PICKED"}</span>` : ""}
          ${getRelicSvg(r.id, r.name)}
          <div class="room-relic-name">${escapeHtml(r.name || r.id)}</div>
          ${typeof r.price === "number" ? `<span class="meta-chip" style="color: var(--gold-bright);">${r.price}g</span>` : ""}
        `;
        row.appendChild(card);
      }
      chamber.appendChild(row);
    }

    // Offered Potions (Shop or Combat Rewards)
    if (Array.isArray(ev.offered_potions) && ev.offered_potions.length > 0) {
      const row = document.createElement("div");
      row.className = "room-relics-row";
      for (const p of ev.offered_potions) {
        const card = document.createElement("div");
        card.className = "room-relic-card";
        card.innerHTML = `
          ${getPotionSvg(p.id, p.name)}
          <div class="room-relic-name">${escapeHtml(p.name || p.id)}</div>
          ${typeof p.price === "number" ? `<span class="meta-chip" style="color: var(--gold-bright);">${p.price}g</span>` : ""}
        `;
        row.appendChild(card);
      }
      chamber.appendChild(row);
    }

    const isSolarpunk = getTheme() === "solarpunk";
    if (isSolarpunk) {
      setHd2dAct(st.act, false);
    }
    const roomBackdrop = isSolarpunk
      ? `<div class="sp-hd2d-stage-wrap">
           <img class="sp-horizon-vista" src="${escapeHtml(getSolarpunkLandscapeUrl(st.act, st.floor))}" alt="" aria-hidden="true" />
           <img class="sp-hd2d-stage-img" src="${escapeHtml(getHd2dStageUrl(st.act, false))}" alt="Solarpunk HD-2D sanctuary" />
           <div class="sp-tiltshift-top"></div>
           <div class="sp-tiltshift-bottom"></div>
         </div>`
      : getActBackdropSvg(st.act);
    this.els.viewRoom.innerHTML = `<div class="room-backdrop">${roomBackdrop}</div>`;
    this.els.viewRoom.appendChild(chamber);
  }

  renderRunEndOverlay(ev, st) {
    const meta = this.trace?.meta || {};
    const themeMeta = getThemeMeta();
    const actTitles = getTheme() === "solarpunk" ? SOLARPUNK_ACT_TITLES : ACT_TITLES;
    const isVictory = String(ev.outcome || meta.outcome || "").toUpperCase() === "VICTORY";
    const fAct = ev.final_act ?? meta.final_act;
    const fFloor = ev.final_floor ?? meta.final_floor;

    this.els.runEndBanner.classList.toggle("is-victory", isVictory);
    this.els.runEndKicker.textContent = `RUN COMPLETE · PLAYBACK STOPPED`;
    this.els.runEndTitle.textContent = isVictory ? "VICTORY" : "DEFEAT";
    this.els.runEndSubtitle.textContent = isVictory
      ? `The ${themeMeta.heroDisplay} conquered the Spire on Act ${fAct} · Floor ${fFloor}!`
      : `The ${themeMeta.heroDisplay} fell on Act ${fAct} (${actTitles[fAct ?? st.act] || ""}) · Floor ${fFloor}.`;

    const stats = [
      { label: "Seed", value: meta.seed_str || meta.seed || "—" },
      { label: "Ascension", value: `A${meta.ascension ?? 0}` },
      { label: "Agent", value: meta.agent === "mcts" ? `MCTS (${meta.sims || 200})` : "SimpleAgent" },
      { label: "Act / Floor", value: `Act ${ev.final_act ?? st.act} · F${ev.final_floor ?? st.floor}` },
      { label: "Total Turns", value: String(ev.total_turns ?? meta.total_turns ?? 0) },
      { label: "Cards Played", value: String(ev.total_cards_played ?? meta.total_cards_played ?? 0) },
      { label: "Final HP", value: `${ev.hp ?? st.hp} / ${ev.max_hp ?? st.maxHp}` },
      { label: "Final Gold", value: `${ev.gold ?? st.gold}g` },
    ];

    this.els.runEndStats.innerHTML = stats
      .map(
        (s) => `
          <div class="stat-tile">
            <span class="stat-tile-label">${escapeHtml(s.label)}</span>
            <span class="stat-tile-value">${escapeHtml(s.value)}</span>
          </div>
        `
      )
      .join("");

    const relics = ev.relics || st.relics || [];
    this.els.runEndRelics.innerHTML = relics.length
      ? relics
          .map(
            (r) => `
              <span class="end-relic-pill">
                ${getRelicSvg(r.id, r.name)}
                <span>${escapeHtml(r.name || r.id)}</span>
              </span>
            `
          )
          .join("")
      : `<span class="meta-chip">None</span>`;

    const deck = ev.deck || st.deck || [];
    this.els.runEndDeckCount.textContent = String(deck.length);
    this.els.runEndDeckGrid.innerHTML = "";
    const frag = document.createDocumentFragment();
    for (const card of deck) {
      frag.appendChild(createCardElement(card, this.manifestMap));
    }
    this.els.runEndDeckGrid.appendChild(frag);

    if (this.els.btnEndReplay) {
      this.els.btnEndReplay.textContent = "↺ Replay This Run";
    }
    this.els.runEndOverlay.classList.remove("hidden");
  }

  // ========================================================================
  // Interactive Play Mode (Decoupled from Watch Emulation)
  // ========================================================================

  async startPlayRun(config) {
    this.pause();
    clearFx();
    await this.closeActivePlaySession();
    this.setMode("play");
    this.runGeneration += 1;
    const myGen = this.runGeneration;

    this.els.launchError.classList.add("hidden");
    if (this.els.btnPlayRun) this.els.btnPlayRun.disabled = true;
    this.els.btnStartRun.disabled = true;
    if (this.els.btnPlayLabel) this.els.btnPlayLabel.textContent = "Starting Live Engine...";

    try {
      const snap = await this.client.startInteractiveSession({
        seed: config.seed,
        ascension: Number(config.ascension) || 0,
      });
      if (myGen !== this.runGeneration) return;

      this.playSessionId = snap.session_id;
      this.playState = snap;
      this.playBusy = false;
      this.playSelectedCardIdx = null;
      this.playSelectedPotion = null;
      this.playLogEvents = [];
      this.els.logList.innerHTML = "";
      this.battleView.reset();

      // Enable HUD Deck & Map buttons
      this.els.btnViewDeck.disabled = false;
      this.els.btnViewMap.disabled = false;

      // Update static meta chips
      const meta = snap.meta || {};
      this.els.hudSeedChip.textContent = `SEED ${meta.seed_str || meta.seed || "—"}`;
      this.els.hudAgentChip.textContent = `A${meta.ascension ?? 0} · 🎮 PLAY`;

      this.els.endInputSeed.value = "";
      this.els.endInputAscension.value = String(meta.ascension ?? 0);

      this.appendPlayLog(snap.delta_events || []);
      this.els.launchOverlay.classList.add("hidden");
      this.els.runEndOverlay.classList.add("hidden");
      this.renderPlaySnapshot(snap);
    } catch (err) {
      this.setMode("watch");
      this.els.launchError.textContent = `Failed to start Play Run: ${err.message}`;
      this.els.launchError.classList.remove("hidden");
      this.els.launchOverlay.classList.remove("hidden");
      if (getTheme() === "solarpunk") {
        setHd2dAct(1, true);
      }
    } finally {
      if (myGen === this.runGeneration) {
        if (this.els.btnPlayRun) this.els.btnPlayRun.disabled = false;
        this.els.btnStartRun.disabled = false;
        if (this.els.btnPlayLabel) {
          this.els.btnPlayLabel.textContent =
            getTheme() === "solarpunk" ? "☀ Play Alchemist" : "⚔ Play Run";
        }
      }
    }
  }

  selectPlayCard(handIdx) {
    if (this.mode !== "play" || this.playBusy || !this.playState) return;
    this.playSelectedPotion = null;
    this.playSelectedCardIdx = handIdx;
    this.renderPlaySnapshot(this.playState);
  }

  selectPlayPotion(potUi) {
    if (this.mode !== "play" || this.playBusy || !this.playState) return;
    this.playSelectedCardIdx = null;
    this.playSelectedPotion = potUi;
    this.renderPlaySnapshot(this.playState);
  }

  cancelPlayTargeting() {
    if (this.playSelectedCardIdx === null && this.playSelectedPotion === null) return;
    this.playSelectedCardIdx = null;
    this.playSelectedPotion = null;
    if (this.playState) {
      this.renderPlaySnapshot(this.playState);
    }
  }

  appendPlayLog(deltaEvents) {
    if (!Array.isArray(deltaEvents) || deltaEvents.length === 0) return;
    const frag = document.createDocumentFragment();
    for (const ev of deltaEvents) {
      const idx = this.playLogEvents.length;
      this.playLogEvents.push(ev);
      const item = document.createElement("div");
      item.className = `log-entry kind-${ev.type}`;
      item.innerHTML = `
        <span class="log-idx">#${idx + 1}</span>
        <span class="log-type-dot" aria-hidden="true"></span>
        <span>${escapeHtml(formatEventCaption(ev))}</span>
      `;
      frag.appendChild(item);
    }
    this.els.logList.appendChild(frag);
    if (!this.els.logDrawer.classList.contains("collapsed") && this.els.logList.lastElementChild) {
      this.els.logList.lastElementChild.scrollIntoView({ block: "nearest", behavior: "smooth" });
    }
  }

  async dispatchPlayAction(cmdPayload) {
    if (this.mode !== "play" || !this.playSessionId || this.playBusy) return;

    const myGen = this.runGeneration;
    const prevSnap = this.playState;
    const prevMonsters = prevSnap?.battle?.monsters || [];
    this.playBusy = true;
    this.playSelectedCardIdx = null;
    this.playSelectedPotion = null;
    if (prevSnap) {
      this.renderPlaySnapshot(prevSnap);
    }

    try {
      const nextSnap = await this.client.sendInteractiveAction(this.playSessionId, cmdPayload);
      if (myGen !== this.runGeneration) return;

      const deltas = Array.isArray(nextSnap.delta_events) ? nextSnap.delta_events : [];
      this.appendPlayLog(deltas);

      await this.animatePlayDeltaEvents(deltas, prevSnap, nextSnap, prevMonsters, myGen);
      if (myGen !== this.runGeneration) return;

      this.playState = nextSnap;
      this.playBusy = false;
      this.renderPlaySnapshot(nextSnap);

      if (nextSnap.screen === "RUN_END") {
        this.renderPlayRunEndOverlay(nextSnap);
      }
    } catch (err) {
      if (myGen !== this.runGeneration) return;
      this.playBusy = false;
      if (this.els.playStatusText) {
        this.els.playStatusText.textContent = `Action error: ${err.message}`;
      }
      if (this.playState) {
        this.renderPlaySnapshot(this.playState);
      }
    }
  }

  async animatePlayDeltaEvents(deltas, prevSnap, nextSnap, prevMonsters, myGen) {
    if (!Array.isArray(deltas) || deltas.length === 0) return;

    let rollingMonsters = prevMonsters;
    let firstMonsterTurn = true;
    const act = nextSnap.state?.act || prevSnap?.state?.act || 1;
    const floor = nextSnap.state?.floor ?? prevSnap?.state?.floor ?? 1;

    for (const ev of deltas) {
      if (myGen !== this.runGeneration) return;

      if (ev.type === "battle_start") {
        this.battleView.enemySignature = "";
        this.showView("battle");
        this.battleView.renderState({
          act: ev.act ?? act,
          floor: ev.floor ?? floor,
          encounterName: ev.encounter_name || ev.encounter || "Combat",
          turn: 1,
          player: ev.player,
          monsters: ev.monsters || [],
          interactive: true,
          busy: true,
        });
        rollingMonsters = ev.monsters || [];
      } else if (ev.type === "card_play") {
        this.showView("battle");
        this.battleView.renderState({
          act: ev.act ?? act,
          floor: ev.floor ?? floor,
          encounterName: prevSnap?.battle?.encounter_name || nextSnap?.battle?.encounter_name || "Combat",
          turn: ev.turn || 1,
          player: ev.player,
          monsters: ev.monsters || [],
          interactive: true,
          busy: true,
        });
        this.battleView.playCardPlayFx(ev, rollingMonsters, 1.15);
        rollingMonsters = ev.monsters || [];
        // Pause briefly if enemy turns or battle_end follow
        const hasFollowUp = deltas.some((d) => d.type === "monster_turn" || d.type === "battle_end");
        if (hasFollowUp) {
          await sleep(420);
        }
      } else if (ev.type === "potion_use") {
        this.showView("battle");
        this.battleView.renderState({
          act: ev.act ?? act,
          floor: ev.floor ?? floor,
          encounterName: prevSnap?.battle?.encounter_name || nextSnap?.battle?.encounter_name || "Combat",
          turn: ev.turn || 1,
          player: ev.player,
          monsters: ev.monsters || [],
          interactive: true,
          busy: true,
        });
        this.battleView.playPotionUseFx(ev, rollingMonsters, 1.15);
        rollingMonsters = ev.monsters || [];
        if (deltas.some((d) => d.type === "battle_end")) {
          await sleep(420);
        }
      } else if (ev.type === "monster_turn") {
        this.showView("battle");
        if (this.els.playStatusText) {
          this.els.playStatusText.textContent = formatEventCaption(ev);
        }
        this.battleView.renderState({
          act: ev.act ?? act,
          floor: ev.floor ?? floor,
          encounterName: prevSnap?.battle?.encounter_name || nextSnap?.battle?.encounter_name || "Combat",
          turn: ev.turn || 1,
          player: ev.player,
          monsters: ev.monsters || [],
          interactive: true,
          busy: true,
        });
        this.battleView.playMonsterTurnFx(ev, firstMonsterTurn, 1.1);
        firstMonsterTurn = false;
        rollingMonsters = ev.monsters || [];
        await sleep(520);
      } else if (ev.type === "turn_start") {
        if (nextSnap.screen === "BATTLE" && nextSnap.battle) {
          this.showView("battle");
          this.battleView.playTurnStartFx(ev, 1.15);
        }
      } else if (ev.type === "battle_end") {
        if (this.els.playStatusText) {
          this.els.playStatusText.textContent = formatEventCaption(ev);
        }
        await sleep(360);
      }
    }
  }

  getPlayMapForAct(act) {
    const maps = this.playState?.maps;
    if (!Array.isArray(maps) || maps.length === 0) return null;
    return maps.find((m) => Number(m.act) === Number(act)) || maps[maps.length - 1] || null;
  }

  renderPlayPotions(snap) {
    const st = snap.state || {};
    const cap = Math.max(1, Number(st.potion_capacity ?? 3));
    const inBattle = snap.screen === "BATTLE" && Boolean(snap.battle);
    const battlePotions = inBattle ? (snap.battle.potions_ui || []) : null;
    const outPotionsMap = new Map((st.potions || []).map((p) => [Number(p.slot ?? 0), p]));

    this.els.hudPotions.innerHTML = "";
    for (let s = 0; s < cap; s++) {
      const pot = inBattle
        ? (battlePotions.find((p) => Number(p.slot) === s && !p.empty) || null)
        : (outPotionsMap.get(s) || null);

      if (!pot) {
        const emptyEl = document.createElement("div");
        emptyEl.className = "potion-slot empty";
        emptyEl.title = "Empty Potion Slot";
        this.els.hudPotions.appendChild(emptyEl);
        continue;
      }

      const usable = inBattle ? Boolean(pot.usable) : Boolean(pot.usable_out_of_combat);
      const discardable = inBattle ? (snap.battle.input_state === "PLAYER_NORMAL") : Boolean(pot.discardable);
      const isSelected = Boolean(this.playSelectedPotion && this.playSelectedPotion.slot === s);

      const slotEl = document.createElement("div");
      slotEl.className = `potion-slot filled is-play-potion${usable ? " is-usable" : ""}${isSelected ? " is-selected" : ""}`;
      slotEl.dataset.tooltipTitle = pot.name || pot.id;
      slotEl.dataset.tooltipBody = inBattle
        ? (usable
            ? `${pot.requires_target ? "Click to choose target" : "Click to drink"} · Right-click or × to discard`
            : "Passive / unusable now · Right-click or × to discard")
        : (usable
            ? "Click to drink out of combat · Right-click or × to discard"
            : "Usable in combat · Right-click or × to discard");

      slotEl.innerHTML = getPotionSvg(pot.id, pot.name);

      if (usable && !this.playBusy) {
        slotEl.addEventListener("click", (e) => {
          if (e.target.closest(".potion-discard-x")) return;
          if (inBattle) {
            if (!pot.requires_target) {
              this.dispatchPlayAction({ cmd: "battle_action", bits: pot.action_bits });
            } else if (isSelected) {
              this.cancelPlayTargeting();
            } else {
              this.selectPlayPotion(pot);
            }
          } else {
            this.dispatchPlayAction({ cmd: "drink_potion", slot: s });
          }
        });
      }

      if (discardable && !this.playBusy) {
        const xBtn = document.createElement("button");
        xBtn.type = "button";
        xBtn.className = "potion-discard-x";
        xBtn.title = `Discard ${pot.name || "Potion"}`;
        xBtn.textContent = "×";
        xBtn.addEventListener("click", (e) => {
          e.stopPropagation();
          if (inBattle) {
            this.dispatchPlayAction({ cmd: "battle_action", bits: pot.discard_bits });
          } else {
            this.dispatchPlayAction({ cmd: "discard_potion", slot: s });
          }
        });
        slotEl.appendChild(xBtn);

        slotEl.addEventListener("contextmenu", (e) => {
          e.preventDefault();
          if (inBattle) {
            this.dispatchPlayAction({ cmd: "battle_action", bits: pot.discard_bits });
          } else {
            this.dispatchPlayAction({ cmd: "discard_potion", slot: s });
          }
        });
      }

      this.els.hudPotions.appendChild(slotEl);
    }
  }

  renderPlaySnapshot(snap) {
    if (!snap) return;
    const st = snap.state || {};
    const hudState = {
      act: st.act || 1,
      floor: st.floor ?? 0,
      room: snap.screen === "RUN_END" ? (snap.meta?.outcome || "DONE") : (st.room || snap.screen),
      hp: st.hp ?? 0,
      maxHp: st.max_hp ?? 80,
      gold: st.gold ?? 0,
      potionCapacity: st.potion_capacity ?? 3,
      deck: st.deck || [],
      relics: st.relics || [],
      potions: st.potions || [],
    };
    this.renderHud(hudState);
    this.renderPlayPotions(snap);

    const setStatus = (txt) => {
      if (this.els.playStatusText) this.els.playStatusText.textContent = txt;
    };

    if (snap.screen === "BATTLE" && snap.battle) {
      this.showView("battle");
      const b = snap.battle;
      this.battleView.renderState({
        act: st.act || 1,
        floor: st.floor ?? 1,
        encounterName: b.encounter_name || b.encounter || "Combat",
        turn: b.turn || 1,
        player: b.player,
        monsters: b.monsters || [],
        interactive: true,
        busy: this.playBusy,
        selectedCardIdx: this.playSelectedCardIdx,
        selectedPotion: this.playSelectedPotion,
        cardSelect: b.card_select || null,
        endTurnBits: b.end_turn_bits,
        callbacks: {
          onBattleAction: (bits) => this.dispatchPlayAction({ cmd: "battle_action", bits }),
          onBattleMultiSelect: (indices) => this.dispatchPlayAction({ cmd: "battle_multi_select", indices }),
          onSelectCard: (handIdx) => this.selectPlayCard(handIdx),
          onCancelTarget: () => this.cancelPlayTargeting(),
          onEndTurn: () => this.dispatchPlayAction({ cmd: "battle_action", bits: b.end_turn_bits }),
        },
      });
      if (this.playBusy) {
        setStatus("Resolving combat action...");
      } else if (b.card_select) {
        setStatus(b.card_select.prompt || "Choose a card to continue");
      } else if (this.playSelectedCardIdx !== null || this.playSelectedPotion !== null) {
        setStatus("Targeting — click a glowing enemy, or press Esc / Right-click to cancel");
      } else {
        setStatus(`Turn ${b.turn || 1} vs ${b.encounter_name || "Enemy"} — Energy ${b.player?.energy ?? 0}/${b.player?.max_energy ?? 3}`);
      }
      return;
    }

    if (snap.screen === "MAP_SCREEN") {
      this.showView("map");
      const mapData = this.getPlayMapForAct(st.act || 1);
      renderSpireMap(this.els.viewMap, {
        mapData,
        act: st.act || 1,
        visitedCoords: st.visited_coords || [],
        currentCoord: st.current_coord || null,
        prevCoord: st.prev_coord || null,
        showLegend: true,
        selectableNodes: this.playBusy ? [] : (snap.room_ui?.selectable_nodes || []),
        onSelectNode: (node) => {
          if (!this.playBusy) {
            this.dispatchPlayAction({ cmd: "game_action", bits: node.bits });
          }
        },
      });
      setStatus(`Act ${st.act || 1} Spire Map — Click a glowing node to choose your path`);
      return;
    }

    if (snap.screen === "RUN_END") {
      setStatus(`Run Complete — ${snap.meta?.outcome || "FINISHED"} on Act ${snap.meta?.final_act ?? st.act} Floor ${snap.meta?.final_floor ?? st.floor}`);
      return;
    }

    if (snap.room_ui) {
      this.showView("room");
      renderInteractiveRoom(this.els.viewRoom, {
        roomUi: snap.room_ui,
        state: st,
        manifestMap: this.manifestMap,
        busy: this.playBusy,
        onGameAction: (bits) => this.dispatchPlayAction({ cmd: "game_action", bits }),
        onMatchKeep: (idx1, idx2) => this.dispatchPlayAction({ cmd: "match_keep", idx1, idx2 }),
      });
      setStatus(`${snap.room_ui.title || snap.screen} — Make your choice`);
    }
  }

  renderPlayRunEndOverlay(snap) {
    const meta = snap.meta || {};
    const st = snap.state || {};
    const themeMeta = getThemeMeta();
    const actTitles = getTheme() === "solarpunk" ? SOLARPUNK_ACT_TITLES : ACT_TITLES;
    const isVictory = String(meta.outcome || "").toUpperCase() === "VICTORY";
    const fAct = meta.final_act ?? st.act;
    const fFloor = meta.final_floor ?? st.floor;

    this.els.runEndBanner.classList.toggle("is-victory", isVictory);
    this.els.runEndKicker.textContent = "INTERACTIVE RUN COMPLETE";
    this.els.runEndTitle.textContent = isVictory ? "VICTORY" : "DEFEAT";
    this.els.runEndSubtitle.textContent = isVictory
      ? `You conquered the Spire as ${themeMeta.heroDisplay} on Act ${fAct} · Floor ${fFloor}!`
      : `Your ${themeMeta.heroDisplay} fell on Act ${fAct} (${actTitles[fAct] || ""}) · Floor ${fFloor}.`;

    const stats = [
      { label: "Seed", value: meta.seed_str || meta.seed || "—" },
      { label: "Ascension", value: `A${meta.ascension ?? 0}` },
      { label: "Mode", value: "Player (Interactive)" },
      { label: "Act / Floor", value: `Act ${fAct} · F${fFloor}` },
      { label: "Total Turns", value: String(meta.total_turns ?? 0) },
      { label: "Cards Played", value: String(meta.total_cards_played ?? 0) },
      { label: "Final HP", value: `${st.hp ?? 0} / ${st.max_hp ?? 80}` },
      { label: "Final Gold", value: `${st.gold ?? 0}g` },
    ];

    this.els.runEndStats.innerHTML = stats
      .map(
        (s) => `
          <div class="stat-tile">
            <span class="stat-tile-label">${escapeHtml(s.label)}</span>
            <span class="stat-tile-value">${escapeHtml(s.value)}</span>
          </div>
        `
      )
      .join("");

    const relics = st.relics || [];
    this.els.runEndRelics.innerHTML = relics.length
      ? relics
          .map(
            (r) => `
              <span class="end-relic-pill">
                ${getRelicSvg(r.id, r.name)}
                <span>${escapeHtml(r.name || r.id)}</span>
              </span>
            `
          )
          .join("")
      : `<span class="meta-chip">None</span>`;

    const deck = st.deck || [];
    this.els.runEndDeckCount.textContent = String(deck.length);
    this.els.runEndDeckGrid.innerHTML = "";
    const frag = document.createDocumentFragment();
    for (const card of deck) {
      frag.appendChild(createCardElement(card, this.manifestMap));
    }
    this.els.runEndDeckGrid.appendChild(frag);

    if (this.els.btnEndReplay) {
      this.els.btnEndReplay.textContent = "🤖 Watch AI on Same Seed";
    }
    this.els.runEndOverlay.classList.remove("hidden");
  }

  openDeckModal(pileKind = "deck") {
    this.activePileKind = pileKind;
    let cards = [];
    let title = "Master Deck";

    if (this.mode === "play") {
      if (!this.playState) return;
      const b = this.playState.battle;
      if (pileKind === "draw" && b && Array.isArray(b.draw_pile)) {
        cards = b.draw_pile;
        title = "Draw Pile";
      } else if (pileKind === "discard" && b && Array.isArray(b.discard_pile)) {
        cards = b.discard_pile;
        title = "Discard Pile";
      } else if (pileKind === "exhaust" && b && Array.isArray(b.exhaust_pile)) {
        cards = b.exhaust_pile;
        title = "Exhaust Pile";
      } else {
        cards = this.playState.state?.deck || [];
        title = "Master Deck";
      }
    } else {
      if (!this.trace || this.currentIdx < 0) return;
      const st = this.derivedStates[this.currentIdx];
      cards = st?.deck || [];
      title = "Master Deck";
    }

    this.els.deckModalTitle.textContent = `${title} (${cards.length} Cards)`;
    this.els.deckModalGrid.innerHTML = "";
    const frag = document.createDocumentFragment();
    for (const card of cards) {
      frag.appendChild(createCardElement(card, this.manifestMap));
    }
    this.els.deckModalGrid.appendChild(frag);
    this.els.deckModal.classList.remove("hidden");
  }

  closeDeckModal() {
    this.els.deckModal.classList.add("hidden");
  }

  openMapPeek() {
    let act = 1;
    let mapData = null;
    let visitedCoords = [];
    let currentCoord = null;

    if (this.mode === "play") {
      if (!this.playState) return;
      const st = this.playState.state || {};
      act = st.act || 1;
      mapData = this.getPlayMapForAct(act);
      visitedCoords = st.visited_coords || [];
      currentCoord = st.current_coord || null;
    } else {
      if (!this.trace || this.currentIdx < 0) return;
      const st = this.derivedStates[this.currentIdx];
      act = st.act;
      mapData = this.getMapForAct(act);
      visitedCoords = st.visitedCoords;
      currentCoord = st.currentCoord;
    }

    const actTitles = getTheme() === "solarpunk" ? SOLARPUNK_ACT_TITLES : ACT_TITLES;
    this.els.mapPeekTitle.textContent = `Act ${ACT_ROMAN[act] || act} — ${actTitles[act] || "Spire"} Map (Boss: ${mapData?.boss_name || "Unknown"})`;
    renderSpireMap(this.els.mapPeekBody, {
      mapData,
      act,
      visitedCoords,
      currentCoord,
      prevCoord: null,
      showLegend: true,
      isPeek: true,
    });
    this.els.mapPeekOverlay.classList.remove("hidden");
  }

  closeMapPeek() {
    this.els.mapPeekOverlay.classList.add("hidden");
  }
}

const app = new SpireViewerApp();
app.init();
window.__spireViewerApp = app;
