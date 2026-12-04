#!/usr/bin/env python3
"""Импорт спортивных мест Узбекистана из OpenStreetMap (Overpass API).

Данные: © участники OpenStreetMap, лицензия ODbL 1.0 (https://www.openstreetmap.org/copyright).
Запуск (раз в месяц):  python3 tools/import_osm_sport.py
Опции:  --cache DIR   хранить сырые ответы Overpass (повторный запуск без сети)
        --date YYYY-MM-DD  дата в имени файла (по умолчанию сегодня)
Без внешних библиотек.
"""
import argparse
import datetime as dt
import json
import math
import os
import random
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.normpath(os.path.join(HERE, "..", "import"))
ENDPOINTS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
]
UA = "FormadaSite/1.0 (data import)"
AREA = 'area["ISO3166-1"="UZ"][admin_level=2]->.a;'

# Запросы разбиты на части, чтобы не упираться в лимиты.
QUERIES = {
    "fitness_sports_centre": 'nwr[leisure~"^(fitness_centre|sports_centre|sports_hall)$"](area.a);',
    "pool": 'nwr[leisure=swimming_pool][name][access!=private](area.a);',
    "stadium_ice_horse_golf": 'nwr[leisure~"^(stadium|ice_rink|horse_riding|golf_course)$"](area.a);',
    "pitch_track": 'nwr[leisure~"^(pitch|track)$"][name](area.a);',
    "sport_tag": 'nwr[sport][~"^(amenity|leisure|club)$"~"."](area.a);',
    "club_dojo": 'nwr[club=sport](area.a); nwr[amenity=dojo](area.a);',
    "shop": 'nwr[shop=sports](area.a);',
}

CITIES = [
    # slug, ru, uz, lat, lon
    ("tashkent", "Ташкент", "Toshkent", 41.3111, 69.2797),
    ("samarkand", "Самарканд", "Samarqand", 39.6542, 66.9597),
    ("bukhara", "Бухара", "Buxoro", 39.7747, 64.4286),
    ("namangan", "Наманган", "Namangan", 40.9983, 71.6726),
    ("andijan", "Андижан", "Andijon", 40.7821, 72.3442),
    ("fergana", "Фергана", "Farg'ona", 40.3864, 71.7864),
    ("nukus", "Нукус", "Nukus", 42.4600, 59.6100),
    ("karshi", "Карши", "Qarshi", 38.8606, 65.7891),
    ("termez", "Термез", "Termiz", 37.2242, 67.2783),
    ("jizzakh", "Джизак", "Jizzax", 40.1158, 67.8422),
    ("navoi", "Навои", "Navoiy", 40.0844, 65.3792),
    ("urgench", "Ургенч", "Urganch", 41.5500, 60.6333),
    ("gulistan", "Гулистан", "Guliston", 40.4897, 68.7842),
    ("nurafshon", "Нурафшан", "Nurafshon", 41.0420, 69.3580),
    ("kokand", "Коканд", "Qo'qon", 40.5286, 70.9425),
    ("margilan", "Маргилан", "Marg'ilon", 40.4711, 71.7247),
    ("chirchiq", "Чирчик", "Chirchiq", 41.4689, 69.5822),
    ("angren", "Ангрен", "Angren", 41.0167, 70.1436),
    ("almalyk", "Алмалык", "Olmaliq", 40.8447, 69.5983),
]
CITY_RADIUS_KM = 35

CATEGORIES = {
    "gym": "Фитнес и тренажёрные залы",
    "pool": "Бассейны",
    "martial": "Единоборства",
    "tennis": "Теннис, падел, настольный теннис",
    "football": "Футбол",
    "stadium": "Стадионы",
    "yoga": "Йога",
    "dance": "Танцы",
    "chess": "Шахматы",
    "ice": "Катки",
    "horse": "Конный спорт",
    "kids": "Детские спортшколы",
    "shop": "Спорттовары",
    "other_sport": "Другой спорт",
}

