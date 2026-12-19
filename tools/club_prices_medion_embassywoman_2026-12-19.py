"""Цены Medion Sport и Embassy Woman из директа @formada.uz 19.12.2026 (ответы клубов — Соцсети/Директ залам/ответы — Medion Sport 19.12.md, ответы — Embassy Woman 19.12.md)."""
import json
P = "src/data/gyms.json"
D = "2026-12-19"
def L(ru, uz): return {"ru": ru, "uz": uz}
def mk(ig):
    def p(kind, amount, note=None):
        r = {"kind": kind, "amount": amount, "source": ig, "checked": D, "byClub": True}
        if note: r["note"] = L(*note)
        return r
    return p
def H(sa_o, sa_c, su_o, su_c):
    return [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": sa_o, "close": sa_c},
            {"code": "Su", "days": L("Вс", "Yak"), "open": su_o, "close": su_c}]

m = mk("https://instagram.com/medionsport")
FD = ("Full Day 7:00–22:00", "Full Day 7:00–22:00")
MEDION = [
    m("single", 120000, ("зал, CrossFit или Fight самостоятельно", "zal, CrossFit yoki Fight mustaqil")),
    m("other", 150000, ("разовое групповое занятие", "bir martalik guruh mashgʻuloti")),
    m("month_day", 800000, ("Standard 7:00–16:00", "Standard 7:00–16:00")),
    m("month", 1000000, ("Night 16:00–22:00", "Night 16:00–22:00")),
    m("month", 1200000, FD),
    m("women_month", 700000, ("Lady's Gym, Standard 7:00–16:00", "Lady's Gym, Standard 7:00–16:00")),
    m("women_month", 1100000, ("Lady's Gym, Full Day 7:00–22:00", "Lady's Gym, Full Day 7:00–22:00")),
    m("3m", 3240000, FD),
    m("6m", 6120000, FD),
    m("year", 7200000, ("Standard 7:00–16:00", "Standard 7:00–16:00")),
    m("year", 10800000, FD),
    m("pack", 1000000, ("групповые бокс, MMA или CrossFit — 12 тренировок в месяц", "guruh: boks, MMA yoki CrossFit — oyiga 12 mashgʻulot")),
    m("other", 1500000, ("Gym Family на двоих, месяц Full Day", "Gym Family ikki kishiga, bir oy Full Day")),
    m("trainer", 1200000, ("персональные, 12 занятий, в группе до 3 человек", "shaxsiy, 12 mashgʻulot, 3 kishigacha")),
    m("trainer", 2040000, ("индивидуальные, 12 занятий, один на один", "individual, 12 mashgʻulot, yakkama-yakka")),
]
MEDION_NOTE = L("Цены одинаковы для тренажёрного зала, Fight Zone и CrossFit. Абонементы на 3, 6 и 12 месяцев — со скидкой 10, 15 и 25%.",
                "Narxlar trenajyor zali, Fight Zone va CrossFit uchun bir xil. 3, 6 va 12 oylik abonementlarga 10, 15 va 25% chegirma.")

e = mk("https://instagram.com/embassywoman")
PROMO = ("новогодняя акция до 30 декабря", "yangi yil aksiyasi 30-dekabrgacha")
EMBW = [
    e("single", 100000),
    e("month", 750000, ("безлимит", "cheksiz")),
    e("3m", 880000, PROMO),
    e("3m", 1800000, ("безлимит", "cheksiz")),
    e("3m", 1560000, ("12 посещений в месяц", "oyiga 12 marta")),
    e("6m", 1540000, PROMO),
    e("6m", 3150000, ("безлимит", "cheksiz")),
    e("6m", 2730000, ("12 посещений в месяц", "oyiga 12 marta")),
    e("year", 2200000, PROMO),
    e("year", 4500000, ("безлимит", "cheksiz")),
    e("year", 3900000, ("12 посещений в месяц", "oyiga 12 marta")),
    e("other", 800000, ("стретчинг, йогалатес, арабские танцы, стрип-пластика или фит-микс — 12 занятий", "stretching, yogalates, arab raqslari, strip-plastika yoki fit-miks — 12 mashgʻulot")),
    e("other", 600000, ("зумба — 12 занятий", "zumba — 12 mashgʻulot")),
    e("trainer", 650000, ("12 занятий в месяц, оплачивается отдельно от абонемента", "oyiga 12 mashgʻulot, abonementdan alohida")),
]
EMBW_NOTE = L("Новогодняя акция действует до 30 декабря. Тренер оплачивается отдельно от абонемента.",
              "Yangi yil aksiyasi 30-dekabrgacha. Murabbiy abonementdan alohida toʻlanadi.")

DATA = {"medion-sport": (MEDION, MEDION_NOTE, H("07:00", "22:00", "09:00", "21:00")),
        "embassy-woman-yunusobod": (EMBW, EMBW_NOTE, H("07:00", "22:00", "09:00", "18:00"))}
gs = json.load(open(P)); seen = set()
for g in gs:
    if g["slug"] in DATA:
        g["prices"], g["priceNote"], g["hours"] = DATA[g["slug"]]
        seen.add(g["slug"])
assert seen == set(DATA), set(DATA) - seen
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok", sorted(seen))
