// ==========================================================================
// themes/solarpunk_hd2d.js — HD-2D Multi-Plane Atmospheric & Combat VFX Compositor
// Pins additive 3D lantern halos, volumetric shafts, act-specific particles,
// clamped parallax, and reactive combat bursts over Summer Engine D3D12 stages.
// ==========================================================================

const STAGE_IMAGES = {
  act1: "/assets/solarpunk/hd2d/act1_brass_citadel_hd2d.jpg",
  act2: "/assets/solarpunk/hd2d/act2_cinder_caldera_hd2d.jpg",
  act3: "/assets/solarpunk/hd2d/act3_aether_zenith_hd2d.jpg",
  title: "/assets/solarpunk/hd2d/title_cathedral_hd2d.jpg",
};

const FALLBACK_LANTERNS = {
  act1: [
    { name: "LanternLight", u: 0.1, v: 0.39, color: "#ffb954", energy: 3.2 },
    { name: "LanternLight", u: 0.366, v: 0.357, color: "#ffb954", energy: 3.2 },
    { name: "LanternLight", u: 0.634, v: 0.357, color: "#ffb954", energy: 3.2 },
    { name: "LanternLight", u: 0.9, v: 0.39, color: "#ffb954", energy: 3.2 },
    { name: "BrazierLight", u: 0.176, v: 0.504, color: "#ffaa44", energy: 2.9 },
    { name: "BrazierLight", u: 0.824, v: 0.504, color: "#ffaa44", energy: 2.9 },
    { name: "SolarHubLight", u: 0.5, v: 0.176, color: "#ffbe55", energy: 3.1 },
  ],
  act2: [
    { name: "LanternLight", u: 0.1, v: 0.39, color: "#ff9842", energy: 3.2 },
    { name: "LanternLight", u: 0.366, v: 0.357, color: "#ff9842", energy: 3.2 },
    { name: "LanternLight", u: 0.634, v: 0.357, color: "#ff9842", energy: 3.2 },
    { name: "LanternLight", u: 0.9, v: 0.39, color: "#ff9842", energy: 3.2 },
    { name: "SmelterGlow", u: 0.5, v: 0.31, color: "#ff7224", energy: 3.6 },
  ],
  act3: [
    { name: "LanternLight", u: 0.1, v: 0.39, color: "#ffdca8", energy: 3.0 },
    { name: "LanternLight", u: 0.366, v: 0.357, color: "#ffdca8", energy: 3.0 },
    { name: "LanternLight", u: 0.634, v: 0.357, color: "#ffdca8", energy: 3.0 },
    { name: "LanternLight", u: 0.9, v: 0.39, color: "#ffdca8", energy: 3.0 },
    { name: "AetherCoreLight", u: 0.5, v: 0.21, color: "#d5a3ff", energy: 3.4 },
  ],
  title: [
    { name: "LanternLight", u: 0.08, v: 0.41, color: "#ffbe5e", energy: 3.2 },
    { name: "LanternLight", u: 0.35, v: 0.38, color: "#ffb954", energy: 3.2 },
    { name: "LanternLight", u: 0.65, v: 0.38, color: "#ffb954", energy: 3.2 },
    { name: "LanternLight", u: 0.92, v: 0.41, color: "#ffbe5e", energy: 3.2 },
    { name: "RoseSunLight", u: 0.5, v: 0.28, color: "#ffd470", energy: 3.4 },
  ],
};

const ACT_LOOK = {
  act1: {
    rays: [
      { xFrac: 0.22, width: 135, angle: 0.24, color: "rgba(255, 224, 145, 0.065)" },
      { xFrac: 0.5, width: 185, angle: 0.16, color: "rgba(255, 212, 128, 0.085)" },
      { xFrac: 0.78, width: 130, angle: 0.26, color: "rgba(185, 242, 166, 0.05)" },
    ],
    particleColors: ["#ffe58a", "#b9f2a6", "#ffbf5e", "#e79bc4"],
    mode: "pollen",
    count: 34,
  },
  act2: {
    rays: [
      { xFrac: 0.28, width: 145, angle: 0.18, color: "rgba(255, 148, 66, 0.075)" },
      { xFrac: 0.5, width: 195, angle: 0.11, color: "rgba(255, 118, 48, 0.095)" },
      { xFrac: 0.74, width: 145, angle: 0.22, color: "rgba(255, 198, 96, 0.065)" },
    ],
    particleColors: ["#ffaa44", "#ff6832", "#ffe28a", "#ffb76b"],
    mode: "ember",
    count: 42,
  },
  act3: {
    rays: [
      { xFrac: 0.24, width: 140, angle: 0.2, color: "rgba(175, 145, 255, 0.065)" },
      { xFrac: 0.5, width: 190, angle: 0.12, color: "rgba(213, 163, 255, 0.085)" },
      { xFrac: 0.76, width: 140, angle: 0.22, color: "rgba(143, 211, 232, 0.06)" },
    ],
    particleColors: ["#d5a3ff", "#8fd3e8", "#f6e7c6", "#b59cd4"],
    mode: "aether",
    count: 36,
  },
  title: {
    rays: [
      { xFrac: 0.22, width: 140, angle: 0.24, color: "rgba(255, 232, 162, 0.07)" },
      { xFrac: 0.5, width: 220, angle: 0.1, color: "rgba(255, 224, 140, 0.1)" },
      { xFrac: 0.78, width: 140, angle: -0.18, color: "rgba(185, 242, 166, 0.055)" },
    ],
    particleColors: ["#ffe58a", "#efbf4c", "#b9f2a6", "#f6e7c6"],
    mode: "cathedral",
    count: 38,
  },
};

