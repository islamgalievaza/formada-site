"""Геракл (Ташкент): цены и часы из хайлайтов «Прайс» и «Режим» (август 2026), акция из закреплённого поста 04.12.2026."""
import json
P = "src/data/gyms.json"; IG = "https://www.instagram.com/fitnes_club_gerakl/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz): return {"kind": kind, "amount": amount, "source": IG, "checked": "2026-12-26", "note": L(ru, uz)}
gs = json.load(open(P)); g = next(x for x in gs if x["slug"] == "gerakl")
g["instagram"] = IG
g["hours"] = [
    {"code": "Mo-Fr", "days": L("Пн–Пт", "Du–Ju"), "open": "08:00", "close": "22:00"},
    {"code": "Sa", "days": L("Сб", "Sha"), "open": "08:00", "close": "21:00"},
]
g["prices"] = [
    p("month", 600000, "тренажёрный зал, безлимит", "trenajyor zali, cheklovsiz"),
    p("month", 500000, "тренажёрный зал, 12 занятий", "trenajyor zali, 12 mashgʻulot"),
    p("month", 400000, "тренажёрный зал, 8 занятий", "trenajyor zali, 8 mashgʻulot"),
    p("single", 70000, "зал или групповое занятие", "zal yoki guruh mashgʻuloti"),
    p("3m", 1500000, "безлимит", "cheklovsiz"),
    p("3m", 1300000, "36 занятий", "36 mashgʻulot"),
    p("6m", 2800000, "безлимит", "cheklovsiz"),
    p("6m", 2400000, "72 занятия", "72 mashgʻulot"),
    p("year", 5400000, "безлимит", "cheklovsiz"),
    p("year", 4500000, "144 занятия", "144 mashgʻulot"),
    p("trainer", 950000, "12 занятий в месяц", "oyiga 12 mashgʻulot"),
    p("other", 550000, "групповые: фитнес", "guruhda: fitnes"),
    p("other", 600000, "групповые: фитнес-микс", "guruhda: fitnes-miks"),
    p("other", 600000, "групповые: восточные танцы", "guruhda: sharq raqslari"),
    p("other", 450000, "групповые: йога", "guruhda: yoga"),
    p("other", 300000, "групповые: ЛФК", "guruhda: davolovchi jismoniy tarbiya"),
    p("other", 350000, "групповые: K-pop", "guruhda: K-pop"),
    p("other", 450000, "групповые: хип-хоп", "guruhda: xip-xop"),
    p("other", 400000, "групповые: детские танцы, 3–7 лет", "guruhda: bolalar raqsi, 3–7 yosh"),
    p("other", 450000, "групповые: детские танцы, 8–15 лет", "guruhda: bolalar raqsi, 8–15 yosh"),
]
g["priceNote"] = L(
    "До 1 января 2027 года действует акция: годовой абонемент на 144 занятия за 1 999 999 сумов. Воскресенье — выходной. Срок абонемента на групповые в прайсе не указан, уточните в клубе. Прайс из профиля клуба в Instagram, август 2026 года.",
    "2027-yil 1-yanvargacha aksiya: 144 mashgʻulotli yillik abonement 1 999 999 soʻm. Yakshanba — dam olish kuni. Guruh mashgʻulotlari abonementi muddati koʻrsatilmagan, klubdan aniqlang. Narxlar klubning Instagram sahifasidan, 2026-yil avgust.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
