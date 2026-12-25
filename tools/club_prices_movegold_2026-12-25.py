"""Move Gold Gym (Янгихаёт): цены из ответа клуба в директе 25.12.2026, часы и дом — из профиля Instagram."""
import json
P = "src/data/gyms.json"; IG = "https://www.instagram.com/move_gold_gym/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, note=None):
    r = {"kind": kind, "amount": amount, "source": IG, "checked": "2026-12-25", "byClub": True}
    if note: r["note"] = L(*note)
    return r
gs = json.load(open(P)); g = next(x for x in gs if x["slug"] == "fitness-club-movegoldgym")
g["instagram"] = IG
g["address"] = L("Ташкент, улица Дустлик, 2", "Toshkent, Doʻstlik koʻchasi, 2")
g["hours"] = [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "09:00", "close": "23:00"},
  {"code": "Su", "days": L("Вс", "Ya"), "open": "10:00", "close": "22:00"}]  # воскресенье — ответ клуба 25.12, 17:20
g["prices"] = [p("single", 35000, ("для женщин", "ayollar uchun")), p("single", 40000, ("для мужчин", "erkaklar uchun")),
  p("month", 300000, ("12 занятий", "12 mashgʻulot")), p("month", 400000, ("VIP", "VIP")),
  p("3m", 1000000), p("6m", 1800000), p("year", 2800000)]
g["priceNote"] = L("Абонементы стоят одинаково для мужчин и женщин, разовое посещение для женщин дешевле.", "Abonementlar erkaklar va ayollar uchun bir xil narxda, bir martalik kirish ayollarga arzonroq.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
