#!/usr/bin/env bash
set -euo pipefail

# Clone upstream headless simulator (gamerpuppy/sts_lightspeed, MIT License)
# and build the trace bridge binary engine/sts_trace_runner.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
STS_DIR="${REPO_ROOT}/third_party/sts_lightspeed"
STS_COMMIT="7476a81"

mkdir -p "${REPO_ROOT}/third_party"

if [[ ! -d "${STS_DIR}/.git" ]]; then
    echo "[setup_engine.sh] Cloning gamerpuppy/sts_lightspeed..."
    git clone https://github.com/gamerpuppy/sts_lightspeed.git "${STS_DIR}"
fi

echo "[setup_engine.sh] Checking out pinned upstream commit ${STS_COMMIT}..."
git -C "${STS_DIR}" fetch origin
git -C "${STS_DIR}" -c advice.detachedHead=false checkout "${STS_COMMIT}"

echo "[setup_engine.sh] Initializing nlohmann/json submodule..."
git -C "${STS_DIR}" submodule update --init --depth 1 json || git -C "${STS_DIR}" submodule update --init json

STS_DIR="${STS_DIR}" "${REPO_ROOT}/engine/build.sh"
echo "[setup_engine.sh] Done. Start viewer with: python3 server.py"
