"""USA Gym, Бухара — директ @formada.uz 23.12.2026: Соцсети/Директ залам/ответы — USA Gym Бухара 23.12.md."""
import json
P, D, S = "src/data/gyms.json", "2026-12-23", "https://www.instagram.com/temp_usa_gym"
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": S, "checked": D, "byClub": True, "note": {"ru": ru, "uz": uz}}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "usa-gym-bukhara":
        g["prices"] = [p("month", 200000, "без тренера", "trenersiz"), p("month", 600000, "с тренером", "trener bilan"),
                       p("month", 300000, "для иностранных граждан", "chet el fuqarolari uchun"),
                       p("single", 50000, "разовая тренировка", "bir martalik mashgʻulot")]
        g["priceNote"] = {"ru": "Цены 200 000 и 600 000 сум — для граждан Узбекистана. В воскресенье зал не работает.",
                          "uz": "200 000 va 600 000 soʻm — Oʻzbekiston fuqarolari uchun. Yakshanba kuni zal ishlamaydi."}
        g["hours"] = [{"code": "Mo-Sa", "days": {"ru": "Пн–Сб", "uz": "Du–Sha"}, "open": "09:00", "close": "23:00"}]
        g["phone2"] = "+998 91 410 52 25"
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
