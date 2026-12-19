#!/usr/bin/env bash
# Install academic-paper-review skill into the user-level Claude Code skills directory.
# Usage: bash scripts/install.sh [--copy]
set -euo pipefail
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET_DIR="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
mkdir -p "$TARGET_DIR"
LINK="$TARGET_DIR/academic-paper-review"
if [[ "${1:-}" == "--copy" ]]; then
  rm -rf "$LINK"
  cp -r "$REPO_DIR" "$LINK"
  echo "Copied skill to $LINK"
else
  ln -sfn "$REPO_DIR" "$LINK"
  echo "Linked $LINK -> $REPO_DIR"
fi
echo "Run self-check: python3 \"$REPO_DIR/scripts/self_check.py\""
