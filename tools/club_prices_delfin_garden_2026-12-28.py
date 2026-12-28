"""Ответы клубов в директе 28.12.2026: Delfin Fitness (Ангрен) цены и расписание; Garden Plaza часы бассейна;
Lady Fit Beruniy личный тренер 700 000 (вместо «от 500 000», по просьбе клуба); Mergan закрыт на зиму."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
gs = json.load(open(P)); by = {x["slug"]: x for x in gs}
def mk(ig): return lambda kind, amount, ru, uz: {"kind": kind, "amount": amount, "source": ig, "checked": "2026-12-28", "byClub": True, "note": L(ru, uz)}
g = by["delphin-fitness"]; IG = "https://www.instagram.com/delfin_fitness/"; p = mk(IG)
g["instagram"] = IG; g["women"] = True
g["prices"] = [
    p("month", 350000, "тренировки каждый день", "har kuni mashgʻulot"),
    p("month", 250000, "тренировки через день", "kun ora mashgʻulot"),
    p("single", 30000, "разовая тренировка", "bir martalik mashgʻulot"),
]
g["priceNote"] = L("Женский фитнес. Пробная тренировка бесплатно. Занятия в 9:00–11:00, 16:00–18:00 и 18:00–20:00.",
                   "Ayollar fitnesi. Sinov mashgʻuloti bepul. Mashgʻulotlar 9:00–11:00, 16:00–18:00 va 18:00–20:00 da.")
by["garden-plaza"]["hours"] = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "09:00", "close": "23:00"}]
t = [x for x in by["lady-fit-beruniy"]["prices"] if x["kind"] == "trainer"]; assert len(t) == 1
t[0].update(amount=700000, note=L("личный тренер", "shaxsiy murabbiy"))
g = by["mergan"]; g["instagram"] = "https://www.instagram.com/mergan_kamon_klub/"
g["priceNote"] = L("Зимой клуб закрыт, откроется весной 2027 года.", "Klub qishda yopiq, 2027-yil bahorida ochiladi.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
