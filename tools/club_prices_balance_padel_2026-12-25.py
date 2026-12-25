"""Balance Padel Club (Самарканд, Молодёжный парк) — прайс из закреплённого поста и хайлайта в Instagram, снято 25.12.2026. byClub не ставим."""
import json
P, D, S = "src/data/gyms.json", "2026-12-25", "https://www.instagram.com/balancepadel.club/"
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": S, "checked": D, "note": {"ru": ru, "uz": uz}}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "balance-padel-club-park-uzbekistanskaya":
        assert not g["prices"]
        g["instagram"] = S
        g["prices"] = [p("other", 300000, "корт за час, 06:00–11:00", "kort soatiga, 06:00–11:00"),
                       p("other", 230000, "корт за час, 11:00–17:00", "kort soatiga, 11:00–17:00"),
                       p("other", 400000, "корт за час, 17:00–23:00", "kort soatiga, 17:00–23:00"),
                       p("trainer", 300000, "персонально, взрослые, 1 час", "shaxsiy, kattalar, 1 soat"),
                       p("trainer", 450000, "вдвоём, взрослые, 1 час", "ikki kishi, kattalar, 1 soat"),
                       p("trainer", 280000, "персонально, дети 8–16 лет, 1 час", "shaxsiy, 8–16 yosh, 1 soat"),
                       p("other", 140000, "детская группа 4–6 человек, 1 час, за ребёнка", "bolalar guruhi, 4–6 kishi, 1 soat, bir bola uchun"),
                       p("other", 1100000, "абонемент для детей 6–16 лет, утро, 3 раза в неделю", "6–16 yosh bolalar abonementi, ertalab, haftasiga 3 marta")]
        g["priceNote"] = {"ru": "Цены из прайса клуба в Instagram (опубликован в октябре 2026) — могли измениться, уточняйте у клуба. Ракетка и три мяча к аренде корта — по 30 000 сум, в занятия с тренером инвентарь включён. У клуба есть второй адрес: 4-я Гулистан, 17.",
                          "uz": "Narxlar klubning Instagram'idagi prays-varaqdan (2026-yil oktabr) — oʻzgargan boʻlishi mumkin, klubdan aniqlang. Kort ijarasiga raketka va uchta toʻp — 30 000 soʻmdan, murabbiy bilan mashgʻulotga inventar kiradi. Klubning ikkinchi manzili: Guliston 4, 17."}
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
