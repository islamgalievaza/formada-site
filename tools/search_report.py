#!/usr/bin/env python3
"""Отчёт «что ищут на formada.uz» за 7 дней из Яндекс Метрики → в @check_formada_bot.
Запросы без результата и запросы, после которых ничего не открыли, = темы для статей.
Ключ Метрики (OAuth-токен) лежит в ~/.metrika_key, не печатается. Запуск: python3 -I tools/search_report.py [--dry]
"""
import json, pathlib, subprocess, sys, urllib.parse, urllib.request, html
from collections import Counter

ID = 114853821
KEY = pathlib.Path.home() / ".metrika_key"
REVIEW = pathlib.Path(__file__).resolve().parents[2] / "review" / "tools" / "review.py"

def rows():
    q = {"ids": ID, "date1": "7daysAgo", "date2": "today", "metrics": "ym:s:visits", "limit": 10000,
         "dimensions": "ym:s:paramsLevel1,ym:s:paramsLevel2,ym:s:paramsLevel3,ym:s:paramsLevel4",
         "filters": "ym:s:paramsLevel1=='search'"}
    r = urllib.request.Request("https://api-metrika.yandex.net/stat/v1/data?" + urllib.parse.urlencode(q),
                               headers={"Authorization": "OAuth " + KEY.read_text().strip()})
    for x in json.load(urllib.request.urlopen(r, timeout=60))["data"]:
        yield [d.get("name") or "" for d in x["dimensions"]], int(x["metrics"][0])

def main():
    if not KEY.exists():
        print("нет ~/.metrika_key — нужен OAuth-токен Метрики (права «Получение статистики»)"); return 1
    zero, found, opened = Counter(), Counter(), Counter()
    for (_, lang, kind, val), n in rows():
        key = f"{val}" + (" (uz)" if lang == "uz" else "")
        if kind == "ноль": zero[key] += n
        elif kind == "нашлось": found[key] += n
        elif kind == "открыли": opened[key] += n
    blind = Counter({k: v for k, v in found.items() if k not in opened})
    e = html.escape
    top = lambda c, n=15: "\n".join(f"• {e(k)} — {v}" for k, v in c.most_common(n)) or "—"
    text = (f"<b>Что искали на сайте за 7 дней</b>\nВсего запросов: {sum(zero.values()) + sum(found.values())}\n\n"
            f"<b>Не нашли ничего</b> (темы для статей и страниц):\n{top(zero)}\n\n"
            f"<b>Нашли, но ничего не открыли</b> (выдача не то):\n{top(blind, 10)}\n\n"
            f"<b>Чаще всего ищут</b>:\n{top(found + zero, 10)}")
    if "--dry" in sys.argv: print(text); return 0
    subprocess.run([sys.executable, "-I", str(REVIEW), "notify", text], check=True)
    return 0

if __name__ == "__main__":
    sys.exit(main())
