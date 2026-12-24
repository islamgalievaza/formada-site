"""24.12.2026: 20 самых показываемых в Google карточек — часы, адреса, цены, фото, закрытые клубы. Запуск из корня: python3 -I tools/top20_2026-12-24.py"""
import json
D = "2026-12-24"
load = lambda n: json.load(open(f"src/data/{n}.json", encoding="utf-8"))
def save(n, d): open(f"src/data/{n}.json", "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1))
G, M, X, P = load("gyms"), load("gyms-gmaps"), load("gyms-extra"), load("places")
PH, GA = load("gym-photos"), load("gym-gallery")
by = {g["slug"]: g for g in G + M}
L = lambda ru, uz: {"ru": ru, "uz": uz}
DAYS = {"Mo-Su": L("Пн–Вс", "Du–Ya"), "Mo-Sa": L("Пн–Сб", "Du–Sh"), "Mo-Fr": L("Пн–Пт", "Du–Ju"), "Sa-Su": L("Сб–Вс", "Sh–Ya"), "Tu-Sa": L("Вт–Сб", "Se–Sh")}
def H(*a): return [{"code": c, "days": DAYS[c], "open": o, "close": z} for c, o, z in a]
def price(kind, amount, src, note=None, frm=False):
    p = {"kind": kind, "amount": amount, "from": frm, "source": src, "checked": D}
    if note: p["note"] = note
    return p
GIS = "https://2gis.uz/tashkent/firm/"
def up(slug, **kw):
    g = by[slug]
    for k, v in kw.items(): g[k] = v
    g["source"]["checked"] = D

up("casl-fit", address=L("Ташкент, улица Янги Алмазар, 51Б/1", "Toshkent, Yangi Olmazor koʻchasi, 51B/1"), hours=H(("Mo-Su", "06:00", "24:00")),
   types=["gym", "group", "stretching"], prices=[price("month", 250000, GIS + "70000001116683676", frm=True)])
up("casl-fit-3", address=L("Бухара, махалля Бехиштиён", "Buxoro, Behishtiyon mahallasi"))
up("casl-fit-4", address=L("Андижан, махалля Урикзор", "Andijon, Oʻrikzor mahallasi"))
up("kaizen-jiu-jitsu-academy", types=["martial", "kids"], address=L("Ташкент, улица Козитарнов, 21", "Toshkent, Qozitarnov koʻchasi, 21"), bookingUrl="https://kaizenjiujitsu.uz/",
   prices=[price("single", 100000, "https://kaizenjiujitsu.uz/"), price("month", 600000, "https://kaizenjiujitsu.uz/")],
   priceNote=L("Первая тренировка бесплатно. Занятия в понедельник, среду и пятницу: дети 6–14 лет — 17:00–18:00, взрослые начинающие — 19:30–20:30, опытные — 20:30–21:30.",
               "Birinchi mashgʻulot bepul. Mashgʻulotlar dushanba, chorshanba va juma kunlari: 6–14 yoshli bolalar — 17:00–18:00, yangi boshlagan kattalar — 19:30–20:30, tajribalilar — 20:30–21:30."))
up("fitness-planet", address=L("Ташкент, улица Кушбеги, 46, цокольный этаж", "Toshkent, Qushbegi koʻchasi, 46, yertoʻla qavati"), hours=H(("Mo-Su", "06:00", "23:00")), phone2="+998 99 816 14 00",
   prices=[price("month", 500000, GIS.replace("firm/", "search/Fitness%20Planet"), frm=True)])
up("plaza-fcc", address=L("Ташкент, улица Авиасозлар, 128, 3 этаж", "Toshkent, Aviasozlar koʻchasi, 128, 3-qavat"), types=["gym", "crossfit"], instagram="https://www.instagram.com/plaza_fcc/",
   prices=[price("month", 400000, GIS + "70000001063816379", frm=True)], priceNote=L("Площадь клуба — 1300 м², из них 400 м² — отдельный женский зал.", "Klub maydoni — 1300 m², shundan 400 m² — alohida ayollar zali."))
up("freedom-gym", prices=[price("month", 300000, GIS + "70000001036790880", frm=True)])
up("level-gym", hours=H(("Mo-Su", "07:00", "24:00")))
up("iba-fit", address=L("Ташкент, 8-й проезд Мироншаха, 16", "Toshkent, Mironshoh 8-tor koʻchasi, 16"), types=["gym", "boxing"])
up("buka-fit-minor", address=L("Ташкент, набережная Анхора, 57А", "Toshkent, Anhor boʻyi koʻchasi, 57A"), types=["gym", "pool", "boxing"], amenities=["sauna"], phone2="+998 90 018 33 34",
   instagram="https://www.instagram.com/bukafit_mi/",
   priceNote=L("Клуб только для мужчин. Тариф Full Time — на весь день, Half Time — по будням 07:00–16:00, в выходные 09:00–16:00. В абонемент входят зал, кардио, два бассейна, финская сауна, хаммам и зона бокса.",
               "Klub faqat erkaklar uchun. Full Time tarifi — kun boʻyi, Half Time — ish kunlari 07:00–16:00, dam olish kunlari 09:00–16:00. Abonementga zal, kardio, ikkita basseyn, fin saunasi, hammom va boks zonasi kiradi."))
up("lady-only", hours=H(("Tu-Sa", "07:00", "22:00")), phone2="+998 99 805 22 99", instagram=None, address=L("Ташкент, улица Нукус, 27А, 3 этаж", "Toshkent, Nukus koʻchasi, 27A, 3-qavat"))
up("wellness-fitness", hours=H(("Mo-Sa", "07:00", "22:00")), phone2="+998 71 245 90 60")
up("ledoviy-katok-riviera-mall", hours=H(("Mo-Su", "10:30", "21:20")), address=L("Ташкент, улица Нодиры, 4, ТЦ Riviera, 3 этаж", "Toshkent, Nodira koʻchasi, 4, Riviera savdo markazi, 3-qavat"))
up("sauna-delfin", name=L("Сауна «Дельфин»", "«Delfin» saunasi"), brand="Сауна «Дельфин»", types=["spa", "pool"], address=L("Наманган, 1-й микрорайон, 65", "Namangan, 1-mikrorayon, 65"), hours=H(("Mo-Su", "09:00", "01:00")))
up("chekhov-underground", priceNote=L("Первое занятие бесплатно. Цены клуб не публикует, но тарифы известны: Sunrise 07:00–12:00, Siesta 12:00–17:00, VIP 07:00–23:00.",
                                      "Birinchi mashgʻulot bepul. Klub narxlarni eʼlon qilmaydi, lekin tariflar maʼlum: Sunrise 07:00–12:00, Siesta 12:00–17:00, VIP 07:00–23:00."))
up("chekhov-sagban", phone2="+998 55 514 77 88")
# levelgym.uz — шаблон, выставленный на продажу, не сайт клуба: его «цены» и ссылку убираем
for k in ("prices", "hours", "website"): X["level-gym"].pop(k, None)
# ozsport.uz — посторонний аккаунт, ошибочно попал в 19 карточек
n = 0
for g in G + M:
    if "ozsport.uz" in (g.get("instagram") or ""): g["instagram"] = None; n += 1
print("снят ozsport.uz:", n)

# закрытые World Gym
w = by["world-gym"]; w.update(gone=D, hours=[], phone=None, address=L("Ташкент, улица Саида Барака, 16Г", "Toshkent, Said Baraka koʻchasi, 16G")); w["source"]["checked"] = D
pl = {p["slug"]: p for p in P}
q = pl["world-gym-trenajor-zali-tashkent"]
q.update(gone=D, opening_hours=None, website=None, address="ул. Дамарик, 1А")
YA = lambda u: {"name": "Яндекс Карты", "url": u, "checked": D}
q["extra"] = {"title": L("World Gym на Дамарик закрылся: какие залы работают рядом", "World Gym (Damariq) yopilgan: yaqin atrofda qaysi zallar ishlaydi"),
  "desc": L("Клуб World Gym на Дамарик в Ташкенте больше не работает. Показываем действующие залы рядом: цены, часы, расстояние.", "Toshkentdagi Damariq koʻchasidagi World Gym endi ishlamaydi. Yaqin atrofdagi ishlayotgan zallar: narxlar, ish vaqti, masofa."),
  "lead": L("Клуб больше не работает: на Яндекс Картах он отмечен как закрытый. Проверили 24.12.2026. Ниже — действующие залы рядом.", "Klub endi ishlamaydi: Yandex Xaritada yopilgan deb belgilangan. 24.12.2026 kuni tekshirildi. Quyida — yaqin atrofdagi ishlayotgan zallar."), "src": YA("https://yandex.uz/maps/?text=World%20Gym%20Ташкент")}
t = pl["trenazhernaya-tashkent"]
t["extra"] = {"title": L("Фитнес-зал на улице Ширин, Учтепа: адрес и залы рядом с ценами", "Shirin koʻchasidagi fitnes zal, Uchtepa: manzil va yaqin zallar narxi"),
  "lead": L("На карте здесь отмечен тренажёрный зал без названия и телефона, поэтому перед визитом лучше выбрать запасной вариант. На этой же улице работает Green Gym: Ширин, 54, ежедневно 15:00–23:00, +998 97 764 24 57.",
            "Xaritada bu yerda nomi va telefoni koʻrsatilmagan trenajyor zali belgilangan, shuning uchun borishdan oldin zaxira variant tanlagan maʼqul. Shu koʻchada Green Gym ishlaydi: Shirin, 54, har kuni 15:00–23:00, +998 97 764 24 57."),
  "src": YA("https://yandex.uz/maps/org/green_gym/232390036020/")}

# фото: порядок = порядок в галерее
PICS = {"casl-fit": ("casl_fit/16774041772", 3, 4, 2), "casl-fit-3": ("caslfit/124394357260", 1, 5, 4), "casl-fit-4": ("casl_fit/177197655060", 3, 4, 1), "fitness-planet": ("fitness_planet/232708627419", 0, 2, 5),
 "plaza-fcc": ("plaza/71733019079", 1, 4), "level-gym": ("level_gym/194967074391", 3, 2), "iba-fit": ("iba_fit/194499293341", 3, 2, 5), "buka-fit-minor": ("buka_fit_minor/174137617611", 1, 3), "lady-only": ("lady_only/93578221262", 0, 4),
 "wellness-fitness": ("wellness_fitness/56360491922", 0, 4, 2), "basseyn-delfin-sportivnoy-shkoli-no2-g-andijan": ("delfin/175003292299", 0, 2), "sauna-delfin": ("delfin/90060000738", 4, 0, 3), "ledoviy-katok-riviera-mall": ("riviera_ice_rink/43990944419", 2)}
for s, (org, *ids) in PICS.items():
    a = [{"src": f"/images/zal/{s}-{i}-800.jpg", "big": f"/images/zal/{s}-{i}.jpg", "source": "Яндекс Карты", "url": f"https://yandex.uz/maps/org/{org}/gallery/"} for i in range(1, len(ids) + 1)]
    PH[s] = a[0]; GA[s] = a
save("gyms", G); save("gyms-gmaps", M); save("gyms-extra", X); save("places", P); save("gym-photos", PH); save("gym-gallery", GA)
