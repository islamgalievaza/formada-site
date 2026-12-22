"""Цены CrossLifting Club из директа @formada.uz 22.12.2026 (текст + два голосовых, расшифровал Азамат).
Ответ — Соцсети/Директ залам/ответы — CrossLifting Club 22.12.md."""
import json
P = "src/data/gyms.json"
D = "2026-12-22"
IG = "https://www.instagram.com/crosslifting_club/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": IG, "checked": D, "byClub": True, "note": L(ru, uz)}
PR = [
    p("month", 600000, "мужской абонемент", "erkaklar abonementi"),
    p("month", 500000, "женский абонемент", "ayollar abonementi"),
    p("month", 500000, "закрытая женская группа: Пн, Ср, Пт 15:30–16:30", "yopiq ayollar guruhi: Du, Ch, Ju 15:30–16:30"),
    p("single", 70000, "разовая тренировка", "bir martalik mashgʻulot"),
    p("3m", 1620000, "мужчины, оплата сразу за 3 месяца", "erkaklar, 3 oyga birdaniga"),
    p("3m", 1350000, "женщины, оплата сразу за 3 месяца", "ayollar, 3 oyga birdaniga"),
]
H = [{"code": "Mo-Fr", "days": L("Пн–Пт", "Du–Ju"), "open": "07:00", "close": "22:00"},
     {"code": "Sa-Su", "days": L("Сб–Вс", "Sha–Ya"), "open": "17:00", "close": "19:00"}]
NOTE = L("Групповые тренировки по кроссфиту. В будни группы в 7:00, 8:00, 9:00, 18:00, 19:00, 20:00 и 21:00, "
         "в выходные — в 17:00 и 18:00. Можно заниматься по 1Fit и Push30.",
         "Krossfit boʻyicha guruh mashgʻulotlari. Ish kunlari guruhlar 7:00, 8:00, 9:00, 18:00, 19:00, 20:00 va 21:00 da, "
         "dam olish kunlari — 17:00 va 18:00 da. 1Fit va Push30 orqali ham kelish mumkin.")
gs = json.load(open(P)); seen = set()
for g in gs:
    if g["slug"] == "crosslifting-club":
        g["prices"], g["hours"], g["priceNote"] = PR, H, NOTE
        if not g.get("instagram"): g["instagram"] = IG
        seen.add(g["slug"])
assert seen == {"crosslifting-club"}, seen
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok", sorted(seen))
