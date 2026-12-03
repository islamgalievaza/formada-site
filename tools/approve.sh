#!/bin/sh
# Одобрить черновик: tools/approve.sh <slug> [ru|uz]  → draft: false
set -e
cd "$(dirname "$0")/.."
f="src/content/articles/${2:-ru}/$1.md"
[ -f "$f" ] || { echo "нет файла $f"; exit 1; }
sed -i '' 's/^draft: true$/draft: false/' "$f" && grep -n '^draft:' "$f"
