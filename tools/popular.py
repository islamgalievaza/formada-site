"""«Читают сейчас»: самые читаемые статьи журнала по Яндекс Метрике → src/data/popular.json.

  python3 -I tools/popular.py            — взять просмотры статей за 7 дней и записать файл
  python3 -I tools/popular.py --days 30  — за 30 дней

Ключ Метрики — ~/.metrika_key (не печатается). Нет ключа или Метрика не ответила — файл не трогаем,
главная тогда берёт свежие важные статьи (см. src/pages/[lang]/index.astro, popularFor).
В файле только адреса статей по порядку, без цифр просмотров.
Запускать перед сборкой (облако / пульт раз в час), файл коммитить вместе с правкой.
"""
import json, pathlib, re, sys, urllib.parse, urllib.request
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "src" / "data" / "popular.json"
METRIKA_ID = "114853821"
days = int(sys.argv[sys.argv.index("--days") + 1]) if "--days" in sys.argv else 7

key_file = pathlib.Path.home() / ".metrika_key"
if not key_file.exists():
    print("нет ~/.metrika_key — popular.json не обновлён"); sys.exit(0)
p = {"ids": METRIKA_ID, "accuracy": "full", "metrics": "ym:pv:pageviews", "dimensions": "ym:pv:URLPath",
     "date1": f"{days - 1}daysAgo", "date2": "today", "sort": "-ym:pv:pageviews", "limit": 1000,
     "filters": "ym:pv:URLPath=~'^/(ru|uz)/zhurnal/[a-z0-9-]+/?$'"}
req = urllib.request.Request("https://api-metrika.yandex.net/stat/v1/data?" + urllib.parse.urlencode(p),
                             headers={"Authorization": "OAuth " + key_file.read_text().strip()})
try:
    data = json.load(urllib.request.urlopen(req, timeout=60))["data"]
except Exception as e:
    print("Метрика не ответила:", type(e).__name__, "— popular.json не обновлён"); sys.exit(0)

out = {"updated": date.today().isoformat(), "days": days, "ru": [], "uz": []}
for r in data:
    m = re.match(r"^/(ru|uz)/zhurnal/([a-z0-9-]+)/?$", r["dimensions"][0].get("name") or "")
    if m and m.group(2) not in out[m.group(1)] and len(out[m.group(1)]) < 15:
        out[m.group(1)].append(m.group(2))
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(f"popular.json: ru {len(out['ru'])}, uz {len(out['uz'])} статей за {days} дн.")
