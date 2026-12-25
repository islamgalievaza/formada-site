"""Two Friends (Ташкент) — ответ клуба в директе 25.12.2026."""
import json
P, D, S = "src/data/gyms.json", "2026-12-25", "https://www.instagram.com/twofriendsgym/"
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": S, "checked": D, "byClub": True, "note": {"ru": ru, "uz": uz}}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "two-friends":
        assert not g["prices"] and not g["hours"]
        g["address"] = {"ru": "Ташкент, улица Фараби, 448А, 2-й этаж сбоку здания Oqtepa Lavash, вход по наружной лестнице. Ориентир — новый ТашМИ, Makro",
                        "uz": "Toshkent, Farobiy koʻchasi, 448A, Oqtepa Lavash binosining yon tomonida, 2-qavat, kirish tashqi zinapoyadan. Moʻljal — yangi ToshMI, Makro"}
        g["prices"] = [p("single", 50000, "один день", "bir kunlik"),
                       p("month", 350000, "12 посещений", "12 marta"),
                       p("student_month", 300000, "12 посещений, для студентов", "12 marta, talabalar uchun"),
                       p("month", 500000, "VIP", "VIP"),
                       p("trainer", 300000, "в месяц, отдельно от абонемента", "oyiga, abonementdan alohida")]
        g["hours"] = [{"code": "Mo-Sa", "days": {"ru": "Пн–Сб", "uz": "Du–Sha"}, "open": "07:00", "close": "24:00"},
                      {"code": "Su", "days": {"ru": "Вс", "uz": "Ya"}, "open": "14:00", "close": "23:00"}]
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
