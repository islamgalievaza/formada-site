"""Zairov Karate (Навои): цены, расписание, адрес и телефон из ответа клуба в директе 26.12.2026."""
import json
P = "src/data/gyms.json"; IG = "https://www.instagram.com/zairov_karate_klubi/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz): return {"kind": kind, "amount": amount, "source": IG, "checked": "2026-12-26", "byClub": True, "note": L(ru, uz)}
gs = json.load(open(P)); g = next(x for x in gs if x["slug"] == "zairov-team")
g["instagram"] = IG
g["phone"] = "+998 90 665 19 93"
g["address"] = L("Навои, улица Махмуда Тароби, 130А", "Navoiy, Mahmud Tarobiy koʻchasi, 130A")
g["hours"] = [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "18:00", "close": "20:00"}]
g["prices"] = [
    p("month", 280000, "старшая группа, 8–16 лет", "katta guruh, 8–16 yosh"),
    p("month", 250000, "младшая группа, 4–7 лет", "kichik guruh, 4–7 yosh"),
]
g["priceNote"] = L(
    "Старшая группа занимается в понедельник, среду и пятницу, младшая — во вторник, четверг и субботу. Воскресенье — выходной. Тренер — Джалолиддин Зойиров.",
    "Katta guruh dushanba, chorshanba va juma kunlari, kichik guruh seshanba, payshanba va shanba kunlari shugʻullanadi. Yakshanba — dam olish kuni. Murabbiy — Jaloliddin Zoyirov.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
