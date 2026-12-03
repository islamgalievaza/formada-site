"""Импорт залов в src/data/gyms.json по правилам скилла fitness-platform.

Использование: python3 -I tools/import_gyms.py import/*.json
- Филиал ищется по slug (бренд + адрес). Повторный импорт не создаёт дублей.
- Пустое значение из нового источника не затирает подтверждённое старое.
- Записи без района или адреса уходят в import/review.json на ручную проверку.
"""
import json, re, sys, pathlib
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "src/data/gyms.json"
REVIEW = ROOT / "import/review.json"
DISTRICTS = {d["slug"]: d for d in json.loads((ROOT / "src/data/districts.json").read_text())}
TYPES = {"gym", "group", "pool", "yoga", "pilates", "boxing", "crossfit"}
KINDS = {"single", "trial", "month", "year"}
DAYS = {"Mo": ("Пн", "Du"), "Tu": ("Вт", "Se"), "We": ("Ср", "Ch"), "Th": ("Чт", "Pa"), "Fr": ("Пт", "Ju"), "Sa": ("Сб", "Sha"), "Su": ("Вс", "Ya")}
TR = dict(zip("абвгдеёжзийклмнопрстуфхцчшщъыьэюяў", ["a","b","v","g","d","e","yo","zh","z","i","y","k","l","m","n","o","p","r","s","t","u","f","h","ts","ch","sh","sch","","y","","e","yu","ya","o"]))

def slugify(s):
    s = "".join(TR.get(c, c) for c in s.lower())
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s)).strip("-")[:60]

def days_label(code):
    """'Mo-Fr' → Пн–Пт, 'Mo,We,Fr' → Пн, Ср, Пт."""
    sep, out_sep = ("-", "–") if "-" in code else (",", ", ")
    parts = code.split(sep)
    if not all(p in DAYS for p in parts):
        return None
    return {"ru": out_sep.join(DAYS[p][0] for p in parts), "uz": out_sep.join(DAYS[p][1] for p in parts)}

def convert(r, today):
    d = r.get("district")
    addr = (r.get("address_ru") or "").strip()
    if d not in DISTRICTS or not addr:
        return None, "нет района или адреса"
    brand = (r.get("brand") or "").strip()
    branch = (r.get("branch") or brand).strip()
    # короткий постоянный адрес страницы: /zal/chekhov-yulduz/
    slug = slugify(branch) if branch != brand else slugify(f"{brand} {d}")
    hours = []
    for h in r.get("hours") or []:
        lab = days_label(h.get("code", ""))
        if lab and re.match(r"^\d\d:\d\d$", h.get("open", "")) and re.match(r"^\d\d:\d\d$", h.get("close", "")):
            hours.append({"code": h["code"], "days": lab, "open": h["open"], "close": h["close"]})
    prices = [{"kind": p["kind"], "amount": int(p["amount"]), "source": p.get("source")}
              for p in r.get("prices") or [] if p.get("kind") in KINDS and isinstance(p.get("amount"), (int, float)) and p["amount"] > 0]
    dz = DISTRICTS[d]
    name_ru = branch if branch != brand else f"{brand}, {dz['ru']}"
    return {
        "slug": slug, "brand": brand,
        "name": {"ru": name_ru, "uz": name_ru if branch != brand else f"{brand}, {dz['uz']}"},
        "district": d, "types": [t for t in r.get("types") or [] if t in TYPES] or ["gym"],
        "address": {"ru": addr, "uz": addr}, "hours": hours,
        "phone": r.get("phone") or None, "bookingUrl": r.get("website") or None, "instagram": r.get("instagram") or None,
        "prices": prices, "source": {"url": r.get("source") or None, "checked": today},
        "confidence": r.get("confidence") or "medium",
    }, None

def merge(old, new):
    """Новые непустые значения дополняют старые; пустые старые не затирают."""
    out = dict(old)
    for k, v in new.items():
        if v in (None, [], {}, ""):
            continue
        if k == "types":
            v = sorted(set(old.get("types") or []) | set(v))
        out[k] = v
    return out

def main(files):
    today = date.today().isoformat()
    existing = {g["slug"]: g for g in json.loads(DATA.read_text()) if not g.get("demo")}
    demo = [g for g in json.loads(DATA.read_text()) if g.get("demo")]
    review, added, updated = [], 0, 0
    for f in files:
        for r in json.loads(pathlib.Path(f).read_text()):
            g, why = convert(r, today)
            if not g:
                review.append({"why": why, "raw": r}); continue
            # тот же филиал из другого источника: тот же бренд и телефон
            digits = re.sub(r"\D", "", g["phone"] or "")[-9:]
            twin = next((s for s, o in existing.items() if digits and o["brand"] == g["brand"]
                         and re.sub(r"\D", "", o.get("phone") or "")[-9:] == digits), None)
            if twin and twin != g["slug"]:
                g["slug"] = twin
            if g["slug"] in existing:
                existing[g["slug"]] = merge(existing[g["slug"]], g); updated += 1
            else:
                existing[g["slug"]] = g; added += 1
    gyms = sorted(existing.values(), key=lambda g: (g["district"], g["brand"], g["slug"]))
    DATA.write_text(json.dumps(demo + gyms, ensure_ascii=False, indent=1))
    REVIEW.write_text(json.dumps(review, ensure_ascii=False, indent=1))
    by = {}
    for g in gyms: by[g["district"]] = by.get(g["district"], 0) + 1
    print(f"новых {added}, обновлено {updated}, на проверку {len(review)}, всего {len(gyms)}")
    print("по районам:", dict(sorted(by.items(), key=lambda x: -x[1])))

if __name__ == "__main__":
    main(sys.argv[1:])
