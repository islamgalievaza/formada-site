"""Цены Nika Sport от клуба в директе @formada.uz 17.12.2026 (Соцсети/Директ залам/ответы — Nika 17.12.md).
Чимган — прайс клуба с 15.09.26 (на сайте nikasport.uz старый). Юнусабад — прайс клуба, женский тренажёрный зал Пн–Сб 8–21.
Сергели — клуб прислал только расписание, цены ждём. Integro не трогаем (цены с сайта)."""
import json
P = "src/data/gyms.json"; D = "2026-12-17"; IG = "https://www.instagram.com/club_nikasport"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru=None, uz=None):
    r = {"kind": kind, "amount": amount, "source": IG, "checked": D, "byClub": True}
    if ru: r["note"] = L(ru, uz)
    return r
def trio(ru, uz, a12, a8, a6=None):
    out = [p("month", a12, f"{ru}, 12 занятий", f"{uz}, 12 ta mashgʻulot"), p("month", a8, f"{ru}, 8 занятий", f"{uz}, 8 ta mashgʻulot")]
    if a6: out.append(p("month", a6, f"{ru}, 6 занятий", f"{uz}, 6 ta mashgʻulot"))
    return out
GYM = ("тренажёрный зал с тренером", "trener bilan trenajyor zali"); GR = ("групповые", "guruh mashgʻulotlari"); UNI = ("UNIVERSAL: зал + группы", "UNIVERSAL: zal + guruhlar")
CARD = [p("month", 1500000, "клубная карта, безлимит", "klub kartasi, cheksiz"),
        p("3m", 2400000, "36 занятий", "36 ta mashgʻulot"), p("3m", 3200000, "75 занятий", "75 ta mashgʻulot"),
        p("6m", 5300000, "150 занятий", "150 ta mashgʻulot"),
        p("year", 5000000, "100 занятий", "100 ta mashgʻulot"), p("year", 8400000, "300 занятий", "300 ta mashgʻulot"),
        p("year", 10600000, "безлимит", "cheksiz")]
CHIMGAN = (trio(*GYM, 800000, 615000, 475000) + trio(*GR, 680000, 560000, 450000) + trio(*UNI, 820000, 625000, 510000)
           + [p("single", 100000), p("pack", 200000, "3 пробных занятия", "3 ta sinov mashgʻuloti")] + CARD)
YUNUS = (trio(*GYM, 900000, 700000, 550000) + trio(*GR, 750000, 600000, 500000) + trio(*UNI, 920000, 720000)
         + [p("single", 100000), p("pack", 150000, "3 пробных занятия", "3 ta sinov mashgʻuloti")] + CARD)
gs = json.load(open(P)); done = []
for g in gs:
    if g["slug"] == "nika-sport-chimgan":
        g["prices"] = CHIMGAN; done.append(g["slug"])
        g["priceNote"] = L("Скидки: «Утро» −10% (до 12:00), семейная −10%, 55+ −15%. Группы на 12:00–15:00 — 510 000 за 12 занятий. Детские абонементы — от 260 000.",
                           "Chegirmalar: «Ertalab» −10% (12:00 gacha), oilaviy −10%, 55+ −15%. 12:00–15:00 guruhlari — 12 mashgʻulot 510 000. Bolalar abonementi — 260 000 dan.")
    if g["slug"] == "nika-sport-yunusobod":
        g["prices"] = YUNUS; done.append(g["slug"])
        g["hours"] = [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "08:00", "close": "21:00"}]
        g["priceNote"] = L("Тренажёрный зал женский, с 16 лет. Днём (13:00–17:00) дешевле: зал — от 560 000 за 8 занятий. Детские групповые — от 330 000.",
                           "Trenajyor zali ayollar uchun, 16 yoshdan. Kunduzi (13:00–17:00) arzonroq: zal — 8 mashgʻulot 560 000 dan. Bolalar guruhlari — 330 000 dan.")
assert len(done) == 2, done
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1); print("обновлено:", done)