SPORT_MAP = {
    "fitness": "gym", "bodybuilding": "gym", "crossfit": "gym", "weightlifting": "gym",
    "powerlifting": "gym", "aerobics": "gym", "gymnastics": "other_sport", "pilates": "yoga",
    "swimming": "pool", "diving": "pool", "water_polo": "pool",
    "boxing": "martial", "judo": "martial", "karate": "martial", "taekwondo": "martial",
    "wrestling": "martial", "mma": "martial", "martial_arts": "martial", "kickboxing": "martial",
    "sambo": "martial", "aikido": "martial", "jiu-jitsu": "martial", "jiu_jitsu": "martial",
    "kurash": "martial", "muay_thai": "martial", "kung_fu": "martial", "wushu": "martial",
    "fencing": "martial",
    "tennis": "tennis", "padel": "tennis", "table_tennis": "tennis", "badminton": "tennis",
    "squash": "tennis",
    "soccer": "football", "football": "football", "futsal": "football",
    "yoga": "yoga", "dance": "dance", "chess": "chess",
    "ice_skating": "ice", "ice_hockey": "ice", "figure_skating": "ice",
    "equestrian": "horse", "horse_racing": "horse",
}

NAME_RULES = [  # (категория, regex по имени, нижний регистр)
    ("kids", r"дюсш|сдюшор|детск|bolalar|sport maktab|o'smirlar|ўсмирлар|болалар"),
    ("shop", r"спорттовар|sport ?shop|sportmaster|спортмастер|decathlon|adidas|nike|puma|reebok"),
    ("pool", r"бассейн|basseyn|hovuz|ҳовуз|swimming|aqua|аква"),
    ("martial", r"бокс|boks|box(ing)?\b|дзюдо|judo|карате|karate|таэквон|taekwon|борьб|kurash|кураш|mma|мма|кикбокс|kickbox|самбо|sambo|единоборст|fight|файт|jiu|джиу|ушу|wushu"),
    ("tennis", r"теннис|tennis|tenis|падел|padel|бадминтон|badminton|squash|сквош"),
    ("football", r"футбол|futbol|football|soccer|мини-футбол|futsal|футзал"),
    ("yoga", r"йога|yoga|пилатес|pilates|stretch|стретч"),
    ("dance", r"танц|dance|raqs|рақс|хореограф|балет|ballet"),
    ("chess", r"шахмат|chess|shaxmat"),
    ("ice", r"каток|ice|муз ?майдон|хоккей|hockey"),
    ("horse", r"конн|ипподром|horse|ot sporti|equestr"),
    ("gym", r"фитнес|fitness|gym|джим|тренаж|crossfit|кроссфит|bodybuilding|бодибилд|sport ?zal|спортзал|power|атлет"),
    ("stadium", r"стадион|stadion|stadium|арена|arena"),
]

JUNK_NAMES = {"без названия", "nomsiz", "noname", "no name", "unnamed", "спортзал", "стадион",
              "футбольное поле", "поле", "pitch", "stadium", "gym", "бассейн", "sport"}

TRANSLIT = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "yo", "ж": "zh", "з": "z",
    "и": "i", "й": "y", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r",
    "с": "s", "т": "t", "у": "u", "ф": "f", "х": "kh", "ц": "ts", "ч": "ch", "ш": "sh",
    "щ": "sch", "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya",
    "ў": "o", "қ": "q", "ғ": "g", "ҳ": "h", "ә": "a", "ө": "o", "ү": "u", "ң": "n",
}


def log(*a):
    print(*a, file=sys.stderr, flush=True)


def overpass(body, name, cache_dir=None):
    if cache_dir:
        path = os.path.join(cache_dir, name + ".json")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                return json.load(f)
    q = "[out:json][timeout:240];" + AREA + "(" + body + ");out center tags;"
    data = urllib.parse.urlencode({"data": q}).encode()
    last = None
    for attempt in range(6):
        url = ENDPOINTS[attempt % len(ENDPOINTS)]
        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=300) as r:
                res = json.loads(r.read().decode("utf-8"))
            if cache_dir:
                os.makedirs(cache_dir, exist_ok=True)
                with open(os.path.join(cache_dir, name + ".json"), "w", encoding="utf-8") as f:
                    json.dump(res, f)
            return res
        except Exception as e:  # 429/504/сеть — пауза и другой сервер
            last = e
            wait = 15 * (attempt + 1)
            log(f"  {name}: ошибка {url} — {e}; пауза {wait} с")
            time.sleep(wait)
    raise RuntimeError(f"Overpass не ответил для {name}: {last}")


