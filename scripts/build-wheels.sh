#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DIST="${ROOT}/dist"

mkdir -p "${DIST}"

echo "==> Vendoring deepeval"
bash "${ROOT}/scripts/vendor-deepeval.sh"

echo "==> Applying deepeval patches"
bash "${ROOT}/scripts/apply-patches.sh"

echo "==> Building pyodide-otel-stubs wheel"
VENV="${ROOT}/.venv-build"
if [[ ! -d "${VENV}" ]]; then
  python3 -m venv "${VENV}"
fi
# shellcheck disable=SC1091
source "${VENV}/bin/activate"
python -m pip install --quiet --upgrade pip build
python -m build "${ROOT}/packages/pyodide-otel-stubs" --outdir "${DIST}"

echo "==> Building patched deepeval wheel"
python -m build "${ROOT}/vendor/deepeval" --outdir "${DIST}"

echo "Built wheels:"
ls -1 "${DIST}"/*.whl
