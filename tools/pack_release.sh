#!/usr/bin/env bash
# Pack bbgtalk-writing as a private release zip (no .git history).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
REPO_ROOT="$(cd "$ROOT/../../.." && pwd)"
VERSION="$(grep -E '^\s*version:' "$ROOT/SKILL.md" | head -1 | sed -E 's/.*"([^"]+)".*/\1/')"
VERSION="${VERSION:-0.0.0}"
NAME="bbgtalk-writing"
OUT_DIR="${REPO_ROOT}/dist"
STAGE="${OUT_DIR}/.stage-${NAME}"
ZIP="${OUT_DIR}/${NAME}-${VERSION}.zip"

mkdir -p "$OUT_DIR"
rm -rf "$STAGE"
mkdir -p "$STAGE/${NAME}"

# Copy skill tree with find (no rsync dependency)
(
  cd "$ROOT"
  find . -type f \
    ! -path './__pycache__/*' \
    ! -name '*.pyc' \
    ! -name '*.pyo' \
    ! -name '.DS_Store' \
    ! -path './.git/*' \
    -print0 |
    while IFS= read -r -d '' f; do
      dest="$STAGE/${NAME}/${f#./}"
      mkdir -p "$(dirname "$dest")"
      cp -a "$f" "$dest"
    done
)

rm -f "$ZIP"
(
  cd "$STAGE"
  zip -r -q "$ZIP" "$NAME"
)

rm -rf "$STAGE"
echo "Packed private release: $ZIP"
echo "Do NOT upload to a public repository. See ${NAME}/LICENSE"
ls -lh "$ZIP"
