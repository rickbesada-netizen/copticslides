"""One-shot: St Gregory from p. 297 to the end (p. 324) replaces the deacon book's older wording."""
import json
D = json.load(open('reader/data/deacon.json')); L = json.load(open('reader/data/library.json')); G = 'dc-liturgy-of-st-gregory'
R = next(s for s in D['sections'] if s['id'] == G)
old = R['rows']; a = next(i for i, r in enumerate(old) if (r.get('en') or '').startswith('Bless the crown of the year')); assert a == 472 and len(old) == 573
new = []
for p in range(297, 325):
    try: new += [dict(r, pg=p) for r in json.load(open('reader/tools/book/tx/p%03d.json' % p))]
    except FileNotFoundError: pass
R['rows'] = rows = old[:a] + new
at = lambda t: next(i for i, r in enumerate(rows) if i >= a and r.get('kind') and (r.get('en') or '').startswith(t))
m = {477: at('The priest says the following litany'), 543: at('Introduction to the Fraction'), 573: len(rows)}
for k, d in L['docs'].items():
    if k != G and d.get('parent') != G: continue
    for e in ('start', 'end'):
        if (d.get(e) or 0) > a: d[e] = m[d[e]]
    s, e = d.get('start') or 0, d.get('end') or len(rows)
    if d.get('heads') is not None: d['heads'] = [[i - s, rows[i].get('en') or ''] for i in range(s, e) if rows[i].get('kind') == 'heading']
L['docs'][G + '@dist']['title'] = {'en': 'Fraction & Communion', 'ar': 'القسمة والتناول'}
json.dump(D, open('reader/data/deacon.json', 'w'), ensure_ascii=False, separators=(',', ':')); json.dump(L, open('reader/data/library.json', 'w'), ensure_ascii=False, indent=1)
print(len(rows), m)
