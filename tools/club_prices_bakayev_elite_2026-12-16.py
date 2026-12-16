"""Цены от клубов в директе @formada.uz 16.12.2026 (Соцсети/Директ залам/ответы — Bakayev 16.12.md, ответы — Elite Fitness 16.12.md).
Bakayev: прайс одинаковый во всех трёх залах (Шукурова 12, Сарттепо, Рудаки 82А). 21:42 клуб: круглосуточно Сарттепо и Намозгох (= Шукурова 12, ждём подтверждения), Вокзал (Рудаки 82А) 7:00–0:00.
Elite (женский): стандарт и VIP; часы 8–21 Пн–Сб, Вс выходной (клуб 21:42)."""
import json
P = "src/data/gyms.json"; D = "2026-12-16"
def L(ru, uz): return {"ru": ru, "uz": uz}
def mk(ig):
    def p(kind, amount, note=None):
        r = {"kind": kind, "amount": amount, "source": ig, "checked": D, "byClub": True}
        if note: r["note"] = L(*note)
        return r
    return p
BIG = "https://www.instagram.com/bakayevsportclubs"; b = mk(BIG)
BAK = [b("single", 50000, ("дневной", "kunlik")),
       b("pack", 75000, ("3 тренировки в течение месяца", "oy davomida 3 ta mashgʻulot")),
       b("pack", 200000, ("через день: 12 тренировок за 2 месяца", "kun ora: 2 oyda 12 ta mashgʻulot")),
       b("month", 350000, ("VIP, каждый день", "VIP, har kuni")),
       b("year", 2000000)]
EIG = "https://instagram.com/elitefitness.uz"; e = mk(EIG)
STD, VIP = ("стандарт: через день, одно направление + зал", "standart: kun ora, bitta yoʻnalish + zal"), ("VIP: каждый день, все направления + зал", "VIP: har kuni, barcha yoʻnalishlar + zal")
ELITE = [e("single", 60000), e("month", 500000, STD), e("month", 800000, VIP),
         e("3m", 1200000, STD), e("3m", 2000000, VIP), e("6m", 2200000, STD), e("6m", 3500000, VIP),
         e("year", 4000000, STD), e("year", 6000000, VIP)]
gs = json.load(open(P)); done = []
for g in gs:
    if g["slug"] in ("olympia-samarkand", "bakayev-sport-sarttepo", "bakayev-sport-rudaki"):
        g["prices"] = BAK; g["instagram"] = BIG
        g["priceNote"] = L("Цены одинаковые во всех залах Bakayev в Самарканде.", "Narxlar Samarqanddagi barcha Bakayev zallarida bir xil.")
        if g["slug"] == "bakayev-sport-sarttepo":
            g["hours"] = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "00:00", "close": "24:00"}]; g["h24"] = True
        if g["slug"] == "bakayev-sport-rudaki":
            g["hours"] = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "07:00", "close": "24:00"}]
        done.append(g["slug"])
    if g["slug"] == "elite-samarkand":
        g["prices"] = ELITE; done.append(g["slug"])
        g["hours"] = [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "08:00", "close": "21:00"}]
        g["priceNote"] = L("Воскресенье — выходной. Купленные абонементы возврату не подлежат.", "Yakshanba — dam olish kuni. Sotib olingan abonementlar qaytarilmaydi.")
assert len(done) == 4, done
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1); print("обновлено:", done)
