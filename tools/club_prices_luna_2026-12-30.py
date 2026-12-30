"""Luna (женский велнес-клуб): прайс из закреплённого поста @luna.womenclub от 01.07.2026, три слайда."""
import json
PM = "src/data/gyms-gmaps.json"; ig = "https://www.instagram.com/luna.womenclub/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz): return {"kind": kind, "amount": amount, "source": "https://www.instagram.com/p/DaPS6YtjfXh/", "checked": "2026-12-30", "note": L(ru, uz)}
gm = json.load(open(PM)); g = {x["slug"]: x for x in gm}["luna"]
g["instagram"] = ig; g["women"] = True
g["types"] = ["pilates", "yoga", "stretching", "group"]
g["address"] = L("Ташкент, улица Махтумкули, 1, БЦ «Каян», 16 этаж", "Toshkent, Maxtumquli koʻchasi, 1, «Kayan» biznes markazi, 16-qavat")
R, C, S = L("пилатес на реформере", "reformerda pilates"), L("сайклинг", "saykling"), L("йога, стретчинг, TRX и другие группы", "yoga, stretching, TRX va boshqa guruhlar")
def n(b, ru, uz): return (b["ru"] + ", " + ru, b["uz"] + ", " + uz)
one = ("одно занятие", "bitta mashgʻulot")
def m(k): return (f"{k} занятий в месяц" if k > 4 else "4 занятия в месяц", f"oyiga {k} ta mashgʻulot")
q = ("20 занятий на 3 месяца", "3 oyga 20 ta mashgʻulot")
g["prices"] = [p("trial", 550000, "3 занятия на 7 дней для знакомства: реформер, сайклинг, группа", "tanishuv uchun 7 kunga 3 ta mashgʻulot: reformer, saykling, guruh")]
for b, s, a4, a8, a12, a20 in ((R, 300000, 1000000, 2200000, 2700000, 4000000), (C, 200000, 700000, 1400000, 2000000, 3600000), (S, 250000, 950000, 1800000, 2500000, 3500000)):
    g["prices"] += [p("single", s, *n(b, *one)), p("month", a4, *n(b, *m(4))), p("month", a8, *n(b, *m(8))), p("month", a12, *n(b, *m(12))), p("3m", a20, *n(b, *q))]
g["prices"] += [p("month", 2490000, "по 4 занятия: реформер, сайклинг, группа", "4 tadan mashgʻulot: reformer, saykling, guruh"),
                p("trainer", 500000, "персонально на реформере", "reformerda individual"), p("trainer", 450000, "персонально: йога, стретчинг и другое", "individual: yoga, stretching va boshqalar"), p("trainer", 350000, "персонально, сайклинг", "individual saykling")]
g["priceNote"] = L("Только для женщин. Нужна запись и предоплата 50%. До 12:00 есть дневные абонементы: 8 занятий за 1 550 000. Абонемент на все направления: 12 занятий за 4 200 000. Отменить запись нужно минимум за 6 часов, иначе занятие спишут. Цены из профиля клуба в Instagram, они могли измениться.",
                   "Faqat ayollar uchun. Oldindan yozilish va 50% oldindan toʻlov kerak. Soat 12:00 gacha kunduzgi abonement bor: 8 ta mashgʻulot 1 550 000 soʻm. Barcha yoʻnalishlar uchun abonement: 12 ta mashgʻulot 4 200 000 soʻm. Yozilishni kamida 6 soat oldin bekor qilish kerak, aks holda mashgʻulot hisobdan yechiladi. Narxlar klubning Instagram sahifasidan, oʻzgargan boʻlishi mumkin.")
json.dump(gm, open(PM, "w"), ensure_ascii=False, indent=1)
