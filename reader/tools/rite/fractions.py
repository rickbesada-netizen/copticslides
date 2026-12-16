"""One-shot: the Fractions of the printed book (pp. 413-474) replace the deacon book's English-only ones.
The three Fractions printed inside the liturgies are copied in, and the six that the book does not have are kept, in English only."""
import json
D = json.load(open('reader/data/deacon.json')); L = json.load(open('reader/data/library.json'))
S = {s['id']: s for s in D['sections']}; F = S['dc-fractions']; old = F['rows']; assert len(old) == 141
tx = lambda p: json.load(open('reader/tools/book/tx/p%03d.json' % p))
E, A = lambda r: r.get('en') or '', None
def book(a, b): return [dict(r, pg=p) for p in range(a, b + 1) for r in tx(p)]
def inside(sec, first, last):
    R = S[sec]['rows']; i = next(i for i, r in enumerate(R) if r.get('kind') == 'heading' and E(r).startswith('The Prayer of the Fraction'))
    i = next(j for j in range(i, len(R)) if E(R[j]).startswith(first)); j = next(j for j in range(i, len(R)) if E(R[j]).startswith(last))
    return [dict(r) for r in R[i:j + 1]]
def deacon(a, b, skip=()): return [{'kind': 'rubric', 'en': 'From the deacon’s book, in English only.', 'ar': 'من كتاب الشماس، بالإنجليزية فقط.'}] + [dict(r) for i, r in enumerate(old[a:b], a) if i not in skip and r.get('kind') != 'heading']
H = lambda en, ar: {'kind': 'heading', 'en': en, 'ar': ar}
rows, docs = [], []
def put(n, title, ar, body, head=None):
    if not (body[0].get('kind') == 'heading'): body = [H(head or title, ar)] + body
    docs.append((n, len(rows), len(rows) + len(body), {'en': title, 'ar': ar})); rows.extend(body)
res = book(442, 444); i = next(i for i, r in enumerate(res) if E(r).startswith('“Christ is risen')) + 1
res[i:i] = [{'kind': 'role', 'role': 'PEOPLE'}, {'en': 'Truly He has risen from the dead. (Alithos anesti, ek nekron.)'}]
ang = book(414, 416); ang[1:1] = [{'kind': 'rubric', 'en': 'The people respond “Amen. Alleluia.” with the priest each time.', 'ar': 'يجاوب الشعب “آمين. الليلويا.” في كل مرة.'}]
put('basil', 'St Basil’s Liturgy', 'قسمة القداس الباسيلي', inside('dc-liturgy-of-st-basil', 'O Master, Lord our God, the Great', 'we may dare with boldness'), 'The Fraction of the Liturgy of St Basil')
put(37, 'St Gregory’s Liturgy (to the Son)', 'قسمة القداس الغريغوري', inside('dc-liturgy-of-st-gregory', 'Blessed are You, O Christ', 'Our Father'), 'The Fraction of the Liturgy of St Gregory')
c = [r for r in book(392, 395)]; i = next(i for i, r in enumerate(c) if r.get('kind') == 'heading'); j = next(j for j, r in enumerate(c) if '‘Our Father' in E(r))
put(48, 'St Cyril’s Liturgy (to the Father)', 'قسمة القداس الكيرلسي', [r for r in c[i + 1:j + 1] if r.get('kind') != 'role'], 'The Fraction of the Liturgy of St Cyril')
put(46, 'Short Fraction (to the Father)', 'قسمة وجيزة للآب', book(413, 413))
put(122, 'St Mary & the Angels', 'أعياد العذراء والملائكة', ang)
put(7, 'Feasts of our Lord', 'الأعياد السيدية', book(417, 419))
put(79, 'Nativity Fast & Nativity', 'صوم وعيد الميلاد', book(420, 421))
put(82, 'Theophany', 'عيد الغطاس', book(422, 423))
put(86, 'Theophany & St John the Baptist', 'الغطاس ويوحنا المعمدان', book(424, 426))
put(427, 'Great Lent (to the Son)', 'الصوم الكبير للابن', book(427, 428))
put(89, 'Great Lent (fasting and prayer)', 'الصوم الكبير للآب', book(429, 431))
put(94, 'Palm Sunday', 'أحد الشعانين', book(432, 432))
put(433, 'Covenant Thursday (Isaac)', 'خميس العهد (ذبح إسحق)', book(433, 436))
put(437, 'Joyous Saturday', 'سبت الفرح', book(437, 439))
put(440, 'Resurrection (to the Son)', 'القيامة للابن', book(440, 441))
put(99, 'Resurrection to Pentecost (to the Father)', 'القيامة والخمسين للآب', res)
put(111, 'Apostles’ Fast', 'صوم الرسل', book(445, 447))
put(448, 'Apostles’ Fast (Peter and Paul)', 'صوم الرسل (بطرس وبولس)', book(448, 451))
put(13, 'O God, Begetter of the Light', 'اللهم والد النور', book(452, 453))
put(16, 'O Lord our God, the Great', 'أيها الرب إلهنا العظيم', book(454, 454))
put(455, 'You are the Logos of the Father', 'أنت هو كلمة الآب', book(455, 456))
put(56, 'O Lamb of God', 'يا حمل الله', book(457, 461))
put(462, 'O You, THE BEING', 'أيها الكائن', book(462, 466))
put(19, 'O Only-begotten Son', 'أيها الابن الوحيد', book(467, 471))
put(472, 'The Syrian Fraction (Cross & standard days)', 'القسمة السريانية', book(472, 474))
put(66, '29th of the Coptic month', 'اليوم التاسع والعشرون من الشهر القبطي', deacon(66, 73))
put(73, 'Coptic New Year', 'عيد النيروز', deacon(73, 79))
put(117, 'Transfiguration', 'عيد التجلي', deacon(117, 122))
put(130, 'St Mary’s Fast & Feast', 'صوم وعيد العذراء', deacon(130, 141))
put(28, 'St Gregory (to the Father)', 'قسمة للآب للقديس غريغوريوس', deacon(28, 37))
put(42, 'St Athanasius', 'قسمة للقديس أثناسيوس', deacon(42, 46))
F['rows'] = rows; X = L['docs']
for k in [k for k in X if k.startswith('fraction-choice-')]: del X[k]
for n, s, e, t in docs: X['fraction-choice-%s' % n] = {'file': 'deacon.json', 'parent': 'dc-fractions', 'start': s, 'end': e, 'title': t, 'heads': []}
X['dc-fractions']['heads'] = [[i, E(r)] for i, r in enumerate(rows) if r.get('kind') == 'heading']
L['nodes']['fractions']['items'] = [{'doc': 'fraction-choice-%s' % n} for n, *_ in docs] + [{'doc': 'dc-fractions'}]
json.dump(D, open('reader/data/deacon.json', 'w'), ensure_ascii=False, separators=(',', ':')); json.dump(L, open('reader/data/library.json', 'w'), ensure_ascii=False, indent=1)
sp = [r for r in rows if not r.get('kind')]; print(len(rows), len(docs), 'spoken', len(sp), 'no coptic', sum(not r.get('cop') for r in sp), 'no arabic', sum(not r.get('ar') for r in sp))
for n, s, e, t in docs: print(n, e - s, t['en'])
