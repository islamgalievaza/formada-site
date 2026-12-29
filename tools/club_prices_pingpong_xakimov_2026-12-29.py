"""Ответы в директе 29.12.2026: Ping Pong Dev цены стола, тренера и робота; Xakimov Fit: 500 000 с ограничением по времени."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
gs = json.load(open(P)); by = {x["slug"]: x for x in gs}; IG = "https://www.instagram.com/pingpong_dev/"
def p(kind, amount, ru, uz): return {"kind": kind, "amount": amount, "source": IG, "checked": "2026-12-29", "byClub": True, "note": L(ru, uz)}
g = by["ping-pong-dev"]; assert not g["prices"]
g["prices"] = [
    p("single", 40000, "стол, 1 час, с 11:00 до 17:00", "stol, 1 soat, 11:00 dan 17:00 gacha"),
    p("single", 50000, "стол, 1 час, с 17:00 до 24:00", "stol, 1 soat, 17:00 dan 24:00 gacha"),
    p("trainer", 100000, "индивидуально с тренером, 1 час", "murabbiy bilan individual, 1 soat"),
    p("other", 90000, "занятие с роботом, 1 час", "robot bilan mashgʻulot, 1 soat"),
]
m = by["xakimov-fit-samarkand"]["prices"]; assert len(m) == 1
m[0]["note"] = L("цена от, с ограничением по времени посещения", "boshlangʻich narx, tashrif vaqti cheklangan")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
