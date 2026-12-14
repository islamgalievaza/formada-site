#!/usr/bin/env python3
"""14.12.2026: часы работы, сайт, телефон из выгрузки Google Карт (Apify compass/crawler-google-places)
→ наложение src/data/gyms-extra.json (gyms.json не трогаем: его правят другие сессии).
python3 tools/enrich_gmaps.py <gmaps1.json> [gmaps2.json ...]"""
import json, sys, math, re, difflib
DAYS = ['понедельник', 'вторник', 'среда', 'четверг', 'пятница', 'суббота', 'воскресенье']
EN = ['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su']; RU = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']; UZ = ['Du', 'Se', 'Ch', 'Pa', 'Ju', 'Sh', 'Ya']
def dist(a, b):
    r = math.pi / 180; x = math.sin((b[0]-a[0])*r/2)**2 + math.cos(a[0]*r)*math.cos(b[0]*r)*math.sin((b[1]-a[1])*r/2)**2
    return 2*6371000*math.asin(math.sqrt(x))
norm = lambda s: re.sub(r'[^a-zа-яё0-9]+', '', (s or '').lower().replace('ё', 'е'))
def sim(a, b):
    a, b = norm(a), norm(b)
    if not a or not b: return 0
    if a in b or b in a: return 1
    return difflib.SequenceMatcher(None, a, b).ratio()
def hours(oh):
    per = []
    for i, d in enumerate(DAYS):
        h = next((x['hours'] for x in oh if x.get('day', '').lower() == d), None)
        if not h or 'закрыт' in h.lower(): per.append(None); continue
        if 'круглосуточно' in h.lower(): per.append(('00:00', '24:00')); continue
        t = re.findall(r'(\d{1,2}:\d{2})', h)
        if len(t) < 2: per.append(None); continue
        o, c = t[0].zfill(5), t[-1].zfill(5)
        if c == '00:00': c = '24:00'
        per.append((o, c))
    out, i = [], 0
    while i < 7:
        if per[i] is None: i += 1; continue
        j = i
        while j + 1 < 7 and per[j+1] == per[i]: j += 1
        code = EN[i] if i == j else f'{EN[i]}-{EN[j]}'
        out.append({'code': code, 'days': {'ru': RU[i] if i == j else f'{RU[i]}–{RU[j]}', 'uz': UZ[i] if i == j else f'{UZ[i]}–{UZ[j]}'}, 'open': per[i][0], 'close': per[i][1]})
        i = j + 1
    return out
def main():
    G = json.load(open('src/data/gyms.json'))
    X_P = 'src/data/gyms-extra.json'
    try: X = json.load(open(X_P))
    except FileNotFoundError: X = {}
    P = [p for f in sys.argv[1:] for p in json.load(open(f)) if p.get('location')]
    n = {'match': 0, 'hours': 0, 'site': 0, 'closed': 0}
    for g in G:
        if not g.get('geo'): continue
        a = (g['geo']['lat'], g['geo']['lon'])
        best = None
        for p in P:
            d = dist(a, (p['location']['lat'], p['location']['lng']))
            if d > 250: continue
            s = max(sim(g['name']['ru'], p['title']), sim(g['brand'], p['title']))
            score = s - d / 1000
            if (s >= 0.6 or (d < 40 and s >= 0.35)) and (not best or score > best[0]): best = (score, p, d)
        if not best: continue
        p = best[1]; e = X.setdefault(g['slug'], {}); n['match'] += 1
        e['gmaps'] = {'url': p.get('url'), 'title': p['title'], 'dist': round(best[2]), 'checked': '2026-12-14'}
        if p.get('totalScore'): e['gmaps']['rating'] = p['totalScore']; e['gmaps']['reviews'] = p.get('reviewsCount')
        if p.get('openingHours') and not g.get('hours'):
            h = hours(p['openingHours'])
            if h: e['hours'] = h; n['hours'] += 1
        if p.get('website') and not g.get('website') and 'instagram.com' not in p['website']: e['website'] = p['website']; n['site'] += 1
        if p.get('phone') and not g.get('phone'): e['phone'] = p['phone']
        if p.get('permanentlyClosed'): e['closed'] = True; n['closed'] += 1
    json.dump(X, open(X_P, 'w'), ensure_ascii=False, indent=1)
    print(n, '| всего в наложении', len(X))

if __name__ == '__main__': main()
