# Revite: ответ клуба в директе 02.01.2027 (пробное бесплатно, занятие взрослым 100–120 тыс.)
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
gm = json.load(open(P)); g = {x["slug"]: x for x in gm}["revite"]
g["prices"] = [{"kind": "single", "amount": 100000, "from": True, "source": "https://www.instagram.com/revite.uz/", "checked": "2027-01-02", "byClub": True,
  "note": L("для взрослых", "kattalar uchun")}]
g["priceNote"] = L("Пробное занятие бесплатное: 50 минут и консультация физиотерапевта. Обычное занятие для взрослых стоит 100 000–120 000 сум, со скидкой 88 000–100 000. Итоговая цена зависит от курса, его подбирает физиотерапевт.",
 "Sinov mashgʻuloti bepul: 50 daqiqa va fizioterapevt maslahati. Kattalar uchun oddiy mashgʻulot 100 000–120 000 soʻm, chegirma bilan 88 000–100 000 soʻm. Yakuniy narx kursga bogʻliq, kursni fizioterapevt tanlaydi.")
json.dump(gm, open(P, "w"), ensure_ascii=False, indent=1)
