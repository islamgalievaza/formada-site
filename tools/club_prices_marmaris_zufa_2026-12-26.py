"""Marmaris Hotel (бассейн) и Zufa Fitness (Ташкент): цены и часы от клубов в директе 26.12.2026; 14 занятий Zufa — из поста клуба 19.12.2026."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
def mk(src):
    return lambda kind, amount, ru, uz: {"kind": kind, "amount": amount, "source": src, "checked": "2026-12-26", "byClub": True, "note": L(ru, uz)}
gs = json.load(open(P)); by = {x["slug"]: x for x in gs}
g = by["marmaris-hotel"]; IG = "https://www.instagram.com/marmarishotels_uz/"; p = mk(IG)
g["instagram"] = IG
g["address"] = L("Ташкент, Чиланзарский район, улица Гавхар, 163", "Toshkent, Chilonzor tumani, Gavhar koʻchasi, 163")
g["hours"] = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "09:00", "close": "00:00"}]
g["prices"] = [
    p("single", 50000, "1 час в общем бассейне с человека, фитнес-зал входит", "umumiy basseynda 1 soat, 1 kishiga, fitnes zali narxga kiradi"),
    p("other", 500000, "1 час, весь бассейн для компании до 10 человек", "1 soat, butun basseyn 10 kishigacha boʻlgan davraga"),
]
g["priceNote"] = L(
    "Мужское время в бассейне с 9:00 до 22:00, женское с 22:00 до 00:00. Сауну включают, если пришли пять человек и больше. В ресторане и мини-баре к счёту добавляют 10% за обслуживание.",
    "Basseynda erkaklar vaqti 9:00 dan 22:00 gacha, ayollar vaqti 22:00 dan 00:00 gacha. Sauna besh va undan koʻp kishi kelganda yoqiladi. Restoran va mini-barda hisobga 10% xizmat haqi qoʻshiladi.")
g = by["zufa-fitness"]; IG = "https://www.instagram.com/zufa_fitness/"; p = mk(IG)
g["instagram"] = IG
g["hours"] = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "09:00", "close": "23:00"}]
g["prices"] = [
    p("single", 50000, "разовое посещение", "bir martalik kirish"),
    p("pack", 450000, "14 занятий", "14 ta mashgʻulot"),
    p("other", 500000, "женские группы Mix Fit с тренером, Пн, Ср, Пт", "ayollar uchun Mix Fit guruhi, trener bilan, Du, Chor, Ju"),
]
g["priceNote"] = L(
    "До 31 декабря 2026 года абонемент на 14 занятий по акции стоит 300 000 сумов. Женское время: понедельник, среда и пятница с 5:30 до 11:00 и с 15:00 до 17:00, мужчин в эти часы не пускают. Тренер для мужчин оплачивается отдельно.",
    "2026-yil 31-dekabrgacha 14 ta mashgʻulotli abonement aksiyada 300 000 soʻm. Ayollar vaqti: dushanba, chorshanba va juma 5:30–11:00 va 15:00–17:00, bu soatlarda erkaklar kiritilmaydi. Erkaklar uchun trener alohida toʻlanadi.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
