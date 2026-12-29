"""Delfin Fitness (Ангрен), адрес из ответа клуба в директе 28–29.12.2026: «2/2 Delfin», «Махаля Таракиёт»."""
import json
P = "src/data/gyms.json"; gs = json.load(open(P))
g = next(x for x in gs if x["slug"] == "delphin-fitness"); assert g["address"]["ru"] == "Ангрен"
g["address"] = {"ru": "Ангрен, махалля Тараккиёт, 2/2", "uz": "Angren, Taraqqiyot mahallasi, 2/2"}
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
