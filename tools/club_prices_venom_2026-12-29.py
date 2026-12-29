"""29.12.2026, ответы Venom Gym в директе: цены, адрес, телефон. Часы из шапки их профиля."""
import json
P = "src/data/gyms.json"; ig = "https://www.instagram.com/venom_gym1/"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(kind, amount, ru, uz): return {"kind": kind, "amount": amount, "source": ig, "checked": "2026-12-29", "byClub": True, "note": L(ru, uz)}
gs = json.load(open(P)); g = {x["slug"]: x for x in gs}["venom-gym"]
g["instagram"] = ig
g["address"] = L("Ташкент, улица Мирабад, 39Б", "Toshkent, Mirobod koʻchasi, 39B")
g["hours"] = [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "08:00", "close": "23:00"},
              {"code": "Su", "days": L("Вс", "Ya"), "open": "10:00", "close": "20:00"}]
g["prices"] = [p("month", 600000, "12 занятий в месяц", "oyiga 12 ta mashgʻulot"),
               p("single", 100000, "разовое посещение", "bir martalik tashrif")]
g["priceNote"] = L("Есть и абонемент за 800 000 сумов. Чем он отличается, уточните в клубе.",
                   "800 000 soʻmlik abonement ham bor. Farqini klubdan aniqlashtiring.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
