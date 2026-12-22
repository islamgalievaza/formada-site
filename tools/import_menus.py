"""Полные меню сетей с их официальных сайтов → src/data/cafe-menus.json (цены, вес, калорийность сети).
Запуск: python3 -I tools/import_menus.py            — скачать и записать
        python3 -I tools/import_menus.py --from DIR — взять уже скачанные <slug>.html
Правила: берём только то, что сеть сама публикует. Калорийность приводим к ПОРЦИИ:
Feed Up и Bellissimo пишут на 100 г (у мини и большого лаваша цифра одна), Oqtepa — на порцию.
Не сходятся БЖУ и ккал или вес явно служебный — калорийность не пишем. Сеть не ответила или
позиций стало меньше половины прежнего — оставляем старые данные этой сети.
"""
import datetime, html, json, pathlib, re, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "src/data/cafe-menus.json"
SITES = {"oqtepa-lavash": "https://oqtepalavash.uz/", "les-ailes": "https://lesailes.uz/tashkent", "max-way": "https://maxway.uz/",
         "feed-up": "https://feedup.uz/uz", "chopar-pizza": "https://choparpizza.uz/tashkent", "bellissimo": "https://bellissimo.uz/"}
DEC = json.JSONDecoder()

def fetch(u):
    r = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; FormadaBot/1.0; +https://formada.uz)"})
    return urllib.request.urlopen(r, timeout=60).read().decode("utf-8", "ignore")

def clean(s):
    s = html.unescape(s or "")
    s = re.sub(r"[\U0001F000-\U0001FFFF\u2600-\u27BF\uFE0F\u200d]", "", s)
    if s.count("\"") % 2: s = s.replace("\"", "")
    s = re.sub(r"\s+", " ", s).strip(" .·-")
    # КАПС → обычный регистр (короткие BBQ, XL не трогаем)
    s = re.sub(r"[^\W\d_][^\W\d_'’‘]{3,}", lambda m: m.group(0).lower() if m.group(0).isupper() else m.group(0), s)
    return s[:1].upper() + s[1:]

def rsc(t):
    out = []
    for m in re.finditer(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)', t):
        try: out.append(json.loads(m.group(1)))
        except ValueError: pass
    return "".join(out) or t

def objs(t, key):
    i, res = 0, []
    while (k := t.find(key, i)) >= 0:
        j, best = k, None
        for _ in range(60):
            j = t.rfind("{", 0, j)
            if j < i: break
            try:
                o, e = DEC.raw_decode(t, j)
                if e > k: best = (o, e)
            except ValueError: pass
        if best: res.append(best[0]); i = best[1]
        else: i = k + len(key)
    return res

def name(d):
    for k in ("title", "name", "name_ru", "nameRu"):
        v = d.get(k)
        if isinstance(v, dict): v = v.get("ru") or v.get("uz")
        if isinstance(v, str) and v.strip(): return clean(v)

def tree(o, path, out, pk):
    if isinstance(o, dict):
        n = name(o)
        if o.get(pk) is not None and n: out.append((path, n, o))
        for v in o.values(): tree(v, path + ([n] if n else []), out, pk)
    elif isinstance(o, list):
        for v in o: tree(v, path, out, pk)

def uzname(d):
    for k in ("title", "name"):
        if isinstance(d.get(k), dict) and d[k].get("uz"): return clean(d[k]["uz"])

def item(n, price, g=None, kcal=None, p=0, f=0, c=0, per100=False, uz=None):
    it = {"n": n, "p": int(price)}
    if uz and uz != n: it["u"] = uz
    if g in (100, 1000) and not kcal: g = None  # вес-заглушка
    if g and 20 <= g <= 1500: it["g"] = round(g)
    if kcal:
        macro = 4 * (p or 0) + 9 * (f or 0) + 4 * (c or 0)
        if macro and abs(macro - kcal) <= 0.15 * kcal:
            if per100:
                if "g" not in it or kcal > 600: return it
                k = it["g"] / 100
            else: k = 1
            it.update(kcal=round(kcal * k), b=round((p or 0) * k), f=round((f or 0) * k), c=round((c or 0) * k))
    return it

def oqtepa(t):
    m = re.search(r'<script[^>]*id="__NUXT_DATA__"[^>]*>(.*?)</script>', t, re.S)
    A = json.loads(m.group(1)); g = lambda i: A[i] if isinstance(i, int) and 0 <= i < len(A) else None
    for o in A:
        if isinstance(o, dict) and "posProductId" in o and "price" in o:
            v = {k: g(o[k]) for k in ("nameRu", "nameUz", "price", "calories", "proteins", "fats", "carbohydrates", "measure") if k in o}
            c = g(o.get("category")); cat = clean(g(c.get("nameRu", c.get("name")))) if isinstance(c, dict) else ""
            if not v.get("price") or re.search(r"акци|1\+1|летн|картофель фри малый", cat, re.I): continue
            yield {"Говядина": "Лаваш", "Курица": "Лаваш", "Горячие напитки": "Напитки", "Холодные напитки": "Напитки"}.get(cat, cat), \
                item(clean(v["nameRu"]), v["price"], v.get("measure"), v.get("calories"), v.get("proteins"), v.get("fats"), v.get("carbohydrates"), uz=clean(v.get("nameUz")))

