"""Цены из директа @formada.uz 21.12.2026: UNFITNESS, Merci Danse, FAZISH FITNESS WOMAN, Йога с Лазизой, Spine Center (часы).
Ответы клубов — Соцсети/Директ залам/ответы — <клуб> 21.12.md."""
import json
P = "src/data/gyms.json"
D = "2026-12-21"
def L(ru, uz): return {"ru": ru, "uz": uz}
def mk(ig):
    def p(kind, amount, note=None):
        r = {"kind": kind, "amount": amount, "source": ig, "checked": D, "byClub": True}
        if note: r["note"] = L(*note)
        return r
    return p
def h(code, ru, uz, o, c): return {"code": code, "days": L(ru, uz), "open": o, "close": c}

# UNFITNESS — прайс 2026 и режим из профиля, клуб прислал сам
u = mk("https://instagram.com/unfitnessclub")
M, W = ("мужчины", "erkaklar"), ("женщины", "ayollar")
def uu(kind, amt, who, day):
    n = (who[0] + (", дневной 06:00–16:00" if day else ", полный"), who[1] + (", kunduzgi 06:00–16:00" if day else ", toʻliq"))
    return u(kind, amt, n)
UNF = []
for who, day, row in [(M, True, (550000, 1320000, 2475000, 4200000)), (M, False, (750000, 1800000, 3100000, 5400000)),
                      (W, True, (350000, 945000, 1680000, 3000000)), (W, False, (490000, 1250000, 2000000, 3500000))]:
    for kind, amt in zip(("month_day" if day else "month", "3m", "6m", "year"), row):
        UNF.append(uu(kind, amt, who, day))
UNF_NOTE = L("Есть рассрочка через Uzum Nasiya — до 12 месяцев.", "Uzum Nasiya orqali 12 oygacha boʻlib toʻlash mumkin.")
UNF_H = [h("Mo-Sa", "Пн–Сб", "Du–Sha", "06:00", "24:00"), h("Su", "Вс", "Yak", "09:00", "23:00")]
UNF_ADDR = L("Ташкент, Юнусабадский район, улица Ахмада Дониша, 4/80", "Toshkent, Yunusobod tumani, Ahmad Donish koʻchasi, 4/80")

# Merci Danse
m = mk("https://instagram.com/mercidanse")
MERCI = [
    m("month", 600000, ("взрослые, в зависимости от направления", "kattalar, yoʻnalishga qarab")),
    m("month", 700000, ("взрослые, в зависимости от направления", "kattalar, yoʻnalishga qarab")),
    m("month", 900000, ("взрослые, в зависимости от направления", "kattalar, yoʻnalishga qarab")),
    m("single", 70000, ("взрослые, в зависимости от направления", "kattalar, yoʻnalishga qarab")),
    m("single", 80000, ("взрослые, в зависимости от направления", "kattalar, yoʻnalishga qarab")),
    m("single", 100000, ("взрослые, в зависимости от направления", "kattalar, yoʻnalishga qarab")),
    m("month", 500000, ("детские направления", "bolalar yoʻnalishlari")),
    m("trial", 60000, ("детские направления", "bolalar yoʻnalishlari")),
]
MERCI_NOTE = L("Студия в ТЦ «Парус», 5-й этаж — подниматься на лифте. Цена абонемента и разового зависит от направления.",
               "Studiya «Parus» savdo markazida, 5-qavat — liftda chiqiladi. Narx yoʻnalishga bogʻliq.")
MERCI_H = [h("Mo-Sa", "Пн–Сб", "Du–Sha", "10:00", "21:00")]
MERCI_ADDR = L("Ташкент, улица Катартал, 60, ТЦ «Парус», 5-й этаж", "Toshkent, Katartal koʻchasi, 60, «Parus» savdo markazi, 5-qavat")

# FAZISH FITNESS WOMAN
f = mk("https://instagram.com/fazish_fitness_woman")
FAZ = [f("month", 600000, ("взрослые", "kattalar")), f("single", 70000, ("взрослые", "kattalar")),
       f("month", 400000, ("дети", "bolalar")), f("single", 50000, ("дети", "bolalar"))]
FAZ_NOTE = L("Расписание: Пн, Ср, Пт — 8:30 аэробика, 10:00 шейпинг, 13:00 танцы для детей, 15:00 аэробика, 19:00 шейпинг; "
             "Вт, Чт, Сб — 10:00 шейпинг, 12:00 ЛФК, 16:00 гимнастика, 19:00 аэробика. Есть массаж по записи.",
             "Jadval: Du, Ch, Ju — 8:30 aerobika, 10:00 sheyping, 13:00 bolalar raqsi, 15:00 aerobika, 19:00 sheyping; "
             "Se, Pa, Sha — 10:00 sheyping, 12:00 LFK, 16:00 gimnastika, 19:00 aerobika. Massaj — oldindan yozilib.")

# Йога с Лазизой
l = mk("https://instagram.com/laziza_yoga")
LAZ = [l("single", 100000, ("разовое занятие", "bir martalik mashgʻulot")),
       l("pack", 720000, ("8 занятий", "8 mashgʻulot")), l("pack", 800000, ("10 занятий", "10 mashgʻulot"))]
LAZ_NOTE = L("В холодное время занятия проходят в зале: Ц-1, улица Узбекистон Овози, 21, 4-й этаж, зал Osanka. Расписание: Пн, Ср, Пт в 10:30 — инь-йога в студии Shakti.",
             "Sovuq kunlarda mashgʻulotlar zalda: Ts-1, Oʻzbekiston Ovozi koʻchasi, 21, 4-qavat, Osanka zali. Jadval: Du, Ch, Ju soat 10:30 — Shakti studiyasida in-yoga.")

# Spine Center — цены клуб не сообщает, только часы
SP_NOTE = L("Пробное занятие и осмотр — бесплатно, занятия групповые. Стоимость курса клуб сообщает при записи. Обеденный перерыв 15:00–16:00.",
            "Sinov mashgʻuloti va koʻrik — bepul, mashgʻulotlar guruhda. Kurs narxini klub yozilishda aytadi. Tushlik tanaffusi 15:00–16:00.")
SP_ALAI = [h("Mo-Fr", "Пн–Пт", "Du–Ju", "09:00", "21:00"), h("Sa", "Сб", "Sha", "09:00", "15:00"), h("Su", "Вс", "Yak", "10:00", "15:00")]
SP_FURK = [h("Mo-Fr", "Пн–Пт", "Du–Ju", "10:00", "21:00"), h("Sa", "Сб", "Sha", "10:00", "15:00")]

gs = json.load(open(P)); seen = set()
for g in gs:
    s = g["slug"]
    if s == "un-fitness-club": g["prices"], g["priceNote"], g["hours"], g["address"] = UNF, UNF_NOTE, UNF_H, UNF_ADDR
    elif s == "merci-danse": g["prices"], g["priceNote"], g["address"], g["hours"] = MERCI, MERCI_NOTE, MERCI_ADDR, MERCI_H
    elif s == "fazish-fitness-woman": g["prices"], g["priceNote"] = FAZ, FAZ_NOTE
    elif s == "yoga-v-eko-parke-s-lazizoy": g["prices"], g["priceNote"] = LAZ, LAZ_NOTE
    elif s == "spine-center-amira-temura": g["priceNote"], g["hours"] = SP_NOTE, SP_ALAI
    elif s == "spine-center-drujba": g["priceNote"], g["hours"] = SP_NOTE, SP_FURK
    else: continue
    seen.add(s)
assert len(seen) == 6, seen
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok", sorted(seen))
