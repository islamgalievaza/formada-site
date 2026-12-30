"""Gym X Fitness (Карши): прайс из хайлайта Narx @gymx_fitnes (март-апрель 2026), два слайда: общий и женский."""
import json
PM = "src/data/gyms-gmaps.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru=None, uz=None):
    x = {"kind": kind, "amount": amount, "source": "https://www.instagram.com/stories/highlights/17996844938946350/", "checked": "2026-12-30"}
    if ru: x["note"] = L(ru, uz)
    return x
gm = json.load(open(PM)); g = {x["slug"]: x for x in gm}["gym-x-fitness"]
g["phone"] = "+998 55 405 27 72"
g["address"] = L("Карши, махалля Чулкувар", "Qarshi, Chulkuvar MFY")
g["prices"] = [p("single", 40000), p("month", 400000), p("month", 600000, "VIP", "VIP"), p("3m", 1000000), p("3m", 1300000, "VIP", "VIP"),
               p("6m", 1800000), p("6m", 2700000, "VIP", "VIP"), p("year", 5400000, "VIP", "VIP"),
               p("single", 20000, "для женщин", "ayollar uchun"), p("women_month", 400000, "VIP для женщин", "ayollar uchun VIP"), p("3m", 700000, "VIP для женщин", "ayollar uchun VIP")]
g["priceNote"] = L("Для женщин отдельный прайс. Тренер в зале бесплатный. Цены из профиля клуба в Instagram, они могли измениться.",
                   "Ayollar uchun alohida narxlar bor. Zalda murabbiy bepul. Narxlar klubning Instagram sahifasidan, oʻzgargan boʻlishi mumkin.")
json.dump(gm, open(PM, "w"), ensure_ascii=False, indent=1)
