"""LABIHOVUZ (Избаскан): цены и адрес из поста 01.12.2026 в профиле Instagram, телефон совпал с карточкой."""
import json
P = "src/data/gyms.json"; IG = "https://www.instagram.com/labi.hovuz/"; POST = "https://www.instagram.com/p/DgaJN-zRVPB/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(amount, ru, uz): return {"kind": "single", "amount": amount, "source": POST, "checked": "2026-12-25", "note": L(ru, uz)}
gs = json.load(open(P)); g = next(x for x in gs if x["slug"] == "labihovuz")
g["instagram"] = IG
g["address"] = L("Андижанская область, Избасканский район, кишлак Яккатут", "Andijon viloyati, Izboskan tumani, Yakkatut qishlogʻi")
g["prices"] = [p(35000, "взрослые", "kattalar"), p(20000, "дети", "bolalar")]
g["priceNote"] = L("В пятницу до 15:00 бассейн работает только для женщин. В профиле бассейна указаны часы 10:00–23:00.", "Juma kuni 15:00 gacha basseyn faqat ayollar uchun. Basseyn profilida ish vaqti 10:00–23:00 deb koʻrsatilgan.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
