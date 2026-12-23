"""CrossLifting Club: 17:00–19:00 только в воскресенье, суббота как будни (голосовое клуба 23.12, расшифровал Азамат; Пн–Сб 7–22 совпадает с Google Картами)."""
import json
P = "src/data/gyms.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
gs = json.load(open(P)); n = 0
for g in gs:
    if g["slug"] == "crosslifting-club":
        g["hours"] = [{"code": "Mo-Sa", "days": L("Пн–Сб", "Du–Sha"), "open": "07:00", "close": "22:00"},
                      {"code": "Su", "days": L("Вс", "Ya"), "open": "17:00", "close": "19:00"}]
        g["priceNote"] = L(
            "Групповые тренировки по кроссфиту. С понедельника по субботу группы в 7:00, 8:00, 9:00, 18:00, 19:00, 20:00 и 21:00, "
            "в воскресенье — в 17:00 и 18:00. Можно заниматься по 1Fit и Push30.",
            "Krossfit boʻyicha guruh mashgʻulotlari. Dushanbadan shanbagacha guruhlar 7:00, 8:00, 9:00, 18:00, 19:00, 20:00 va 21:00 da, "
            "yakshanba kuni — 17:00 va 18:00 da. 1Fit va Push30 orqali ham kelish mumkin.")
        n += 1
assert n == 1
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
print("ok")
