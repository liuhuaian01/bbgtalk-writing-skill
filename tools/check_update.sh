#!/usr/bin/env bash
# Compare local bbgtalk-writing version with upstream GitHub main.
# Exit: 0 up-to-date | 1 update available | 2 check failed
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SKILL="$ROOT/SKILL.md"
SOURCE_DEFAULT="https://github.com/liuhuaian01/bbgtalk-writing-skill"
RAW_SKILL_DEFAULT="https://raw.githubusercontent.com/liuhuaian01/bbgtalk-writing-skill/main/SKILL.md"

local_version() {
  grep -E '^\s*version:' "$SKILL" | head -1 | sed -E 's/.*"([^"]+)".*/\1/'
}

remote_raw_url() {
  local src
  src="$(grep -E '^\s*source:' "$SKILL" | head -1 | sed -E 's/.*"([^"]+)".*/\1/' || true)"
  if [[ -z "${src:-}" ]]; then
    src="$SOURCE_DEFAULT"
  fi
  # https://github.com/owner/repo[/...] -> raw main SKILL.md
  if [[ "$src" =~ ^https://github.com/([^/]+)/([^/#]+) ]]; then
    echo "https://raw.githubusercontent.com/${BASH_REMATCH[1]}/${BASH_REMATCH[2]%.git}/main/SKILL.md"
  else
    echo "$RAW_SKILL_DEFAULT"
  fi
}

semver_gt() {
  # return 0 if $1 > $2
  local a b
  a="$(echo "$1" | tr -d 'v')"
  b="$(echo "$2" | tr -d 'v')"
  [[ "$(printf '%s\n%s\n' "$a" "$b" | sort -V | tail -1)" == "$a" && "$a" != "$b" ]]
}

LOCAL="$(local_version)"
LOCAL="${LOCAL:-0.0.0}"
URL="$(remote_raw_url)"

TMP="$(mktemp)"
trap 'rm -f "$TMP"' EXIT

if ! curl -fsSL --max-time 15 "$URL" -o "$TMP"; then
  echo "bbgtalk-writing: update check failed (network). Local=$LOCAL" >&2
  exit 2
fi

REMOTE="$(grep -E '^\s*version:' "$TMP" | head -1 | sed -E 's/.*"([^"]+)".*/\1/')"
REMOTE="${REMOTE:-0.0.0}"

echo "bbgtalk-writing: local=$LOCAL upstream=$REMOTE"

if semver_gt "$REMOTE" "$LOCAL"; then
  echo "Update available: $LOCAL -> $REMOTE"
  echo "Changelog: https://github.com/liuhuaian01/bbgtalk-writing-skill/blob/main/CHANGELOG.md"
  echo "Update (git install):"
  echo "  cd <this-skill-dir> && git fetch --tags origin && git pull --ff-only origin main"
  echo "If you customized style/columns|preferences|sources, back them up first or merge manually."
  exit 1
fi

echo "Up to date."
exit 0
