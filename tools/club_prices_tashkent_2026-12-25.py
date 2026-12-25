"""Цены из профилей и сайтов клубов (Ташкент): Xalima_N, Imperia, Solo Gym, Amirprofit, B7Gym, Feel ×3, Artgravity; часы/телефоны; чистка «address_details» в адресах. Снято 25.12.2026."""
import json, re
P, D = "src/data/gyms.json", "2026-12-25"
gs = json.load(open(P)); G = {g["slug"]: g for g in gs}
IG = lambda u: f"https://www.instagram.com/{u}/"
def pr(src, rows):
    out = []
    for r in rows:
        x = {"kind": r[0], "amount": r[1], "source": src, "checked": D}
        if len(r) > 2: x["note"] = {"ru": r[2], "uz": r[3]}
        out.append(x)
    return out
def daily(o, c): return [{"code": "Mo-Su", "days": {"ru": "Пн–Вс", "uz": "Du–Ya"}, "open": o, "close": c}]
IGN = {"ru": "Цены из профиля клуба в Instagram — могли измениться, уточняйте у клуба.", "uz": "Narxlar klubning Instagram sahifasidan — oʻzgargan boʻlishi mumkin, klubdan aniqlang."}
SN = {"ru": "Цены с сайта клуба — могли измениться, уточняйте у клуба.", "uz": "Narxlar klub saytidan — oʻzgargan boʻlishi mumkin, klubdan aniqlang."}
add = lambda n, ru, uz: {"ru": n["ru"] + " " + ru, "uz": n["uz"] + " " + uz}
def put(slug, ig, prices, note, **kw):
    g = G[slug]; assert not g["prices"], slug
    g["instagram"] = IG(ig); g["prices"] = prices; g["priceNote"] = note; g.update(kw)

w3 = ("3 раза в неделю", "haftada 3 marta")
put("xalima-n-fitness-club", "xalima_nfit", pr(IG("xalima_nfit"), [
    ("trial", 100000), ("month", 550000, *w3), ("3m", 1200000, *w3), ("6m", 2100000, *w3),
    ("other", 2400000, "8 месяцев, 3 раза в неделю", "8 oy, haftada 3 marta"), ("year", 3600000, *w3)]), IGN, hours=daily("09:00", "23:00"), women=True)

m, w = ("мужчины, VIP, со скидкой", "erkaklar, VIP, chegirma bilan"), ("женщины, VIP, со скидкой", "ayollar, VIP, chegirma bilan")
put("imperia-gym", "imperia_gym_club", pr(IG("imperia_gym_club"), [
    ("3m", 1200000, *m), ("6m", 2400000, *m), ("year", 3000000, *m), ("3m", 1000000, *w), ("6m", 1800000, *w), ("year", 2700000, *w)]),
    add(IGN, "Без скидки: мужчины 1 500 000, 3 000 000 и 4 000 000, женщины 1 200 000, 2 200 000 и 3 500 000 сум. Часы в профиле: 06:00–00:00, дни не указаны.",
             "Chegirmasiz: erkaklar 1 500 000, 3 000 000 va 4 000 000, ayollar 1 200 000, 2 200 000 va 3 500 000 soʻm. Sahifada ish vaqti 06:00–00:00, kunlari koʻrsatilmagan."))

put("solo-gym", "solo_gym.uz", pr(IG("solo_gym.uz"), [("month", 250000, "по акции, декабрь 2026", "aksiya narxi, 2026-yil dekabr")]),
    add(IGN, "Часы в профиле: 09:00–00:00, дни не указаны.", "Sahifada ish vaqti 09:00–00:00, kunlari koʻrsatilmagan."),
    phone2="+998 90 054 70 70", address={"ru": "Ташкент, улица Чукуркуприк, 24", "uz": "Toshkent, Chukurkuprik koʻchasi, 24"})

