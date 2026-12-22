"""Блюда сетей кафе Ташкента из базы бота → src/data/cafes.json.
Источник: Бот-тренер/docs/Кафе Ташкента v<версия>.json (вес из меню сети, КБЖУ — официально или оценка редакции по составу).
Запуск: python3 -I tools/import_cafes.py
"""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = sorted((ROOT.parents[1] / "Бот-тренер" / "docs").glob("Кафе Ташкента v*.json"))[-1]
TR = dict(zip("абвгдеёжзийклмнопрстуфхцчшщъыьэюя", ["a","b","v","g","d","e","yo","zh","z","i","y","k","l","m","n","o","p","r","s","t","u","f","h","ts","ch","sh","sch","","y","","e","yu","ya"]))
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", "".join(TR.get(c, c) for c in s.lower()))).strip("-")
rows = json.loads(SRC.read_text(encoding="utf-8"))
chains = {}
for d in rows:
    if not d.get("grams") or not d.get("kcal"):
        continue
    c = chains.setdefault(d["chain"], {"chain": d["chain"], "slug": slug(d["chain"]), "site": None, "dishes": []})
    if d.get("source_url") and not c["site"]:
        c["site"] = re.match(r"https?://[^/]+", d["source_url"]).group(0)
    c["dishes"].append({k: d.get(k) for k in ("name", "grams", "kcal", "protein", "fat", "carbs", "src", "source_url", "note")})
out = sorted(chains.values(), key=lambda c: -len(c["dishes"]))
for c in out:
    c["dishes"].sort(key=lambda x: x["kcal"])
# сети, которые приходят не из базы бота (Bellissimo — tools/import_menus.py), не терять
prev = json.loads((ROOT / "src/data/cafes.json").read_text(encoding="utf-8"))["chains"]
out += [c for c in prev if c["slug"] not in {x["slug"] for x in out}]
(ROOT / "src/data/cafes.json").write_text(json.dumps({"source": SRC.name, "checked": "2026-12-01", "chains": out}, ensure_ascii=False, indent=1), encoding="utf-8")
print(SRC.name, "→", len(out), "сетей,", sum(len(c["dishes"]) for c in out), "блюд")
