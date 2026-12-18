"""GoFit и AtlantisFit из директа @formada.uz 18.12.2026 (ответы дословно — Соцсети/Директ залам/ответы — GoFit 18.12.md, ответы — AtlantisFit 18.12.md)."""
import json
P = "src/data/gyms.json"
D = "2026-12-18"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(src, kind, amount, note=None):
    r = {"kind": kind, "amount": amount, "source": src, "checked": D, "byClub": True}
    if note: r["note"] = L(*note)
    return r
def h(code, ru, uz, o, c): return {"code": code, "days": L(ru, uz), "open": o, "close": c}
GO = "https://instagram.com/gofituz"
gs = json.load(open(P)); done = set()
for g in gs:
    if g["slug"] == "gofit":
        g["name"] = L("GoFit", "GoFit")
        g["address"] = L("Ташкент, Северный Алмазар, Park City TJM (рядом с Asia Alliance Bank)", "Toshkent, Shimoliy Olmazor, Park City TJM (Asia Alliance Bank yonida)")
        g["hours"] = [h("Mo-Fr", "Пн–Пт", "Du–Ju", "07:00", "24:00"), h("Sa-Su", "Сб–Вс", "Sha–Ya", "09:00", "22:00")]
        g["prices"] = [p(GO, "month", 850000, ("VIP", "VIP")), p(GO, "pack", 700000, ("бокс для взрослых, 10 занятий", "kattalar uchun boks, 10 mashgʻulot"))]
        g["priceNote"] = L("Файт-зона входит в абонемент. Разового посещения в прайсе клуба нет.", "Fayt-zona abonementga kiradi. Klub narxnomasida bir martalik tashrif yoʻq.")
        done.add("gofit")
    if g["slug"] == "atlantisfit-gym":
        g["hours"] = [h("Mo-Sa", "Пн–Сб", "Du–Sha", "07:00", "24:00"), h("Su", "Вс", "Ya", "10:00", "21:00")]
        done.add("atlantisfit-gym")
assert done == {"gofit", "atlantisfit-gym"}, done
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("gofit, atlantis: ок")
