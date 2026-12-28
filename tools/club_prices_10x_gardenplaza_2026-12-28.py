"""10X Gym (Ташкент): часы и акция; Garden Plaza (Бухара): цена бассейна. Ответы в директе 28.12.2026."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
gs = json.load(open(P)); by = {x["slug"]: x for x in gs}
g = by["10x-gym"]
g["hours"] = [
    {"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "08:00", "close": "23:00"},
    {"code": "Su", "days": L("Вс", "Ya"), "open": "09:00", "close": "22:00"},
]
g["priceNote"] = L(
    "Сейчас действует акция 2+1: при покупке двух абонементов третий дают в подарок. Проданные абонементы клуб не возвращает. Полотенце нужно приносить своё.",
    "Hozir 2+1 aksiyasi bor: ikkita abonement olsangiz, uchinchisi sovgʻa. Sotilgan abonementlar qaytarib olinmaydi. Sochiqni oʻzingiz bilan olib kelish kerak.")
g = by["garden-plaza"]; IG = "https://www.instagram.com/garden_plaza_bukhara/"
g["instagram"] = IG
g["prices"] = [{"kind": "single", "amount": 50000, "source": IG, "checked": "2026-12-28", "byClub": True, "note": L("бассейн, 1 час", "basseyn, 1 soat")}]
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
