"""Цены A-LIN (Тафаккур, 43) из директа @formada.uz 20.12.2026 (ответ клуба — Соцсети/Директ залам/ответы — A-LIN 20.12.md)."""
import json
P = "src/data/gyms.json"
D = "2026-12-20"
IG = "https://instagram.com/a_lin_alpha_gravity2025"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, note=None):
    r = {"kind": kind, "amount": amount, "source": IG, "checked": D, "byClub": True}
    if note: r["note"] = L(*note)
    return r
PRICES = [
    p("trial", 120000, ("пробное занятие", "sinov mashgʻuloti")),
    p("single", 200000, ("разовое занятие", "bir martalik mashgʻulot")),
    p("pack", 1200000, ("8 занятий в месяц, все направления", "oyiga 8 mashgʻulot, barcha yoʻnalishlar")),
    p("pack", 1400000, ("12 занятий в месяц, все направления", "oyiga 12 mashgʻulot, barcha yoʻnalishlar")),
    p("3m", 2700000, ("акция до февраля: 3 месяца по 8 занятий", "fevralgacha aksiya: 3 oy, oyiga 8 mashgʻulot")),
]
NOTE = L("Абонемент действует на все занятия студии. Акция на 3 месяца — до февраля.",
         "Abonement studiyaning barcha mashgʻulotlariga amal qiladi. 3 oylik aksiya — fevralgacha.")
HOURS = [{"code": "Mo-Fr", "days": L("Пн–Пт", "Du–Ju"), "open": "08:00", "close": "21:00"},
         {"code": "Sa-Su", "days": L("Сб–Вс", "Sha–Ya"), "open": "10:00", "close": "20:00"}]
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "a-lin":
        g["prices"], g["priceNote"], g["hours"] = PRICES, NOTE, HOURS; n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok a-lin")
