"""Самарканд, 23.12.2026.
Сеть Flex (Flex, Plaza, Atlant) — директ @formada.uz: Соцсети/Директ залам/ответы — Flex Samarkand 23.12.md.
Life Fitness — закреплённый прайс в их Instagram (пост от 17.03), не от клуба лично: без byClub.
+ «Открыто сейчас» в zal/[slug].astro: часы за полночь (09:00–02:00)."""
import json
P, D = "src/data/gyms.json", "2026-12-23"
def L(ru, uz): return {"ru": ru, "uz": uz}
def mk(src, club):
    def p(kind, amount, ru, uz):
        r = {"kind": kind, "amount": amount, "source": src, "checked": D, "note": L(ru, uz)}
        if club: r["byClub"] = True
        return r
    return p
def h(code, ru, uz, a, b): return {"code": code, "days": L(ru, uz), "open": a, "close": b}
FX, LF = "https://www.instagram.com/flexclub.uz", "https://www.instagram.com/p/DV_w00JgKSW/"
p = mk(FX, True)
FLEX = [p("month", 550000, "через день", "kun ora"), p("month", 600000, "VIP", "VIP"),
        p("3m", 1500000, "VIP, по акции", "VIP, aksiya boʻyicha"), p("6m", 2500000, "VIP, по акции", "VIP, aksiya boʻyicha"),
        p("year", 3500000, "VIP, по акции", "VIP, aksiya boʻyicha"), p("single", 70000, "разовое посещение", "bir martalik tashrif")]
FN = L("Сеть из трёх залов: Flex, Plaza и Atlant. По VIP-абонементу можно тренироваться во всех трёх. Скидка на 3, 6 и 12 месяцев пока бессрочная.",
       "Uchta zaldan iborat tarmoq: Flex, Plaza va Atlant. VIP abonement bilan uchalasida ham shugʻullanish mumkin. 3, 6 va 12 oylik chegirma hozircha muddatsiz.")
p = mk(LF, False)
LIFE = [p("month", 550000, "мужчины, 12 тренировок", "erkaklar, 12 mashgʻulot"), p("month", 750000, "мужчины, безлимит", "erkaklar, cheksiz"),
        p("3m", 1200000, "мужчины, 36 тренировок", "erkaklar, 36 mashgʻulot"), p("3m", 1800000, "мужчины, безлимит", "erkaklar, cheksiz"),
        p("6m", 2200000, "мужчины, 72 тренировки", "erkaklar, 72 mashgʻulot"), p("6m", 3000000, "мужчины, безлимит", "erkaklar, cheksiz"),
        p("year", 4000000, "мужчины, через день", "erkaklar, kun ora"), p("year", 5000000, "мужчины, безлимит", "erkaklar, cheksiz"),
        p("single", 70000, "мужчины, разовая тренировка", "erkaklar, bir martalik mashgʻulot")]
gs = json.load(open(P)); seen = set()
for g in gs:
    s = g["slug"]
    if s in ("flex-samarkand", "plaza-samarkand", "atlant-club-samarkand"):
        g["prices"], g["priceNote"] = FLEX, FN
        g["hours"] = [h("Mo-Su", "Пн–Вс", "Du–Ya", "09:00", "02:00" if s.startswith("atlant") else "23:00")]
        if not g.get("instagram"): g["instagram"] = FX
        seen.add(s)
    if s == "life-fitness-samarkand":
        g["prices"] = LIFE
        g["priceNote"] = L("Цены для мужчин из прайса в Instagram зала, опубликован в марте 2026 года. Цены для женщин уточняйте у клуба.",
                           "Erkaklar uchun narxlar zalning Instagramidagi 2026-yil mart oyidagi narxnomadan. Ayollar uchun narxlarni klubdan aniqlang.")
        g["hours"] = [h("Mo-Sa", "Пн–Сб", "Du–Sha", "06:00", "02:00"), h("Su", "Вс", "Ya", "12:00", "24:00")]
        g.pop("h24", None)  # на Яндекс Картах было «круглосуточно», в прайсе клуба — нет
        g["address"] = L("Самарканд, ул. М. Кашгари, 58", "Samarqand, M. Qoshgʻariy koʻchasi, 58")
        seen.add(s)
assert len(seen) == 4, seen
json.dump(gs, open(P, "w"), ensure_ascii=False, indent=1)

F = "src/pages/[lang]/zal/[slug].astro"; t = open(F).read()
if "night(" not in t:
    for a, b in [
        ("const inRange = (code: string) =>", "const inRange = (code: string, dow: number) =>"),
        ("const today = H.find(([c]) => inRange(c));",
         "const today = H.find(([c]) => inRange(c, dow));\n      // зал закрывается после полуночи: 09:00–02:00\n      const night = (x?: string[]) => !!x && x[2] < x[1];\n      const prev = H.find(([c]) => inRange(c, (dow + 6) % 7));"),
        ("      if (!today) {", "      if (prev && night(prev) && hm < prev[2]) { el.textContent = ru ? `Открыто до ${prev[2]}` : `${prev[2]} gacha ochiq`; el.classList.add('open'); }\n      else if (!today) {"),
        ("else if (hm >= today[1] && hm < today[2])", "else if (hm >= today[1] && (hm < today[2] || night(today)))"),
    ]:
        assert t.count(a) == 1, a; t = t.replace(a, b)
    open(F, "w").write(t)
print("ok", sorted(seen))
