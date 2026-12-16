"""One-shot: St Cyril pp. 325-335 (veil and reconciliation) replace the deacon book's rows 0-30; its Aspasmos Adam stays."""
import json
D = json.load(open('reader/data/deacon.json')); L = json.load(open('reader/data/library.json')); C = 'dc-liturgy-of-st-cyril'; J = json.load(open('reader/data/scripture.json'))
S = next(s for s in D['sections'] if s['id'] == C); old = S['rows']; b = 31
assert old[b]['en'].startswith('Aspasmos Adam') and old[20]['en'].endswith('(BY SAINT JOHN THE TRIPLE BLESSED)')
new = [dict(r, pg=p) for p in range(325, 336) for r in json.load(open('reader/tools/book/tx/p%03d.json' % p))]
S['rows'] = rows = new + old[b:]; d = len(new) - b
at = lambda t: next(i for i, r in enumerate(rows) if r.get('kind') == 'heading' and r['en'] == t)
m = lambda i: {0: 0, 20: at('Another Prayer of Reconciliation')}.get(i, i + d)
for k, x in L['docs'].items():
    if k != C and x.get('parent') != C: continue
    for e in ('start', 'end'):
        if x.get(e) is not None: x[e] = m(x[e])
    if k == 'cyril-individual-prayers-0': x['start'] = at('The Prayer of Reconciliation')
    s, e = x.get('start') or 0, x.get('end') or len(rows)
    if x.get('heads') is not None: x['heads'] = [[i - s, rows[i].get('en') or ''] for i in range(s, e) if rows[i].get('kind') == 'heading']
L['docs'][C + '@recon']['title'] = {'en': 'Prayers of the Veil & Reconciliation', 'ar': 'صلوات الحجاب والصلح'}
for e in J:
    if e['doc'] == C: assert e['row'] >= b, e; e['row'] += d
json.dump(D, open('reader/data/deacon.json', 'w'), ensure_ascii=False, separators=(',', ':')); json.dump(L, open('reader/data/library.json', 'w'), ensure_ascii=False, indent=1)
json.dump(J, open('reader/data/scripture.json', 'w'), ensure_ascii=False, separators=(',', ':')); print(len(old), len(rows), d)
