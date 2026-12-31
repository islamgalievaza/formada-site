"""Группа «Фазенда» клуба Fazo-Tulpor (@rancho.uz): ответ в директе 31.12.2026, прайс с 1 октября 2026."""
import json
PM = "src/data/gyms-gmaps.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz): return {"kind": kind, "amount": amount, "source": "https://www.instagram.com/rancho.uz/", "checked": "2026-12-31", "byClub": True, "note": L(ru, uz)}
gm = json.load(open(PM)); g = {x["slug"]: x for x in gm}["konnyy-klub-fazenda"]
g["name"] = L("Фазенда, группа КСК Fazo-Tulpor", "Fazenda, Fazo-Tulpor ot sporti klubi guruhi"); g["brand"] = "Фазенда"
g["types"] = ["horse"]; g["district"] = "mirzo-ulugbek"
g["address"] = L("Ташкент, улица Темура Малика, клуб Fazo-Tulpor, напротив областного ГАИ", "Toshkent, Temur Malik koʻchasi, Fazo-Tulpor klubi, viloyat YHXX roʻparasida")
g["prices"] = [p("single", 250000, "обучение, 30 минут", "oʻrgatish, 30 daqiqa"), p("single", 300000, "обучение, 45 минут", "oʻrgatish, 45 daqiqa"), p("single", 350000, "обучение, 1 час", "oʻrgatish, 1 soat"),
               p("other", 1000000, "фотосессия, 1 час, одна лошадь", "fotosessiya, 1 soat, bitta ot")]
g["priceNote"] = L("Абонементов в этой группе нет, платят за занятие. Берут взрослых весом до 80 кг и детей с 10 лет. Проезд: 500 метров по карману от заправки «Лукойл», после автосервиса первый поворот направо.",
                   "Bu guruhda abonement yoʻq, har bir mashgʻulot uchun toʻlanadi. 80 kg gacha boʻlgan kattalar va 10 yoshdan bolalar qabul qilinadi. Yoʻl: «Lukoyl» yoqilgʻi shoxobchasidan yon yoʻl boʻylab 500 metr, avtoservisdan keyin birinchi burilish oʻngga.")
json.dump(gm, open(PM, "w"), ensure_ascii=False, indent=1)
