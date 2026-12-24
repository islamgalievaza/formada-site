"""Pride Fitness (Самарканд) — цены из директа 24.12.2026; ST Golf — замена телефонов по просьбе клуба. Соцсети/Директ залам/ответы — …"""
import json
P, D, S = "src/data/gyms.json", "2026-12-24", "https://www.instagram.com/pride.fitness_club/"
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": S, "checked": D, "byClub": True, "note": {"ru": ru, "uz": uz}}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "pride-fitness-club":
        y = p("year", 1200000, "акция до 31 декабря 2026 года", "aksiya, 2026-yil 31-dekabrgacha"); del y["byClub"]
        g["prices"] = [p("month", 350000, "для мужчин и женщин", "erkaklar va ayollar uchun"), p("single", 45000, "за день", "bir kunlik"), y]
        g["hours"] = [{"code": "Mo-Sa", "days": {"ru": "Пн–Сб", "uz": "Du–Sha"}, "open": "09:00", "close": "23:00"}]
        g["phone2"] = "+998 77 231 99 99"
        g["priceNote"] = {"ru": "Зал общий для мужчин и женщин, женщинам делают скидку: размер уточняйте в клубе. Цена за год — акция из профиля клуба.",
                          "uz": "Zal erkaklar va ayollar uchun umumiy, ayollarga chegirma bor: miqdorini klubdan aniqlang. Yillik narx — klub profilidagi aksiya."}
        n += 1
    if g["slug"] == "st-golf":
        g["phone"], g["phone2"] = "+998 93 100 88 42", "+998 88 100 88 42"; n += 1
assert n == 2
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
