"""LemonFit One: цена года из поста клуба 21.12.2026; Buka Gym: телефон и Instagram из профиля; Bogishamol: улица из профиля. Снято 25.12.2026."""
import json
P, D = "src/data/gyms.json", "2026-12-25"
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "lemonfit-one":
        assert not g["prices"]
        S = "https://www.instagram.com/lemonfit.one/"
        g["instagram"] = S
        g["prices"] = [{"kind": "year", "amount": 4800000, "source": S, "checked": D, "note": {"ru": "обычная цена", "uz": "odatdagi narx"}}]
        g["priceNote"] = {"ru": "Цена из поста клуба в Instagram (декабрь 2026) — могла измениться, уточняйте у клуба. По новогодней акции до 25 декабря год стоил 3 360 000 сум.",
                          "uz": "Narx klubning Instagram'idagi postdan (2026-yil dekabr) — oʻzgargan boʻlishi mumkin, klubdan aniqlang. 25-dekabrgacha boʻlgan yangi yil aksiyasida yillik abonement 3 360 000 soʻm edi."}
        n += 1
    if g["slug"] == "buka-gym":
        assert g["phone"] == "+998 95 513 00 17"
        g["phone"] = "+998 99 858 00 17"; g["instagram"] = "https://www.instagram.com/bukagym/"; n += 1
    if g["slug"] == "bogishamol-hotel":
        assert g["address"]["ru"] == "Самарканд"
        g["address"] = {"ru": "Самарканд, улица Туракула Зехни, сбоку от нового базара (Янги бозор)", "uz": "Samarqand, Toʻraqul Zehniy koʻchasi, Yangi bozor yonida"}
        g["instagram"] = "https://www.instagram.com/bogishamol_hotel_samarkand/"; n += 1
assert n == 3, n
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
