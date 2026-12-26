"""Leras Berry (хайлайт «Прайс», с 01.02.2026) и Фабрика похудения (сайт hudey.uz): цены из открытых источников клубов."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
def mk(src):
    return lambda kind, amount, ru, uz: {"kind": kind, "amount": amount, "source": src, "checked": "2026-12-26", "note": L(ru, uz)}
gs = json.load(open(P)); by = {x["slug"]: x for x in gs}
g = by["leras-berry"]; IG = "https://www.instagram.com/leras.berry_dance/"; p = mk(IG)
g["instagram"] = IG
g["prices"] = [
    p("trial", 75000, "пробная тренировка", "sinov mashgʻuloti"),
    p("single", 100000, "групповое занятие", "guruh mashgʻuloti"),
    p("other", 600000, "групповые: стретчинг фит", "guruhda: stretching fit"),
    p("other", 600000, "групповые: зумба", "guruhda: zumba"),
    p("other", 600000, "групповые: ЛФК", "guruhda: davolovchi jismoniy tarbiya"),
    p("other", 600000, "групповые: стрип-дэнс", "guruhda: strip dance"),
    p("other", 600000, "групповые: тюбетейка микс", "guruhda: tyubeteyka mix"),
    p("other", 600000, "групповые: стрип-пластика на стуле и пилон, Вт и Чт", "guruhda: stulda strip-plastika va pilon, Se va Pa"),
    p("other", 650000, "групповые: дэнс-микс", "guruhda: dance mix"),
    p("other", 650000, "групповые: пилон", "guruhda: pilon"),
    p("trainer", 250000, "индивидуально, одно занятие", "yakka tartibda, bitta mashgʻulot"),
    p("trainer", 2500000, "индивидуально, 12 занятий", "yakka tartibda, 12 mashgʻulot"),
]
g["priceNote"] = L(
    "Студия для девушек. Прайс из Instagram студии, действует с 1 февраля 2026 года. Срок абонемента на групповые занятия в нём не указан, уточните в студии.",
    "Qizlar uchun studiya. Narxlar studiyaning Instagram sahifasidan, 2026-yil 1-fevraldan amal qiladi. Guruh abonementi muddati koʻrsatilmagan, studiyadan aniqlang.")
g = by["fabrika-poxudeniya"]; p = mk("https://hudey.uz/")
g["instagram"] = "https://www.instagram.com/fabrika_pohudeniya/"
g["prices"] = [
    p("month", 2000000, "групповые занятия", "guruh mashgʻulotlari"),
    p("single", 100000, "одно групповое занятие", "bitta guruh mashgʻuloti"),
    p("trainer", 600000, "персонально с автором метода, одна тренировка", "metod muallifi bilan yakka mashgʻulot"),
]
g["priceNote"] = L("Цены с сайта клуба hudey.uz. Расписание занятий уточните по телефону.",
                   "Narxlar klubning hudey.uz saytidan. Mashgʻulotlar jadvalini telefon orqali aniqlang.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
