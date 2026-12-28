"""Neo Gym (Чирчик): прайс мужского зала из хайлайта клуба от 15.12.2026. Ritmix (Чирчик): прайс с сайта ritmix.uz, снят 28.12.2026, групповые цены совпадают с хайлайтом.
Не внесено: Neo Gym «50 посещений на год 3 000 000» (60 000 за визит при разовом 30 000, похоже на опечатку клуба)."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
def mk(src): return lambda kind, amount, ru, uz: {"kind": kind, "amount": amount, "source": src, "checked": "2026-12-28", "note": L(ru, uz)}
def daily(o, c): return [{"days": L("Пн–Вс", "Du–Ya"), "code": "Mo-Su", "open": o, "close": c}]
gs = json.load(open(P)); by = {x["slug"]: x for x in gs}
ref = next(x["hours"][0] for x in gs if x.get("hours"))
assert set(ref) == set(daily("", "")[0]), ref
g = by["neo-gym"]; IG = "https://www.instagram.com/neogym.uz/"; p = mk(IG)
g["instagram"] = IG; g["hours"] = daily("07:00", "23:00")
g["prices"] = [
    p("single", 30000, "разовое посещение", "bir martalik kirish"),
    p("pack", 330000, "12 посещений, действует 2 месяца", "12 ta tashrif, 2 oy amal qiladi"),
    p("pack", 600000, "24 тренировки, действует 3 месяца", "24 ta mashgʻulot, 3 oy amal qiladi"),
    p("pack", 800000, "36 тренировок, действует 4 месяца", "36 ta mashgʻulot, 4 oy amal qiladi"),
]
g["priceNote"] = L("Цены мужского зала из прайса клуба за декабрь 2026 года. Людей с ограниченными возможностями пускают бесплатно.",
                   "Erkaklar zali narxlari, klubning 2026-yil dekabr narxnomasidan. Imkoniyati cheklangan kishilar bepul kiradi.")
g = by["ritmix"]; SITE = "https://ritmix.uz/"; p = mk(SITE)
g["instagram"] = "https://www.instagram.com/ritmix.chirchik/"; g["hours"] = daily("08:00", "21:00")
g["prices"] = [
    p("single", 60000, "групповое занятие: джампинг, йога, растяжка, зумба, восточные танцы", "guruh mashgʻuloti: jamping, yoga, choʻzilish, zumba, sharq raqslari"),
    p("pack", 210000, "4 групповых занятия", "4 ta guruh mashgʻuloti"),
    p("pack", 370000, "8 групповых занятий", "8 ta guruh mashgʻuloti"),
    p("pack", 450000, "12 групповых занятий", "12 ta guruh mashgʻuloti"),
    p("pack", 870000, "24 групповых занятия", "24 ta guruh mashgʻuloti"),
    p("pack", 300000, "детская гимнастика, 12 занятий (разовое 50 000)", "bolalar gimnastikasi, 12 ta mashgʻulot (bir martalik 50 000)"),
    p("trainer", 120000, "личная тренировка, от 120 000 до 160 000 в зависимости от направления", "shaxsiy mashgʻulot, yoʻnalishga qarab 120 000 dan 160 000 gacha"),
    p("3m", 1056000, "джампинг, 3 месяца, 36 занятий", "jamping, 3 oy, 36 ta mashgʻulot"),
    p("6m", 2040000, "джампинг, 6 месяцев, 72 занятия", "jamping, 6 oy, 72 ta mashgʻulot"),
    p("year", 3840000, "джампинг, год, 144 занятия", "jamping, 1 yil, 144 ta mashgʻulot"),
]
g["priceNote"] = L("Студия для женщин. Первое занятие бесплатно, если купить абонемент.",
                   "Ayollar uchun studiya. Abonement olsangiz, birinchi mashgʻulot bepul.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
