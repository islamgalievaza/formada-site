"""Muscle Fit (Бухара) — прайс и график из хайлайтов @musclefit_uz, снято 24.12.2026 (клуб не подтверждал)."""
import json
P, D, S = "src/data/gyms.json", "2026-12-24", "https://www.instagram.com/musclefit_uz/"
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": S, "checked": D, "note": {"ru": ru, "uz": uz}}
def a(kind, full, sale):
    f = f"{sale:,}".replace(",", " ")
    return p(kind, full, f"по акции {f}", f"aksiyada {f}")
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "muscle-fit":
        g["prices"] = [a("month", 600000, 360000), a("3m", 1600000, 960000), a("6m", 2700000, 1620000), a("year", 4000000, 2400000),
                       p("single", 30000, "за день", "bir kunlik")]
        g["hours"] = [{"code": "Mo-Sa", "days": {"ru": "Пн–Сб", "uz": "Du–Sha"}, "open": "07:00", "close": "23:00"},
                      {"code": "Su", "days": {"ru": "Вс", "uz": "Ya"}, "open": "08:00", "close": "22:00"}]
        g["priceNote"] = {"ru": "Цены и часы из профиля клуба в Instagram, могли измениться. Акция — скидка 40% на первый месяц, действует ли она сейчас, уточняйте в клубе.",
                          "uz": "Narxlar va ish vaqti klubning Instagram sahifasidan olingan, oʻzgargan boʻlishi mumkin. Aksiya — birinchi oyga 40% chegirma, hozir amal qilishini klubdan aniqlang."}
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
