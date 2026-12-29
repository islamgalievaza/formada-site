"""29.12.2026, ответы в директе. Бассейн «Дельфин» (Андижан): разовое 25–30 тыс., месяц 300–450 тыс.
Lady Fit, филиал Нурафшон (Шерози, 41): месяц 600 / 650 тыс., 3 раза в неделю, тренер 800 тыс., тел. 33 760 80 08."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
def mk(ig): return lambda kind, amount, ru, uz: {"kind": kind, "amount": amount, "source": ig, "checked": "2026-12-29", "byClub": True, "note": L(ru, uz)}
gs = json.load(open(P)); by = {x["slug"]: x for x in gs}
g = by["basseyn-delfin-sportivnoy-shkoli-no2-g-andijan"]; p = mk("https://www.instagram.com/and_2_son_sport_maktab_press/")
g["prices"] = [p("month", 300000, "занятия с тренером, от 300 000 до 450 000", "murabbiy bilan mashgʻulotlar, 300 000 dan 450 000 gacha"),
               p("single", 25000, "разовый вход, от 25 000 до 30 000", "bir martalik kirish, 25 000 dan 30 000 gacha")]
g["priceNote"] = {"ru": g["priceNote"]["ru"] + " Без тренера месяц стоит по-другому, сумму подскажут в школе.", "uz": g["priceNote"]["uz"] + " Murabbiysiz oylik toʻlov boshqacha, summasini maktabda aytishadi."}
g = by["mens-fit-lady-fit"]; p = mk("https://www.instagram.com/lady_fit_uz/")
g["phone"] = "+998 33 760 80 08"
g["prices"] = [p("month", 600000, "Lady Fit, дневной, вход с 08:00 до 16:00", "Lady Fit, kunduzgi, kirish 08:00 dan 16:00 gacha"),
               p("month", 650000, "Lady Fit, вход с 08:00 до 21:00", "Lady Fit, kirish 08:00 dan 21:00 gacha"),
               p("trainer", 800000, "услуги тренера", "murabbiy xizmati")]
g["priceNote"] = L("Цены женского зала. Абонемент на 3 дня в неделю, дни выбираете сами. Зал работает с 08:00 до 21:00. Цены мужского зала уточняем.",
                   "Ayollar zali narxlari. Abonement haftada 3 kunga, kunlarni oʻzingiz tanlaysiz. Zal 08:00 dan 21:00 gacha ishlaydi. Erkaklar zali narxlarini aniqlashtiryapmiz.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
