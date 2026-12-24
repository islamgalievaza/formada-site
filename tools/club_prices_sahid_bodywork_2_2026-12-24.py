"""Дополнение 24.12.2026: Sahid Zarafshon — тренажёрный зал 30 000/час, без выходных; BodyWork — пробная 30 000 (ответы в директе @formada.uz)."""
import json
P, D = "src/data/gyms.json", "2026-12-24"
def p(src, kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": src, "checked": D, "byClub": True, "note": {"ru": ru, "uz": uz}}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "sahid-zarafshon":
        assert len(g["prices"]) == 4
        g["prices"].insert(0, p(g["instagram"], "single", 30000, "тренажёрный зал, 1 час", "trenajyor zali, 1 soat"))
        g["priceNote"] = {"ru": "Спа-комплекс Aquamarine при отеле, можно приходить без проживания, работает без выходных. Цены на бассейн, сауну и SPA-пакет — по зимней акции, до 28 февраля 2027 года. В SPA-пакет входят сауна, бассейн, фрукты, напитки и полотенца.",
                          "uz": "Mehmonxona qoshidagi Aquamarine spa-majmuasi, mehmonxonada yashamasdan ham kirish mumkin, dam olish kunisiz ishlaydi. Hovuz, sauna va SPA-paket narxlari qishki aksiya boʻyicha, 2027-yil 28-fevralgacha. SPA-paketga sauna, hovuz, meva, ichimliklar va sochiqlar kiradi."}
        n += 1
    if g["slug"] == "bodywork-bukhara":
        assert len(g["prices"]) == 4
        g["prices"].append(p(g["instagram"], "trial", 30000, "первая тренировка, цена со скидкой", "birinchi mashgʻulot, chegirmali narx"))
        g["priceNote"]["ru"] = g["priceNote"]["ru"].replace(" Есть первая пробная тренировка, цену уточняйте в клубе.", " Пробная — один раз, со второй тренировки нужен абонемент.")
        g["priceNote"]["uz"] = g["priceNote"]["uz"].replace(" Birinchi sinov mashgʻuloti bor, narxini klubdan aniqlang.", " Sinov mashgʻuloti bir marta, ikkinchisidan boshlab abonement kerak.")
        assert "Пробная — один раз" in g["priceNote"]["ru"] and "bir marta" in g["priceNote"]["uz"]
        n += 1
assert n == 2, n
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
