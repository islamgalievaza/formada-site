"""Usmonov's Fitness (Самарканд) — ответ клуба в директе 24.12.2026."""
import json
P, D, S = "src/data/gyms.json", "2026-12-24", "https://www.instagram.com/usmonovs.fitness/"
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": S, "checked": D, "byClub": True, "note": {"ru": ru, "uz": uz}}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "usmonovs-fitness":
        assert not g["prices"] and g["phone"] == "+998 90 505 00 91"
        g["address"] = {"ru": "Самарканд, улица Абу Али Ибн Сино, 168, напротив филиала ТУИТ, ориентир — Геофизика",
                        "uz": "Samarqand, Abu Ali Ibn Sino koʻchasi, 168, TATU filiali roʻparasida, moʻljal — Geofizika"}
        g["phone"] = "+998 70 549 50 50"
        g["instagram"] = S
        g["prices"] = [p("month", 700000, "через день", "kunora"), p("month", 900000, "VIP", "VIP"),
                       p("single", 100000, "одна тренировка", "bir martalik mashgʻulot"),
                       p("6m", 2500000, "по акции", "aksiya boʻyicha"), p("year", 5000000, "по акции", "aksiya boʻyicha"),
                       p("year", 6400000, "обычная цена", "odatdagi narx")]
        g["hours"] = [{"code": "Mo-Su", "days": {"ru": "Пн–Вс", "uz": "Du–Ya"}, "open": "00:00", "close": "24:00"}]
        g["priceNote"] = {"ru": "Зал открыт круглосуточно, без выходных и праздников. Акция на 6 месяцев и год ограничена по времени, срок клуб не назвал: уточняйте по телефону.",
                          "uz": "Zal kechayu kunduz, dam olish va bayram kunlarisiz ochiq. 6 oylik va yillik aksiya muddati cheklangan, klub sanani aytmagan: telefon orqali aniqlang."}
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