d, e, v = ("дневной, 00:00–16:00, 12 посещений в месяц", "kunduzgi, 00:00–16:00, oyiga 12 marta"), ("вечерний, 16:00–00:00, 12 посещений в месяц", "kechki, 16:00–00:00, oyiga 12 marta"), ("VIP, круглосуточно, без ограничений", "VIP, kechayu kunduz, cheksiz")
put("amirprofit", "amirpro.gym", pr(IG("amirpro.gym"), [
    ("single", 70000, "00:00–16:00", "00:00–16:00"), ("month", 400000, *d), ("3m", 899000, *d), ("6m", 1399000, *d), ("year", 1899000, *d),
    ("single", 100000, "16:00–00:00", "16:00–00:00"), ("month", 599000, *e), ("3m", 1199000, *e), ("6m", 1849000, *e), ("year", 2399000, *e),
    ("month", 649000, *v), ("3m", 1499000, *v), ("6m", 2099000, *v), ("year", 2699000, *v),
    ("trainer", 500000, "12 тренировок в месяц", "oyiga 12 mashgʻulot"), ("trainer", 1000000, "VIP, тренировка при каждом посещении", "VIP, har tashrifda mashgʻulot")]),
    add(IGN, "В декабре 2026 клуб объявил скидку 40% на абонементы на 6 и 12 месяцев: например, год VIP — 1 619 400 сум.",
             "2026-yil dekabrda klub 6 va 12 oylik abonementlarga 40% chegirma eʼlon qilgan: masalan, yillik VIP — 1 619 400 soʻm."), hours=daily("00:00", "24:00"))

h, f, vb, md = ("тренажёрный зал, 06:00–15:00", "trenajyor zali, 06:00–15:00"), ("тренажёрный зал, весь день", "trenajyor zali, kun boʻyi"), ("VIP: зал и кроссфит", "VIP: zal va krossfit"), ("тренажёрный зал, 13:00–18:00", "trenajyor zali, 13:00–18:00")
put("b7gym", "b7gym_", pr(IG("b7gym_"), [
    ("single", 100000), ("month", 400000, *md), ("3m", 1000000, *md),
    ("month", 500000, *h), ("3m", 1250000, *h), ("6m", 2200000, *h), ("year", 3900000, *h),
    ("month", 750000, *f), ("3m", 2000000, *f), ("6m", 3500000, *f), ("year", 5500000, *f),
    ("month", 1200000, *vb), ("3m", 3000000, *vb), ("6m", 4500000, *vb), ("year", 7500000, *vb),
    ("month", 450000, "кроссфит, весь день", "krossfit, kun boʻyi"), ("trainer", 800000, "10 занятий", "10 mashgʻulot")]), IGN, hours=daily("06:00", "23:00"))

FS = "https://feelclub.uz/"; s, u = ("стандартный: одна группа", "standart: bitta guruh"), ("единый: разные направления", "yagona: turli yoʻnalishlar")
feel = [("trial", 100000), ("single", 150000),
    ("pack", 800000, "8 тренировок, " + s[0], "8 mashgʻulot, " + s[1]), ("pack", 900000, "12 тренировок, " + s[0], "12 mashgʻulot, " + s[1]), ("pack", 2400000, "36 тренировок, " + s[0], "36 mashgʻulot, " + s[1]),
    ("month", 1100000, "12 тренировок, " + u[0], "12 mashgʻulot, " + u[1]), ("3m", 3000000, "36 тренировок, " + u[0], "36 mashgʻulot, " + u[1]),
    ("month", 1800000, "FEEL PRO, 28 тренировок", "FEEL PRO, 28 mashgʻulot")]
for sl in ("feel-by-istora-tur", "feel-by-istora-tur-mirzo-ulugbek", "feel-by-istora-tur-yunusabad"):
    put(sl, "feel_by_istoratur", pr(FS, feel), add(SN, "На направление LIBDO отдельные цены: 8 или 12 тренировок — 1 500 000 сум.", "LIBDO yoʻnalishi narxi alohida: 8 yoki 12 mashgʻulot — 1 500 000 soʻm."))

put("artgravity", "artgravity.tashkent", pr("https://alfagravity.uz/", [("trial", 180000), ("single", 230000),
    ("month", 1200000, "8 занятий", "8 mashgʻulot"), ("month", 1400000, "12 занятий", "12 mashgʻulot")]), SN)

g = G["fit-time"]; g["instagram"] = IG("fittime_uz"); g["phone2"] = "+998 94 755 99 00"

n = 0
for g in gs:
    for l, t in g["address"].items():
        c = re.sub(r",\s*(Qoʻshimcha kontekst uchun maydon nomi: )?address_details", "", t)
        if c != t: g["address"][l] = c; n += 1
assert n == 6, n
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
