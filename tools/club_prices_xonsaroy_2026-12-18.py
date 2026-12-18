"""Цены Xonsaroy Fitness из директа @formada.uz 18.12.2026 (ответ клуба дословно — Соцсети/Директ залам/ответы — Xonsaroy Fitness 18.12.md)."""
import json
P = "src/data/gyms.json"
IG = "https://instagram.com/xonsaroy.fitness"
D = "2026-12-18"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, note=None):
    r = {"kind": kind, "amount": amount, "source": IG, "checked": D, "byClub": True}
    if note: r["note"] = L(*note)
    return r
VIP = ("VIP, без ограничения по времени", "VIP, vaqt cheklovisiz")
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "xonsaroy-fitness":
        g["name"] = L("Xonsaroy Fitness", "Xonsaroy Fitness")
        g["address"] = L("Ташкент, Юнусабад, 13-й квартал, 72 (Mega Tower)", "Toshkent, Yunusobod, 13-kvartal, 72 (Mega Tower)")
        g["hours"] = [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "07:00", "close": "23:00"}]
        g["prices"] = [p("single", 150000), p("month", 1500000, VIP), p("3m", 4000000, VIP), p("year", 10000000, VIP)]
        g["priceNote"] = L("Сауна и полотенца включены в абонемент. Воскресенье — выходной.", "Sauna va sochiqlar abonementga kiritilgan. Yakshanba — dam olish kuni.")
        a = set(g.get("amenities") or []); a |= {"sauna", "towels"}; g["amenities"] = sorted(a)
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("xonsaroy: ок")
