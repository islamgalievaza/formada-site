"""Focus Gym Xiva: зал только для мужчин (директ 31.12.2026). Fight Club Cuba: раздел единоборств."""
import json
PM = "src/data/gyms-gmaps.json"
gm = json.load(open(PM)); M = {x["slug"]: x for x in gm}
M["focus-gym-xiva"]["priceNote"] = {"ru": "Зал только для мужчин.", "uz": "Zal faqat erkaklar uchun."}
M["fight-club-cuba-muay-tay-kikboksing-k-1"]["types"] = ["martial"]
json.dump(gm, open(PM, "w"), ensure_ascii=False, indent=1)
