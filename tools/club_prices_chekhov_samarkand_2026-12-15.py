"""Chekhov Samarkand — ответ менеджера Регины в директе @formada.uz 15.12.2026 (Соцсети/Директ залам/ответы — Chekhov Samarkand 15.12.md).
Часы Пн–Пт 7–23, Сб–Вс и праздники 9–22; разовых нет; абонементы 3/6/12 мес (цены не назвали); помесячно: взнос 800 000 + 500 000/мес.
16.12 клуб попросил прайс не публиковать (акции каждый месяц) — только график, помесячная оплата и «уточняйте по телефону»."""
import json
P = "src/data/gyms.json"
IG = "https://instagram.com/chekhovsportclubs_samarqand"
D = "2026-12-15"
def L(ru, uz): return {"ru": ru, "uz": uz}
gs = json.load(open(P))
for g in gs:
    if g["slug"] == "chekhov-samarkand":
        g["hours"] = [{"code": "Mo-Fr", "days": L("Пн–Пт", "Du–Ju"), "open": "07:00", "close": "23:00"},
                      {"code": "Sa-Su", "days": L("Сб–Вс и праздники", "Sha–Ya va bayramlar"), "open": "09:00", "close": "22:00"}]
        g["prices"] = [{"kind": "month", "amount": 500000, "source": IG, "checked": D, "byClub": True,
                        "note": L("помесячная оплата; первый взнос 800 000", "oylik toʻlov; birinchi toʻlov 800 000")}]
        g["priceNote"] = L("Разовых посещений нет. Есть абонементы на 3, 6 и 12 месяцев; клуб часто проводит акции, поэтому актуальные цены лучше уточнить по телефону.",
                           "Bir martalik tashrif yoʻq. 3, 6 va 12 oylik abonementlar bor; klubda aksiyalar tez-tez boʻladi, shuning uchun amaldagi narxlarni telefon orqali aniqlang.")
        break
else: raise SystemExit("нет chekhov-samarkand")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1); print("ok")
