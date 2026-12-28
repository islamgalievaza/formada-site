"""Gulkam Resort: бассейн без заселения, цены и часы прислал клуб в директ 28.12.2026."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
IG = "https://www.instagram.com/gulkam.resort/"
p = lambda kind, amount, ru, uz: {"kind": kind, "amount": amount, "source": IG, "checked": "2026-12-28", "byClub": True, "note": L(ru, uz)}
gs = json.load(open(P)); g = next(x for x in gs if x["slug"] == "gulkam-resort")
g["instagram"] = IG
g["hours"] = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "07:00", "close": "24:00"}]
g["prices"] = [
    p("single", 150000, "бассейн на 2 часа, с человека", "hovuz, 2 soat, bir kishi uchun"),
    p("other", 50000, "бассейн, дети до 6 лет", "hovuz, 6 yoshgacha bolalar"),
]
g["priceNote"] = L("В бассейн можно прийти, не заселяясь в отель. Заранее позвоните.", "Hovuzga mehmonxonada turmasdan ham kirish mumkin. Oldindan qoʻngʻiroq qiling.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
