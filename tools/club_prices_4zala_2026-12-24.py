"""24.12.2026, директ @formada.uz: Temiroof — новые цены и второй телефон; Pride — цена для женщин и обычная цена года.
Energy Fitness Asaka и Limon Fit — цены из хайлайтов профиля (клуб не подтверждал)."""
import json
P, D = "src/data/gyms.json", "2026-12-24"
def p(ig, kind, amount, ru="", uz="", club=True):
    r = {"kind": kind, "amount": amount, "source": f"https://www.instagram.com/{ig}/", "checked": D}
    if club: r["byClub"] = True
    if ru: r["note"] = {"ru": ru, "uz": uz}
    return r
gs = json.load(open(P)); n = 0
for g in gs:
    s = g["slug"]
    if s == "temiroof":
        i = "temiroof_gym"
        g["prices"] = [p(i, "month", 500000, "с 16 лет", "16 yoshdan"), p(i, "month", 400000, "до 15 лет", "15 yoshgacha"),
                       p(i, "other", 600000, "группа Ахрорбека Хамидовича", "Axrorbek Xamidovich guruhi")]
        g["phone"], g["phone2"] = "+998 70 217 20 20", "+998 50 157 20 20"; n += 1
    if s == "pride-fitness-club":
        i = "pride.fitness_club"
        g["prices"] = [p(i, "month", 350000, "для мужчин", "erkaklar uchun"), p(i, "women_month", 300000),
                       p(i, "single", 45000, "за день", "bir kunlik"),
                       p(i, "year", 1200000, "акция до 31 декабря 2026 года, обычная цена 2 400 000", "aksiya, 2026-yil 31-dekabrgacha, asl narxi 2 400 000")]
        g["priceNote"] = {"ru": "Мужчины и женщины занимаются в общем зале.", "uz": "Erkaklar va ayollar umumiy zalda shugʻullanadi."}; n += 1
    if s == "energy-fitness-asaka":
        i = "energyfit__asaka"
        g["prices"] = [p(i, "month", 450000, club=False), p(i, "3m", 1350000, club=False),
                       p(i, "other", 350000, "месяц, занятия через день", "bir oy, kunora", False), p(i, "single", 30000, "за день", "bir kunlik", False)]
        g["hours"] = [{"code": "Mo-Su", "days": {"ru": "Пн–Вс", "uz": "Du–Ya"}, "open": "12:00", "close": "23:30"}]
        g["phone2"] = "+998 88 174 10 10"
        g["priceNote"] = {"ru": "Цены и часы из профиля клуба в Instagram, могли измениться. 12:00–23:30 — мужское время, женское уточняйте по телефону. Ориентир: город Асака, у торгового центра «Гарант», здание Mustafo, 3-й этаж.",
                          "uz": "Narxlar va ish vaqti klubning Instagram sahifasidan olingan, oʻzgargan boʻlishi mumkin. 12:00–23:30 — erkaklar vaqti, ayollar vaqtini telefon orqali aniqlang. Moʻljal: Asaka shahri, Garant savdo markazi yonida, Mustafo binosi, 3-qavat."}; n += 1
    if s == "limon-fit":
        i = "limon_fitness_club"
        g["prices"] = [p(i, "month", 225000, club=False), p(i, "3m", 600000, club=False), p(i, "6m", 1100000, club=False),
                       p(i, "single", 20000, "за день", "bir kunlik", False)]
        g["priceNote"] = {"ru": "Прайс из профиля клуба в Instagram, опубликован в 2025 году: перед визитом уточните цену по телефону. Зал работает каждый день. Ориентир: Limone Arena.",
                          "uz": "Narxlar klubning Instagram sahifasidan, 2025-yilda eʼlon qilingan: borishdan oldin telefon orqali aniqlang. Zal har kuni ochiq. Moʻljal: Limone Arena."}; n += 1
assert n == 4, n
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
