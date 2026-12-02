// ==========================================================================
// game_client.js — Decoupled Engine Transport Adapter
// Isolates all HTTP communication with sts_lightspeed (both Watch Emulation
// traces and Interactive Play sessions) from the presentation layer.
// ==========================================================================

export class GameClient {
  async fetchManifest() {
    const resp = await fetch("/api/manifest");
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    return resp.json();
  }

  async runEmulation({ seed, ascension = 0, agent = "simple", sims = 200 }, signal) {
    const payload = {
      ascension: Number(ascension) || 0,
      agent: agent || "simple",
    };
    if (seed !== "" && seed !== null && seed !== undefined) {
      payload.seed = seed;
    }
    if (payload.agent === "mcts" && sims) {
      payload.sims = Number(sims) || 200;
    }

    const resp = await fetch("/api/run", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
      signal,
    });
    const data = await resp.json();
    if (!resp.ok || data.ok === false) {
      throw new Error(data.error || `Server error (HTTP ${resp.status})`);
    }
    return data;
  }

  async startInteractiveSession({ seed, ascension = 0 }) {
    const payload = {
      ascension: Number(ascension) || 0,
    };
    if (seed !== "" && seed !== null && seed !== undefined) {
      payload.seed = seed;
    }

    const resp = await fetch("/api/session/start", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await resp.json();
    if (!resp.ok || data.ok === false) {
      throw new Error(data.error || `Failed to start session (HTTP ${resp.status})`);
    }
    return data;
  }

  async sendInteractiveAction(sessionId, commandPayload) {
    const resp = await fetch("/api/session/action", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        session_id: sessionId,
        ...commandPayload,
      }),
    });
    const data = await resp.json();
    if (!resp.ok || data.ok === false) {
      throw new Error(data.error || `Action rejected (HTTP ${resp.status})`);
    }
    return data;
  }

  async endInteractiveSession(sessionId) {
    if (!sessionId) return;
    try {
      await fetch("/api/session/end", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ session_id: sessionId }),
      });
    } catch {
      // Best-effort cleanup
    }
  }
}
