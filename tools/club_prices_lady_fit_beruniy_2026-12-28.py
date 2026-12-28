"""Lady Fit Beruniy: полный прайс (фото) и часы, прислал клуб в директ 28.12.2026."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
IG = "https://www.instagram.com/lady_fit_uz/"
p = lambda kind, amount, ru, uz: {"kind": kind, "amount": amount, "source": IG, "checked": "2026-12-28", "byClub": True, "note": L(ru, uz)}
gs = json.load(open(P)); g = next(x for x in gs if x["slug"] == "lady-fit-beruniy")
g["instagram"] = IG
g["hours"] = [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "08:00", "close": "21:00"}]
g["prices"] = [
    p("month", 600000, "«Бронза», 12 посещений", "«Bronza», 12 tashrif"),
    p("month", 850000, "«Сильвер», 24 посещения", "«Silver», 24 tashrif"),
    p("single", 120000, "одно занятие", "bir martalik mashgʻulot"),
    p("3m", 1500000, "«Голд», 36 посещений", "«Gold», 36 tashrif"),
    p("6m", 2800000, "«Платинум», 72 посещения", "«Platinum», 72 tashrif"),
    p("year", 4900000, "VIP, 144 посещения", "VIP, 144 tashrif"),
    p("trainer", 500000, "услуги тренера, от 500 000", "murabbiy xizmati, 500 000 dan"),
]
g["priceNote"] = L("Цены для женщин, филиал Беруни. Воскресенье выходной.", "Ayollar uchun narxlar, Beruniy filiali. Yakshanba dam olish kuni.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
