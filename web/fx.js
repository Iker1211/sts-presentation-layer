// ==========================================================================
// fx.js — 2D Visual FX, Floating Numbers, Slashes, Card Arc & Screen Shake
// Generation-safe: clearFx() cancels all active VFX immediately on scrub/reset
// ==========================================================================

const fxLayer = () => document.getElementById("fx-layer");
const stageEl = () => document.getElementById("stage-container");

let fxGeneration = 0;
const activeTimers = new Set();

function scheduleCleanup(fn, ms) {
  const gen = fxGeneration;
  const id = setTimeout(() => {
    activeTimers.delete(id);
    if (gen === fxGeneration) {
      fn();
    }
  }, ms);
  activeTimers.add(id);
  return id;
}

export function trackTimeout(fn, ms) {
  return scheduleCleanup(fn, ms);
}

export function clearFx() {
  fxGeneration += 1;
  for (const id of activeTimers) {
    clearTimeout(id);
  }
  activeTimers.clear();
  const layer = fxLayer();
  if (layer) {
    layer.innerHTML = "";
  }
  const stage = stageEl();
  if (stage) {
    stage.classList.remove("screen-shake");
  }
  document.querySelectorAll(".enemy-slot.is-targeted").forEach((el) => {
    el.classList.remove("is-targeted");
  });
}

function getRelativeCenter(targetEl) {
  const layer = fxLayer();
  if (!layer || !targetEl) {
    return { x: 400, y: 240 };
  }
  const layerRect = layer.getBoundingClientRect();
  const targetRect = targetEl.getBoundingClientRect();
  return {
    x: targetRect.left - layerRect.left + targetRect.width * 0.5,
    y: targetRect.top - layerRect.top + targetRect.height * 0.42,
  };
}

export function showTurnBanner(title, subtitle = "", isEnemy = false, speed = 1) {
  const layer = fxLayer();
  if (!layer) return;

  // Remove any previous turn banner so rapid stepping stays crisp
  layer.querySelectorAll(".fx-turn-banner").forEach((n) => n.remove());

  const duration = Math.max(260, Math.round(1050 / Math.max(0.5, Math.min(speed, 4))));
  const banner = document.createElement("div");
  banner.className = `fx-turn-banner${isEnemy ? " is-enemy" : ""}`;
  banner.style.animationDuration = `${duration}ms`;

  const titleEl = document.createElement("div");
  titleEl.className = "fx-turn-title";
  titleEl.textContent = title;
  banner.appendChild(titleEl);

  if (subtitle) {
    const subEl = document.createElement("div");
    subEl.className = "fx-turn-sub";
    subEl.textContent = subtitle;
    banner.appendChild(subEl);
  }

  layer.appendChild(banner);
  scheduleCleanup(() => banner.remove(), duration + 40);
}

export function showPopupAtElement(targetEl, text, kind = "damage", offsetY = 0, speed = 1) {
  const layer = fxLayer();
  if (!layer || !targetEl) return;

  const { x, y } = getRelativeCenter(targetEl);
  const jitterX = (Math.random() - 0.5) * 28;
  const duration = Math.max(320, Math.round(980 / Math.max(0.5, Math.min(speed, 3.5))));

  const el = document.createElement("div");
  el.className = `fx-popup kind-${kind}`;
  el.textContent = text;
  el.style.left = `${x + jitterX}px`;
  el.style.top = `${y + offsetY}px`;
  el.style.animationDuration = `${duration}ms`;

  layer.appendChild(el);
  scheduleCleanup(() => el.remove(), duration + 40);
}

export function showSlashAtElement(targetEl, color = "#ff7847", speed = 1) {
  const layer = fxLayer();
  if (!layer || !targetEl) return;

  const { x, y } = getRelativeCenter(targetEl);
  const duration = Math.max(160, Math.round(420 / Math.max(0.5, Math.min(speed, 3.5))));

  const wrap = document.createElement("div");
  wrap.className = "fx-slash";
  wrap.style.left = `${x}px`;
  wrap.style.top = `${y}px`;
  wrap.style.animationDuration = `${duration}ms`;
  wrap.innerHTML = `
    <svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="slashGrad_${fxGeneration}_${Math.floor(Math.random() * 10000)}" x1="0%" y1="100%" x2="100%" y2="0%">
          <stop offset="0%" stop-color="${color}" stop-opacity="0"/>
          <stop offset="45%" stop-color="#fff4cc" stop-opacity="0.95"/>
          <stop offset="70%" stop-color="${color}" stop-opacity="0.95"/>
          <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
        </linearGradient>
      </defs>
      <path d="M12 104 Q56 44 108 14 Q68 58 22 110 Z" fill="${color}" opacity="0.88"/>
      <path d="M18 98 Q58 48 104 18 Q64 56 26 102 Z" fill="#fff6d6" opacity="0.92"/>
      <path d="M32 22 L46 38 M82 78 L98 92" stroke="#ffe082" stroke-width="3" stroke-linecap="round" opacity="0.8"/>
    </svg>
  `;

  layer.appendChild(wrap);
  scheduleCleanup(() => wrap.remove(), duration + 40);
}

export function showShieldRingAtElement(targetEl, speed = 1) {
  const layer = fxLayer();
  if (!layer || !targetEl) return;

  const { x, y } = getRelativeCenter(targetEl);
  const duration = Math.max(180, Math.round(520 / Math.max(0.5, Math.min(speed, 3.5))));

  const ring = document.createElement("div");
  ring.className = "fx-shield-ring";
  ring.style.left = `${x}px`;
  ring.style.top = `${y}px`;
  ring.style.animationDuration = `${duration}ms`;

  layer.appendChild(ring);
  scheduleCleanup(() => ring.remove(), duration + 40);
}

export function showPlayedCardArc(cardNode, speed = 1) {
  const layer = fxLayer();
  if (!layer || !cardNode) return;

  // Keep only the latest played card arc during rapid playback
  layer.querySelectorAll(".fx-played-card").forEach((n) => n.remove());

  const duration = Math.max(220, Math.round(820 / Math.max(0.5, Math.min(speed, 4))));
  const holder = document.createElement("div");
  holder.className = "fx-played-card";
  holder.style.animationDuration = `${duration}ms`;
  holder.appendChild(cardNode);

  layer.appendChild(holder);
  scheduleCleanup(() => holder.remove(), duration + 40);
}

export function triggerScreenShake() {
  const stage = stageEl();
  if (!stage) return;
  stage.classList.remove("screen-shake");
  // Force reflow so rapid consecutive hits re-trigger shake
  void stage.offsetWidth;
  stage.classList.add("screen-shake");
  scheduleCleanup(() => stage.classList.remove("screen-shake"), 360);
}

export function triggerSpriteAnim(spriteEl, animClass, durationMs = 450) {
  if (!spriteEl) return;
  spriteEl.classList.remove(
    "anim-attack-right",
    "anim-attack-left",
    "anim-hit",
    "anim-block",
    "anim-buff"
  );
  void spriteEl.offsetWidth;
  spriteEl.classList.add(animClass);
  scheduleCleanup(() => spriteEl.classList.remove(animClass), durationMs);
}
