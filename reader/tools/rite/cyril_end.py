"""One-shot: St Cyril pp. 336-412 replace the deacon book's older wording (rows 108 on). Its two optional Aspasmos verses are kept."""
import json
D = json.load(open('reader/data/deacon.json')); L = json.load(open('reader/data/library.json')); C = 'dc-liturgy-of-st-cyril'; J = json.load(open('reader/data/scripture.json'))
S = next(s for s in D['sections'] if s['id'] == C); old = S['rows']; a = 108
assert len(old) == 419 and old[140]['en'].startswith('Aspasmos Adam: (Optional) Yearly') and old[141]['en'].startswith('Lent: I know')
assert not any(e['doc'] == C for e in J)
new = [dict(r, pg=p) for p in range(336, 413) for r in json.load(open('reader/tools/book/tx/p%03d.json' % p))]
i = next(i for i, r in enumerate(new) if r['pg'] == 377 and (r.get('en') or '').startswith('Holy, holy, holy, Lord of hosts')) + 1
t = lambda r, pre, w: {'en': r['en'].split(pre, 1)[1].strip(), 'w': w}
new[i:i] = [{'kind': 'rubric', 'en': 'Another Aspasmos, optional (from the deacon’s book, in English only):', 'ar': 'أسبسمس آخر اختياري (من كتاب الشماس، بالإنجليزية فقط):', 'w': w, 'pg': 377} for w in ('annual',)] + [t(old[140], 'Yearly:', 'annual')] + \
           [{'kind': 'rubric', 'en': 'Another Aspasmos for Lent, optional (from the deacon’s book, in English only):', 'ar': 'أسبسمس آخر للصوم الكبير اختياري (من كتاب الشماس، بالإنجليزية فقط):', 'w': 'lent', 'pg': 377}, t(old[141], 'Lent:', 'lent')]
S['rows'] = rows = old[:a] + new
def at(text, kind=None, after=a): return next(i for i, r in enumerate(rows) if i >= after and (r.get('kind') == kind) and (r.get('en') or '').startswith(text))
peace, seas, lead, saints, dep, frac = (at(x, 'heading') for x in ('The Litany for the Peace', 'The Litanies for the Three Seasons', 'The Litany for the Leader', 'The Commemoration of the Saints', 'The Litany for the Departed', 'The Prayer of the Preface to the Fraction'))
god = at('Look toward the East.', after=peace + 1) if False else at('For You are God, who is above') - 3      # the deacon's "Look toward the East"
assert rows[god].get('role') == 'DEACON' and rows[god + 1]['en'] == 'Look toward the East.'
X = L['docs']; I = 'cyril-individual-prayers-'
def put(k, s, e, title=None, like=None):
    if k not in X: X[k] = dict(X[like]); X[k].pop('title')
    X[k].update(start=s, end=e)
    if title: X[k]['title'] = title
put(C + '@anaphora', a, peace)
put(C + '@litanies', peace, god, {'en': 'The Litanies & Commemoration', 'ar': 'الأواشي والمجمع'})
put(C + '@commemoration', saints, dep)
put(C + '@consecration', god, frac)
put(C + '@dist', frac, None, {'en': 'Fraction & Communion', 'ar': 'القسمة والتناول'}, C + '@consecration')
put('creation-litany-cyril', seas, lead)
put(I + '38', a, peace); put(I + '170', peace, god); put(I + '299', saints, dep); put(I + '77', god, frac)
put(I + 'fraction', frac, None, {'en': 'Fraction & Communion'}, I + '77')
for k, d in X.items():
    if k != C and d.get('parent') != C: continue
    s, e = d.get('start') or 0, d.get('end') or len(rows)
    if k != 'creation-litany-cyril': d['heads'] = [[i - s, rows[i].get('en') or ''] for i in range(s, e) if rows[i].get('kind') == 'heading' and rows[i].get('w') != 'never']
N = L['nodes']
N['cyril']['items'] = [{'doc': C + '@' + x} for x in ('recon', 'anaphora', 'litanies', 'consecration', 'dist')] + [{'doc': 'creation-litany-cyril'}, {'node': 'cyril-individual-prayers'}]
N['cyril-individual-prayers']['items'] = [{'doc': I + x} for x in ('0', '20', '38', '170', '299', '77', 'fraction')]
json.dump(D, open('reader/data/deacon.json', 'w'), ensure_ascii=False, separators=(',', ':')); json.dump(L, open('reader/data/library.json', 'w'), ensure_ascii=False, indent=1)
print(len(old), len(rows), dict(peace=peace, seas=seas, lead=lead, saints=saints, dep=dep, god=god, frac=frac))
