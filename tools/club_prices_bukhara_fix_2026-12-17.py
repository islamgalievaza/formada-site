"""17.12.2026 вечер: Chekhov Бухара — «Разовое посещение только для гостей - 150.000 сум. Часы работы клуба без изменений».
Proform — «Туман эмас, 6 микрорайон»: правка узбекского адреса."""
import json
P = "src/data/gyms.json"; D = "2026-12-17"
gs = json.load(open(P)); done = []
for g in gs:
    if g["slug"] == "chekhov-bukhara" and not any(p["kind"] == "single" for p in g["prices"]):
        g["prices"].append({"kind": "single", "amount": 150000, "source": "https://instagram.com/chekhovsportclubs_bukhara", "checked": D, "byClub": True,
                            "note": {"ru": "только для гостей", "uz": "faqat mehmonlar uchun"}}); done.append(g["slug"])
    if g["slug"] == "proform-bukhara":
        g["address"]["uz"] = "Buxoro, Turdi Farogʻiy koʻchasi, 80, 6-mikrorayon"; done.append(g["slug"])
assert len(done) == 2, done
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1); print("обновлено:", done)
