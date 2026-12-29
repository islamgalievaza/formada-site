"""29.12.2026, ответы в директе. Underground на Лабзаке: цены и адрес. Men's Fit на Шерози: цены и часы мужского зала,
разовое, выходной. Soul Me: часы. Карточку Underground нашли по телефону 99 840 24 74 из профиля клуба."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
def mk(ig): return lambda kind, amount, ru, uz: {"kind": kind, "amount": amount, "source": ig, "checked": "2026-12-29", "byClub": True, "note": L(ru, uz)}
def sat(o, c): return [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": o, "close": c}]
gs = json.load(open(P)); by = {x["slug"]: x for x in gs}
g = by["underground-gym-labzak"]; ig = "https://www.instagram.com/underground__gym/"; p = mk(ig)
g["instagram"] = ig
g["address"] = L("Ташкент, улица Лабзак, 95", "Toshkent, Labzak koʻchasi, 95")
g["prices"] = [p("month", 500000, "абонемент на месяц", "bir oylik abonement"),
               p("single", 50000, "разовое посещение", "bir martalik tashrif"),
               p("year", 3000000, "годовой абонемент с тренером", "murabbiy bilan yillik abonement")]
g = by["mens-fit-lady-fit"]; p = mk("https://www.instagram.com/lady_fit_uz/")
g["hours"] = sat("06:00", "23:00")
g["prices"] = [x for x in g["prices"] if x["kind"] != "single" and "Men's Fit" not in x["note"]["ru"]] + [
    p("month", 600000, "Men's Fit, дневной", "Men's Fit, kunduzgi"),
    p("month", 700000, "Men's Fit, вечерний", "Men's Fit, kechki"),
    p("single", 150000, "разовое посещение", "bir martalik tashrif")]
g["priceNote"] = L("Мужской зал работает с 06:00 до 23:00, женский с 08:00 до 21:00. Воскресенье выходной. Абонемент женского зала на 3 дня в неделю, дни выбираете сами.",
                   "Erkaklar zali 06:00 dan 23:00 gacha, ayollar zali 08:00 dan 21:00 gacha ishlaydi. Yakshanba dam olish kuni. Ayollar zali abonementi haftada 3 kunga, kunlarni oʻzingiz tanlaysiz.")
by["soul-me"]["hours"] = sat("09:00", "21:00")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
