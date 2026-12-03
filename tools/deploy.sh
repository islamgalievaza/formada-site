#!/bin/sh
# Сборка и выкладка Formada на GitHub Pages (ветка gh-pages). Ключ берётся из ~/.github_key и не печатается.
set -e
cd "$(dirname "$0")/.."
export PATH="$HOME/.local/bin:$PATH"
npx astro build >/dev/null
K=$(cat ~/.github_key)
T=$(mktemp -d)
cp -R dist/. "$T/"
cd "$T"
git init -q -b gh-pages
git add -A
git -c user.name="Azamat Islamgaliev" -c user.email="islamgalievaza@users.noreply.github.com" commit -q -m "Выкладка $(date '+%Y-%m-%d %H:%M')"
git push -q -f "https://x-access-token:${K}@github.com/islamgalievaza/formada-site.git" gh-pages 2>&1 | sed "s/${K}/***/g"
cd / && rm -rf "$T"
echo "выложено: https://formada.uz"