let metaCache = null;
let metaPromise = null;

function resolveStageKey(act = 1, isTitle = false) {
  if (isTitle) return "title";
  const a = Number(act) || 1;
  if (a === 2) return "act2";
  if (a >= 3) return "act3";
  return "act1";
}

export function getHd2dStageUrl(act = 1, isTitle = false) {
  return STAGE_IMAGES[resolveStageKey(act, isTitle)];
}

export function loadStagesMeta() {
  if (metaCache) return Promise.resolve(metaCache);
  if (metaPromise) return metaPromise;
  metaPromise = fetch("/assets/solarpunk/hd2d/stages_meta.json")
    .then((resp) => (resp.ok ? resp.json() : null))
    .then((data) => {
      if (data && data.stages) {
        metaCache = data;
      }
      return metaCache;
    })
    .catch(() => null);
  return metaPromise;
}

// --------------------------------------------------------------------------
// Compositor State
// --------------------------------------------------------------------------

const state = {
  stageKey: "title",
  canvas: null,
  ctx: null,
  rafId: null,
  particles: [],
  bursts: [],
  flashAlpha: 0,
  flashColor: "#ffe59c",
  parallaxEl: null,
  parallaxTargetX: 0,
  parallaxTargetY: 0,
  parallaxCurrX: 0,
  parallaxCurrY: 0,
  pointerHandler: null,
  punchTimer: null,
};

function hexToRgba(hex, alpha) {
  const h = String(hex || "#ffb954").replace("#", "");
  const full = h.length === 3 ? h.split("").map((c) => c + c).join("") : h;
  const num = Number.parseInt(full, 16);
  if (Number.isNaN(num)) return `rgba(255, 195, 92, ${alpha})`;
  const r = (num >> 16) & 255;
  const g = (num >> 8) & 255;
  const b = num & 255;
  return `rgba(${r}, ${g}, ${b}, ${alpha})`;
}

function buildParticles(w, h, lookKey) {
  const look = ACT_LOOK[lookKey] || ACT_LOOK.act1;
  const out = [];
  for (let i = 0; i < look.count; i++) {
    out.push({
      x: Math.random() * Math.max(320, w),
      y: Math.random() * Math.max(240, h),
      size: 1.8 + Math.random() * 2.2,
      phase: Math.random() * Math.PI * 2,
      speed: 8 + Math.random() * 14,
      color: look.particleColors[i % look.particleColors.length],
    });
  }
  return out;
}

export function setHd2dAct(act = 1, isTitle = false) {
  const nextKey = resolveStageKey(act, isTitle);
  if (state.stageKey !== nextKey) {
    state.stageKey = nextKey;
    if (state.canvas) {
      state.particles = buildParticles(state.canvas.width, state.canvas.height, nextKey);
    }
  }
}

// Map normalized 1280x720 source UV (u,v) into object-fit:cover screen coordinates
function coverUvToPx(u, v, vw, vh) {
  const srcAspect = 16 / 9;
  const dstAspect = vw / Math.max(1, vh);
  let drawW, drawH, offX, offY;
  if (dstAspect > srcAspect) {
    drawW = vw;
    drawH = vw / srcAspect;
    offX = 0;
    offY = (vh - drawH) * 0.5;
  } else {
    drawH = vh;
    drawW = vh * srcAspect;
    offX = (vw - drawW) * 0.5;
    offY = 0;
  }
  return {
    x: offX + u * drawW + state.parallaxCurrX,
    y: offY + v * drawH + state.parallaxCurrY,
  };
}

