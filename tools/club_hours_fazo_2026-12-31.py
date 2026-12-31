"""КСК Fazo-Tulpor: часы и телефон подтверждены клубом в директе 31.12.2026."""
import json
P = "src/data/gyms.json"
gs = json.load(open(P)); g = {x["slug"]: x for x in gs}["ksk-fazo-tulpor"]
g["hours"] = [{"code": "Mo-Su", "days": {"ru": "Пн–Вс", "uz": "Du–Ya"}, "open": "08:00", "close": "23:00"}]
g["phone"] = "+998 93 503 99 77"
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
