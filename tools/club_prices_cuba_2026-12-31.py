"""Fight Club Cuba (@afk_legenda): цена из ответа клуба в директе 31.12.2026."""
import json
PM = "src/data/gyms-gmaps.json"
def L(ru, uz): return {"ru": ru, "uz": uz}
gm = json.load(open(PM)); g = {x["slug"]: x for x in gm}["fight-club-cuba-muay-tay-kikboksing-k-1"]
g["prices"] = [{"kind": "month", "amount": 600000, "source": "https://www.instagram.com/afk_legenda/", "checked": "2026-12-31", "byClub": True, "note": L("3 тренировки в неделю", "haftasiga 3 ta mashgʻulot")}]
g["priceNote"] = L("Разовых тренировок в клубе нет, только оплата за месяц.", "Klubda bir martalik mashgʻulot yoʻq, faqat oylik toʻlov.")
json.dump(gm, open(PM, "w"), ensure_ascii=False, indent=1)
