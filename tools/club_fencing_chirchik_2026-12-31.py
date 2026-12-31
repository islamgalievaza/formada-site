"""Фехтование, Чирчик (@fencing_chirchik): место и расписание из директа 31.12.2026. Цену ещё не назвали."""
import json
PM = "src/data/gyms-gmaps.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
gm = json.load(open(PM)); g = {x["slug"]: x for x in gm}["federatsiya-fehtovanii-tashkentskoy-oblasti-g-ch"]
g["brand"] = "Федерация фехтования Ташкентской области, Чирчик"
g["name"] = L("Федерация фехтования Ташкентской области, Чирчик", "Toshkent viloyati qilichbozlik federatsiyasi, Chirchiq")
g["types"] = ["martial"]
g["address"] = L("Чирчик, 3-й микрорайон, спортзал школы № 20", "Chirchiq, 3-mikrorayon, 20-maktab sport zali")
g["hours"] = [{"code": "Mo,We,Fr", "days": L("Пн, Ср, Пт", "Du, Cho, Ju"), "open": "18:00", "close": "20:00"},
              {"code": "Tu,Th,Sa", "days": L("Вт, Чт, Сб", "Se, Pa, Sha"), "open": "16:00", "close": "18:00"}]
json.dump(gm, open(PM, "w"), ensure_ascii=False, indent=1)
