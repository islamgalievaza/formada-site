# My Fitness: часы от клуба в директе 19.12 — пн–сб 8:00–22:00, вс 9:00–21:00.
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "my-fitness":
        g["hours"] = [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "08:00", "close": "22:00"},
                      {"code": "Su", "days": L("Вс", "Yak"), "open": "09:00", "close": "21:00"}]
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
