"""Директ @formada.uz 17.12.2026 (Соцсети/Директ залам/ответы — Parliament 17.12.md, ответы — Chekhov Bukhara 17.12.md).
Proform (@proform.plus), Бухара — новый зал: сам написал нам, адрес ул. Турди Фароги, 80 (6-й мкр), зал 200 000/мес, дневной 20 000,
с 7:00 до последнего клиента, без выходных. Координаты — середина улицы по OSM (exact False).
Chekhov Бухара — менеджер: подписка 450 000/мес, вступительный взнос 250 000 единоразово."""
import json
P = "src/data/gyms.json"; D = "2026-12-17"
def L(ru, uz): return {"ru": ru, "uz": uz}
def p(src, kind, amount, note=None):
    r = {"kind": kind, "amount": amount, "source": src, "checked": D, "byClub": True}
    if note: r["note"] = L(*note)
    return r
PIG = "https://www.instagram.com/proform.plus"
PROFORM = {
 "slug": "proform-bukhara", "brand": "Proform", "name": L("Proform, Бухара", "Proform, Buxoro"),
 "district": "buxoro-sh", "city": "bukhara", "types": ["gym"],
 "address": L("Бухара, ул. Турди Фароги, 80, 6-й микрорайон", "Buxoro, Turdi Farogʻiy koʻchasi, 80, 6-kichik tuman"),
 "hours": [], "phone": None, "bookingUrl": None, "instagram": PIG,
 "prices": [p(PIG, "month", 200000), p(PIG, "single", 20000, ("дневное посещение", "kunlik tashrif"))],
 "priceNote": L("Работает без выходных: с 7:00 и до последнего клиента вечером.", "Dam olish kunisiz ishlaydi: 7:00 dan oxirgi mijoz ketguncha."),
 "source": {"url": PIG, "checked": D}, "confidence": "medium",
 "geo": {"lat": 39.73697, "lon": 64.42685, "exact": False},
}
CIG = "https://instagram.com/chekhovsportclubs_bukhara"
gs = json.load(open(P)); done = []
assert not any(g["slug"] == "proform-bukhara" for g in gs)
for g in gs:
    if g["slug"] == "chekhov-bukhara":
        g["prices"] = [p(CIG, "month", 450000, ("подписка с автоплатежом с карты", "kartadan avtoto‘lovli obuna")),
                       p(CIG, "other", 250000, ("вступительный взнос, единоразово", "a’zolik badali, bir martalik"))]
        g["priceNote"] = L("Клубное членство по подписке: годовой абонемент сразу покупать не нужно, платёж 450 000 списывается ежемесячно.",
                           "Obuna asosidagi klub a’zoligi: yillik abonementni birdaniga olish shart emas, 450 000 har oy yechiladi.")
        done.append(g["slug"])
gs.append(PROFORM); done.append("proform-bukhara")
assert len(done) == 2, done
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1); print("обновлено:", done)
