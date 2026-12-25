"""Цены из актуальных хайлайтов Instagram и сайтов клубов: сплошной просмотр очереди 25.12.2026. Плюс ответ Panda Gym про VIP."""
import json
P, PM, D = "src/data/gyms.json", "src/data/gyms-gmaps.json", "2026-12-25"
gs = json.load(open(P)); gm = json.load(open(PM))
G = {g["slug"]: g for g in gs}; M = {g["slug"]: g for g in gm}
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
def put(slug, ig, prices, note, src=G, **kw):
    g = src[slug]; assert not g["prices"], slug
    if src is G: g["instagram"] = IG(ig)
    g["prices"] = prices; g["priceNote"] = note; g.update(kw)
def hrs(ru, uz): return ("Часы в профиле: " + ru + ".", "Sahifada ish vaqti: " + uz + ".")
def ser(kinds, sums, ru, uz): return [(k, s, ru, uz) for k, s in zip(kinds, sums)]
K4 = ("month", "3m", "6m", "year"); W4 = ("women_month", "3m", "6m", "year")
K5 = ("month", "2m", "3m", "6m", "year"); W5 = ("women_month", "2m", "3m", "6m", "year")

put("shakti", "shakti_uz", pr(IG("shakti_uz"), [("trial", 140000), ("single", 180000),
    ("month", 1100000, "8 занятий, все направления", "8 mashgʻulot, barcha yoʻnalishlar"), ("month", 1400000, "12 занятий, все направления", "12 mashgʻulot, barcha yoʻnalishlar")]), IGN)

me, wo = ("мужчины", "erkaklar"), ("женщины", "ayollar")
alpha = [("single", 100000), *ser(K4, (500000, 1200000, 2000000, 3000000), *me), *ser(W4, (400000, 900000, 1500000, 2100000), *wo),
    ("month_day", 400000, "05:00–16:00", "05:00–16:00"), ("student_month", 250000, "школьники 14–18 лет, 11:00–16:00", "14–18 yoshli oʻquvchilar, 11:00–16:00")]
for s in ("alpha-sport-sergeli-fit", "alpha-sport-sergeli-gym"):
    put(s, "alpha_sport_sergeli_gym", pr(IG("alpha_sport_sergeli_gym"), alpha), IGN, hours=daily("00:00", "24:00"))

a, b, v = ("06:00–15:00", "06:00–15:00"), ("мужчины, 06:00–23:00", "erkaklar, 06:00–23:00"), ("VIP", "VIP")
put("fitza", "fitza_gym", pr(IG("fitza_gym"), [("single", 60000), *ser(K4, (400000, 1100000, 1800000, 3200000), "мужчины, 06:00–15:00", "erkaklar, 06:00–15:00"),
    ("month", 500000, "мужчины, VIP, 06:00–15:00", "erkaklar, VIP, 06:00–15:00"), *ser(K4, (500000, 1300000, 2300000, 3700000), *b), ("month", 600000, "мужчины, VIP, 06:00–23:00", "erkaklar, VIP, 06:00–23:00"),
    *ser(W4, (400000, 1100000, 1800000, 2800000), "женщины, 06:00–23:00", "ayollar, 06:00–23:00"), ("women_month", 500000, "женщины, VIP", "ayollar, VIP")]), add(IGN, *hrs("06:00–23:00, дни не указаны", "06:00–23:00, kunlari koʻrsatilmagan")))

hf = []
for K, n, rows in ((K5, me, ((550, 900, 1300, 2400, 4000), (600, 1000, 1500, 2700, 4500), (800, 1400, 2000, 3500))), (W5, wo, ((500, 750, 1100, 2000, 3400), (550, 850, 1300, 2300, 3800), (700, 1200, 1700, 3000)))):
    for r, t in zip(rows, (("дневной, 06:00–17:00", "kunduzgi, 06:00–17:00"), ("вечерний, 17:00–23:00", "kechki, 17:00–23:00"), ("VIP", "VIP"))):
        hf += ser(K, [x * 1000 for x in r], n[0] + ", " + t[0], n[1] + ", " + t[1])
