"""Цены Тонус Клуба из директа @formada.uz 22.12.2026 (оба филиала, цены одинаковые).
Ответ клуба — Соцсети/Директ залам/ответы — Тонус Клуб 22.12.md."""
import json
P = "src/data/gyms.json"
D = "2026-12-22"
IG = "https://www.instagram.com/tonusclub_tashkent/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": IG, "checked": D, "byClub": True, "note": L(ru, uz)}
PR = [
    p("single", 100000, "пакет M — 1 процедура", "M paket — 1 muolaja"),
    p("pack", 450000, "пакет L — 5 процедур", "L paket — 5 muolaja"),
    p("pack", 620000, "пакет XL — 8 процедур", "XL paket — 8 muolaja"),
    p("pack", 750000, "пакет XXL — 10 процедур", "XXL paket — 10 muolaja"),
    p("pack", 500000, "программа «Комфорт» — 8 процедур: тонусные столы и роликовый тренажёр",
      "«Komfort» dasturi — 8 muolaja: tonus stollari va rolikli trenajyor"),
    p("pack", 500000, "программа «Кардио» — 8 процедур: велотренажёр, баротренажёр, баланс- и виброплатформа (до 2 тренажёров в день)",
      "«Kardio» dasturi — 8 muolaja: velotrenajyor, barotrenajyor, balans- va vibroplatforma (kuniga 2 tagacha)"),
    p("trial", 50000, "пробная тренировка, 1,5 часа", "sinov mashgʻuloti, 1,5 soat"),
]
H = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "08:00", "close": "20:00"}]
def note(ru_l, uz_l):
    return L("Женский оздоровительный клуб. Цены и условия одинаковые в обоих филиалах. На пробной тренировке тренер заводит анкету с противопоказаниями, "
             f"делает замеры и анализ состава тела и подбирает программу. Ориентир: {ru_l}.",
             "Ayollar sogʻlomlashtirish klubi. Narxlar ikkala filialda bir xil. Sinov mashgʻulotida murabbiy anketa toʻldiradi, "
             f"oʻlchov va tana tarkibi tahlilini qiladi hamda dastur tanlaydi. Moʻljal: {uz_l}.")
NOTES = {
    "tonus-klub-shayxontoxur": note("бывший Минздрав", "sobiq Sogʻliqni saqlash vazirligi"),
    "tonus-klub-parkentskaya": note("не доезжая моста ТАПОиЧ", "TAPOiCh koʻprigiga yetmasdan"),
}
gs = json.load(open(P)); seen = set()
for g in gs:
    if g["slug"] in NOTES:
        g["prices"], g["hours"], g["priceNote"] = PR, H, NOTES[g["slug"]]
        if not g.get("instagram"): g["instagram"] = IG
        seen.add(g["slug"])
assert len(seen) == 2, seen
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok", sorted(seen))
