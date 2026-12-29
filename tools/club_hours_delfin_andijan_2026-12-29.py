"""Бассейн «Дельфин» (спортшкола №2, Андижан), ответ в директе 29.12.2026: часы и условия входа. Суммы спросили."""
import json
P = "src/data/gyms.json"; IG = "https://www.instagram.com/and_2_son_sport_maktab_press/"
def L(ru, uz): return {"ru": ru, "uz": uz}
gs = json.load(open(P)); g = next(x for x in gs if x["slug"] == "basseyn-delfin-sportivnoy-shkoli-no2-g-andijan")
g["instagram"] = IG
g["hours"] = [{"code": "Mo-Su", "days": L("Пн–Вс", "Du–Ya"), "open": "06:00", "close": "22:00"}]
g["priceNote"] = L("С 06:00 до 20:00 идут занятия, по разовой оплате пускают с 20:00 до 22:00. Летом разовый вход открыт весь день. Возраст: от 6 лет.",
                   "06:00 dan 20:00 gacha mashgʻulotlar oʻtadi, bir martalik toʻlov bilan 20:00 dan 22:00 gacha kirish mumkin. Yozda bir martalik kirish kun davomida ochiq. Yosh: 6 yoshdan.")
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