hf += [("year", 3500000, "мужчины, VIP, предпродажа", "erkaklar, VIP, oldindan sotuv"), ("year", 3000000, "женщины, VIP, предпродажа", "ayollar, VIP, oldindan sotuv")]
put("highfit", "highfit_tashkent", pr(IG("highfit_tashkent"), [("single", 70000, "06:00–17:00", "06:00–17:00"), ("single", 100000, "17:00–23:00", "17:00–23:00")] + hf),
    add(IGN, "Обычная цена годового VIP: мужчины 6 000 000, женщины 5 000 000 сум. Часы в профиле: 06:00–23:00, дни не указаны.", "Yillik VIPning odatiy narxi: erkaklar 6 000 000, ayollar 5 000 000 soʻm. Sahifada ish vaqti 06:00–23:00, kunlari koʻrsatilmagan."))

FR = "https://freedom-gym-clubuz.lovable.app/"; G["freedom-gym"]["prices"] = []
put("freedom-gym", "freedomgym_", pr(FR, [("single", 40000), ("month", 300000, "12 тренировок", "12 mashgʻulot"), ("month", 500000, "VIP, без ограничений", "VIP, cheksiz"),
    ("trainer", 400000, "месяц, базовый тренер", "oylik, bazaviy trener"), ("trainer", 600000, "месяц, тренировки и диета", "oylik, mashgʻulot va dieta")]), SN,
    hours=[{"code": "Mo-Sa", "days": {"ru": "Пн–Сб", "uz": "Du–Sha"}, "open": "08:00", "close": "23:00"}, {"code": "Su", "days": {"ru": "Вс", "uz": "Ya"}, "open": "10:00", "close": "20:00"}])

put("just-sense-it", "just.sense.it", pr(IG("just.sense.it"), [("trial", 90000), ("single", 180000), ("month", 900000, "8 занятий", "8 mashgʻulot"), ("month", 1000000, "12 занятий", "12 mashgʻulot"),
    ("month", 2000000, "VIP, 24 занятия", "VIP, 24 mashgʻulot"), ("year", 8000000)]), add(IGN, "Абонемент действует 29 дней.", "Abonement 29 kun amal qiladi."), women=True)

vs = ("VIP, со скидкой", "VIP, chegirma bilan")
for s in ("olympia-fitness-axangaran", "olympia-fitness-nurafshan"):
    put(s, "olympiaf1t", pr(IG("olympiaf1t"), [("single", 30000), ("month", 230000, "12 дней", "12 kun"), ("month", 290000, "16 дней", "16 kun"), ("month", 350000, "VIP, 30 дней", "VIP, 30 kun"),
        *ser(("3m", "6m", "year"), (722500, 1232500, 2167500), *vs)]),
        add(IGN, "VIP без скидки: 3 месяца 850 000, 6 месяцев 1 450 000, год 2 550 000 сум.", "VIP chegirmasiz: 3 oy 850 000, 6 oy 1 450 000, yil 2 550 000 soʻm."), phone2="+998 93 222 99 22")

put("air-gym", "air_gym_fitness", pr(IG("air_gym_fitness"), [("single", 100000), ("month", 600000, "мужчины, 12 посещений, 07:00–16:00", "erkaklar, 12 tashrif, 07:00–16:00"), ("month", 750000, "мужчины, 12 посещений, 07:00–00:00", "erkaklar, 12 tashrif, 07:00–00:00"),
    ("3m", 1500000, "мужчины, 36 посещений", "erkaklar, 36 tashrif"), *ser(K4, (850000, 1900000, 3500000, 4000000), "мужчины, VIP", "erkaklar, VIP"), *ser(("3m", "6m", "year"), (1600000, 2900000, 3500000), "женщины, VIP", "ayollar, VIP"),
    ("student_month", 450000, "12 посещений, 07:00–16:00", "12 tashrif, 07:00–16:00"), ("student_month", 600000, "12 посещений, весь день", "12 tashrif, kun boʻyi"), ("student_month", 750000, *v), ("3m", 1300000, "студенты, 36 посещений", "talabalar, 36 tashrif")]),
    add(IGN, "Студентам нужен студенческий билет. Часы в прайсе: 07:00–00:00, дни не указаны.", "Talabalarga talabalik guvohnomasi kerak. Narxlar roʻyxatida ish vaqti 07:00–00:00, kunlari koʻrsatilmagan."))

