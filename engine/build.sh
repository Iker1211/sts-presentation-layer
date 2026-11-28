#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
if [[ -n "${STS_DIR:-}" ]]; then
    STS_DIR="${STS_DIR}"
elif [[ -d "${REPO_ROOT}/third_party/sts_lightspeed" ]]; then
    STS_DIR="${REPO_ROOT}/third_party/sts_lightspeed"
elif [[ -d "${HOME}/SlayTheSpire-research/sts_lightspeed" ]]; then
    STS_DIR="${HOME}/SlayTheSpire-research/sts_lightspeed"
else
    echo "[build.sh] ERROR: sts_lightspeed not found. Run ./scripts/setup_engine.sh or set STS_DIR." >&2
    exit 1
fi
OBJ_DIR="${SCRIPT_DIR}/.obj"
OUT_BIN="${SCRIPT_DIR}/sts_trace_runner"

mkdir -p "${OBJ_DIR}"

echo "[build.sh] Compiling sts_lightspeed objects (cached in .obj)..."

CXXFLAGS=(-std=c++17 -O2 -Wno-shift-count-overflow -I"${STS_DIR}/include" -I"${STS_DIR}/json/single_include")

mapfile -t STS_SRCS < <(find "${STS_DIR}/src" -name '*.cpp' | sort)
OBJS=()

compile_jobs=()
for src in "${STS_SRCS[@]}"; do
    rel="${src#${STS_DIR}/src/}"
    obj="${OBJ_DIR}/${rel%.cpp}.o"
    mkdir -p "$(dirname "${obj}")"
    OBJS+=("${obj}")
    if [[ ! -f "${obj}" || "${src}" -nt "${obj}" ]]; then
        g++ "${CXXFLAGS[@]}" -c "${src}" -o "${obj}" &
        compile_jobs+=($!)
        if (( ${#compile_jobs[@]} >= $(nproc) )); then
            wait "${compile_jobs[0]}"
            compile_jobs=("${compile_jobs[@]:1}")
        fi
    fi
done

for pid in "${compile_jobs[@]}"; do
    wait "${pid}"
done

echo "[build.sh] Compiling and linking sts_trace_runner..."
g++ "${CXXFLAGS[@]}" \
    "${SCRIPT_DIR}/sts_trace_runner.cpp" \
    "${OBJS[@]}" \
    -pthread \
    -o "${OUT_BIN}"

echo "[build.sh] Built ${OUT_BIN} successfully."
