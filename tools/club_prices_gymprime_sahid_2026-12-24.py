"""Gym Prime Fit (Наманган) — цены из директа 24.12.2026; Sahid Zarafshon — новый телефон (клуб написал в директ); Shishaki — убран чужой Instagram (@uzbminifutbol ответили «Bizniki emas»)."""
import json
P, D, I = "src/data/gyms.json", "2026-12-24", "https://www.instagram.com/gym_prime_fit/"
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "sahid-zarafshon":
        assert g["phone"] == "+998 93 624 13 23"
        g["phone"] = "+998 65 505 55 53"; n += 1
    if g["slug"] == "sport-complex-shishaki":
        assert "uzbminifutbol" in g["instagram"]
        g["instagram"] = None; n += 1
    if g["slug"] == "gym-prime-fit":
        assert not g["prices"]
        g["prices"] = [
            {"kind": "month", "amount": 250000, "source": I, "checked": D, "byClub": True, "note": {"ru": "через день", "uz": "kunora"}},
            {"kind": "single", "amount": 25000, "source": I, "checked": D, "byClub": True, "note": {"ru": "один день", "uz": "bir kunlik"}}]
        g["priceNote"] = {"ru": "Клуб работает с 9:00 до 23:00. Открыт ли зал в воскресенье, уточняйте по телефону.",
                          "uz": "Klub 9:00 dan 23:00 gacha ishlaydi. Yakshanba kuni ochiqligini telefon orqali aniqlang."}
        n += 1
assert n == 3, n
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
