"""GoFit: разовое 150 000 и пояснение по тарифам — ответ менеджера 18.12.2026 19:07 (Соцсети/Директ залам/ответы — GoFit 18.12.md)."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "gofit":
        g["prices"] = [x for x in g["prices"] if x["kind"] != "single"]
        g["prices"].insert(0, {"kind": "single", "amount": 150000, "source": "https://instagram.com/gofituz", "checked": "2026-12-18", "byClub": True})
        for x in g["prices"]:
            if x["kind"] == "month": x["note"] = L("стандартный VIP, единственный месячный тариф", "standart VIP, yagona oylik tarif")
        g["priceNote"] = L("Файт-зона входит в абонемент. Утренний и дневной тарифы — только при абонементе от 6 месяцев.", "Fayt-zona abonementga kiradi. Ertalabki va kunduzgi tariflar — faqat 6 oylik va undan uzoq abonementda.")
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("gofit single: ок")
