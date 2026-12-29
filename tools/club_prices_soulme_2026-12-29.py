"""Soul Me (Ташкент), ответ в директе 29.12.2026: 12 занятий 1 000 000, 8 занятий 900 000, пробное 100 000, разовое 125 000."""
import json
P = "src/data/gyms.json"; IG = "https://www.instagram.com/soulme.uz/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz): return {"kind": kind, "amount": amount, "source": IG, "checked": "2026-12-29", "byClub": True, "note": L(ru, uz)}
gs = json.load(open(P)); g = next(x for x in gs if x["slug"] == "soul-me"); assert not g["prices"]
g["instagram"] = IG
g["address"] = L("Ташкент, улица Шарафабад, 15, ЖК Imperial, блок Б2, цокольный этаж", "Toshkent, Sharafabad koʻchasi, 15, Imperial turar joy majmuasi, B2 blok, sokol qavati")
g["prices"] = [p("pack", 1000000, "12 занятий", "12 mashgʻulot"), p("pack", 900000, "8 занятий", "8 mashgʻulot"),
               p("trial", 100000, "пробное занятие", "sinov mashgʻuloti"), p("single", 125000, "разовое занятие", "bir martalik mashgʻulot")]
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