def maxway(t):
    out, cats = [], {}
    def find(o):  # разделы меню: id + title + products
        if isinstance(o, dict):
            if "parent_id" in o and o.get("slug") not in ("promotion", "new") and o.get("id") and name(o): cats[o["id"]] = name(o)
            for v in o.values(): find(v)
        elif isinstance(o, list):
            for v in o: find(v)
    for o in objs(rsc(t), '"parent_id"'): find(o)
    for o in objs(rsc(t), '"out_price"'): find(o); tree(o, [], out, "out_price")
    for path, n, o in out:
        cat = next((cats[c] for c in o.get("categories") or [] if c in cats), None)
        if cat and o.get("active") and o["out_price"]: yield cat, item(n, o["out_price"], o.get("weight") or None, uz=uzname(o))

FU = [("Комбо", r"combo"), ("Лаваш", r"lavash"), ("Хот-доги", r"dog"), ("Бургеры", r"burger|zinger|apper"), ("Напитки", r"pepsi|mirinda|7up|limonad|choy|coffee|kofe|suv|water|aqua|latte|cappuc|americano|sok|cola|lipton|adrenal|кофе|чай"),
      ("Соусы", r"соус|sous"), ("Десерты", r"ponchik|kruassan|donut|chizkeyk|cheesecake|muzqaymoq"), ("Салаты", r"salat"), ("Закуски", r"fri\b|kartoshka|nag|kub|strips|qanot|wings|klab|sendvich")]
def feedup(t):
    out = []
    for o in objs(rsc(t), '"yandex_eats_price"'): tree(o, [], out, "price")
    for path, n, o in out:
        if path or not o.get("is_active") or not o["price"] or re.match(r"(?i)stakan|halapeno", n): continue
        cat = next((c for c, r in FU if re.search(r, n, re.I)), "Другое"); combo = cat == "Комбо"
        yield cat, item(n, o["price"], o.get("measure"), o.get("calories"), o.get("proteins"), o.get("fats"), o.get("carbohydrates"), per100=not combo)

def bellissimo(t):
    out = []
    uzn = {}  # узбекское название пиццы лежит у родителя размеров
    def names(o):
        if isinstance(o, dict):
            if isinstance(o.get("name"), dict) and name(o) and uzname(o): uzn[name(o)] = uzname(o)
            for v in o.values(): names(v)
        elif isinstance(o, list):
            for v in o: names(v)
    for o in objs(rsc(t), '"portionSize"'): names(o); tree(o, [], out, "price")
    for path, n, o in out:
        cat = path[1] if len(path) > 1 else ""
        if not o["price"] or cat not in ("Пицца", "Закуски", "Напитки", "Десерты", "Соусы", "Салаты"): continue
        if len(path) > 3 or (len(path) == 3 and not re.fullmatch(r"\d\d см", n)): continue
        u = o.get("nutrition") or {}; g = o.get("portionSize") if o.get("measurementUnit") == "GRAM" and o.get("portionSize") not in (1000, 1584, 1327, 10) else None
        # пицца: вес у размеров служебный; синнамончики: 4 и 8 шт противоречат друг другу
        if cat == "Пицца" or "иннамон" in n: g, u = None, {}
        yield cat, item(f"{path[2]}, {n}" if len(path) == 3 else n, o["price"], g, u.get("energy"), u.get("proteins"), u.get("fats"), u.get("carbohydrates"), per100=True, uz=f"{uzn[path[2]]}, {n}" if len(path) == 3 and path[2] in uzn else uzname(o) if len(path) < 3 else None)

PRICE = re.compile(r"(от )?(\d[\d ]*) сум")
def cards(t):
    """Les Ailes и Chopar: карточки «название, состав, цена» в готовом HTML"""
    v = re.sub(r"<(script|style|svg).*?</\1>", "", t, flags=re.S)
    v = re.sub(r"<h2[^>]*>", "\n#H2 ", v); v = html.unescape(re.sub(r"<[^>]+>", "\n", v)).replace("\xa0", " ")
    cat, first = None, None
    for x in (x.strip() for x in v.split("\n")):
        if not x: continue
        if x.startswith("#H2"): cat, first = clean(x[3:]), None; continue
        m = PRICE.fullmatch(x)
        if m:
            if cat and first: yield cat, item(first, m.group(2).replace(" ", ""))
            first = None
        elif x in ("В корзину", "Выбрать", "Подробнее", "New", "Новинка", "Хит"): first = None
        elif first is None: first = clean(x)

