"""Цены Ozone из директа @formada.uz 15.12.2026 (прайс-картинка клуба, расшифровка — Соцсети/Директ залам/ответы — Ozone 15.12.md).
16.12 клуб подтвердил: прайс тот же и в Паркенте; часы всех филиалов Пн–Пт 6–23, Сб 6–22, Вс 7–22.
Разовое — 300 000 (ответ клуба 15.12 ~18:20)."""
import json
P = "src/data/gyms.json"
IG = "https://www.instagram.com/ozonefc.uz"
D = "2026-12-15"
def L(ru, uz): return {"ru": ru, "uz": uz}
T = {"siesta": ("Siesta, 12:00–17:00", "Siesta, 12:00–17:00"), "sunrise": ("Sunrise, 06:00–12:00", "Sunrise, 06:00–12:00"),
     "half": ("Half-day, 06:00–17:00", "Half-day, 06:00–17:00"), "full": ("Full-day, без ограничений по времени", "Full-day, vaqt cheklovisiz"),
     "vip": ("VIP, без ограничений по времени", "VIP, vaqt cheklovisiz")}
PR = {"month": dict(siesta=900000, sunrise=1100000, half=1300000, full=1500000, vip=2000000),
      "3m": dict(full=4090000), "6m": dict(full=7190000),
      "year": dict(siesta=7590000, sunrise=9290000, half=10890000, full=12590000, vip=16790000)}
def p(kind, t, amount): return {"kind": kind, "amount": amount, "source": IG, "checked": D, "byClub": True, "note": L(*T[t])}
NOTE = L("Цены указаны с НДС. Групповые занятия входят во все тарифы, кроме Siesta. Цены на 3, 6 и 12 месяцев есть для всех тарифов — уточняйте в клубе.",
         "Narxlar QQS bilan. Guruh mashgʻulotlari Siestadan tashqari barcha tariflarda bor. 3, 6 va 12 oylik narxlarni klubdan soʻrang.")
HOURS = [{"code": "Mo-Fr", "days": L("Пн–Пт", "Du–Ju"), "open": "06:00", "close": "23:00"},
         {"code": "Sa", "days": L("Сб", "Sha"), "open": "06:00", "close": "22:00"},
         {"code": "Su", "days": L("Вс", "Ya"), "open": "07:00", "close": "22:00"}]
gs = json.load(open(P)); done = []
for g in gs:
    if g["slug"] in ("ozone-nukus", "ozone-darhan", "ozone-parkent"):
        single = {"kind": "single", "amount": 300000, "source": IG, "checked": D, "byClub": True}  # клуб, 15.12 ~18:20
        g["prices"] = [single] + [p(k, t, a) for k, m in PR.items() for t, a in m.items()]
        g["priceNote"] = NOTE
        g["instagram"] = IG
        g["hours"] = HOURS
        done.append(g["slug"])
assert len(done) == 3, done
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("обновлено:", done)