// --------------------------------------------------------------------------
// Parallax Binding
// --------------------------------------------------------------------------

export function unbindHd2dParallax() {
  if (state.pointerHandler) {
    window.removeEventListener("pointermove", state.pointerHandler);
    state.pointerHandler = null;
  }
  if (state.parallaxEl) {
    state.parallaxEl.style.removeProperty("--sp-px");
    state.parallaxEl.style.removeProperty("--sp-py");
    state.parallaxEl = null;
  }
  state.parallaxTargetX = 0;
  state.parallaxTargetY = 0;
  state.parallaxCurrX = 0;
  state.parallaxCurrY = 0;
}

export function bindHd2dParallax(stageEl) {
  unbindHd2dParallax();
  if (!stageEl) return;
  if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    return;
  }
  state.parallaxEl = stageEl;
  state.pointerHandler = (e) => {
    const w = Math.max(1, window.innerWidth);
    const h = Math.max(1, window.innerHeight);
    const nx = (e.clientX / w - 0.5) * 2;
    const ny = (e.clientY / h - 0.5) * 2;
    state.parallaxTargetX = Math.max(-11, Math.min(11, -nx * 10));
    state.parallaxTargetY = Math.max(-6, Math.min(6, -ny * 5.5));
  };
  window.addEventListener("pointermove", state.pointerHandler, { passive: true });
}

// --------------------------------------------------------------------------
// Reactive Combat Bursts & 55ms Heavy-Hit Impact Punch
// --------------------------------------------------------------------------

const BURST_COLORS = {
  attack: ["#ff9a3c", "#fff0a8", "#ff6832"],
  heavy: ["#ffe58a", "#ff8438", "#ffffff"],
  block: ["#8fd3e8", "#b9f2a6", "#e6fbff"],
  heal: ["#79c37c", "#b9f2a6", "#fff4c4"],
  buff: ["#efbf4c", "#ffe59c", "#d5a3ff"],
  debuff: ["#b57ad4", "#e8704a", "#f2d6ff"],
  death: ["#ffbe55", "#ff6832", "#ffffff"],
  enemy_attack: ["#e8704a", "#ffb884", "#fff0d4"],
};

export function triggerHd2dCombatBurst(kind = "attack", opts = {}) {
  const canvas = state.canvas;
  if (!canvas || canvas.classList.contains("hidden")) return;

  const palette = BURST_COLORS[kind] || BURST_COLORS.attack;
  let cx = (opts.xNorm ?? 0.62) * canvas.width;
  let cy = (opts.yNorm ?? 0.48) * canvas.height;

  if (opts.el && typeof opts.el.getBoundingClientRect === "function") {
    const cRect = canvas.getBoundingClientRect();
    const tRect = opts.el.getBoundingClientRect();
    if (cRect.width > 0 && tRect.width > 0) {
      cx = tRect.left + tRect.width * 0.5 - cRect.left;
      cy = tRect.top + tRect.height * 0.45 - cRect.top;
    }
  }

  const isHeavy = kind === "heavy" || kind === "death";
  const count = opts.count ?? (isHeavy ? 28 : 16);
  const sparks = [];
  for (let i = 0; i < count; i++) {
    const angle = (Math.PI * 2 * i) / count + (Math.random() - 0.5) * 0.45;
    const spd = (isHeavy ? 140 : 95) + Math.random() * 145;
    sparks.push({
      x: cx,
      y: cy,
      vx: Math.cos(angle) * spd,
      vy: Math.sin(angle) * spd - (kind === "heal" ? 45 : 15),
      size: (isHeavy ? 3.5 : 2.5) + Math.random() * 2.5,
      color: palette[i % palette.length],
    });
  }

  state.bursts.push({
    x: cx,
    y: cy,
    ringRadius: isHeavy ? 88 : 56,
    ringColor: palette[0],
    age: 0,
    maxAge: isHeavy ? 0.52 : 0.38,
    sparks,
    isHeavy,
  });

  if (isHeavy) {
    state.flashAlpha = 0.22;
    state.flashColor = kind === "death" ? "#ffc96e" : "#fff1bd";
    const stageHost = state.parallaxEl || document.getElementById("stage-container");
    if (stageHost) {
      clearTimeout(state.punchTimer);
      stageHost.classList.remove("sp-hit-punch");
      void stageHost.offsetWidth;
      stageHost.classList.add("sp-hit-punch");
      state.punchTimer = setTimeout(() => {
        stageHost.classList.remove("sp-hit-punch");
      }, 55);
    }
  } else if (kind === "block" || kind === "attack") {
    state.flashAlpha = Math.max(state.flashAlpha, 0.08);
    state.flashColor = palette[0];
  }
}

