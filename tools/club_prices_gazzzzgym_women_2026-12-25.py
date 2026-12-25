"""GazzzzGym (Сергели): мужской и женский прайс картинками из директа 25.12.2026 (17:57 и 20:30)."""
import json
P = "src/data/gyms.json"; IG = "https://www.instagram.com/gazzzzgym/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru=None, uz=None):
    r = {"kind": kind, "amount": amount, "source": IG, "checked": "2026-12-25", "byClub": True}
    if ru: r["note"] = L(ru, uz)
    return r
T = [("мужчины", "erkaklar", [550000, 1000000, 1500000], [700000, 1250000, 1700000, 3200000, 5000000]),
     ("женщины", "ayollar", [500000, 750000, 1300000], [600000, 1100000, 1500000, 3000000, 4500000])]
gs = json.load(open(P)); g = next(x for x in gs if x["slug"] == "gazzzzgym")
pr = [p("single", 100000)]
for ru, uz, day, vip in T:
    pr += [p(k, a, ru + ", дневной 07:00–16:00", uz + ", kunduzgi 07:00–16:00") for k, a in zip(["month_day", "2m", "3m"], day)]
    pr += [p(k, a, ru + ", VIP", uz + ", VIP") for k, a in zip(["month", "2m", "3m", "6m", "year"], vip)]
g["prices"] = pr
g["priceNote"] = L("Дневной абонемент действует с 07:00 до 16:00. Разовое посещение стоит одинаково для мужчин и женщин. Воскресенье выходной.", "Kunduzgi abonement 07:00 dan 16:00 gacha amal qiladi. Bir martalik tashrif erkaklar va ayollar uchun bir xil narxda. Yakshanba dam olish kuni.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
