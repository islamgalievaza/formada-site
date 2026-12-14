#!/usr/bin/env python3
"""14.12.2026: цены/часы/сайт из открытых источников (файл помощника в Портал/Конкуренты) → src/data/gyms-extra.json.
Цены старше 2025-06 не берём. Правило «цены клуба главнее» применяется при сборке (index.ts mergeExtra).
python3 tools/merge_open_prices.py '../Конкуренты/цены залов — открытые источники v1.0.json'"""
import json, sys
X_P = 'src/data/gyms-extra.json'; X = json.load(open(X_P))
slugs = {g['slug'] for g in json.load(open('src/data/gyms.json'))}
n = {'gyms': 0, 'prices': 0, 'hours': 0, 'site': 0, 'unknown_slug': 0}
for r in json.load(open(sys.argv[1])):
    if r['slug'] not in slugs: n['unknown_slug'] += 1; continue
    e = X.setdefault(r['slug'], {}); n['gyms'] += 1
    ps = [p for p in r.get('prices') or [] if p.get('amount') and (p.get('checked') or '') >= '2025-06']
    # дубли: одинаковая сумма и подпись — оставляем вариант с понятным видом (не «other»)
    ps.sort(key=lambda p: p['kind'] == 'other'); seen = set(); uniq = []
    for p in ps:
        k = (p['amount'], ((p.get('note') or {}).get('ru') or '').strip().lower())
        if k in seen: continue
        seen.add(k); uniq.append(p)
    ps = uniq
    if ps: e['prices'] = ps; n['prices'] += len(ps)
    if r.get('hours') and not e.get('hours'): e['hours'] = r['hours']; n['hours'] += 1
    if r.get('website') and not e.get('website'): e['website'] = r['website']; n['site'] += 1
json.dump(X, open(X_P, 'w'), ensure_ascii=False, indent=1)
print(n)
