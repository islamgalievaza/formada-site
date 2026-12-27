"""Mamont Fitness (Бухара), 10X Gym, Lady Fit Beruniy, адрес Zufa Fitness (Ташкент): ответы клубов в директе 26–27.12.2026."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
def mk(src):
    return lambda kind, amount, ru, uz: {"kind": kind, "amount": amount, "source": src, "checked": "2026-12-27", "byClub": True, "note": L(ru, uz)}
gs = json.load(open(P)); by = {x["slug"]: x for x in gs}

g = by["mamont-fitness"]; IG = "https://www.instagram.com/mamont.fitness/"; p = mk(IG)
g["instagram"] = IG
g["hours"] = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "08:00", "close": "23:00"}]
g["prices"] = [
    p("month", 480000, "VIP, 30 дней", "VIP, 30 kun"),
    p("month", 350000, "Lite, 15 дней", "Lite, 15 kun"),
    p("3m", 1300000, "VIP, 90 дней", "VIP, 90 kun"),
    p("3m", 900000, "Lite, 45 дней", "Lite, 45 kun"),
    p("6m", 2220000, "VIP, 180 дней", "VIP, 180 kun"),
    p("6m", 1700000, "Lite, 90 дней", "Lite, 90 kun"),
    p("year", 3100000, "VIP, 364 дня", "VIP, 364 kun"),
    p("year", 2650000, "Lite, 182 дня", "Lite, 182 kun"),
]
g["priceNote"] = L(
    "Сауна и кроссфит входят в абонемент. Компании от 5 человек дают скидку 10%, от 10 человек 15%, от 20 человек 25%.",
    "Sauna va krossfit abonementga kiradi. 5 kishidan boshlab 10%, 10 kishidan 15%, 20 kishidan 25% chegirma bor.")

g = by["10x-gym"]; IG = "https://www.instagram.com/10x_gym_/"; p = mk(IG)
g["instagram"] = IG
g["address"] = L("Ташкент, массив Куйлюк-5, между домами 7 и 8, здание Havas", "Toshkent, Qoʻyliq-5 massivi, 7- va 8-uylar orasida, Havas binosi")
g["prices"] = [
    p("single", 30000, "с 8:00 до 17:00", "8:00 dan 17:00 gacha"),
    p("single", 40000, "с 17:00 до 23:00", "17:00 dan 23:00 gacha"),
    p("month_day", 200000, "12 посещений, с 8:00 до 17:00", "12 marta, 8:00 dan 17:00 gacha"),
    p("month", 300000, "12 посещений, с 17:00 до 23:00", "12 marta, 17:00 dan 23:00 gacha"),
    p("month", 350000, "VIP, в любое время", "VIP, istalgan vaqtda"),
    p("3m", 650000, "по 12 посещений в месяц, с 8:00 до 23:00", "oyiga 12 marta, 8:00 dan 23:00 gacha"),
    p("6m", 1500000, "VIP", "VIP"),
    p("year", 2500000, "VIP", "VIP"),
    p("women_month", 200000, "женский абонемент", "ayollar uchun abonement"),
    p("3m", 400000, "женский абонемент", "ayollar uchun abonement"),
    p("6m", 700000, "женский абонемент, VIP", "ayollar uchun abonement, VIP"),
    p("year", 1200000, "женский абонемент, VIP", "ayollar uchun abonement, VIP"),
    p("trainer", 50000, "одна тренировка с тренером", "murabbiy bilan bitta mashgʻulot"),
    p("trainer", 600000, "тренер на месяц", "murabbiy, 1 oyga"),
]
g["priceNote"] = L(
    "Проданные абонементы клуб не возвращает. Полотенце нужно приносить своё.",
    "Sotilgan abonementlar qaytarib olinmaydi. Sochiqni oʻzingiz bilan olib kelish kerak.")

g = by["lady-fit-beruniy"]; IG = "https://www.instagram.com/lady_fit_uz/"; p = mk(IG)
g["instagram"] = IG
g["prices"] = [
    p("month", 600000, "абонемент на месяц", "1 oylik abonement"),
    p("single", 120000, "разовое посещение", "bir martalik kirish"),
]

g = by["zufa-fitness"]
g["address"] = L("Ташкент, Янгихаётский район, махалля Янги Умид, спортивный центр, 2-й этаж, ориентир Evos",
                 "Toshkent, Yangihayot tumani, Yangi Umid mahallasi, Sport markazi, 2-qavat, moʻljal Evos")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
