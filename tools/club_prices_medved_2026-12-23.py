"""Medved Fitnes (Навои) — цены из шапки профиля Instagram, Ping Pong Ibn Sino — часы из шапки профиля. 23.12.2026."""
import json
P, D = "src/data/gyms.json", "2026-12-23"
I = "https://www.instagram.com/medved_fitnes_navoiy/"
def p(kind, amount, ru=None, uz=None):
    r = {"kind": kind, "amount": amount, "source": I, "checked": D}
    if ru: r["note"] = {"ru": ru, "uz": uz}
    return r
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "medved-fitnes-club":
        g["prices"] = [p("month", 250000, "через день", "kun ora"), p("month", 350000, "VIP", "VIP"), p("single", 25000)]
        g["priceNote"] = {"ru": "Цены из профиля клуба в Instagram — могли измениться, уточняйте у клуба.",
                          "uz": "Narxlar klubning Instagram'dagi profilidan — oʻzgargan boʻlishi mumkin, klubdan aniqlang."}
        g["phone2"] = "+998 93 002 99 33"; n += 1
    if g["slug"] == "ping-pong-ibn-sino":
        g["hours"] = [{"code": "Mo-Su", "days": {"ru": "Пн–Вс", "uz": "Du–Ya"}, "open": "10:00", "close": "01:00"}]; n += 1
assert n == 2
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
