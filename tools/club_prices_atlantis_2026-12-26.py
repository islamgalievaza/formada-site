"""Atlantis Pool (Бухара): цены, часы и адрес из закреплённого поста 31.07.2026, телефон совпал с карточкой."""
import json
P = "src/data/gyms.json"; IG = "https://www.instagram.com/atlantispool.uz/"; POST = "https://www.instagram.com/p/DbdEHpQsEgd/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz): return {"kind": kind, "amount": amount, "source": POST, "checked": "2026-12-26", "note": L(ru, uz)}
gs = json.load(open(P)); g = next(x for x in gs if x["slug"] == "atlantis-pool")
g["instagram"] = IG
g["types"] = ["pool", "gym", "spa"]
g["address"] = L("Бухара, улица Ибрагима Муминова, напротив городского военкомата, ориентир — ресторан «Фатхобод»", "Buxoro, Ibrohim Moʻminov koʻchasi, shahar harbiy komissariyati qarshisida, moʻljal — Fatxobod restorani")
g["hours"] = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "09:00", "close": "22:00"}]
g["prices"] = [
    p("single", 60000, "взрослые, будни, 1 час", "kattalar, ish kunlari, 1 soat"),
    p("single", 40000, "дети, будни, 1 час", "bolalar, ish kunlari, 1 soat"),
    p("single", 100000, "взрослые, будни, 2 часа", "kattalar, ish kunlari, 2 soat"),
    p("single", 70000, "дети, будни, 2 часа", "bolalar, ish kunlari, 2 soat"),
    p("single", 80000, "взрослые, выходные, 1 час", "kattalar, dam olish kunlari, 1 soat"),
    p("single", 50000, "дети, выходные, 1 час", "bolalar, dam olish kunlari, 1 soat"),
    p("single", 120000, "взрослые, выходные, 2 часа", "kattalar, dam olish kunlari, 2 soat"),
    p("single", 80000, "дети, выходные, 2 часа", "bolalar, dam olish kunlari, 2 soat"),
    p("pack", 300000, "бассейн + зал + сауна, 5 посещений по 3 часа", "basseyn + zal + sauna, 3 soatdan 5 marta"),
    p("pack", 400000, "бассейн + зал + сауна, 8 посещений по 3 часа", "basseyn + zal + sauna, 3 soatdan 8 marta"),
    p("pack", 500000, "бассейн + зал + сауна, 15 посещений по 3 часа", "basseyn + zal + sauna, 3 soatdan 15 marta"),
    p("month", 700000, "бассейн + зал + сауна, 30 посещений без ограничения времени", "basseyn + zal + sauna, 30 marta, vaqt cheklovisiz"),
    p("year", 4500000, "бассейн + зал + сауна, без ограничения времени", "basseyn + zal + sauna, vaqt cheklovisiz"),
]
g["priceNote"] = L(
    "С 9:00 до 11:00 два часа стоят как один. VIP на весь день: в будни 130 000 сумов взрослым и 90 000 детям, в выходные 160 000 и 110 000. Цены из поста бассейна в Instagram от 31.07.2026, перед визитом лучше уточнить.",
    "9:00 dan 11:00 gacha ikki soat bir soat narxida. Kun boʻyi VIP: ish kunlari kattalarga 130 000 soʻm, bolalarga 90 000, dam olish kunlari 160 000 va 110 000. Narxlar basseynning Instagramdagi 31.07.2026 postidan, borishdan oldin aniqlab oling.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
