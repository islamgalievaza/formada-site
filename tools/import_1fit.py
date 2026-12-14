#!/usr/bin/env python3
"""14.12.2026: слить выгрузку 1fit (факты: название, адрес, координаты, телефон, Instagram, виды, удобства)
в src/data/gyms.json. Описания, фото и рейтинги 1fit не берём. Цен у 1fit нет.
python3 tools/import_1fit.py <1fit_import.json> <1fit_import_dupes.json>"""
import json, sys, math, re
G_P = 'src/data/gyms.json'
G = json.load(open(G_P)); D = json.load(open('src/data/districts.json'))
new = json.load(open(sys.argv[1])); dupes = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else []
TASH = {d['slug'] for d in D if not d.get('city')}
CITY_D = {'samarkand': 'samarqand-sh', 'bukhara': 'buxoro-sh', 'andijan': 'andijon-sh', 'namangan': 'namangan-sh',
          'navoi': 'navoiy-sh', 'fergana': 'fargona-sh', 'tashkent-region': 'toshkent-vil'}
TYPES = {'gym', 'group', 'pool', 'yoga', 'pilates', 'boxing', 'crossfit', 'martial', 'dance', 'stretching', 'tennis', 'padel', 'horse', 'ice', 'outdoor', 'kids', 'spa', 'other'}
def dist(a, b):
    r = math.pi / 180; x = math.sin((b['lat'] - a['lat']) * r / 2) ** 2 + math.cos(a['lat'] * r) * math.cos(b['lat'] * r) * math.sin((b['lon'] - a['lon']) * r / 2) ** 2
    return 2 * 6371000 * math.asin(math.sqrt(x))
anchors = [g for g in G if g.get('geo') and g['district'] in TASH]
def nearest_district(geo):
    return min(anchors, key=lambda g: dist(g['geo'], geo))['district'] if geo else 'yunusobod'
bys = {g['slug']: g for g in G}
# 1) дубли: дополнить наши записи
for d in dupes:
    g = bys.get(d.get('slug_ours'))
    if not g: continue
    a = d.get('add') or {}
    if a.get('metro_near'): g['metro_near'] = True
    if a.get('amenities'): g['amenities'] = sorted(set(g.get('amenities', [])) | set(a['amenities']))
    if a.get('women') is True: g['women'] = True
    if a.get('h24') is True: g['h24'] = True
    if a.get('types'): g['types'] = sorted(set(g['types']) | (set(a['types']) & TYPES), key=lambda x: (x != 'gym', x))
    if a.get('instagram') and not g.get('instagram'): g['instagram'] = a['instagram']
    if a.get('phone') and not g.get('phone'): g['phone'] = a['phone']
# 2) новые
added, skipped = 0, []
for r in new:
    if not r.get('geo') or not r.get('name'):
        skipped.append((r.get('slug'), 'нет координат/названия')); continue
    c = r.get('city') or 'tashkent'
    if c not in ('tashkent', *CITY_D):
        c = 'tashkent-region'  # мелкие города и районы области
    r['types'] = [x for x in (r.get('types') or ['other']) if x in TYPES] or ['other']
    if c == 'tashkent':
        r.pop('city', None)
        if r.get('district') not in TASH: r['district'] = nearest_district(r['geo'])
    else:
        r['city'] = c; r['district'] = CITY_D[c]
    s = re.sub(r'[^a-z0-9-]+', '-', (r.get('slug') or '').lower()).strip('-') or 'zal'
    base, i = s, 2
    while s in bys: s = f'{base}-{i}'; i += 1
    r['slug'] = s
    for k in ('women', 'h24', 'metro_near'):
        if not r.get(k): r.pop(k, None)
    if not r.get('amenities'): r.pop('amenities', None)
    r.setdefault('hours', []); r.setdefault('prices', []); r.setdefault('bookingUrl', None)
    r['confidence'] = 'medium'
    G.append(r); bys[s] = r; added += 1
json.dump(G, open(G_P, 'w'), ensure_ascii=False, indent=1)
print('добавлено', added, '| дополнено дублей', len(dupes), '| пропущено', len(skipped), '| всего', len(G))
for s in skipped[:20]: print('  -', s)
