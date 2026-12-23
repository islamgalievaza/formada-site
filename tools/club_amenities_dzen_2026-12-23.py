"""DZEN YOGA: фитобара пока нет, с детьми нельзя (директ 23.12)."""
import json
P = "src/data/gyms.json"
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "dzenyoga":
        g["amenities"] = [a for a in g["amenities"] if a not in ("fitobar", "kids_ok")]; n += 1; print(g["amenities"], g.get("women"))
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