n1, n2 = ("09:00–17:00", "09:00–17:00"), ("09:00–20:30", "09:00–20:30")
def vol(k, s, t, c, cu, old): return (k, s, f"{t}, {c}, акция −30%, обычно {old}", f"{t}, {cu}, −30% aksiya, odatda {old}")
put("volna-uz", "volnauz.club_", pr(IG("volnauz.club_"), [("single", 250000), vol("month", 840000, n1[0], "10 занятий", "10 mashgʻulot", "1 200 000"), vol("month", 1015000, n1[0], "без ограничений", "cheksiz", "1 450 000"),
    vol("month", 1015000, n2[0], "10 занятий", "10 mashgʻulot", "1 450 000"), vol("month", 1260000, n2[0], "без ограничений", "cheksiz", "1 800 000")]),
    add(IGN, "Новогодняя акция, декабрь 2026. Пилатес на реформере в абонемент не входит: 250 000 сум за занятие.", "Yangi yil aksiyasi, 2026-yil dekabr. Reformerda pilates abonementga kirmaydi: bir mashgʻulot 250 000 soʻm."), women=True)

put("ping-pong-community", "pingpong.community", pr(IG("pingpong.community"), [("other", 50000, "стол за час, 11:00–18:00", "stol soatiga, 11:00–18:00"), ("other", 60000, "стол за час, 18:00–02:00", "stol soatiga, 18:00–02:00")]), IGN)

put("shoot-club-ice-city", "shootclub_uz", pr(IG("shootclub_uz"), [("single", 40000, "10 выстрелов", "10 ta oʻq uzish"), ("month", 800000, "12 посещений по 30 выстрелов", "12 tashrif, har biri 30 ta oʻq uzish")]), IGN, phone2="+998 90 994 85 85")

put("stone-force", "stone.force_mma", pr(IG("stone.force_mma"), [("single", 100000), ("month", 600000, "12 тренировок", "12 mashgʻulot"), ("month", 1000000, "каждый день", "har kuni"), ("trainer", 2500000, "12 персональных тренировок", "12 shaxsiy mashgʻulot")]),
    add(IGN, "Группы: дети 5–12, юниоры 12–18, взрослые 18+.", "Guruhlar: bolalar 5–12, oʻsmirlar 12–18, kattalar 18+."), phone2="+998 90 992 81 83")

court = [("other", 400000, "корт за час, до 4 человек", "kort soatiga, 4 kishigacha"), ("other", 25000, "аренда ракетки, 1 час", "raketka ijarasi, 1 soat")]
grp = [("pack", 1600000, "дети, 12 групповых занятий по 60 минут", "bolalar, 60 daqiqalik 12 guruh mashgʻuloti"), ("pack", 3000000, "взрослые, 12 групповых занятий по 60 минут", "kattalar, 60 daqiqalik 12 guruh mashgʻuloti")]
put("7-padel-oybek", "7padel.uzb", pr(IG("7padel.uzb"), court + grp), add(IGN, *hrs("07:00–22:00, дни не указаны", "07:00–22:00, kunlari koʻrsatilmagan")), phone2="+998 71 500 00 08")
put("7-padel-aeroport", "7padel.uzb", pr(IG("7padel.uzb"), court), add(IGN, *hrs("07:00–23:00, дни не указаны", "07:00–23:00, kunlari koʻrsatilmagan")), phone2="+998 71 500 00 08")

put("vostok-life-fitness", "vostok_fitness_andijon", pr(IG("vostok_fitness_andijon"), [("women_month", 450000, "через день", "kunora"), ("women_month", 550000, "каждый день", "har kuni")]),
    add(IGN, "Только для женщин. Часы в профиле: Пн–Пт 07:00–20:00, Сб 07:00–17:00, зимой до 17:00.", "Faqat ayollar uchun. Sahifada ish vaqti: Du–Ju 07:00–20:00, Sha 07:00–17:00, qishda 17:00 gacha."), women=True, phone2="+998 88 474 11 41")

