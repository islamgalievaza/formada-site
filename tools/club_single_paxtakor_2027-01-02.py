# Paxtakor Fight Club: разовое 50 000, ответ клуба в директе 02.01.2027
import json
P = "src/data/gyms.json"
gm = json.load(open(P)); g = {x["slug"]: x for x in gm}["pahtakor-fight-club"]
if not any(p["kind"] == "single" for p in g["prices"]):
    g["prices"].append({"kind": "single", "amount": 50000, "source": "https://www.instagram.com/paxtakor_fightclub/", "checked": "2027-01-02", "byClub": True})
json.dump(gm, open(P, "w"), ensure_ascii=False, indent=1)
