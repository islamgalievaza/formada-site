#!/bin/sh
# Сборка и выкладка Formada на GitHub Pages (ветка gh-pages). Ключ берётся из ~/.github_key и не печатается.
set -e
cd "$(dirname "$0")/.."
ROOT=$(pwd)
export PATH="$HOME/.local/bin:$PATH"
python3 tools/thumbs.py || true  # недостающие копии фото -800 (иначе пустые карточки), 18.12
npx astro build >/dev/null
K=$(cat ~/.github_key)
GHU() { if [ -d /home/user/formada-site/.git ]; then echo "https://github.com/islamgalievaza/$1.git"; else echo "https://x-access-token:$(cat ~/.github_key)@github.com/islamgalievaza/$1.git"; fi; }  # в облаке ключ подставляет прокси GitHub
T=$(mktemp -d)
cp -R dist/. "$T/"
cd "$T"
git init -q -b gh-pages
git add -A
git -c user.name="Azamat Islamgaliev" -c user.email="islamgalievaza@users.noreply.github.com" commit -q -m "Выкладка $(date '+%Y-%m-%d %H:%M')"
git push -q -f "$(GHU formada-site)" gh-pages 2>&1 | sed "s/${K}/***/g"
cd / && rm -rf "$T"
echo "выложено: https://formada.uz"
# сообщить Яндексу/Bing о новых страницах (сработает, когда домен откроется)
sleep 45; (cd "$ROOT" && python3 tools/indexnow.py) || true
