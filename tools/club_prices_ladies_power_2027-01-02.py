# Ladies Power Gym, Фергана: тарифы от клуба в директе 02.01.2027
import json
P = "src/data/gyms.json"; IG = "https://www.instagram.com/fergana_ladies/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, note=None):
    d = {"kind": kind, "amount": amount, "source": IG, "checked": "2027-01-02", "byClub": True}
    if note: d["note"] = note
    return d
gm = json.load(open(P)); g = {x["slug"]: x for x in gm}["ladies-power-gym"]
g["instagram"] = IG
g["hours"] = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "08:00", "close": "21:00"}]
g["prices"] = [
  p("month", 400000, L("Silver: Пн, Ср, Вс, 8:00–15:00", "Silver: Du, Cho, Ya, 8:00–15:00")),
  p("month", 500000, L("Gold: любой день, 8:00–15:00", "Gold: istalgan kun, 8:00–15:00")),
  p("month", 600000, L("VIP: любой день, 8:00–21:00", "VIP: istalgan kun, 8:00–21:00")),
  p("single", 70000)]
g["priceNote"] = L("Клуб женский. Если удобно заниматься вечером, нужен тариф VIP: Silver и Gold действуют только до 15:00.",
 "Klub faqat ayollar uchun. Kechqurun shugʻullanish uchun VIP tarifi kerak: Silver va Gold faqat 15:00 gacha amal qiladi.")
json.dump(gm, open(P, "w"), ensure_ascii=False, indent=1)
