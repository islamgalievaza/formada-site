"""Sabur Team (таэквондо, 2 зала): ответы клуба в директе 28.12.2026. Barlas Horse Club: прайс с сайта клуба (ссылка из профиля), снят 28.12.2026."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
gs = json.load(open(P)); by = {x["slug"]: x for x in gs}
IG = "https://www.instagram.com/sabur_team/"
month = lambda: [{"kind": "month", "amount": 500000, "source": IG, "checked": "2026-12-28", "byClub": True, "note": L("таэквондо, месяц", "taekvondo, 1 oy")}]
g = by["sabur-team"]
g["instagram"] = IG; g["prices"] = month()
g["priceNote"] = L("Малыши с 4 лет занимаются по вторникам, четвергам и субботам в 17:00, дети постарше в 18:30. Второй зал клуба на улице Шифокорлар, 21/1.",
                   "4 yoshdan kichkintoylar seshanba, payshanba va shanba kunlari 17:00 da, kattaroq bolalar 18:30 da shugʻullanadi. Klubning ikkinchi zali Shifokorlar koʻchasi, 21/1 da.")
g = by["sabur-team-29-maktab"]
g["instagram"] = IG; g["prices"] = month()
g["priceNote"] = L("Старшая и младшая группы занимаются по понедельникам, средам и пятницам в 18:30 одновременно, у каждой свой тренер. Второй зал клуба на улице Фараби, 37, там же группа для малышей с 4 лет.",
                   "Katta va kichik guruh dushanba, chorshanba va juma kunlari 18:30 da bir vaqtda shugʻullanadi, har birining oʻz murabbiyi bor. Klubning ikkinchi zali Farobiy koʻchasi, 37 da, 4 yoshdan kichkintoylar guruhi ham oʻsha yerda.")
SITE = "https://eminent-ride-pure-pro.base44.app/"
p = lambda kind, amount, ru, uz: {"kind": kind, "amount": amount, "source": SITE, "checked": "2026-12-28", "note": L(ru, uz)}
g = by["barlas-horse-club"]
g["instagram"] = "https://www.instagram.com/barlas.horseclub/"
g["address"] = L("Ташкент, проспект Бунёдкор, 156, ипподром, конюшня 10", "Toshkent, Bunyodkor shoh koʻchasi, 156, ippodrom, 10-otxona")
g["prices"] = [
    p("single", 150000, "катание верхом, 45 минут", "ot minish, 45 daqiqa"),
    p("single", 300000, "катание верхом, 2 часа", "ot minish, 2 soat"),
    p("trainer", 200000, "урок верховой езды с тренером, 45 минут", "murabbiy bilan ot minish darsi, 45 daqiqa"),
    p("other", 300000, "конкур, прыжки через препятствия, 45 минут", "konkur, toʻsiqlardan sakrash, 45 daqiqa"),
    p("other", 300000, "скачки, тренировка на скорость, 45 минут", "poyga, tezlik mashgʻuloti, 45 daqiqa"),
    p("other", 300000, "пробег от 40 км с проводником, еда и вода включены", "40 km va undan uzoq yoʻl, yoʻlboshchi bilan, ovqat va suv kiradi"),
]
g["priceNote"] = L("Цены с сайта клуба, перед поездкой уточните их по телефону. Снаряжение для безопасности дают на месте.",
                   "Narxlar klub saytidan olingan, borishdan oldin telefon orqali aniqlashtiring. Xavfsizlik jihozlari joyida beriladi.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
