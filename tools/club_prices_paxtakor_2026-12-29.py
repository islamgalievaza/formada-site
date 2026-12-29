"""29.12.2026, Paxtakor Fight Club в директе: цена месяца, возраст, расписание (фото от клуба)."""
import json
P = "src/data/gyms.json"; ig = "https://www.instagram.com/paxtakor_fightclub/"
def L(ru, uz): return {"ru": ru, "uz": uz}
gs = json.load(open(P)); g = {x["slug"]: x for x in gs}["pahtakor-fight-club"]
g["instagram"] = ig
g["hours"] = [{"code": "Mo,We,Fr", "days": L("Пн, Ср, Пт", "Du, Cho, Ju"), "open": "15:00", "close": "21:00"},
              {"code": "Tu,Th,Sa", "days": L("Вт, Чт, Сб", "Se, Pa, Sha"), "open": "16:30", "close": "22:00"}]
g["prices"] = [{"kind": "month", "amount": 500000, "source": ig, "checked": "2026-12-29", "byClub": True, "note": L("тренировки в течение месяца", "bir oylik mashgʻulotlar")}]
g["priceNote"] = L("Детей берут с 4 лет. Пн, Ср, Пт: борьба 15:00–16:30 и 19:00–21:00, MMA 16:30–18:30. Вт, Чт, Сб: MMA 16:30–18:30 и 20:00–22:00, детская MMA 18:30–20:00. Воскресенье выходной.",
                   "Bolalarni 4 yoshdan qabul qilishadi. Du, Cho, Ju: kurash 15:00–16:30 va 19:00–21:00, MMA 16:30–18:30. Se, Pa, Sha: MMA 16:30–18:30 va 20:00–22:00, bolalar MMA 18:30–20:00. Yakshanba dam olish kuni.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
