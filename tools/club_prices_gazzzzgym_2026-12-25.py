"""GazzzzGym (Сергели): прайс картинкой и часы из ответа клуба в директе 25.12.2026, 17:57."""
import json
P = "src/data/gyms.json"; IG = "https://www.instagram.com/gazzzzgym/"
def L(ru, uz): return {"ru": ru, "uz": uz}
DAY = ("дневной, 07:00–16:00", "kunduzgi, 07:00–16:00"); VIP = ("VIP", "VIP")
def p(kind, amount, note=None):
    r = {"kind": kind, "amount": amount, "source": IG, "checked": "2026-12-25", "byClub": True}
    if note: r["note"] = L(*note)
    return r
gs = json.load(open(P)); g = next(x for x in gs if x["slug"] == "gazzzzgym")
g["instagram"] = IG
g["hours"] = [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "07:00", "close": "23:00"}]
g["prices"] = [p("single", 100000), p("month", 550000, DAY), p("month", 700000, VIP),
  p("2m", 1000000, DAY), p("2m", 1250000, VIP), p("3m", 1500000, DAY), p("3m", 1700000, VIP),
  p("6m", 3200000, VIP), p("year", 5000000, VIP)]
g["priceNote"] = L("Цены из прайса клуба для мужчин. Стоимость для женщин уточняйте в клубе.", "Narxlar klubning erkaklar uchun narxnomasidan. Ayollar uchun narxni klubdan soʻrang.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
