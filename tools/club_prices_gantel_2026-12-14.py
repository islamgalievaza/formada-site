"""Цены Gantel Fitness из директа @formada.uz 14.12.2026 (ответ клуба, дословно — Соцсети/Директ залам/ответы — Gantel Fitness 14.12.md)."""
import json, sys
P = "src/data/gyms.json"
IG = "https://instagram.com/top_gym_uz"
D = "2026-12-14"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, note=None):
    r = {"kind": kind, "amount": amount, "source": IG, "checked": D, "byClub": True}
    if note: r["note"] = L(*note)
    return r
NEW = L("новым клиентам", "yangi mijozlarga")
STU = ("студенты и школьники", "talaba va oʻquvchilar")
VAT = L("Цены клуб указал без НДС.", "Narxlar QQSsiz koʻrsatilgan.")
TTZ_YUN = [p("month", 350000), p("student_month", 250000, STU), p("2m", 400000, STU), p("6m", 500000, ("акция", "aksiya")), p("year", 700000, ("акция", "aksiya"))]
DATA = {
 "top-gym-tashkent-siti": ("Ташкент Сити", "Tashkent Siti", [
   p("single", 100000),
   p("pack", 200000, ("12 посещений 7:00–17:00, новым и студентам; в первый месяц + подписка 300 000", "12 marta 7:00–17:00, yangi mijoz va talabalarga; birinchi oy + obuna 300 000")),
   p("pack", 200000, ("утро 7:00–7:30, 30 посещений", "ertalab 7:00–7:30, 30 marta")),
   p("month", 350000, ("новым клиентам, безлимит 7:00–23:00", "yangi mijozlarga, cheksiz 7:00–23:00")),
   p("month", 690000, ("безлимит", "cheksiz")),
   p("student_month", 420000),
   p("year", 2000000, ("для девушек", "qizlar uchun")),
   p("year", 3000000, ("для мужчин", "erkaklar uchun")),
   p("trainer", 500000)], L("Цены клуб указал без НДС. Годовые абонементы можно оплатить в рассрочку.", "Narxlar QQSsiz. Yillik abonementni boʻlib toʻlash mumkin.")),
 "top-gym-ttz": ("ТТЗ", "TTZ", TTZ_YUN, VAT),
 "top-gym-yunusobod": ("Юнусабад", "Yunusobod", TTZ_YUN, VAT),
 "gantel-fitness-yunusabad": ("Юнусабад", "Yunusobod", TTZ_YUN, VAT),
 "top-gym-qoraqamish": ("Каракамыш", "Qoraqamish", [p("month", 280000), p("student_month", 220000), p("2m", 400000), p("6m", 500000, ("акция", "aksiya")), p("year", 700000, ("акция", "aksiya"))], VAT),
 "top-gym-sergeli": ("Сергели 4", "Sergeli 4", [p("single", 40000), p("student_month", 180000, ("безлимит", "cheksiz")), p("month", 230000, ("безлимит", "cheksiz")), p("6m", 700000, ("безлимит", "cheksiz")), p("year", 800000, ("безлимит", "cheksiz"))], VAT, [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "09:00", "close": "23:00", "unsure": True}]),
 "top-gym-lisunova": ("Лисунова", "Lisunova", [
   p("single", 100000),
   p("pack", 200000, ("12 посещений 9:00–17:00, новым и студентам; в первый месяц + подписка 300 000", "12 marta 9:00–17:00, yangi mijoz va talabalarga; birinchi oy + obuna 300 000")),
   p("month", 350000, ("новым клиентам, безлимит 9:00–23:00", "yangi mijozlarga, cheksiz 9:00–23:00")),
   p("student_month", 350000, STU),
   p("month_day", 420000, ("9:00–17:00", "9:00–17:00")),
   p("month", 520000, ("безлимит 9:00–23:00", "cheksiz 9:00–23:00")),
   p("year", 2000000, ("новым клиентам, можно в рассрочку; девушкам — допуск в филиал Ташкент Сити", "yangi mijozlarga, boʻlib toʻlash mumkin; qizlarga Tashkent Siti filialiga ham kirish"))], VAT),
}
gs = json.load(open(P))
seen = set()
for g in gs:
    if g["slug"] in DATA:
        ru, uz, prices, note, *rest = DATA[g["slug"]]
        g["brand"] = "Gantel Fitness"
        g["name"] = L(f"Gantel Fitness, {ru}", f"Gantel Fitness, {uz}")
        g["instagram"] = IG
        g["prices"] = prices
        g["priceNote"] = note
        if g["slug"] == "gantel-fitness-yunusabad": g["duplicateOf"] = "top-gym-yunusobod"
        seen.add(g["slug"])
