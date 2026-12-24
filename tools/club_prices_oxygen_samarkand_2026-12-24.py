"""Oxygen (Самарканд) — хайлайт «Цены» и шапка @oxygen.samarkand, снято 24.12.2026 (клуб не подтверждал)."""
import json
P, D, S = "src/data/gyms.json", "2026-12-24", "https://www.instagram.com/oxygen.samarkand/"
O, V = ("мужской, через день", "erkaklar uchun, kunora"), ("мужской, каждый день (VIP)", "erkaklar uchun, har kuni (VIP)")
def p(kind, amount, t):
    return {"kind": kind, "amount": amount, "source": S, "checked": D, "note": {"ru": t[0], "uz": t[1]}}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "oxygen-samarkand":
        assert g["city"] == "samarkand" and not g["prices"]
        g["instagram"] = g.get("instagram") or S
        g["prices"] = [p("month", 700000, O), p("month", 900000, V), p("3m", 2000000, O), p("3m", 2500000, V),
                       p("6m", 3000000, O), p("6m", 3500000, V), p("year", 5000000, O), p("year", 6000000, V),
                       p("single", 80000, ("один день", "bir kunlik"))]
        g["hours"] = [{"code": "Mo-Sa", "days": {"ru": "Пн–Сб", "uz": "Du–Sha"}, "open": "07:00", "close": "24:00"},
                      {"code": "Su", "days": {"ru": "Вс", "uz": "Ya"}, "open": "10:00", "close": "21:00"}]
        g["priceNote"] = {"ru": "Цены и часы из профиля клуба в Instagram, прайс лета 2026 года, могли измениться. Это цены мужского зала; женский зал, кроссфит и единоборства — уточняйте в клубе.",
                          "uz": "Narxlar va ish vaqti klubning Instagram sahifasidan, 2026-yil yozidagi narxlar, oʻzgargan boʻlishi mumkin. Bular erkaklar zali narxlari; ayollar zali, krossfit va yakkakurash narxlarini klubdan aniqlang."}
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