PARSE = {"oqtepa-lavash": oqtepa, "les-ailes": cards, "max-way": maxway, "feed-up": feedup, "chopar-pizza": cards, "bellissimo": bellissimo}
DRINK = re.compile(r"[\s,]+(coca[- ]?cola( zero)?|fanta|sprite|pepsi|кола|фанта|спрайт)\s*$", re.I)

def main():
    src = pathlib.Path(sys.argv[sys.argv.index("--from") + 1]) if "--from" in sys.argv else None
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {"menus": {}}
    today = datetime.date.today().isoformat(); menus = dict(old["menus"])
    for slug, url in SITES.items():
        try:
            t = (src / f"{slug}.html").read_text(encoding="utf-8", errors="ignore") if src else fetch(url)
            secs, seen = {}, set()
            for cat, it in PARSE[slug](t):
                it["n"] = DRINK.sub("", it["n"]) if re.search(r"сет|set|комбо|combo", it["n"], re.I) else it["n"]
                key = (it["n"].lower(), it["p"])
                if not cat or not it["n"] or key in seen or it["p"] < 1000: continue
                seen.add(key); secs.setdefault(cat, []).append(it)
            for c, L in secs.items():  # «Пепперони, 20 см / 25 см / 30 см» → одна строка с размерами
                if not re.search("пицц|десерт", c, re.I): continue
                g2 = {}
                for it in L:
                    m = re.fullmatch(r"(.+?),? (\d\d) ?см", it["n"])
                    if m: g2.setdefault(m[1] + "|", {"n": m[1], "p": it["p"], **({"u": re.sub(r",? \d\d см$", "", it["u"])} if "u" in it else {}), "v": []})["v"].append([int(m[2]), it["p"]])
                    else: g2[it["n"]] = it
                secs[c] = [x if len(x.get("v", [])) != 1 else {"n": f"{x['n']}, {x['v'][0][0]} см", "p": x["p"], **({"u": f"{x['u']}, {x['v'][0][0]} sm"} if "u" in x else {})} for x in g2.values()]
            n = sum(map(len, secs.values())); was = sum(len(s["items"]) for s in menus.get(slug, {}).get("sections", []))
            if n < 15 or n < was / 2: print(f"{slug}: только {n} позиций (было {was}) — оставил старые"); continue
            menus[slug] = {"url": url, "checked": today, "sections": [{"cat": c, "items": L} for c, L in secs.items()]}
            print(f"{slug}: {n} позиций, с калорийностью сети {sum('kcal' in i for L in secs.values() for i in L)}, разделы: " + ", ".join(f"{c} {len(L)}" for c, L in secs.items()))
        except Exception as e:
            print(f"{slug}: не вышло ({type(e).__name__}: {e}) — оставил старые")
    # Bellissimo публикует калорийность сама — её блюда на странице сети берём отсюда
    cf = ROOT / "src/data/cafes.json"; cafes = json.loads(cf.read_text(encoding="utf-8"))
    rows = [{"name": i["n"], "grams": i["g"], "kcal": i["kcal"], "protein": i["b"], "fat": i["f"], "carbs": i["c"], "src": "официально", "source_url": SITES["bellissimo"], "note": "калорийность с сайта сети на 100 г, пересчитана на порцию"}
            for s in menus.get("bellissimo", {}).get("sections", []) for i in s["items"] if "kcal" in i]
    if len(rows) >= 7:
        cafes["chains"] = [c for c in cafes["chains"] if c["slug"] != "bellissimo"] + [{"chain": "Bellissimo Pizza", "slug": "bellissimo", "site": "https://bellissimo.uz", "dishes": sorted(rows, key=lambda x: x["kcal"])}]
        uf = ROOT / "src/data/cafes-uz.json"; uz = json.loads(uf.read_text(encoding="utf-8"))
        uz.update({i["n"]: i["u"] for s in menus["bellissimo"]["sections"] for i in s["items"] if "kcal" in i and "u" in i and i["n"] not in uz})
        uf.write_text(json.dumps(uz, ensure_ascii=False, indent=1), encoding="utf-8")
    # официальные цифры в таблице блюд держим равными меню: сеть меняет вес порций
    for c in cafes["chains"]:
        by = {i["n"].lower(): i for s in menus.get(c["slug"], {}).get("sections", []) for i in s["items"] if "kcal" in i and "g" in i}
        for d in c["dishes"]:
            i = by.get(clean(d["name"]).lower())
            if i and d["src"] == "официально" and abs(i["kcal"] - d["kcal"]) > 3:
                print(f"{c['slug']}: {d['name']} {d['grams']} г {d['kcal']} → {i['g']} г {i['kcal']} ккал")
                d.update(grams=i["g"], kcal=i["kcal"], protein=i["b"], fat=i["f"], carbs=i["c"])
        c["dishes"].sort(key=lambda x: x["kcal"])
    cf.write_text(json.dumps(cafes, ensure_ascii=False, indent=1), encoding="utf-8")
    OUT.write_text(json.dumps({"menus": menus}, ensure_ascii=False, indent=1), encoding="utf-8")
main()
