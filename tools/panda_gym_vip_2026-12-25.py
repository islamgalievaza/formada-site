"""Panda Gym (Самарканд): VIP-раздевалка, со слов клуба 25.12.2026."""
import json
P = "src/data/gyms.json"; gs = json.load(open(P)); g = next(x for x in gs if x["slug"] == "panda-gym")
g["priceNote"]["ru"] += " Есть VIP-раздевалка с арендой шкафа, отдельными душем и туалетом: стоит столько же, сколько VIP-абонемент, только на 3, 6 или 12 месяцев."
g["priceNote"]["uz"] += " VIP kiyinish xonasi bor: ijaraga shkaf, alohida dush va hojatxona. Toʻlovi VIP abonement bilan bir xil, faqat 3, 6 yoki 12 oyga."
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)
