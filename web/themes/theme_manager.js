// ==========================================================================
// themes/theme_manager.js — Theme Registry, URL/Storage Persistence & Events
// ==========================================================================

export const THEMES = {
  ironclad: {
    id: "ironclad",
    label: "Ironclad Spire",
    shortLabel: "Spire",
    heroName: "IRONCLAD",
    heroDisplay: "Ironclad",
    energyLabel: "ENERGY",
    title: "SLAY THE SPIRE",
    kicker: "HEADLESS STS_LIGHTSPEED · LIVE 2D PRESENTATION",
    subtitle:
      "Watch the Ironclad ascend the Spire decision by decision in real user time — complete with illustrated 2D combat, Spire DAG navigation, and full SVG card replays.",
  },
  solarpunk: {
    id: "solarpunk",
    label: "Solarpunk Alquemy",
    shortLabel: "Solarpunk",
    heroName: "ALCHEMIST",
    heroDisplay: "Alchemist",
    energyLabel: "SOL",
    title: "SOLARPUNK ALQUEMY",
    kicker: "AUGMENTED 8-BIT DECK-VS-MACHINE · STS_LIGHTSPEED ENGINE",
    subtitle:
      "You are the last alchemist; the solar engine has gone feral. Watch each Spire run unfold across 20 pixel-art vistas against brass & aether automata.",
  },
};

const STORAGE_KEY = "sts_viewer_theme";
let currentTheme = "ironclad";
const listeners = new Set();

function normalizeTheme(id) {
  const s = String(id || "").trim().toLowerCase();
  return s === "solarpunk" ? "solarpunk" : "ironclad";
}

function applyDomTheme(id) {
  document.documentElement.dataset.theme = id;
}

export function initTheme() {
  let chosen = "ironclad";
  try {
    const params = new URLSearchParams(window.location.search);
    const qTheme = params.get("theme");
    if (qTheme && (qTheme.toLowerCase() === "solarpunk" || qTheme.toLowerCase() === "ironclad")) {
      chosen = normalizeTheme(qTheme);
    } else {
      const saved = window.localStorage.getItem(STORAGE_KEY);
      if (saved === "solarpunk" || saved === "ironclad") {
        chosen = saved;
      }
    }
  } catch {
    chosen = "ironclad";
  }
  currentTheme = chosen;
  applyDomTheme(currentTheme);
  return currentTheme;
}

export function getTheme() {
  return currentTheme;
}

export function getThemeMeta(id = currentTheme) {
  return THEMES[normalizeTheme(id)] || THEMES.ironclad;
}

export function setTheme(id) {
  const next = normalizeTheme(id);
  const changed = next !== currentTheme;
  currentTheme = next;
  applyDomTheme(currentTheme);
  try {
    window.localStorage.setItem(STORAGE_KEY, currentTheme);
  } catch {
    // Ignore storage quota/sandbox errors
  }
  if (changed) {
    for (const fn of listeners) {
      try {
        fn(currentTheme);
      } catch (err) {
        console.error("Theme listener error:", err);
      }
    }
  }
  return currentTheme;
}

export function onThemeChange(fn) {
  if (typeof fn === "function") {
    listeners.add(fn);
  }
  return () => listeners.delete(fn);
}
