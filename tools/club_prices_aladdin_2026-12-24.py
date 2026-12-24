"""Аквапарк Аладдин — хайлайт Price и шапка @aladdinkompleks, снято 24.12.2026 (прайс опубликован в июне 2026). Клуб не подтверждал — без byClub."""
import json
P, D, S = "src/data/gyms.json", "2026-12-24", "https://www.instagram.com/aladdinkompleks/"
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": S, "checked": D, "note": {"ru": ru, "uz": uz}}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "akvapark-aladdin":
        g["prices"] = [p("single", 150000, "за день, с 12 лет", "bir kunga, 12 yoshdan"), p("other", 80000, "за день, дети 5–12 лет", "bir kunga, 5–12 yosh bolalar")]
        g["priceNote"] = {"ru": "Дети до 5 лет бесплатно. В профиле указано время 10:00–22:00; зимний бассейн: 10:00–18:00 только женщины, 18:00–22:00 для всех. Прайс опубликован летом 2026 года, цены могли измениться: уточняйте по телефону.",
                          "uz": "5 yoshgacha bolalar bepul. Profilda ish vaqti 10:00–22:00 deb koʻrsatilgan; qishki basseyn: 10:00–18:00 faqat ayollar, 18:00–22:00 hamma uchun. Narxlar 2026-yil yozida eʼlon qilingan, oʻzgargan boʻlishi mumkin: telefon orqali aniqlang."}
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
