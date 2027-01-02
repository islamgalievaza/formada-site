# BeFit ONE: ответ клуба в директе 02.01.2027 (карта от 3 месяцев, стоимость при личной встрече)
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
gm = json.load(open(P)); g = {x["slug"]: x for x in gm}["befit-one"]
g["priceNote"] = L("Самая короткая клубная карта здесь на 3 месяца. Стоимость клуб называет только при личной встрече.",
 "Bu yerda eng qisqa klub kartasi 3 oylik. Narxini klub faqat shaxsiy uchrashuvda aytadi.")
json.dump(gm, open(P, "w"), ensure_ascii=False, indent=1)
