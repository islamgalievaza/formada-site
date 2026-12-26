"""Next Fit (Ташкент, Юнусабад): цены, часы и адрес от клуба в директе 25–26.12.2026."""
import json
P = "src/data/gyms.json"; IG = "https://www.instagram.com/nextfit.uz/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz): return {"kind": kind, "amount": amount, "source": IG, "checked": "2026-12-26", "byClub": True, "note": L(ru, uz)}
gs = json.load(open(P)); g = next(x for x in gs if x["slug"] == "next-fit")
g["instagram"] = IG
g["address"] = L("Ташкент, Юнусабадский район, улица Мойкурган, 48", "Toshkent, Yunusobod tumani, Moyqoʻrgʻon koʻchasi, 48")
g["hours"] = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "08:00", "close": "00:00"}]
g["prices"] = [
    p("month", 600000, "тренажёрный зал", "trenajyor zali"),
    p("month", 800000, "VIP, до 30 посещений в месяц", "VIP, oyiga 30 martagacha"),
    p("single", 70000, "разовое посещение", "bir martalik kirish"),
    p("3m", 1800000, "без скидки", "chegirmasiz"),
    p("6m", 3600000, "без скидки", "chegirmasiz"),
    p("year", 7800000, "без скидки", "chegirmasiz"),
]
g["priceNote"] = L(
    "Сейчас в клубе новогодние скидки: 3 месяца — 1 440 000, 6 месяцев — 2 520 000, год — 3 900 000 сумов. Дату окончания клуб не назвал, уточните перед покупкой. До 15:00 в клубе есть женское время, дни уточните у администратора.",
    "Hozir klubda yangi yil chegirmalari bor: 3 oy — 1 440 000, 6 oy — 2 520 000, yil — 3 900 000 soʻm. Tugash sanasini klub aytmagan, xariddan oldin aniqlang. Soat 15:00 gacha ayollar vaqti bor, kunlarini administratordan soʻrang.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
