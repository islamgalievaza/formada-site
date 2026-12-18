"""Sten Bridge: цены и часы из хайлайтов Instagram @stenbridge_tashkent («Прайс» ~170 нед., «Расписание» ~166 нед.), сняты 18.12.2026.
Директ у клуба закрыт для новых собеседников, поэтому не byClub — на карточке будет «на 18 декабря 2026»."""
import json
P = "src/data/gyms.json"
SRC = "https://www.instagram.com/stories/highlights/18176570047197383/"
D = "2026-12-18"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, note=None):
    r = {"kind": kind, "amount": amount, "source": SRC, "checked": D}
    if note: r["note"] = L(*note)
    return r
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "sten-bridge":
        g["name"] = L("Sten Bridge", "Sten Bridge")
        g["hours"] = [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "10:00", "close": "22:00"}]
        g["prices"] = [
            p("single", 50000),
            p("pack", 250000, ("12 занятий, днём 10:00–17:00", "12 mashgʻulot, kunduzi 10:00–17:00")),
            p("pack", 350000, ("12 занятий, вечером 17:00–22:00", "12 mashgʻulot, kechqurun 17:00–22:00")),
            p("month_day", 450000, ("каждый день в течение месяца, 10:00–17:00, 1 л воды на тренировку", "oy davomida har kuni, 10:00–17:00, har mashgʻulotga 1 l suv")),
        ]
        g["priceNote"] = L("Цены из прайса клуба в Instagram (хайлайт «Прайс», опубликован около 2023 года) — могли измениться, уточняйте по телефону.",
                           "Narxlar klubning Instagramdagi narxnomasidan (2023-yil atrofida eʼlon qilingan) — oʻzgargan boʻlishi mumkin, telefon orqali aniqlang.")
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("sten-bridge: ок")
