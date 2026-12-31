"""Fight Club Cuba: расписание групп из директа 31.12.2026."""
import json
PM = "src/data/gyms-gmaps.json"
gm = json.load(open(PM)); g = {x["slug"]: x for x in gm}["fight-club-cuba-muay-tay-kikboksing-k-1"]
g["priceNote"] = {"ru": "Разовых тренировок в клубе нет, только оплата за месяц. Дети с 5 до 12 лет: Пн, Ср, Пт или Вт, Чт, Сб, 17:00–18:30. Подростки: Пн, Ср, Пт, 18:30–20:00. Взрослые: Пн, Ср, Пт, 20:00–21:30.",
                  "uz": "Klubda bir martalik mashgʻulot yoʻq, faqat oylik toʻlov. 5–12 yoshli bolalar: Du, Cho, Ju yoki Se, Pa, Sha, 17:00–18:30. Oʻsmirlar: Du, Cho, Ju, 18:30–20:00. Kattalar: Du, Cho, Ju, 20:00–21:30."}
json.dump(gm, open(PM, "w"), ensure_ascii=False, indent=1)
