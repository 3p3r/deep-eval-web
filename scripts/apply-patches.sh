#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENDOR="${ROOT}/vendor/deepeval"
PATCH_DIR="${ROOT}/patches/deepeval"
MARKER="${VENDOR}/.patch-applied"

if [[ ! -f "${VENDOR}/pyproject.toml" ]]; then
  echo "vendor/deepeval missing; run: npm install (or bash scripts/vendor-deepeval.sh)" >&2
  exit 1
fi

patch_hash() {
  if compgen -G "${PATCH_DIR}"/*.patch > /dev/null; then
    cat "${PATCH_DIR}"/*.patch | sha256sum | awk '{print $1}'
  else
    echo "none"
  fi
}

current_hash="$(patch_hash)"

if [[ -f "${MARKER}" && "$(cat "${MARKER}")" == "${current_hash}" ]]; then
  echo "Patches already applied at ${VENDOR}"
  exit 0
fi

if [[ -f "${MARKER}" && "$(cat "${MARKER}")" != "${current_hash}" ]]; then
  echo "Patch set changed; refreshing vendor tree..."
  bash "${ROOT}/scripts/vendor-deepeval.sh" --force
fi

for patch in "${PATCH_DIR}"/*.patch; do
  [[ -f "${patch}" ]] || continue
  echo "Applying $(basename "${patch}")..."
  patch -p1 --forward --batch < "${patch}" -d "${VENDOR}"
done

echo "${current_hash}" > "${MARKER}"
echo "Patches applied successfully."
