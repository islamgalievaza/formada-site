"""Ответы в директе 29–30.12.2026: Venom, Paxtakor Fight Club, Xakimov Fit, Men's Fit & Lady Fit, Anneta Pump."""
import json
P, PM = "src/data/gyms.json", "src/data/gyms-gmaps.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(ig, kind, amount, ru, uz): return {"kind": kind, "amount": amount, "source": f"https://www.instagram.com/{ig}/", "checked": "2026-12-30", "byClub": True, "note": L(ru, uz)}
def h(code, ru, uz, o, c): return {"code": code, "days": L(ru, uz), "open": o, "close": c}
MWF = ("Mo,We,Fr", "Пн, Ср, Пт", "Du, Cho, Ju")
gs = json.load(open(P)); by = {x["slug"]: x for x in gs}

g = by["venom-gym"]; g.pop("priceNote", None)
g["prices"].insert(1, p("venom_gym1", "month", 800000, "VIP, можно ходить каждый день", "VIP, har kuni kelish mumkin"))

g = by["pahtakor-fight-club"]
g["hours"] = [h(*MWF, "15:00", "21:00"), h("Tu,Th", "Вт, Чт", "Se, Pa", "16:30", "22:00"), h("Sa", "Сб", "Sha", "18:30", "22:00")]
g["priceNote"] = L("Детей берут с 4 лет. Пн, Ср, Пт: детская борьба 15:00–16:30, MMA 16:30–18:30, борьба 19:00–21:00. Вт, Чт: MMA 16:30–18:30 и 20:00–22:00, детская MMA 18:30–20:00. Сб: детская MMA 18:30–20:00, MMA 20:00–22:00. Телефоны тренеров: MMA 90 346 89 29 и 90 799 90 00, борьба 99 864 31 13, детская MMA 93 513 09 99.",
                   "Bolalarni 4 yoshdan qabul qilishadi. Du, Cho, Ju: bolalar kurashi 15:00–16:30, MMA 16:30–18:30, kurash 19:00–21:00. Se, Pa: MMA 16:30–18:30 va 20:00–22:00, bolalar MMA 18:30–20:00. Sha: bolalar MMA 18:30–20:00, MMA 20:00–22:00. Murabbiylar telefoni: MMA 90 346 89 29 va 90 799 90 00, kurash 99 864 31 13, bolalar MMA 93 513 09 99.")

g = by["xakimov-fit-samarkand"]
g["prices"] += [p("xfit_samarkand", "month", 1000000, "без ограничения по времени", "vaqt cheklovisiz"),
                p("xfit_samarkand", "single", 100000, "разовое посещение", "bir martalik tashrif")]
g["priceNote"] = L("Есть зал с грушами, групповых занятий нет. Воскресенье выходной.", "Boks qoplari bor zal bor, guruh mashgʻulotlari yoʻq. Yakshanba dam olish kuni.")

g = by["mens-fit-lady-fit"]; n = g["priceNote"]
g["priceNote"] = L("В мужской зал звоните по номеру 98 300 80 08, в женский 33 760 80 08. " + n["ru"], "Erkaklar zali telefoni 98 300 80 08, ayollar zali telefoni 33 760 80 08. " + n["uz"])
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)

raw = open(PM).read(); gm = json.loads(raw)
L2 = gm if isinstance(gm, list) else next(v for v in gm.values() if isinstance(v, list))
g = {x["slug"]: x for x in L2}["anneta-pump-studio"]; ig = "anneta_pump"
g["instagram"] = f"https://www.instagram.com/{ig}/"; g["phone"] = "+998 77 012 38 23"
g["address"] = L("Ташкент, улица Фидокор, 10", "Toshkent, Fidokor koʻchasi, 10")
g["hours"] = [h(*MWF, "09:00", "21:00")]
g["prices"] = [p(ig, "month", 1000000, "12 занятий", "12 ta mashgʻulot"), p(ig, "single", 150000, "разовое занятие", "bir martalik mashgʻulot"),
               p(ig, "trainer", 250000, "индивидуальное занятие", "individual mashgʻulot")]
g["priceNote"] = L("Тренировки начинаются в 9:00, 10:00, 12:00, 13:00, 18:00, 19:00 и 20:00. Есть группы Body Pump и для начинающих.",
                   "Mashgʻulotlar 9:00, 10:00, 12:00, 13:00, 18:00, 19:00 va 20:00 da boshlanadi. Body Pump va yangi boshlovchilar guruhlari bor.")
json.dump(gm, open(PM, "w"), ensure_ascii=False, indent=1)
