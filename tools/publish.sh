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
sh tools/deploy.sh | tail -2
[ $# -gt 0 ] && git add "$@" && git -c user.name="Azamat Islamgaliev" -c user.email="islamgalievaza@users.noreply.github.com" commit -q -m "$MSG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || true
GHU() { if [ -d /home/user/formada-site/.git ]; then echo "https://github.com/islamgalievaza/$1.git"; else echo "https://x-access-token:$(cat ~/.github_key)@github.com/islamgalievaza/$1.git"; fi; }  # в облаке ключ подставляет прокси GitHub
K=$(cat ~/.github_key); git push -q "$(GHU formada-site)" main 2>&1 | sed "s/${K}/***/g"
echo "опубликовано"
