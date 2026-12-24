"""Champion Club (верховая езда и лук, Зангиата) и Gym Prime Fit (Наманган) — ответы клубов в директе 24.12.2026."""
import json
P, D = "src/data/gyms.json", "2026-12-24"
C, G = "https://www.instagram.com/championclub.uz/", "https://www.instagram.com/gym_prime_fit/"
def p(kind, amount, ru, uz, s):
    return {"kind": kind, "amount": amount, "source": s, "checked": D, "byClub": True, "note": {"ru": ru, "uz": uz}}
def h(o, c):
    return [{"code": "Mo-Su", "days": {"ru": "Пн–Вс", "uz": "Du–Ya"}, "open": o, "close": c}]
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "champion-horses":
        assert not g["prices"] and g["phone"] == "+998 87 311 09 99"
        g["phone2"], g["phone"] = g["phone"], "+998 88 646 88 88"
        g["prices"] = [
            p("single", 150000, "верховая езда, 40 минут", "ot minish, 40 daqiqa", C),
            p("single", 200000, "верховая езда, 1 час", "ot minish, 1 soat", C),
            p("month", 1800000, "курс верховой езды", "ot minish kursi", C),
            p("single", 50000, "стрельба из лука, 30 минут", "kamondan otish, 30 daqiqa", C),
            p("month", 500000, "курс стрельбы из лука", "kamondan otish kursi", C),
            p("other", 500000, "фотосессия, 1 час", "fotosessiya, 1 soat", C)]
        g["hours"] = h("09:00", "23:00")
        g["priceNote"] = {"ru": "В клубе можно и ездить верхом, и стрелять из лука. Как проехать, подскажут по телефону: клуб называет ориентиром Бузсув, после рынка.",
                          "uz": "Klubda ot minish ham, kamondan otish ham bor. Yoʻlni telefon orqali aytib berishadi: klub moʻljal sifatida Boʻzsuvni, bozordan oʻtgandagi joyni aytadi."}
        n += 1
    if g["slug"] == "gym-prime-fit":
        assert len(g["prices"]) == 2 and not g["hours"]
        g["prices"].insert(1, p("month", 400000, "каждый день", "har kuni", G))
        g["hours"] = h("09:00", "23:00")
        del g["priceNote"]
        n += 1
assert n == 2, n
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
