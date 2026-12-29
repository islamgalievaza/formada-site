"""29.12.2026, ответы в директе. «Дельфин» (Андижан): школа просит телефон 90 147 37 37. Underground: в 500 000 входят бокс и борьба."""
import json
P = "src/data/gyms.json"
gs = json.load(open(P)); by = {x["slug"]: x for x in gs}
g = by["basseyn-delfin-sportivnoy-shkoli-no2-g-andijan"]; print("было", g["phone"]); g["phone"] = "+998 90 147 37 37"
m = next(x for x in by["underground-gym-labzak"]["prices"] if x["kind"] == "month")
m["note"] = {"ru": "абонемент на месяц, бокс и борьба вместе", "uz": "bir oylik abonement, boks va kurash birga"}
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
