"""Gladiator Gym (Ташкент, Юнусабад), автоответ клуба в директе 29.12.2026. Разовое, тренер и дни работы уточняем."""
import json
P = "src/data/gyms.json"; IG = "https://www.instagram.com/gladiatorgym.uz/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz): return {"kind": kind, "amount": amount, "source": IG, "checked": "2026-12-29", "byClub": True, "note": L(ru, uz)}
gs = json.load(open(P)); g = next(x for x in gs if x["slug"] == "trenajerniy-zal-gladiator"); assert not g["prices"]
g["instagram"] = IG
D = ("вход с 06:00 до 16:00", "kirish 06:00 dan 16:00 gacha"); N = ("вход с 16:00 до 00:00", "kirish 16:00 dan 00:00 gacha")
V = lambda s: ("VIP, " + s[0], "VIP, " + s[1])
g["prices"] = [p("month", 300000, *D), p("month", 400000, *N), p("3m", 700000, *D), p("3m", 850000, *N),
               p("6m", 1200000, *D), p("6m", 1400000, *N), p("year", 2200000, *D), p("year", 2500000, *N),
               p("other", 450000, *V(D)), p("other", 550000, *V(N))]
g["priceNote"] = L("Цена зависит от времени посещения: до 16:00 дешевле.", "Narx tashrif vaqtiga bogʻliq: 16:00 gacha arzonroq.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
