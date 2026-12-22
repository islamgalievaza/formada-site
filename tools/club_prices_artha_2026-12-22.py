"""Цены центра йоги Artha: клуб прислал в директ @formada.uz 22.12.2026 ссылку на свой прайс t.me/artha_uz/8325.
Ответ — Соцсети/Директ залам/ответы — Artha 22.12.md."""
import json
P = "src/data/gyms.json"
D = "2026-12-22"
SRC = "https://t.me/artha_uz/8325"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz):
    return {"kind": kind, "amount": amount, "source": SRC, "checked": D, "byClub": True, "note": L(ru, uz)}
PR = [
    p("single", 150000, "разовое посещение любого урока", "istalgan darsga bir martalik tashrif"),
    p("pack", 500000, "4 занятия на 2 недели, любые направления", "2 haftaga 4 mashgʻulot, istalgan yoʻnalish"),
    p("pack", 880000, "8 занятий в месяц, любые направления, заморозка 5 дней", "oyiga 8 mashgʻulot, istalgan yoʻnalish, 5 kun muzlatish"),
    p("pack", 1200000, "12 занятий в месяц, любые направления, заморозка 5 дней", "oyiga 12 mashgʻulot, istalgan yoʻnalish, 5 kun muzlatish"),
    p("3m", 3200000, "36 занятий на 3 месяца, заморозка 2 недели", "3 oyga 36 mashgʻulot, 2 hafta muzlatish"),
    p("pack", 370000, "детская йога, 4 занятия", "bolalar yogasi, 4 mashgʻulot"),
]
NOTE = L("Абонементы действуют на классы основного расписания. Лекции, мастер-классы и практики с приглашёнными преподавателями — по отдельной цене. "
         "Расписание и запись — у администратора в Telegram @artha_team. При центре есть вег-кафе и коворкинг.",
         "Abonementlar asosiy jadvaldagi darslarga amal qiladi. Ma'ruzalar, master-klasslar va mehmon ustozlar amaliyoti — alohida narxda. "
         "Jadval va yozilish — Telegramda @artha_team administratorida. Markazda veg-kafe va kovorking bor.")
gs = json.load(open(P)); seen = set()
for g in gs:
    if g["slug"] == "artha-tsentr-yogi":
        g["prices"], g["priceNote"] = PR, NOTE
        if not g.get("instagram"): g["instagram"] = "https://www.instagram.com/artha.uz/"
        seen.add(g["slug"])
assert seen == {"artha-tsentr-yogi"}, seen
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok", sorted(seen))