def haversine(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def nearest_city(lat, lon):
    best, bd = "other", 1e9
    for slug, _ru, _uz, clat, clon in CITIES:
        d = haversine(lat, lon, clat, clon)
        if d < bd:
            best, bd = slug, d
    return best if bd <= CITY_RADIUS_KM else "other"


def slugify(text):
    t = text.lower()
    t = "".join(TRANSLIT.get(ch, ch) for ch in t)
    t = t.replace("o'", "o").replace("g'", "g").replace("ʻ", "").replace("’", "").replace("'", "")
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return re.sub(r"-{2,}", "-", t)[:60].strip("-") or "place"


def norm_name(s):
    return re.sub(r"[^\w]+", " ", s.lower()).strip()


def pick_name(tags):
    base = (tags.get("name") or tags.get("name:ru") or tags.get("name:uz")
            or tags.get("name:en") or "").strip()
    ru = (tags.get("name:ru") or base).strip()
    uz = (tags.get("name:uz") or tags.get("name:uz-Latn") or base).strip()
    return base, ru, uz


def is_junk(name, tags):
    n = name.strip().lower()
    if not n or len(n) < 2:
        return True
    if re.fullmatch(r"[\d\W_]+", n):  # одни цифры/знаки
        return True
    if n in JUNK_NAMES:
        return True
    if tags.get("access") in ("private", "no"):
        return True
    return False


def sports_list(tags):
    raw = tags.get("sport", "")
    return [s.strip() for s in raw.split(";") if s.strip()]


def categorize(tags, names_text, sports):
    n = names_text.lower()
    # детские спортшколы — по имени, приоритетно
    if re.search(NAME_RULES[0][1], n):
        return "kids"
    if tags.get("shop") == "sports":
        return "shop"
    leis = tags.get("leisure", "")
    if leis == "stadium":
        return "stadium"
    if leis == "ice_rink" and not any(x.startswith("roller") for x in sports):
        return "ice"
    if leis == "horse_riding":
        return "horse"
    if leis == "swimming_pool" or leis == "water_park":
        return "pool"
    if tags.get("amenity") == "dojo":
        return "martial"
    for s in sports:
        s = s.lower()
        if s in SPORT_MAP:
            return SPORT_MAP[s]
        for cat, rx in NAME_RULES[2:]:  # нестандартные значения sport=, например «фитнес», «боевые_искусства_mma»
            if re.search(rx, s.replace("_", " ")):
                return cat
    for cat, rx in NAME_RULES[1:]:
        if re.search(rx, n):
            return cat
    if leis == "fitness_centre":
        return "gym"
    if leis == "golf_course":
        return "other_sport"
    return "other_sport"


def build_address(tags):
    street = tags.get("addr:street", "").strip()
    house = tags.get("addr:housenumber", "").strip()
    if street and house:
        return f"{street}, {house}"
    return street or tags.get("addr:full", "").strip() or None


def contact(tags, *keys):
    for k in keys:
        v = tags.get(k)
        if v:
            return v.strip()
    return None


def convert(el):
    tags = el.get("tags", {})
    if "lat" in el:
        lat, lon = el["lat"], el["lon"]
    elif "center" in el:
        lat, lon = el["center"]["lat"], el["center"]["lon"]
    else:
        return None
    base, ru, uz = pick_name(tags)
    if not base or is_junk(base, tags):
        return None
    if tags.get("leisure") == "swimming_pool" and tags.get("access") == "private":
        return None
    sports = sports_list(tags)
    names_text = " ".join({base, ru, uz, tags.get("name:en", ""), tags.get("operator", "")})
    cat = categorize(tags, names_text, sports)
    city = nearest_city(lat, lon)
    return {
        "slug": None,
        "osm_type": el["type"],
        "osm_id": el["id"],
        "name": {"ru": ru, "uz": uz},
        "category": cat,
        "city": city,
        "lat": round(lat, 6),
        "lon": round(lon, 6),
        "address": build_address(tags),
        "phone": contact(tags, "phone", "contact:phone", "contact:mobile", "mobile"),
        "website": contact(tags, "website", "contact:website", "url"),
        "instagram": contact(tags, "contact:instagram", "instagram"),
        "telegram": contact(tags, "contact:telegram", "telegram"),
        "opening_hours": tags.get("opening_hours"),
        "sports": sports,
        "source": "OpenStreetMap",
        "_ntags": len(tags),
        "_key": norm_name(base),
    }


def dedupe(items):
    # одинаковое имя в радиусе 150 м — оставить объект с большим числом тегов
    items.sort(key=lambda x: -x["_ntags"])
    kept, by_name = [], {}
    for it in items:
        dup = False
        for k in by_name.get(it["_key"], []):
            if haversine(it["lat"], it["lon"], k["lat"], k["lon"]) <= 0.15:
                dup = True
                break
        if not dup:
            kept.append(it)
            by_name.setdefault(it["_key"], []).append(it)
    return kept, len(items) - len(kept)


def assign_slugs(items):
    used = set()
    items.sort(key=lambda x: (x["city"], x["name"]["ru"].lower(), x["osm_id"]))
    for it in items:
        base = slugify(it["name"]["uz"] if re.search(r"[a-z]", it["name"]["uz"].lower()) else it["name"]["ru"])
        s = f"{base}-{it['city']}"
        if s in used:
            s = f"{s}-{it['osm_type'][0]}{it['osm_id'] % 100000}"
            while s in used:
                s += "x"
        used.add(s)
        it["slug"] = s


def write_summary(path, items, stats, date):
    city_names = {c[0]: c[1] for c in CITIES}
    city_names["other"] = "Другие места"
    by_city = Counter(i["city"] for i in items)
    by_cat = Counter(i["category"] for i in items)
    L = [f"# Спортивные места Узбекистана из OpenStreetMap — {date}", "",
         "Источник: © участники OpenStreetMap, лицензия ODbL 1.0 (https://www.openstreetmap.org/copyright). "
         "На сайте нужна подпись «Данные: © OpenStreetMap contributors».", "",
         f"**Всего объектов: {len(items)}**", "",
         f"Сырых элементов из Overpass: {stats['raw']} (уникальных {stats['unique']}), "
         f"отброшено без имени/мусор/private: {stats['dropped']}, дублей удалено: {stats['dups']}.", "",
         "## По городам", "", "| Город | slug | Объектов |", "|---|---|---|"]
    for slug, n in by_city.most_common():
        L.append(f"| {city_names.get(slug, slug)} | {slug} | {n} |")
    L += ["", "## По категориям", "", "| Категория | Описание | Объектов |", "|---|---|---|"]
    for cat, n in by_cat.most_common():
        L.append(f"| {cat} | {CATEGORIES.get(cat, '')} | {n} |")
    filled = lambda f: sum(1 for i in items if i.get(f))
    L += ["", "## Заполненность полей", "", "| Поле | Объектов |", "|---|---|"]
    for f in ["address", "phone", "website", "instagram", "telegram", "opening_hours", "sports"]:
        L.append(f"| {f} | {filled(f)} |")
    rnd = random.Random(42)
    sample = rnd.sample(items, min(15, len(items)))
    L += ["", "## 15 случайных примеров", "", "| Название (ru) | Категория | Город | Адрес | OSM |", "|---|---|---|---|---|"]
    for i in sample:
        L.append(f"| {i['name']['ru'].replace('|', '/')} | {i['category']} | {i['city']} | "
                 f"{(i['address'] or '—').replace('|', '/')} | {i['osm_type']}/{i['osm_id']} |")
    L += ["", "## Города (справочник)", "", "| slug | ru | uz |", "|---|---|---|"]
    for slug, ru, uz, *_ in CITIES:
        L.append(f"| {slug} | {ru} | {uz} |")
    L += ["", "Обновить: `python3 tools/import_osm_sport.py` (раз в месяц).", ""]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=None)
    ap.add_argument("--date", default=dt.date.today().isoformat())
    args = ap.parse_args()

    elements = {}
    raw = 0
    for i, (name, body) in enumerate(QUERIES.items()):
        if i and not args.cache:
            time.sleep(5)
        log(f"Запрос {name}…")
        res = overpass(body, name, args.cache)
        els = res.get("elements", [])
        raw += len(els)
        log(f"  получено {len(els)}")
        for el in els:
            elements[(el["type"], el["id"])] = el

    items = [c for c in (convert(e) for e in elements.values()) if c]
    dropped = len(elements) - len(items)
    items, dups = dedupe(items)
    assign_slugs(items)
    for it in items:
        it.pop("_ntags", None)
        it.pop("_key", None)

    os.makedirs(OUT_DIR, exist_ok=True)
    out_json = os.path.join(OUT_DIR, f"osm-sport-uz-{args.date}.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=1)
    with open(out_json, encoding="utf-8") as f:
        json.load(f)  # проверка валидности
    write_summary(os.path.join(OUT_DIR, "osm-sport-uz-summary.md"), items,
                  {"raw": raw, "unique": len(elements), "dropped": dropped, "dups": dups}, args.date)
    log(f"Готово: {len(items)} объектов -> {out_json}")


if __name__ == "__main__":
    main()