az = []
for r, t in zip(((350, 900, 1600, 2500), (400, 1050, 1900, 3000), (500, 1300, 2300, 3500)), ("07:00–12:00", "12:00–17:00", "07:00–23:00")): az += ser(K4, [x * 1000 for x in r], "VIP, " + t, "VIP, " + t)
put("azza-fit", "azza_fitt", pr(IG("azza_fitt"), az), add(IGN, "Тренер оплачивается отдельно.", "Trener alohida toʻlanadi."))

mv = ("мужчины, VIP", "erkaklar, VIP")
put("massa-gym", "massagym_fc", pr(IG("massagym_fc"), [("single", 70000, *mv), *ser(K4, (650000, 1560000, 2730000, 4290000), *mv), ("trainer", 70000, "разовое занятие", "bir martalik mashgʻulot"), ("trainer", 600000, "12 занятий в месяц", "oyiga 12 mashgʻulot")]),
    add(IGN, "Пн, Ср, Пт 06:00–12:00 — женское время. Другие тарифы уточняйте в клубе. Часы в профиле: 06:00–00:00, дни не указаны.", "Du, Ch, Ju 06:00–12:00 — ayollar vaqti. Boshqa tariflarni klubdan soʻrang. Sahifada ish vaqti 06:00–00:00, kunlari koʻrsatilmagan."), phone2="+998 98 140 60 02")

PD = "https://proformdinamo.com/ru/abonement"
put("proform-dinamo-combat-arena", "proform_dinamo", pr(PD, [("single", 120000), ("month", 500000, "мужчины, 12 посещений", "erkaklar, 12 tashrif"), ("women_month", 400000, "женщины, 12 посещений", "ayollar, 12 tashrif"), ("year", 3000000, "без ограничений", "cheksiz")]),
    add(SN, "Это цены зала единоборств без тренера; групповые тренировки оплачиваются отдельно.", "Bu yakkakurash zalining trenersiz narxlari; guruh mashgʻulotlari alohida toʻlanadi."))

put("genesis-gym", None, pr(IG("genesis_gym.uz"), [("single", 40000), ("pack", 420000, "12 тренировок, 2 месяца", "12 mashgʻulot, 2 oy"), ("pack", 720000, "24 тренировки, 4 месяца", "24 mashgʻulot, 4 oy"), ("year", 3000000, "150 тренировок", "150 mashgʻulot"),
    ("pack", 240000, "пенсионеры, 16 тренировок, 2 месяца, днём", "nafaqaxoʻrlar, 16 mashgʻulot, 2 oy, kunduzi")]), add(IGN, "Пенсионерам днём разовое посещение 25 000 сум. Людям с инвалидностью вход бесплатный.", "Nafaqaxoʻrlarga kunduzi bir martalik tashrif 25 000 soʻm. Nogironligi bor odamlarga kirish bepul."), M)
put("semeynyy-basseyn-albatros", None, pr(IG("albatros.family.pool"), [("single", 120000, "взрослые, лето 2026", "kattalar, 2026-yil yozi"), ("single", 70000, "дети 3–12 лет, лето 2026", "3–12 yoshli bolalar, 2026-yil yozi")]),
    add(IGN, "Дети до 3 лет бесплатно. Аренда кабинки 300 000 сум.", "3 yoshgacha bolalar bepul. Kabina ijarasi 300 000 soʻm."), M)

G["panda-gym"]["priceNote"] = {"ru": "Мужской и женский залы раздельные. Клуб открыт круглосуточно. С VIP можно приходить каждый день, один раз в сутки. Во все абонементы входят бесплатный план питания и неделя начальных тренировок с тренером.",
    "uz": "Erkaklar va ayollar zali alohida. Klub kechayu kunduz ochiq. VIP bilan har kuni, sutkasiga bir marta kelish mumkin. Barcha abonementlarga bepul ovqatlanish dasturi va murabbiy bilan bir haftalik boshlangʻich mashgʻulot kiradi."}

json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
open(PM, "w").write(json.dumps(gm, ensure_ascii=False, indent=1))
