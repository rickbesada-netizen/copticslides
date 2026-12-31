# Seasonal Prayer of the Fraction in the Liturgy: rite.json seasons[k].slots.frac copied from dc-fractions,
# and the St Basil fraction in dc-liturgy-of-st-basil marked w:'fracStd' with a 'frac' slot before it.
import json, re
D = json.load(open('data/deacon.json')); L = json.load(open('data/library.json')); R = json.load(open('data/rite.json'))
F = next(s for s in D['sections'] if s['id'] == 'dc-fractions')['rows']
def frac(n):
    d = L['docs']['fraction-choice-' + str(n)]; rows = [dict(r) for r in F[d['start']:d['end']]]
    while rows and re.match(r'^\s*(Our Father|In Christ Jesus)', rows[-1].get('en') or ''): rows.pop()
    return rows
MAP = {'kiahk': 79, 'natparamoun': 79, 'nativity': 79, 'theophany': 82, 'circumcision': 7, 'cana': 7, 'temple': 7, 'annunciation': 7,
       'egypt': 7, 'palm': 94, 'cross': 472, 'resurrection': 99, 'ascension': 99, 'pentecost': 99, 'lentss': 427, 'lentwk': 427,
       'transfiguration': 117, 'apostlesfast': 111, 'maryfast': 122, 'maryfeast': 122, 'nayrouz': 73, 'm29': 66}
for k, n in MAP.items():
    if k in R['seasons']: R['seasons'][k].setdefault('slots', {})['frac'] = frac(n)
sec = next(s for s in D['sections'] if s['id'] == 'dc-liturgy-of-st-basil'); rows = sec['rows']
if not any(r.get('slot') == 'frac' for r in rows):
    h = next(i for i, r in enumerate(rows) if r.get('kind') == 'heading' and r.get('en') == 'The Prayer of the Fraction')
    p = next(i for i in range(h, h + 4) if rows[i].get('kind') == 'role')          # Priest:
    e = next(i for i in range(p, p + 30) if re.match(r'^Our Father', rows[i].get('en') or '')) - 1   # the People: before "Our Father"
    for i in range(p + 1, e): rows[i]['w'] = 'fracStd'
    rows.insert(p + 1, {'kind': 'slot', 'slot': 'frac'})
    for doc in L['docs'].values():
        if doc.get('file') == 'deacon.json' and doc.get('parent') == sec['id']:
            if (doc.get('start') or 0) > p: doc['start'] += 1
            if doc.get('end') is not None and doc['end'] > p: doc['end'] += 1
            if doc.get('end') is not None and doc.get('heads') is not None: s0 = doc['start']; doc['heads'] = [[i - s0, r.get('en') or r.get('cop')] for i, r in enumerate(rows[s0:doc['end']], s0) if r.get('kind') == 'heading']
open('data/deacon.json', 'w').write(json.dumps(D, ensure_ascii=False, separators=(',', ':')))
open('data/library.json', 'w').write(json.dumps(L, ensure_ascii=False, indent=2))
open('data/rite.json', 'w').write(json.dumps(R, ensure_ascii=False, indent=2) + '\n')
print('ok')
