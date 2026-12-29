"""Ответы клубов в директе 28–29.12.2026: Antey Fit (Янгибазар), Xakimov Fit (Самарканд), Ping Pong Dev (часы),
Delphin Fitness (воскресенье выходной)."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
gs = json.load(open(P)); by = {x["slug"]: x for x in gs}
def mk(ig): return lambda kind, amount, ru, uz: {"kind": kind, "amount": amount, "source": ig, "checked": "2026-12-29", "byClub": True, "note": L(ru, uz)}
ALL = L("Пн–Вс", "Du–Ya")
g = by["antey-fit"]; IG = "https://www.instagram.com/anteyfit/"; p = mk(IG)
g["instagram"] = IG
g["hours"] = [{"code": "Mo-Su", "days": ALL, "open": "08:00", "close": "24:00"}]
g["prices"] = [p("month", 300000, "12 посещений", "12 tashrif"), p("trainer", 1000000, "занятия с тренером", "murabbiy bilan mashgʻulotlar")]
g["priceNote"] = L("С 1 января 2027 года клуб работает без выходных.", "2027-yil 1-yanvardan klub dam olish kunlarisiz ishlaydi.")
g = by["xakimov-fit-samarkand"]; IG = "https://www.instagram.com/xfit_samarkand/"; p = mk(IG)
g["instagram"] = IG; g["types"] = [t for t in g["types"] if t != "group"]
g["hours"] = [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "08:00", "close": "23:00"}]
g["prices"] = [p("month", 500000, "цена от", "boshlangʻich narx")]
g["priceNote"] = L("Абонементы от 500 000 сум. Есть зал с грушами и разовые занятия, групповых нет. Воскресенье выходной.",
                   "Abonementlar 500 000 soʻmdan. Boks qoplari bor zal va bir martalik mashgʻulotlar bor, guruh mashgʻulotlari yoʻq. Yakshanba dam olish kuni.")
g = by["ping-pong-dev"]; g["instagram"] = "https://www.instagram.com/pingpong_dev/"
g["hours"] = [{"code": "Mo-Su", "days": ALL, "open": "11:00", "close": "24:00"}]
g["priceNote"] = L("Есть занятия с тренером и с роботом. Турнир для любителей раз в две недели. На Новый год клуб закрыт.",
                   "Murabbiy va robot bilan mashgʻulotlar bor. Havaskorlar musobaqasi ikki haftada bir oʻtadi. Yangi yilda klub yopiq.")
n = by["delphin-fitness"]["priceNote"]
assert "Воскресенье" not in n["ru"]
n["ru"] += " Воскресенье выходной."; n["uz"] += " Yakshanba dam olish kuni."
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
