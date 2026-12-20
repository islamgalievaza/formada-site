"""Цены Wellness Gym (Юнусабад, 4-й квартал, 93) из директа @formada.uz 20.12.2026 (ответ клуба — Соцсети/Директ залам/ответы — Wellness Gym 20.12.md)."""
import json
P = "src/data/gyms.json"
D = "2026-12-20"
IG = "https://instagram.com/wellnessgym.uz"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, note=None):
    r = {"kind": kind, "amount": amount, "source": IG, "checked": D, "byClub": True}
    if note: r["note"] = L(*note)
    return r
PRICES = [
    p("single", 80000, ("для мужчин", "erkaklar uchun")),
    p("single", 60000, ("для женщин", "ayollar uchun")),
    p("pack", 500000, ("12 посещений в месяц", "oyiga 12 marta")),
    p("month", 600000, ("VIP, безлимит — каждый день", "VIP, cheksiz — har kuni")),
]
NOTE = L("Зал работает круглосуточно. Обычный абонемент — 12 посещений в месяц, VIP — безлимит.",
         "Zal kecha-kunduz ishlaydi. Oddiy abonement — oyiga 12 marta, VIP — cheksiz.")
HOURS = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "00:00", "close": "24:00"}]
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "wellness-gym":
        g["prices"], g["priceNote"], g["hours"] = PRICES, NOTE, HOURS; n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok wellness-gym")
