"""Antey Fit, ответ в директе 29.12.2026: 1 000 000 за 12 тренировок с тренером, разовое 50 000."""
import json
P = "src/data/gyms.json"; gs = json.load(open(P)); IG = "https://www.instagram.com/anteyfit/"
g = next(x for x in gs if x["slug"] == "antey-fit")
t = [x for x in g["prices"] if x["kind"] == "trainer"]; assert len(t) == 1 and len(g["prices"]) == 2
t[0]["note"] = {"ru": "12 тренировок с тренером", "uz": "murabbiy bilan 12 mashgʻulot"}
g["prices"].append({"kind": "single", "amount": 50000, "source": IG, "checked": "2026-12-29", "byClub": True, "note": {"ru": "разовое посещение", "uz": "bir martalik tashrif"}})
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
