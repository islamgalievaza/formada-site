"""Что ищут люди: подсказки Google по нашим темам (ru + uz) и есть ли у Formada ответ.
Запуск: python3 -I tools/monitor/questions.py → Портал/Мониторинг/<дата> что ищут.md
Подсказки — это реальные частые запросы, но без цифр частоты; это список идей, а не статистика.
"""
import json, re, urllib.request, urllib.parse, datetime as dt, pathlib
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = (lambda p: p if (p / "cloud").is_dir() or not pathlib.Path("/home/user/formada-portal").is_dir() else pathlib.Path("/home/user/formada-portal"))(HERE.parents[2]) / "Мониторинг"
SEEDS = {
    "ru": ["калорийность ", "сколько калорий в ", "калории в ", "как похудеть ", "похудеть за ", "диета для ",
           "зал ташкент ", "фитнес ташкент ", "спортзал ", "бассейн ташкент ", "йога ташкент ", "бег ташкент ",
           "марафон ташкент ", "шахматы ташкент ", "секции для детей ташкент ", "сколько стоит абонемент ",
           "белок в ", "что съесть ", "тренировка дома ", "рамадан ", "навруз "],
    "uz": ["kaloriya ", "ozish uchun ", "sport zal ", "fitnes ", "toshkent sport ", "parhez ", "oqsil "],
}
UA = "Mozilla/5.0 (FormadaMonitor; editorial research)"
STOP = {"одном", "одной", "одна", "один", "грамм", "100", "для", "как", "что", "это", "без", "при"}

def suggest(q, lang):
    u = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode({"client": "firefox", "hl": lang, "gl": "uz", "q": q})
    return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=15).read().decode("utf-8", "replace"))[1]

def covered_words():
    words = set()
    for f in (ROOT / "src/data").glob("*.json"):
        words |= {w.lower() for w in re.findall(r"[А-Яа-яЁёA-Za-zʻ']{4,}", f.read_text(encoding="utf-8"))}
    for f in (ROOT / "src/content/articles").rglob("*.md"):
        words |= {w.lower() for w in re.findall(r"[А-Яа-яЁёA-Za-zʻ']{4,}", f.read_text(encoding="utf-8")[:600])}
    return words

def main():
    have = covered_words()
    rows = []
    for lang, seeds in SEEDS.items():
        for s in seeds:
            try:
                for q in suggest(s, lang):
                    tail = [w for w in re.findall(r"[А-Яа-яЁёA-Za-zʻ']{3,}", q.lower()) if w not in s.lower() and w not in STOP]
                    blob = " ".join(have)
                    hit = all(w[:max(3, len(w) - 2)] in blob for w in tail) if tail else False
                    rows.append((s.strip(), q, hit))
            except Exception as e:
                rows.append((s.strip(), f"(ошибка: {e})", True))
    today = dt.datetime.now(dt.timezone(dt.timedelta(hours=5))).strftime("%Y-%m-%d")
    OUT.mkdir(parents=True, exist_ok=True)
    gaps = [r for r in rows if not r[2]]
    lines = [f"# Что ищут люди — {today}", "", f"Подсказок Google: {len(rows)}. Похоже, ответа у нас нет: {len(gaps)}. Проверка грубая — по словам, не по смыслу.", "", "## Нет ответа на сайте", ""]
    lines += [f"- {q}  _(из «{s}»)_" for s, q, _ in gaps]
    lines += ["", "## Похоже, уже есть", ""] + [f"- {q}" for s, q, h in rows if h]
    (OUT / f"{today} что ищут.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"подсказок {len(rows)}, без ответа {len(gaps)}")
    for s, q, _ in gaps[:25]:
        print("  ", q)

if __name__ == "__main__":
    main()
