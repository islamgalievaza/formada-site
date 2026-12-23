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
U="$(GHU formada-site)"
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
cp -R dist/. "$T/"
cd "$T"
git init -q -b gh-pages
# 23.12: берём список файлов прошлой выкладки (без содержимого) — тогда отправляются только изменения, а не весь сайт (1,5 ГБ).
git -c credential.helper= fetch -q --depth 1 --filter=blob:none "$U" gh-pages:refs/remotes/pages 2>/dev/null || echo "прошлая выкладка не прочиталась — отправляю сайт целиком"
git add -A
git -c user.name="Azamat Islamgaliev" -c user.email="islamgalievaza@users.noreply.github.com" commit -q -m "Выкладка $(date '+%Y-%m-%d %H:%M')"
NEW=$(git rev-parse HEAD)
# 23.12: раньше обрыв отправки не замечали и писали «выложено». Теперь проверяем код отправки, до 3 попыток.
ok=; t=0
while [ $t -lt 3 ]; do t=$((t+1))
  if git push -q -f "$U" gh-pages >.git/push.log 2>&1; then ok=1; break; fi
  sed "s/${K}/***/g" .git/push.log || true
  # отправка могла дойти, а ответ потеряться — сверяем
  [ "$(git ls-remote "$U" refs/heads/gh-pages 2>/dev/null | cut -c1-40)" = "$NEW" ] && { ok=1; break; }
  echo "отправка сайта не прошла (попытка $t из 3)"; [ $t = 3 ] || sleep 10
done
cd "$ROOT"
[ -n "$ok" ] || { echo "НЕ ВЫЛОЖЕНО: сайт на хостинге прежний"; exit 1; }
echo "выложено: https://formada.uz"
# сообщить Яндексу/Bing о новых страницах (сработает, когда домен откроется)
sleep 45; (cd "$ROOT" && python3 tools/indexnow.py) || true
