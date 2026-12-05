"""Район Ташкента для каждого места из places.json — обратное геокодирование Nominatim (1 запрос в секунду, кэш в import/). Где Nominatim района не дал — 05.12 доставлен по 3 из 5 ближайших соседей в радиусе 2,5 км (разово).
Запуск: python3 tools/assign_districts.py  → пишет поле district в src/data/places.json."""
import json, time, urllib.request, urllib.parse, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'src/data/places.json'); C = os.path.join(ROOT, 'import/nominatim-districts-cache.json')
places = json.load(open(P)); cache = json.load(open(C)) if os.path.exists(C) else {}
KEYS = {'bektemir':['bektemir'],'chilonzor':['chilonzor','chilanzar','чиланзар'],'mirobod':['mirobod','mirabad','мирабад'],'mirzo-ulugbek':['ulugbek','ulug','улугбек'],
 'olmazor':['olmazor','almazar','алмазар'],'sergeli':['sergeli','сергели'],'shayxontohur':['shayxontohur','shaykhantakhur','shaykhantaur','шайхантахур'],'uchtepa':['uchtepa','uchtepin','учтепа'],
 'yakkasaroy':['yakkasaroy','yakkasaray','яккасарай'],'yangihayot':['yangihayot','янгихаёт','янгихает'],'yashnobod':['yashnobod','yashnabad','яшнабад'],'yunusobod':['yunusobod','yunusabad','юнусабад']}
def pick(addr):
    s = ' '.join(str(v) for v in addr.values()).lower()
    for slug, ks in KEYS.items():
        if any(k in s for k in ks): return slug
    return None
n = 0
for p in places:
    if p.get('city') != 'tashkent': continue
    k = f"{p['lat']:.5f},{p['lon']:.5f}"
    if k not in cache:
        u = 'https://nominatim.openstreetmap.org/reverse?' + urllib.parse.urlencode({'lat': p['lat'], 'lon': p['lon'], 'format': 'json', 'zoom': 14, 'accept-language': 'en'})
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'formada-site/1.0 (district tagging)'}), timeout=20).read())
            cache[k] = r.get('address', {})
        except Exception as e:
            print('err', p['slug'], e); time.sleep(3); continue
        time.sleep(1.1); n += 1
        if n % 25 == 0: json.dump(cache, open(C, 'w'), ensure_ascii=False); print('запросов', n, flush=True)
    p['district'] = pick(cache[k])
json.dump(cache, open(C, 'w'), ensure_ascii=False)
json.dump(places, open(P, 'w'), ensure_ascii=False, indent=1)
t = [p for p in places if p.get('city') == 'tashkent']
from collections import Counter
print('готово', Counter(p.get('district') for p in t).most_common())