// --------------------------------------------------------------------------
// Main Render Loop
// --------------------------------------------------------------------------

function getActiveLanterns() {
  const stageEntry = metaCache?.stages?.[state.stageKey];
  if (stageEntry && Array.isArray(stageEntry.lanterns) && stageEntry.lanterns.length > 0) {
    return stageEntry.lanterns;
  }
  return FALLBACK_LANTERNS[state.stageKey] || FALLBACK_LANTERNS.act1;
}

export function startHd2dAtmosphere(canvas) {
  if (!canvas) return;
  stopHd2dAtmosphere();
  loadStagesMeta();

  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  state.canvas = canvas;
  state.ctx = ctx;

  const syncSize = () => {
    const rect = canvas.getBoundingClientRect();
    const w = Math.max(320, Math.round(rect.width || window.innerWidth));
    const h = Math.max(240, Math.round(rect.height || window.innerHeight));
    if (canvas.width !== w || canvas.height !== h) {
      canvas.width = w;
      canvas.height = h;
      state.particles = buildParticles(w, h, state.stageKey);
    }
  };
  syncSize();
  if (!state.particles.length) {
    state.particles = buildParticles(canvas.width, canvas.height, state.stageKey);
  }

  let lastTs = performance.now();
  const loop = (now) => {
    syncSize();
    const dt = Math.min(0.05, Math.max(0.001, (now - lastTs) / 1000));
    lastTs = now;
    const t = now / 1000;
    const w = canvas.width;
    const h = canvas.height;

    // Smoothly track parallax offset
    const k = Math.min(1, dt * 8);
    state.parallaxCurrX += (state.parallaxTargetX - state.parallaxCurrX) * k;
    state.parallaxCurrY += (state.parallaxTargetY - state.parallaxCurrY) * k;
    if (state.parallaxEl) {
      state.parallaxEl.style.setProperty("--sp-px", `${state.parallaxCurrX.toFixed(2)}px`);
      state.parallaxEl.style.setProperty("--sp-py", `${state.parallaxCurrY.toFixed(2)}px`);
    }

    ctx.clearRect(0, 0, w, h);

    // 1. Volumetric Diagonal God-Rays
    const look = ACT_LOOK[state.stageKey] || ACT_LOOK.act1;
    ctx.save();
    ctx.globalCompositeOperation = "lighter";
    for (let i = 0; i < look.rays.length; i++) {
      const ray = look.rays[i];
      const sway = Math.sin(t * 0.42 + i * 1.7) * 18;
      const topX = ray.xFrac * w + sway + state.parallaxCurrX * 0.4;
      const botX = topX + Math.sin(ray.angle) * h * 0.88;
      const grad = ctx.createLinearGradient(topX, 0, botX, h * 0.85);
      grad.addColorStop(0, ray.color);
      grad.addColorStop(0.55, ray.color);
      grad.addColorStop(1, "rgba(0, 0, 0, 0)");
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.moveTo(topX - ray.width * 0.35, 0);
      ctx.lineTo(topX + ray.width * 0.35, 0);
      ctx.lineTo(botX + ray.width * 0.95, h * 0.88);
      ctx.lineTo(botX - ray.width * 0.95, h * 0.88);
      ctx.closePath();
      ctx.fill();
    }

    // 2. Pinned 3D Lantern Halos
    const lanterns = getActiveLanterns();
    for (let i = 0; i < lanterns.length; i++) {
      const l = lanterns[i];
      if (l.u < -0.12 || l.u > 1.12 || l.v < -0.1 || l.v > 1.05) continue;
      const pt = coverUvToPx(l.u, l.v, w, h);
      const pulse = 0.84 + 0.16 * Math.sin(t * 3.1 + i * 2.13);
      const baseR = (l.name === "SolarHubLight" || l.name === "RoseSunLight" || l.name === "AetherCoreLight" || l.name === "SmelterGlow")
        ? Math.min(w, h) * 0.13
        : Math.min(w, h) * 0.068;
      const radius = Math.max(22, baseR * pulse);
      const rg = ctx.createRadialGradient(pt.x, pt.y, 1, pt.x, pt.y, radius);
      rg.addColorStop(0, hexToRgba(l.color, 0.34 * pulse));
      rg.addColorStop(0.35, hexToRgba(l.color, 0.16 * pulse));
      rg.addColorStop(1, "rgba(0, 0, 0, 0)");
      ctx.fillStyle = rg;
      ctx.beginPath();
      ctx.arc(pt.x, pt.y, radius, 0, Math.PI * 2);
      ctx.fill();

      // Tiny crisp pixel core cross-glint
      const arm = Math.max(4, Math.round(radius * 0.16));
      ctx.fillStyle = hexToRgba("#ffffff", 0.32 * pulse);
      ctx.fillRect(Math.round(pt.x - arm), Math.round(pt.y - 1), arm * 2, 2);
      ctx.fillRect(Math.round(pt.x - 1), Math.round(pt.y - arm), 2, arm * 2);
    }
    ctx.restore();

    // 3. Act-Themed Atmospheric Particles (pollen / embers / aether)
    for (let i = 0; i < state.particles.length; i++) {
      const p = state.particles[i];
      if (look.mode === "ember") {
        p.y -= p.speed * 1.45 * dt;
        p.x += Math.sin(t * 2.2 + p.phase) * 18 * dt;
      } else if (look.mode === "aether") {
        p.y -= p.speed * 0.45 * dt;
        p.x += Math.cos(t * 1.1 + p.phase) * 14 * dt;
      } else {
        p.y -= p.speed * 0.78 * dt;
        p.x += Math.sin(t * 0.9 + p.phase) * 11 * dt;
      }
      if (p.y < -12) {
        p.y = h + 10;
        p.x = Math.random() * w;
      }
      if (p.x < -12) p.x = w + 8;
      if (p.x > w + 12) p.x = -8;

      const tw = 0.45 + 0.55 * (0.5 + 0.5 * Math.sin(t * 2.4 + p.phase));
      const sz = Math.max(2, Math.round(p.size));
      ctx.globalAlpha = tw * 0.72;
      ctx.fillStyle = p.color;
      ctx.fillRect(Math.round(p.x), Math.round(p.y), sz, sz);
      if (tw > 0.82) {
        ctx.globalAlpha = tw * 0.25;
        ctx.fillRect(Math.round(p.x - 1), Math.round(p.y - 1), sz + 2, sz + 2);
      }
    }
    ctx.globalAlpha = 1;

    // 4. Reactive Combat VFX Bursts
    if (state.bursts.length > 0) {
      ctx.save();
      ctx.globalCompositeOperation = "lighter";
      const surviving = [];
      for (const b of state.bursts) {
        b.age += dt;
        if (b.age >= b.maxAge) continue;
        const p = b.age / b.maxAge;
        const inv = 1 - p;

        // Expanding crisp ring
        const r = Math.max(4, b.ringRadius * (0.18 + 0.85 * Math.sqrt(p)));
        ctx.strokeStyle = hexToRgba(b.ringColor, inv * 0.82);
        ctx.lineWidth = Math.max(1.5, (b.isHeavy ? 4.5 : 2.8) * inv);
        ctx.beginPath();
        ctx.arc(b.x, b.y, r, 0, Math.PI * 2);
        ctx.stroke();

        // Spark particles
        for (const s of b.sparks) {
          s.x += s.vx * dt;
          s.y += s.vy * dt;
          s.vy += 180 * dt;
          s.vx *= 0.94;
          const sz = Math.max(2, Math.round(s.size * inv));
          ctx.globalAlpha = inv;
          ctx.fillStyle = s.color;
          ctx.fillRect(Math.round(s.x - sz * 0.5), Math.round(s.y - sz * 0.5), sz, sz);
        }
        surviving.push(b);
      }
      state.bursts = surviving;
      ctx.restore();
    }

    // 5. Brief Chromatic / Impact Flash
    if (state.flashAlpha > 0.004) {
      ctx.save();
      ctx.globalCompositeOperation = "lighter";
      ctx.fillStyle = hexToRgba(state.flashColor, state.flashAlpha);
      ctx.fillRect(0, 0, w, h);
      ctx.restore();
      state.flashAlpha = Math.max(0, state.flashAlpha - dt * 2.8);
    }

    state.rafId = requestAnimationFrame(loop);
  };

  state.rafId = requestAnimationFrame(loop);
}

export function stopHd2dAtmosphere() {
  if (state.rafId) {
    cancelAnimationFrame(state.rafId);
    state.rafId = null;
  }
  clearTimeout(state.punchTimer);
  state.punchTimer = null;
  state.bursts = [];
  state.flashAlpha = 0;
  if (state.ctx && state.canvas) {
    state.ctx.clearRect(0, 0, state.canvas.width, state.canvas.height);
  }
  state.canvas = null;
  state.ctx = null;
}
