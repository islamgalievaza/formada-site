"""Temiroof — прайс-картинка из директа @formada.uz 24.12.2026: Соцсети/Директ залам/ответы — Temiroof 23.12.md."""
import json
P, D, S = "src/data/gyms.json", "2026-12-24", "https://www.instagram.com/temiroof_gym/"
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": S, "checked": D, "byClub": True, "note": {"ru": ru, "uz": uz}}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "temiroof":
        g["prices"] = [p("month", 400000, "с 16 лет", "16 yoshdan"), p("month", 300000, "до 15 лет", "15 yoshgacha"),
                       p("other", 500000, "сборная команда Ахрорбека Хамидовича", "Axrorbek Xamidovich terma jamoasi")]
        g["hours"] = [{"code": "Mo-Fr", "days": {"ru": "Пн–Пт", "uz": "Du–Ju"}, "open": "09:00", "close": "22:30"}]
        g["phone2"] = g["phone"]; g["phone"] = "+998 70 217 20 20"
        g["priceNote"] = {"ru": "Муай-тай: 9:00, 15:30, 17:00 и 19:00. Кикбоксинг: 9:00 и 15:30. ММА: 20:30. С 11:00 до 15:30 групп нет. Индивидуальные занятия — от 100 долларов. Ориентир: 6-й микрорайон, у супермаркета Makro.",
                          "uz": "Muay-tay: 9:00, 15:30, 17:00 va 19:00. Kikboksing: 9:00 va 15:30. MMA: 20:30. 11:00 dan 15:30 gacha guruh yoʻq. Individual mashgʻulotlar 100 dollardan. Moʻljal: 6-mikrorayon, Makro supermarketi oldida."}
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
