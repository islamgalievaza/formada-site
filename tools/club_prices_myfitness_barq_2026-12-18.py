# My Fitness: клуб в директе 18.12 подтвердил прайс (без скидки) + разовое 150 000.
# Barq Gym: клуб уточнил — 360 000 = 12 посещений в любое время, 460 000 = безлимит.
import json
P = "src/data/gyms.json"; D = "2026-12-18"
def L(ru, uz): return {"ru": ru, "uz": uz}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "my-fitness":
        for p in g["prices"]:
            p["byClub"] = True; p["source"] = "https://instagram.com/mftashkent"; p["checked"] = D
        g["prices"].insert(0, {"kind": "single", "amount": 150000, "source": "https://instagram.com/mftashkent", "checked": D, "byClub": True})
        g["priceNote"] = L("Обычные цены, без новогодней скидки (скидки клуба действуют до 21 декабря).",
                           "Oddiy narxlar, yangi yil chegirmasisiz (klub chegirmalari 21-dekabrgacha amal qiladi).")
        n += 1
    if g["slug"] == "barq-gym":
        for p in g["prices"]:
            r = p.get("note", {}).get("ru", "")
            if r.startswith("через день"):
                p["note"] = L(r.replace("через день", "12 посещений в любое время"), p["note"]["uz"].replace("kun ora", "istalgan vaqtda 12 marta"))
            elif r.startswith("каждый день"):
                p["note"] = L(r.replace("каждый день", "безлимит"), p["note"]["uz"].replace("har kuni", "cheksiz"))
            p["checked"] = D
        n += 1
assert n == 2
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
