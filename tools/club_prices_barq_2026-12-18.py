"""Barq Gym: прайс из хайлайта «Narxlar» @barq_gym (≈4 недели, ноябрь 2026) + ответ клуба в директе 18.12.2026
(часы Пн–Сб 6–23, разовое 50 000, месяц 260–460 тыс. — совпадает с прайсом). Соцсети/Директ залам/ответы — Barq Gym 18.12.md."""
import json
P = "src/data/gyms.json"
IG = "https://instagram.com/barq_gym"
D = "2026-12-18"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": IG, "checked": D, "byClub": True, "note": L(ru, uz)}
M, W = ("мужчины", "erkaklar"), ("женщины", "ayollar")
def both(kind, m, w, ru="", uz=""):
    sep_ru = f"{ru}, " if ru else ""; sep_uz = f"{uz}, " if uz else ""
    return [p(kind, m, sep_ru + M[0], sep_uz + M[1]), p(kind, w, sep_ru + W[0], sep_uz + W[1])]
PR = (both("single", 50000, 50000)
      + both("month_day", 260000, 200000, "до 16:00", "16:00 gacha")
      + both("month", 360000, 300000, "через день", "kun ora")
      + both("month", 460000, 360000, "каждый день", "har kuni")
      + both("3m", 990000, 860000) + both("6m", 1790000, 1590000) + both("year", 2990000, 2590000))
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "barq-gym":
        g["name"] = L("Barq Gym", "Barq Gym")
        g["instagram"] = IG
        g["hours"] = [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "06:00", "close": "23:00"}]
        g["prices"] = PR
        g["priceNote"] = L("Отдельные цены для мужчин и женщин. Воскресенье — выходной.", "Erkaklar va ayollar uchun alohida narxlar. Yakshanba — dam olish kuni.")
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("barq: ок")
