"""Panda Gym (Самарканд, фото прайса) и Komil Fit (Фергана) — ответы клубов в директе 24.12.2026."""
import json
P, D = "src/data/gyms.json", "2026-12-24"
A, B = "https://www.instagram.com/pandagymuz/", "https://www.instagram.com/komil_fit/"
def p(kind, amount, ru, uz, s):
    return {"kind": kind, "amount": amount, "source": s, "checked": D, "byClub": True, "note": {"ru": ru, "uz": uz}}
H = [{"code": "Mo-Su", "days": {"ru": "Пн–Вс", "uz": "Du–Ya"}, "open": "00:00", "close": "24:00"}]
M, Wm = ("мужской зал", "erkaklar zali"), ("женский зал", "ayollar zali")
E, V = ("через день", "kunora"), ("VIP", "VIP")
def row(hall, tar, month, sums):
    n = (f"{hall[0]}, {tar[0]}", f"{hall[1]}, {tar[1]}")
    return [p(k, a, *n, A) for k, a in zip((month, "3m", "6m", "year"), sums)]
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "panda-gym":
        assert not g["prices"] and g["phone"] == "+998 99 079 00 03"
        g["address"] = {"ru": "Самарканд, улица Гагарина, 87В", "uz": "Samarqand, Gagarin koʻchasi, 87V"}
        g["phone2"], g["phone"] = g["phone"], "+998 91 123 00 03"
        g["instagram"], g["hours"] = A, H
        g["prices"] = ([p("single", 70000, *M, A), p("single", 50000, *Wm, A)]
            + row(M, E, "month", (500000, 1200000, 2000000, 4000000)) + row(M, V, "month", (700000, 1800000, 3000000, 5000000))
            + row(Wm, E, "women_month", (400000, 1000000, 1800000, 3500000)) + row(Wm, V, "women_month", (600000, 1500000, 2800000, 4000000))
            + [p("trainer", 800000, "месяц, очно, для любителей", "bir oy, offline, havaskorlar uchun", A)])
        g["priceNote"] = {"ru": "Мужской и женский залы раздельные. Клуб открыт круглосуточно. Что входит в VIP, уточняйте в клубе.",
                          "uz": "Erkaklar va ayollar zali alohida. Klub kechayu kunduz ochiq. VIP abonementga nima kirishini klubdan soʻrang."}
        n += 1
    if g["slug"] == "komil-fit":
        assert not g["prices"] and not g["hours"]
        g["instagram"], g["hours"] = B, H
        g["prices"] = [p("single", 50000, "один день", "bir kunlik", B), p("year", 600000, "", "", B)]
        for x in g["prices"]:
            if not x["note"]["ru"]: del x["note"]
        g["priceNote"] = {"ru": "Круглосуточный режим указан в профиле зала в Instagram. Цену на месяц уточняйте по телефону.",
                          "uz": "Kechayu kunduz ishlashi zalning Instagram sahifasida yozilgan. Oylik narxni telefon orqali aniqlang."}
        n += 1
assert n == 2, n
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
