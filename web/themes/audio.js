// ==========================================================================
// themes/audio.js — Solarpunk Alquemy Soundtrack & Kenney SFX Engine
// Muted by default so autoplay policies & headless browsers never fail.
// ==========================================================================

const MUSIC_TRACKS = {
  1: "/assets/solarpunk/audio/music/OPAL_HEART/Insect%20Factory.mp3",
  2: "/assets/solarpunk/audio/music/OPAL_HEART/Apple%20Cider.mp3",
  3: "/assets/solarpunk/audio/music/OPAL_HEART/the_fun_run.mp3",
  4: "/assets/solarpunk/audio/music/OPAL_HEART/squashin_bugs_fixed.mp3",
};

const SFX_URLS = {
  click: "/assets/solarpunk/audio/sfx/confirmation_002.ogg",
  play: "/assets/solarpunk/audio/sfx/confirmation_002.ogg",
  draw: "/assets/solarpunk/audio/sfx/drop_002.ogg",
  block: "/assets/solarpunk/audio/sfx/drop_002.ogg",
  hit: "/assets/solarpunk/audio/sfx/impactWood_light_002.ogg",
  heavy: "/assets/solarpunk/audio/sfx/chop.ogg",
  hurt: "/assets/solarpunk/audio/sfx/impactWood_light_003.ogg",
  death: "/assets/solarpunk/audio/sfx/doorClose_4.ogg",
  charge: "/assets/solarpunk/audio/sfx/doorOpen_2.ogg",
  deny: "/assets/solarpunk/audio/sfx/error_006.ogg",
};

class SolarpunkAudioController {
  constructor() {
    this.enabled = false;
    this.themeActive = false;
    this.currentAct = 1;
    this.bgm = null;
    this.bgmSrc = "";
    this.lastSfxTime = 0;
  }

  isEnabled() {
    return this.enabled;
  }

  toggle() {
    this.enabled = !this.enabled;
    this._syncMusic();
    if (this.enabled && this.themeActive) {
      this.playSfx("click");
    }
    return this.enabled;
  }

  setThemeActive(active) {
    this.themeActive = Boolean(active);
    this._syncMusic();
  }

  setAct(act) {
    const clamped = Math.max(1, Math.min(4, Number(act) || 1));
    if (clamped !== this.currentAct) {
      this.currentAct = clamped;
      this._syncMusic();
    }
  }

  _syncMusic() {
    if (!this.enabled || !this.themeActive) {
      if (this.bgm && !this.bgm.paused) {
        try {
          this.bgm.pause();
        } catch {
          // Ignore pause errors
        }
      }
      return;
    }

    const desired = MUSIC_TRACKS[this.currentAct] || MUSIC_TRACKS[1];
    try {
      if (!this.bgm) {
        this.bgm = new Audio();
        this.bgm.loop = true;
        this.bgm.volume = 0.28;
      }
      if (this.bgmSrc !== desired) {
        this.bgmSrc = desired;
        this.bgm.src = desired;
      }
      if (this.bgm.paused) {
        const p = this.bgm.play();
        if (p && typeof p.catch === "function") {
          p.catch(() => {});
        }
      }
    } catch {
      // Ignore Audio construction/playback failures in headless environments
    }
  }

  playSfx(key) {
    if (!this.enabled || !this.themeActive) return;
    const url = SFX_URLS[key];
    if (!url) return;
    const now = performance.now();
    if (now - this.lastSfxTime < 45) return;
    this.lastSfxTime = now;
    try {
      const a = new Audio(url);
      a.volume = 0.42;
      const p = a.play();
      if (p && typeof p.catch === "function") {
        p.catch(() => {});
      }
    } catch {
      // Ignore audio failures
    }
  }
}

export const solarpunkAudio = new SolarpunkAudioController();
