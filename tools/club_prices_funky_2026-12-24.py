"""Funky Sketchers — директ @formada.uz 23.12.2026: Соцсети/Директ залам/ответы — Funky Sketchers 23.12.md."""
import json
P, D, S = "src/data/gyms.json", "2026-12-23", "https://www.instagram.com/funky.sketchers/"
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": S, "checked": D, "byClub": True, "note": {"ru": ru, "uz": uz}}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "funky-sketchers":
        g["prices"] = [p("pack", 750000, "12 занятий в месяц", "oyiga 12 mashgʻulot"), p("pack", 700000, "8 занятий в месяц", "oyiga 8 mashgʻulot"),
                       p("trial", 100000, "первое занятие", "birinchi mashgʻulot"), p("single", 200000, "разовое занятие", "bir martalik mashgʻulot")]
        g["priceNote"] = {"ru": "Цены для взрослых и детей одинаковые. Ориентиры: кафе Bon!, школа № 110, ЦУМ, метро «Космонавтов».",
                          "uz": "Kattalar va bolalar uchun narx bir xil. Moʻljal: Bon! kafesi, 110-maktab, SUM, «Kosmonavtlar» metrosi."}
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
