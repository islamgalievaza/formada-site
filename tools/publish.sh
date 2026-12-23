#!/bin/sh
# Безопасная выкладка из автозадач: одна выкладка за раз (замок), сборка, деплой, коммит только указанных файлов, push.
# Запуск: sh tools/publish.sh "Сообщение коммита" файл1 файл2 ...
set -e
cd "$(dirname "$0")/.."
L=/tmp/formada-publish.lock; n=0
until mkdir "$L" 2>/dev/null; do n=$((n+1)); [ $n -gt 60 ] && { echo "замок занят >10 мин"; exit 1; }; sleep 10; done
trap 'rmdir "$L"' EXIT
MSG="$1"; shift
export PATH="$HOME/.local/bin:$PATH"
npx astro build >/dev/null
python3 - <<'PY'
import os,re,glob
D='dist';bad=set()
for f in glob.glob(D+'/**/*.html',recursive=True):
  for u in re.findall(r'href="(/(?:ru|uz)/[^"#?]*)"',open(f,encoding='utf-8').read()):
    if not os.path.exists(D+u+('index.html' if u.endswith('/') else '')): bad.add(u)
if bad: print('битые ссылки:', sorted(bad)); raise SystemExit(1)
PY
# плитки статей: текст не должен вылезать за центральную зону (на сайте их режут по центру)
if python3 -c 'import PIL' 2>/dev/null; then python3 tools/tile-check.py dist
elif command -v uv >/dev/null; then uv run -q --with pillow python tools/tile-check.py dist
else echo "ВНИМАНИЕ: нет Pillow — плитки не проверены"; fi
# 23.12: сбой выкладки не прячем. Коммит в main всё равно отправляем (его подхватит следующая выкладка), но в конце честно выходим с ошибкой.
DL=$(mktemp); DEPLOYED=1
sh tools/deploy.sh >"$DL" 2>&1 || DEPLOYED=
if [ -n "$DEPLOYED" ]; then tail -2 "$DL"; else tail -15 "$DL"; fi
rm -f "$DL"
[ $# -gt 0 ] && git add "$@" && git -c user.name="Azamat Islamgaliev" -c user.email="islamgalievaza@users.noreply.github.com" commit -q -m "$MSG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || true
GHU() { if [ -d /home/user/formada-site/.git ]; then echo "https://github.com/islamgalievaza/$1.git"; else echo "https://x-access-token:$(cat ~/.github_key)@github.com/islamgalievaza/$1.git"; fi; }  # в облаке ключ подставляет прокси GitHub
K=$(cat ~/.github_key); U="$(GHU formada-site)"
# Сначала забрать чужие коммиты (на ноутбуке у main нет upstream — простой git pull молча ничего не делает), потом отправить; при гонке — ещё раз.
for t in 1 2 3; do
  git pull -q --rebase --autostash "$U" main 2>&1 | sed "s/${K}/***/g"
  if [ -d .git/rebase-merge ] || [ -d .git/rebase-apply ]; then git rebase --abort; echo "КОНФЛИКТ — не отправлено, разобрать вручную"; exit 1; fi
  git push -q "$U" HEAD:main 2>&1 | sed "s/${K}/***/g"
  [ "$(git ls-remote "$U" refs/heads/main | cut -c1-40)" = "$(git rev-parse HEAD)" ] && break
  [ $t = 3 ] && { echo "push не прошёл за 3 попытки"; exit 1; }; sleep 5
done
[ -n "$DEPLOYED" ] || { echo "НЕ ОПУБЛИКОВАНО: коммит в main есть, но сайт не обновился — повторить: sh tools/deploy.sh"; exit 1; }
echo "опубликовано"