print("обновлено:", sorted(seen)); assert seen == set(DATA), set(DATA) - seen
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)

# --- часы (ответ клуба ~21:50): воскресенье выходной везде; Сити 7–24, IBC 6–24, остальные 9–23
def H(o, c): return [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": o, "close": c}, ]
HOURS = {"top-gym-tashkent-siti": H("07:00", "24:00")}
for s in ["top-gym-ttz", "top-gym-yunusobod", "gantel-fitness-yunusabad", "top-gym-qoraqamish", "top-gym-lisunova", "top-gym-sergeli"]: HOURS[s] = H("09:00", "23:00")
gs = json.load(open(P))
for g in gs:
    if g["slug"] in HOURS: g["hours"] = HOURS[g["slug"]]
    if g["slug"] == "top-gym-sergeli": g["address"] = L("Ташкент, Сергели-4, улица Обихаёт, 6/1", "Toshkent, Sergeli-4, Obixayot koʻchasi, 6/1")
# --- новые филиалы, которых не было в базе
SRC = {"url": IG, "checked": D}
NEWG = [
 {"slug": "gantel-fitness-ibc", "brand": "Gantel Fitness", "name": L("Gantel Fitness, IBC (Юнусабад)", "Gantel Fitness, IBC (Yunusobod)"), "district": "yunusobod", "types": ["gym"],
  "address": L("Ташкент, проспект Амира Темура, 107Б (International Business Center)", "Toshkent, Amir Temur shoh koʻchasi, 107B (International Business Center)"),
  "hours": H("06:00", "24:00"), "phone": None, "bookingUrl": None, "instagram": IG,
  "prices": [p("month", 2500000, ("новым клиентам скидка 50%", "yangi mijozlarga 50% chegirma")), p("3m", 6000000), p("6m", 10000000), p("year", 15000000)],
  "priceNote": VAT, "source": SRC, "confidence": "high", "geo": {"lat": 41.3396831, "lon": 69.2768451, "exact": True}},
 {"slug": "gantel-fitness-ibn-sino", "brand": "Gantel Fitness", "name": L("Gantel Fitness, Ибн Сина", "Gantel Fitness, Ibn Sino"), "district": "shayxontohur", "types": ["gym"],
  "address": L("Ташкент, улица Жарарык (Ибн Сина)", "Toshkent, Jarariq koʻchasi (Ibn Sino)"),
  "hours": H("09:00", "23:00"), "phone": None, "bookingUrl": None, "instagram": IG,
  "prices": [p("student_month", 200000), p("month", 250000, ("VIP", "VIP")), p("3m", 600000), p("6m", 800000), p("year", 1000000)],
  "priceNote": VAT, "source": SRC, "confidence": "medium", "geo": {"lat": 41.3390624, "lon": 69.1781734, "exact": False}},
 {"slug": "gantel-fitness-chirchik", "brand": "Gantel Fitness", "name": L("Gantel Fitness, Чирчик", "Gantel Fitness, Chirchiq"), "district": "toshkent-vil", "city": "tashkent-region", "types": ["gym"],
  "address": L("Чирчик, махалля Лола, 1-я улица Кичик нохия, 34D", "Chirchiq, Lola MFY, 1-Kichik nohiya koʻchasi, 34D"),
  "hours": H("09:00", "23:00"), "phone": None, "bookingUrl": None, "instagram": IG,
  "prices": [p("pack", 200000, ("утренний тариф", "ertalabki tarif")), p("student_month", 350000), p("month", 400000), p("year", 2000000)],
  "priceNote": VAT, "source": SRC, "confidence": "medium"},
]
have = {g["slug"] for g in gs}
gs += [n for n in NEWG if n["slug"] not in have]
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("часы и новые филиалы: ок")
