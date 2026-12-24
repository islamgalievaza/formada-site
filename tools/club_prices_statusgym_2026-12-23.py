"""STATUS GYM (Наманган) — директ @formada.uz 23.12.2026: Соцсети/Директ залам/ответы — STATUS GYM Наманган 23.12.md."""
import json
P, D, S = "src/data/gyms.json", "2026-12-23", "https://www.instagram.com/status_gym_club/"
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": S, "checked": D, "byClub": True, "note": {"ru": ru, "uz": uz}}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "status-gym":
        g["prices"] = [
            p("month", 400000, "VIP", "VIP"),
            p("women_month", 250000, "для женщин", "ayollar uchun"),
            p("student_month", 300000, "VIP для студентов", "talabalar uchun VIP"),
            p("month_day", 250000, "дневной VIP, 06:00–17:00", "kunduzgi VIP, 06:00–17:00"),
            p("3m", 800000, "VIP, акция до конца 2026 года", "VIP, 2026-yil oxirigacha aksiya"),
            p("single", 40000, "разовая тренировка", "bir martalik mashgʻulot"),
            p("other", 400000, "бокс, до 16 лет", "boks, 16 yoshgacha"),
            p("other", 500000, "бокс, взрослые", "boks, kattalar")]
        g["priceNote"] = {"ru": "Пн, Ср и Пт до 13:00 зал работает только для женщин. Бокс оплачивается отдельно. Воскресенье — выходной.",
                          "uz": "Du, Chor va Ju kunlari 13:00 gacha zal faqat ayollar uchun. Boks alohida toʻlanadi. Yakshanba — dam olish kuni."}
        g["hours"] = [{"code": "Mo-Sa", "days": {"ru": "Пн–Сб", "uz": "Du–Sha"}, "open": "06:00", "close": "23:00"}]
        if "boxing" not in g["types"]: g["types"].append("boxing")
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
