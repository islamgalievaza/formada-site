"""Adrenaline GYM (Навои) — хайлайт «Прайс» @adrenaline_gym_navoiy; Adrenaline Fitness (Наманган) — пост об акции @adrenaline_fitness_club. Снято 24.12.2026, клубы не подтверждали."""
import json
P, D = "src/data/gyms.json", "2026-12-24"
N, A = "https://www.instagram.com/adrenaline_gym_navoiy/", "https://www.instagram.com/adrenaline_fitness_club/"
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "adrenaline-gym":
        assert g["city"] == "navoi", g["city"]
        assert not g["prices"]
        g["instagram"] = g.get("instagram") or N
        g["prices"] = [{"kind": "month", "amount": 350000, "source": N, "checked": D, "note": {"ru": "для мужчин и женщин, можно ходить каждый день", "uz": "erkaklar va ayollar uchun, har kuni kelish mumkin"}}]
        g["hours"] = [{"code": "Mo-Su", "days": {"ru": "Пн–Вс", "uz": "Du–Ya"}, "open": "06:30", "close": "24:00"}]
        g["priceNote"] = {"ru": "Цена и часы из профиля клуба в Instagram, прайсу около года: перед визитом уточните по телефону. Женское время — каждый день с 6:30 до 12:00.",
                          "uz": "Narx va ish vaqti klubning Instagram sahifasidan, narx taxminan bir yil oldin eʼlon qilingan: borishdan oldin telefon orqali aniqlang. Ayollar vaqti — har kuni 6:30 dan 12:00 gacha."}
        n += 1
    if g["slug"] == "adrenaline-fitness":
        assert g["city"] == "namangan", g["city"]
        assert not g["prices"]
        g["instagram"] = g.get("instagram") or A
        g["prices"] = [{"kind": "month", "amount": 300000, "source": A, "checked": D, "note": {"ru": "по акции до 1 марта", "uz": "1-martgacha aksiya boʻyicha"}}]
        g["priceNote"] = {"ru": "Цена из профиля клуба в Instagram: акция с 1 декабря 2026 года до 1 марта 2027 года. Обычную цену и часы работы уточняйте по телефону.",
                          "uz": "Narx klubning Instagram sahifasidan: aksiya 2026-yil 1-dekabrdan 2027-yil 1-martgacha. Odatdagi narx va ish vaqtini telefon orqali aniqlang."}
        n += 1
assert n == 2, n
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
