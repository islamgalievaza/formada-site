# Фехтование, Чирчик: ответ клуба в директе 01.01.2027 (пробная бесплатно, экипировка, цена при встрече)
import json
PM = "src/data/gyms-gmaps.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
gm = json.load(open(PM)); g = {x["slug"]: x for x in gm}["federatsiya-fehtovanii-tashkentskoy-oblasti-g-ch"]
g["priceNote"] = L("Первая пробная тренировка бесплатная, экипировку на неё дают. Дальше экипировку для ребёнка покупают родители. Занятия платные, идёт набор в группы. Стоимость федерация называет только при встрече.",
 "Birinchi sinov mashgʻuloti bepul, unga anjom-uskuna beriladi. Keyin bola uchun anjomlarni ota-onalar sotib oladi. Mashgʻulotlar pullik, guruhlarga qabul ochiq. Narxini federatsiya faqat uchrashuvda aytadi.")
json.dump(gm, open(PM, "w"), ensure_ascii=False, indent=1)
