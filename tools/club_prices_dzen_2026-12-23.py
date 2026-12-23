"""Цены DZEN YOGA из директа @formada.uz 22–23.12.2026. Ответ — Соцсети/Директ залам/ответы — DZEN YOGA 22.12.md."""
import json
P = "src/data/gyms.json"
D = "2026-12-23"
IG = "https://www.instagram.com/dzen_yoga/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": IG, "checked": D, "byClub": True, "note": L(ru, uz)}
PR = [
    p("month", 600000, "12 занятий, дневной тариф — до 16:00", "12 mashgʻulot, kunduzgi tarif — 16:00 gacha"),
    p("month", 750000, "12 занятий, весь день — до 21:00", "12 mashgʻulot, kun boʻyi — 21:00 gacha"),
    p("3m", 1700000, "36 занятий, дневной тариф — до 16:00", "36 mashgʻulot, kunduzgi tarif — 16:00 gacha"),
    p("3m", 2100000, "36 занятий, весь день — до 21:00", "36 mashgʻulot, kun boʻyi — 21:00 gacha"),
    p("trial", 100000, "пробное занятие", "sinov mashgʻuloti"),
    p("single", 120000, "разовое занятие", "bir martalik mashgʻulot"),
    p("other", 200000, "аренда студии по воскресеньям, 1 час", "studiya ijarasi, yakshanba kunlari, 1 soat"),
]
H = [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "11:00", "close": "21:00"}]
NOTE = L("Женская студия. Пропущенные занятия не сгорают. Сейчас студия открывается в 11:00, воскресенье — выходной: "
         "в этот день её сдают в аренду под мероприятия, цену аренды дольше 5 часов обсуждают отдельно.",
         "Ayollar studiyasi. Qoldirilgan mashgʻulotlar kuyib ketmaydi. Hozircha studiya 11:00 da ochiladi, yakshanba — dam olish kuni: "
         "shu kuni u tadbirlar uchun ijaraga beriladi, 5 soatdan ortiq ijara narxi alohida kelishiladi.")
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "dzenyoga":
        g["prices"], g["hours"], g["priceNote"] = PR, H, NOTE; n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
