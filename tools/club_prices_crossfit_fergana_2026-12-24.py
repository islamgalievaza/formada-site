"""Crossfit Fitness Club (Фергана) — прайс из хайлайта PRICE @crossfit_fitnes_club, снято 24.12.2026 (клуб не подтверждал)."""
import json
P, D, S = "src/data/gyms.json", "2026-12-24", "https://www.instagram.com/crossfit_fitnes_club/"
M, F = ("для мужчин", "erkaklar uchun"), ("для женщин", "ayollar uchun")
def p(kind, amount, t):
    return {"kind": kind, "amount": amount, "source": S, "checked": D, "note": {"ru": t[0], "uz": t[1]}}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "crossfit-fitness-club":
        g["prices"] = [p("month", 650000, M), p("women_month", 350000, F), p("3m", 1500000, M), p("3m", 800000, F),
                       p("6m", 2500000, M), p("6m", 1300000, F), p("year", 4500000, M), p("year", 2300000, F),
                       p("single", 65000, M), p("single", 30000, F)]
        g["hours"] = [{"code": "Mo-Su", "days": {"ru": "Пн–Вс", "uz": "Du–Ya"}, "open": "06:00", "close": "23:00"}]
        g["phone2"] = "+998 97 210 97 77"
        g["priceNote"] = {"ru": "Прайс из профиля клуба в Instagram, опубликован в 2025 году: перед визитом уточните цену по телефону. Часы тоже из профиля, график в выходные уточняйте. Ориентир: Mediapark.",
                          "uz": "Narxlar klubning Instagram sahifasidan, 2025-yilda eʼlon qilingan: borishdan oldin telefon orqali aniqlang. Ish vaqti ham sahifadan, dam olish kunlarini aniqlang. Moʻljal: Mediapark."}
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
