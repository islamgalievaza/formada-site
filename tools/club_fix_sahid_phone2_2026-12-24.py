"""Sahid Zarafshon: новый основной телефон уже стоял вторым номером — убираем дубль."""
import json
P = "src/data/gyms.json"
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "sahid-zarafshon" and g.get("phone2") == g["phone"]:
        del g["phone2"]; n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
