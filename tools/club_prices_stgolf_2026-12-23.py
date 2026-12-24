"""ST Golf Academy — клуб подтвердил прайс из хайлайта и поправил цену тренера. Директ @formada.uz 23.12.2026: Соцсети/Директ залам/ответы — ST Golf 23.12.md."""
import json
P, D, S = "src/data/gyms.json", "2026-12-23", "https://www.instagram.com/golfacademy_uz/"
def p(kind, amount, ru=None, uz=None):
    r = {"kind": kind, "amount": amount, "source": S, "checked": D, "byClub": True}
    if ru: r["note"] = {"ru": ru, "uz": uz}
    return r
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "st-golf":
        g["prices"] = [
            p("single", 70000, "тренировочное поле, 30 минут", "mashgʻulot maydoni, 30 daqiqa"),
            p("single", 110000, "тренировочное поле, 1 час", "mashgʻulot maydoni, 1 soat"),
            p("single", 160000, "тренировочное поле, 1,5 часа", "mashgʻulot maydoni, 1,5 soat"),
            p("month", 1700000, "тариф A", "A tarifi"),
            p("month", 2200000, "тариф B, включено 5 игр Screen Golf", "B tarifi, 5 marta Screen Golf kiritilgan"),
            p("6m", 9000000),
            p("year", 16000000, "шкаф бесплатно", "shkaf bepul"),
            p("other", 300000, "занятие с тренером, 30 минут", "murabbiy bilan, 30 daqiqa"),
            p("other", 500000, "занятие с тренером, 1 час", "murabbiy bilan, 1 soat"),
            p("other", 100000, "Screen Golf, 9 полей, с человека", "Screen Golf, 9 maydon, bir kishi uchun"),
            p("other", 150000, "Screen Golf, 18 полей, с человека", "Screen Golf, 18 maydon, bir kishi uchun")]
        g["priceNote"] = {"ru": "Личный шкаф — 120 000 сум в месяц.",
                          "uz": "Shaxsiy shkaf — oyiga 120 000 soʻm."}
        g["hours"] = [{"code": "Mo-Su", "days": {"ru": "Пн–Вс", "uz": "Du–Ya"}, "open": "07:00", "close": "22:00"}]
        g["phone2"] = "+998 93 100 88 42"
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
