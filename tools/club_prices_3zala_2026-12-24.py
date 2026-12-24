"""BodyWork (Бухара), Sahid Zarafshon (Бухара), часы Funky Sketchers — ответы в директе @formada.uz 24.12.2026 (Соцсети/Директ залам/ответы — …)."""
import json
P, D = "src/data/gyms.json", "2026-12-24"
def p(src, kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": src, "checked": D, "byClub": True, "note": {"ru": ru, "uz": uz}}
BW, SZ = "https://www.instagram.com/_bodywork__/", "https://www.instagram.com/sahidzarafshonuzbekistan/"
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "bodywork-bukhara":
        g["instagram"] = BW
        g["types"] = ["gym", "group", "yoga"]
        g["prices"] = [p(BW, "month", 450000, "фитнес-микс и тренажёры, группа, 12 тренировок", "fitnes-miks va trenajyorlar, guruh, 12 mashgʻulot"),
                       p(BW, "other", 650000, "месяц в мини-группе 6–10 человек, 12 тренировок", "6–10 kishilik mini-guruhda bir oy, 12 mashgʻulot"),
                       p(BW, "other", 450000, "оздоровительная гормональная йога, месяц, группа, 12 занятий", "sogʻlomlashtiruvchi gormonal yoga, bir oy, guruh, 12 mashgʻulot"),
                       p(BW, "other", 600000, "гормональная йога и гвоздестояние, мини-группа, месяц, 12 занятий", "gormonal yoga va mixda turish, mini-guruh, bir oy, 12 mashgʻulot")]
        g["priceNote"] = {"ru": "Клуб только для женщин. Занятия строго по расписанию. Фитнес: Пн, Ср, Пт — 10:00 и 11:30 (мини-группы), 15:30, 18:20, 19:40; Вт, Чт, Сб — 18:20. Йога: Вт, Чт, Сб — 9:00 и 20:00 (мини-группа). Абонемент не замораживается и не передаётся другому человеку. Есть первая пробная тренировка, цену уточняйте в клубе.",
                          "uz": "Klub faqat ayollar uchun. Mashgʻulotlar qatʼiy jadval boʻyicha. Fitnes: Du, Chor, Ju — 10:00 va 11:30 (mini-guruhlar), 15:30, 18:20, 19:40; Se, Pay, Sha — 18:20. Yoga: Se, Pay, Sha — 9:00 va 20:00 (mini-guruh). Abonement muzlatilmaydi va boshqa odamga oʻtkazilmaydi. Birinchi sinov mashgʻuloti bor, narxini klubdan aniqlang."}
        n += 1
    if g["slug"] == "sahid-zarafshon":
        g["instagram"] = SZ
        g["types"] = ["gym", "pool", "spa"]
        g["phone2"] = "+998 65 505 55 53"
        g["prices"] = [p(SZ, "other", 60000, "бассейн, 1 час", "hovuz, 1 soat"),
                       p(SZ, "other", 30000, "детский бассейн, 2–12 лет, 1 час", "bolalar hovuzi, 2–12 yosh, 1 soat"),
                       p(SZ, "other", 100000, "сауна и бассейн, 1 час, с человека", "sauna va hovuz, 1 soat, bir kishi uchun"),
                       p(SZ, "other", 899000, "SPA-пакет на компанию 3–5 человек, 3 часа", "3–5 kishilik kompaniya uchun SPA-paket, 3 soat")]
        g["hours"] = [{"code": "Mo-Su", "days": {"ru": "Пн–Вс", "uz": "Du–Ya"}, "open": "09:00", "close": "24:00"}]
        g["priceNote"] = {"ru": "Спа-комплекс Aquamarine при отеле, можно приходить без проживания. Цены по зимней акции, действуют до 28 февраля 2027 года. В SPA-пакет входят сауна, бассейн, фрукты, напитки и полотенца. Цену входа в тренажёрный зал уточняйте по телефону.",
                          "uz": "Mehmonxona qoshidagi Aquamarine spa-majmuasi, mehmonxonada yashamasdan ham kirish mumkin. Narxlar qishki aksiya boʻyicha, 2027-yil 28-fevralgacha amal qiladi. SPA-paketga sauna, hovuz, meva, ichimliklar va sochiqlar kiradi. Trenajyor zaliga kirish narxini telefon orqali aniqlang."}
        n += 1
    if g["slug"] == "funky-sketchers":
        g["hours"] = [{"code": "Mo-Sa", "days": {"ru": "Пн–Сб", "uz": "Du–Sha"}, "open": "17:00", "close": "21:00"}]
        n += 1
assert n == 3, n
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
