#!/usr/bin/env python3
"""14.12.2026: новые спортивные места из Google Карт (Apify compass/crawler-google-places),
которых нет в gyms.json → отдельный файл src/data/gyms-gmaps.json (gyms.json правят другие сессии).
Берём только действующие места с ≥3 отзывами, дальше 80 м от любого места из базы.
python3 tools/import_gmaps_new.py <gmaps1.json> [gmaps2.json ...]"""
import json, sys, math, re, os
sys.path.insert(0, os.path.dirname(__file__))
from enrich_gmaps import hours, dist, sim  # noqa: E402

G = [g for g in json.load(open('src/data/gyms.json')) if g.get('geo')]
OUT = 'src/data/gyms-gmaps.json'
P = {}
for f in sys.argv[1:]:
    for p in json.load(open(f)):
        if p.get('location') and p.get('url'): P[p['url']] = p

# Города вне базы: центр → (city, district)
NEW_CITIES = {
    'nukus': (42.46, 59.61), 'urgench': (41.55, 60.63), 'khiva': (41.38, 60.36), 'karshi': (38.86, 65.79),
    'shahrisabz': (39.06, 66.83), 'termez': (37.22, 67.28), 'denau': (38.27, 67.90), 'jizzakh': (40.12, 67.84),
    'gulistan': (40.49, 68.78), 'kokand': (40.53, 70.94), 'margilan': (40.47, 71.72),
}
REGION = {'angren': (41.02, 70.14), 'bekabad': (40.22, 69.27), 'yangiyul': (41.11, 69.05)}
DISTRICT = {'nukus': 'nukus-sh', 'urgench': 'urganch-sh', 'khiva': 'xiva-sh', 'karshi': 'qarshi-sh', 'shahrisabz': 'shahrisabz-sh',
            'termez': 'termiz-sh', 'denau': 'denov-sh', 'jizzakh': 'jizzax-sh', 'gulistan': 'guliston-sh', 'kokand': 'qoqon-sh', 'margilan': 'margilon-sh'}

def place_city(p):
    a = (p['location']['lat'], p['location']['lng'])
    for c, ctr in NEW_CITIES.items():
        if dist(a, ctr) < 12000: return c, DISTRICT[c]
    for c, ctr in REGION.items():
        if dist(a, ctr) < 12000: return 'tashkent-region', 'toshkent-vil'
    g = min(G, key=lambda g: dist(a, (g['geo']['lat'], g['geo']['lon'])))
    if dist(a, (g['geo']['lat'], g['geo']['lon'])) < 15000: return g.get('city', 'tashkent'), g['district']
    return None, None

def types_of(p):
    c = (p.get('categoryName') or '').lower(); t = (p.get('title') or '').lower()
    if 'йог' in c: return ['yoga']
    if 'бассейн' in c or 'аквапарк' in c: return ['pool']
    if 'бокс' in c: return ['boxing']
    if any(k in c for k in ('боев', 'джиу', 'самооборон', 'карате', 'дзюдо', 'борьб')): return ['martial']
    if 'танц' in c: return ['dance']
    if 'теннис' in c: return ['tennis']
    if any(k in c for k in ('спортивный зал', 'фитнес', 'физической подготовки', 'тренаж')) or re.search(r'gym|fit|фитнес|зал', t): return ['gym']
    if any(k in c for k in ('спорт',)): return ['other']
    return None

TR = dict(zip('абвгдеёжзийклмнопрстуфхцчшщъыьэюяқғўҳ', ['a','b','v','g','d','e','e','zh','z','i','y','k','l','m','n','o','p','r','s','t','u','f','h','ts','ch','sh','sch','','y','','e','yu','ya','q','g','o','h']))
def slugify(s):
    s = ''.join(TR.get(ch, ch) for ch in s.lower())
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', s)).strip('-')[:48] or 'zal'

def clean_addr(a):
    a = re.sub(r',?\s*(Узбекистан|Uzbekistan|Oʻzbekiston)\s*$', '', a or '')
    a = re.sub(r',?\s*\d{6}\b', '', a)
    a = re.sub(r'^[23456789CFGHJMPQRVWX]{4,8}\+[23456789CFGHJMPQRVWX]{2,3},?\s*', '', a)
    return a.strip(' ,') or None

used = {g['slug'] for g in json.load(open('src/data/gyms.json'))}
out, skipped = [], {'closed': 0, 'few_reviews': 0, 'in_base': 0, 'no_city': 0, 'not_sport': 0}
for p in P.values():
    if p.get('permanentlyClosed'): skipped['closed'] += 1; continue
    if 'reviewsCount' in p and (p.get('reviewsCount') or 0) < 3: skipped['few_reviews'] += 1; continue
    a = (p['location']['lat'], p['location']['lng'])
    if any(dist(a, (g['geo']['lat'], g['geo']['lon'])) < 80 or (dist(a, (g['geo']['lat'], g['geo']['lon'])) < 600 and max(sim(p['title'], g['name']['ru']), sim(p['title'], g['brand'])) >= 0.7) for g in G): skipped['in_base'] += 1; continue
    if any(dist(a, (o['geo']['lat'], o['geo']['lon'])) < 30 and o['brand'] == p['title'] for o in out): continue
    ty = types_of(p)
    if not ty: skipped['not_sport'] += 1; continue
    city, district = place_city(p)
    if not city: skipped['no_city'] += 1; continue
    base = slugify(p['title']); slug = base; i = 2
    while slug in used: slug = f'{base}-{i}'; i += 1
    used.add(slug)
    addr = clean_addr(p.get('address'))
    h = hours(p.get('openingHours') or [])
    t = p['title']
    g = {'slug': slug, 'brand': t, 'name': {'ru': t, 'uz': t}, 'district': district, 'types': ty,
         'address': {'ru': addr or '', 'uz': addr or ''}, 'hours': h, 'phone': p.get('phone'),
         'bookingUrl': p['website'] if p.get('website') and 'instagram.com' not in p['website'] else None,
         'instagram': p['website'] if p.get('website') and 'instagram.com' in p['website'] else None,
         'prices': [], 'source': {'url': p['url'], 'checked': '2026-12-14'}, 'confidence': 'medium',
         'geo': {'lat': a[0], 'lon': a[1], 'exact': True},
         'gmaps': {'url': p['url'], 'title': t, 'rating': p.get('totalScore'), 'reviews': p.get('reviewsCount'), 'checked': '2026-12-14'}}
    if city != 'tashkent': g['city'] = city
    if re.search(r'women|lady|ladies|ayol|жен|леди|girl', t.lower()): g['women'] = True
    if h and all(x['open'] == '00:00' and x['close'] == '24:00' for x in h) and h[0]['code'] == 'Mo-Su': g['h24'] = True
    if p.get('temporarilyClosed'): g['tempClosed'] = True
    out.append(g)
json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=1)
from collections import Counter
print('новых мест:', len(out), skipped)
print(Counter(g.get('city', 'tashkent') for g in out))
print(Counter(g['types'][0] for g in out))
print('с часами:', sum(1 for g in out if g['hours']))
