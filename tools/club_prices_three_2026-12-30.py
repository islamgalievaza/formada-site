"""Ответы в директе 30.12.2026: КСК Fazo-Tulpor (Ташкент), Focus Gym (Хива), Maxfit (Карши, два прайса картинками)."""
import json
P, PM = "src/data/gyms.json", "src/data/gyms-gmaps.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
def mk(ig):
    def p(kind, amount, ru=None, uz=None):
        x = {"kind": kind, "amount": amount, "source": f"https://www.instagram.com/{ig}/", "checked": "2026-12-30", "byClub": True}
        if ru: x["note"] = L(ru, uz)
        return x
    return p
gs = json.load(open(P)); gm = json.load(open(PM))
G = {x["slug"]: x for x in gs}; M = {x["slug"]: x for x in gm}

g = G["ksk-fazo-tulpor"]; p = mk("fazo_tulpor")
g["types"] = ["horse", "tennis"]; g["district"] = "mirzo-ulugbek"; g["instagram"] = "https://www.instagram.com/fazo_tulpor/"
g["address"] = L("Ташкент, улица Темура Малика, 120, рядом с кафе Shirinjon", "Toshkent, Temur Malik koʻchasi, 120, Shirinjon kafesi yonida")
g["prices"] = []
for m, a1, a8, a12 in ((30, 250000, 1800000, 2700000), (45, 300000, 2200000, 3200000), (60, 350000, 2500000, 3700000)):
    g["prices"] += [p("single", a1, f"обучение, {m} минут", f"oʻrgatish, {m} daqiqa"),
                    p("pack", a8, f"обучение, 8 занятий по {m} минут", f"oʻrgatish, {m} daqiqadan 8 ta mashgʻulot"),
                    p("pack", a12, f"обучение, 12 занятий по {m} минут", f"oʻrgatish, {m} daqiqadan 12 ta mashgʻulot")]
for m, a in ((30, 200000), (45, 250000), (60, 300000)):
    g["prices"].append(p("other", a, f"самостоятельная езда, {m} минут", f"mustaqil otda yurish, {m} daqiqa"))
g["priceNote"] = L("Самостоятельно ездят под присмотром инструктора. В Яндекс Картах место подписано как Rancho.",
                   "Mustaqil yurganda ham instruktor kuzatib turadi. Yandex Xaritada joy Rancho deb yozilgan.")

g = M["focus-gym-xiva"]; p = mk("focus_gym_xiva")
g["phone"] = "+998 99 749 22 25"
g["address"] = L("Хива, Ободдиёр, 13, за рынком Шукрона, рядом с кафе Asl", "Xiva, Obod diyor, 13, Shukrona bozoridan oʻtib, Asl kafe yonida")
g["prices"] = [p("single", 20000), p("month", 200000, "через день", "kunora"), p("month", 300000, "каждый день", "har kuni")]

g = M["maxfit-karshi"]; p = mk("maxfitkarshi")
g["address"] = L("Карши, Старый город, у старого базара", "Qarshi, Eski shahar, eski bozor yonida")
g["hours"] = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "06:00", "close": "24:00"}]
def rows(w, one, m, y):
    ru, uz = w
    n = lambda k, r, u: (f"{ru}, {r}", f"{uz}, {u}")
    out = [p("single", one, ru, uz)]
    for kind, half, full, h, f in (("month", *m[0], 15, 30), ("3m", *m[1], 45, 90), ("6m", *m[2], 90, 180), ("year", *y, 185, 365)):
        out += [p("women_month" if kind == "month" and ru == "женщины" else kind, half, *n(kind, f"{h} дней посещения", f"{h} kun kelish")),
                p("women_month" if kind == "month" and ru == "женщины" else kind, full, *n(kind, "каждый день", "har kuni"))]
    return out
g["prices"] = rows(("мужчины", "erkaklar"), 30000, ((300000, 400000), (800000, 1000000), (1500000, 1800000)), (2800000, 3200000)) \
    + rows(("женщины", "ayollar"), 20000, ((250000, 350000), (600000, 800000), (1000000, 1200000)), (1800000, 2000000))
for x in g["prices"]:  # в мужском прайсе у годовых дни не указаны
    if x["kind"] == "year" and x["amount"] == 2800000: x["note"] = L("мужчины", "erkaklar")
    if x["kind"] == "year" and x["amount"] == 3200000: x["note"] = L("мужчины, VIP", "erkaklar, VIP")
g["priceNote"] = L("Женщины занимаются с 6:00 до 12:00, мужчины с 12:00 до полуночи. С 12:00 до 17:00 разовый вход для мужчин стоит 20 000. Тренер входит в стоимость.",
                   "Ayollar 6:00 dan 12:00 gacha, erkaklar 12:00 dan yarim tungacha shugʻullanadi. 12:00 dan 17:00 gacha erkaklar uchun bir martalik kirish 20 000 soʻm. Murabbiy narxga kiradi.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1); json.dump(gm, open(PM, "w"), ensure_ascii=False, indent=1)
