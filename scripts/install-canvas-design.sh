#!/usr/bin/env bash
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone --depth=1 https://github.com/anthropics/skills "$tmp/skills"
mkdir -p .claude/skills/canvas-design
cp -r "$tmp/skills/skills/canvas-design/." .claude/skills/canvas-design/
test -s .claude/skills/canvas-design/SKILL.md
