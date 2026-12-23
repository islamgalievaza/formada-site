"""Цены стрельбы из лука (Чиланзар) из директа @formada.uz 22.12.2026.
Ответ — Соцсети/Директ залам/ответы — Стрельба из лука Чиланзар 22.12.md."""
import json
P = "src/data/gyms.json"
D = "2026-12-23"
IG = "https://www.instagram.com/chilonzor_kamon/"
S = "kamondan-oq-otish-chilonzor"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": IG, "checked": D, "byClub": True, "note": L(ru, uz)}
PR = [
    p("month", 600000, "абонемент на месяц", "oylik abonement"),
    p("single", 200000, "разовое профессиональное занятие", "bir martalik professional mashgʻulot"),
    p("other", 150000, "свободная стрельба, 1 час", "erkin otish, 1 soat"),
    p("other", 2000, "свободная стрельба, за одну стрелу", "erkin otish, bitta oʻq uchun"),
]
H = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "10:00", "close": "20:00"}]
NOTE = L("Пробное профессиональное занятие бесплатно. Бронировать время нужно заранее. На профессиональное обучение берут с 10 лет, "
         "если ребёнок справится с нагрузкой. Часы указаны зимние; с весны в Сб–Вс работают до 22:00. "
         "Ориентир: спортивная школа Чиланзарского района, метро «Новза» и «Мирзо Улугбек».",
         "Sinov professional mashgʻuloti bepul. Vaqtni oldindan band qilish shart. Professional taʼlimga 10 yoshdan olinadi, "
         "agar bola yuklamani koʻtara olsa. Ish vaqti qishki; bahordan Sha–Ya kunlari 22:00 gacha. "
         "Moʻljal: Chilonzor tumani sport maktabi, «Novza» va «Mirzo Ulugʻbek» metrosi.")
gs = json.load(open(P)); seen = 0
for g in gs:
    if g["slug"] == S:
        g["prices"], g["hours"], g["priceNote"] = PR, H, NOTE
        g["address"] = L("Ташкент, Чиланзар, 3-й квартал, 36А, спортивная школа Чиланзарского района",
                         "Toshkent, Chilonzor, 3-kvartal, 36A, Chilonzor tumani sport maktabi")
        seen += 1
assert seen == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
