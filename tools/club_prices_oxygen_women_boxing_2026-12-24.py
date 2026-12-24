"""Oxygen Women и Oxygen Boxing (Самарканд) — хайлайты «Цены» @oxygen__women и @oxygen.boxing, снято 24.12.2026 (клуб не подтверждал)."""
import json
P, D = "src/data/gyms.json", "2026-12-24"
WI, BI = "https://www.instagram.com/oxygen__women/", "https://www.instagram.com/oxygen.boxing/"
O, V = ("через день", "kunora"), ("каждый день", "har kuni")
def p(kind, amount, t, s):
    return {"kind": kind, "amount": amount, "source": s, "checked": D, "note": {"ru": t[0], "uz": t[1]}}
def h(o, c):
    return [{"code": "Mo-Sa", "days": {"ru": "Пн–Сб", "uz": "Du–Sha"}, "open": o, "close": c}]
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "oxygen-woman":
        assert not g["prices"] and g["phone"] == "+998 90 461 74 74"
        g["phone2"], g["phone"] = g["phone"], "+998 92 062 10 14"
        g["instagram"] = WI
        g["prices"] = [p(k, a, t, WI) for k, a, t in [
            ("month", 500000, O), ("month", 700000, V), ("3m", 1500000, O), ("3m", 1800000, V),
            ("6m", 2500000, O), ("6m", 3500000, V), ("year", 4000000, O), ("year", 5500000, V)]]
        g["hours"] = h("09:00", "22:00")
        g["priceNote"] = {"ru": "Женский клуб. Цены и часы из профиля клуба в Instagram, прайс осени 2026 года, могли измениться. Разовое посещение уточняйте по телефону.",
                          "uz": "Ayollar klubi. Narxlar va ish vaqti klubning Instagram sahifasidan, 2026-yil kuzidagi narxlar, oʻzgargan boʻlishi mumkin. Bir martalik tashrif narxini telefon orqali aniqlang."}
        n += 1
    if g["slug"] == "oxygen-boxing":
        assert not g["prices"] and g["phone"] == "+998 90 461 74 74"
        g["phone2"], g["phone"] = g["phone"], "+998 97 027 28 11"
        g["instagram"] = BI
        g["prices"] = [p("month", 500000, ("одна секция через день: бокс, MMA, муай-тай, BJJ или дзюдо", "bitta seksiya, kunora: boks, MMA, muay-tay, BJJ yoki dzyudo"), BI),
                       p("month", 1000000, ("групповые занятия каждый день", "guruh mashgʻulotlari har kuni"), BI),
                       p("trainer", 1000000, ("индивидуальные тренировки, месяц", "individual mashgʻulotlar, bir oy"), BI)]
        g["hours"] = h("08:00", "24:00")
        g["priceNote"] = {"ru": "Цены и часы из профиля клуба в Instagram, прайс осени 2026 года, могли измениться. Группы идут утром, днём и вечером; расписание своей секции уточняйте в клубе.",
                          "uz": "Narxlar va ish vaqti klubning Instagram sahifasidan, 2026-yil kuzidagi narxlar, oʻzgargan boʻlishi mumkin. Guruhlar ertalab, kunduzi va kechqurun; seksiya jadvalini klubdan aniqlang."}
        n += 1
assert n == 2, n
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
