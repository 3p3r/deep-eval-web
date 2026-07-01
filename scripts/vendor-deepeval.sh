#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENDOR="${ROOT}/vendor/deepeval"
VERSION="${DEEPEVAL_VERSION:-4.0.7}"
MARKER="${VENDOR}/.vendor-version"
ARCHIVE_URL="https://github.com/confident-ai/deepeval/archive/refs/tags/v${VERSION}.tar.gz"

force=false
if [[ "${1:-}" == "--force" ]]; then
  force=true
fi

if [[ "${force}" != "true" && -f "${MARKER}" && "$(cat "${MARKER}")" == "${VERSION}" && -f "${VENDOR}/pyproject.toml" ]]; then
  echo "deepeval v${VERSION} already vendored at ${VENDOR}"
  exit 0
fi

echo "==> Downloading deepeval v${VERSION}"
tmpdir="$(mktemp -d)"
trap 'rm -rf "${tmpdir}"' EXIT

curl -fsSL "${ARCHIVE_URL}" -o "${tmpdir}/deepeval.tar.gz"
tar -xzf "${tmpdir}/deepeval.tar.gz" -C "${tmpdir}"

rm -rf "${VENDOR}"
mkdir -p "${ROOT}/vendor"
mv "${tmpdir}/deepeval-${VERSION}" "${VENDOR}"
echo "${VERSION}" > "${MARKER}"
echo "Vendored deepeval v${VERSION} to ${VENDOR}"
