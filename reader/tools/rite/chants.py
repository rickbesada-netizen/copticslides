"""The seasonal chants of the printed book (from p. 475): one page per season, and their Arabic copied to the same verses elsewhere.
Safe to rerun: it rebuilds the 'book-chants' section from tx/ and only fills Arabic that is empty. Add a season to SEASONS when it is typed."""
import json, re, sys, unicodedata, difflib
SEASONS = [
 ('cymbals', 475, 476, 'Order of the Joyful Cymbals', 'ترتيب أرباع الناقوس الفرايحي', ()),
 ('nayrouz', 477, 480, 'The Feast of Nayrouz', 'عيد النيروز', ('nayrouz',)),
 ('cross', 481, 486, 'The Feast of the Cross', 'عيد الصليب', ('cross',)),
 ('kiahk', 487, 498, 'The Month of Koiahk', 'شهر كيهك', ('kiahk', 'K', 'natparamoun', 'annunciation')),
 ('nativity', 499, 506, 'The Feast of the Nativity', 'عيد الميلاد', ('nativity', 'natparamoun', 'm29')),
 ('theophany', 507, 513, 'The Feast of the Theophany', 'عيد الغطاس', ('theophany',)),
 ('jonah', 514, 515, 'Jonah’s Fast', 'صوم يونان', ('jonah',)),
 ('lent', 516, 539, 'The Great Fast', 'الصوم الكبير', ('lentss', 'lentwk')),
 ('resurrection', 540, 552, 'The Feast of the Resurrection', 'عيد القيامة', ('resurrection', 'm29')),
 ('ascension', 553, 559, 'The Feast of the Ascension', 'عيد الصعود', ('ascension',)),
 ('pentecost', 560, 566, 'The Feast of Pentecost', 'عيد العنصرة', ('pentecost',)),
 ('apostlesfast', 567, 570, 'The Apostles’ Fast', 'صوم الرسل', ('apostlesfast',)),
 ('mary', 571, 578, 'St Mary’s Fast and Feasts', 'صوم وأعياد السيدة العذراء', ('maryfast',)),
 ('veneration', 579, 595, 'The Veneration (Tamgeed)', 'التمجيد', ('dc-glorification-tamgeed',)),
 ('prelate', 596, 604, 'In the Presence of the Pope or a Bishop', 'في وجود الأب البطريرك أو الأسقف', ()),
]
D = json.load(open('reader/data/deacon.json')); L = json.load(open('reader/data/library.json')); T = json.load(open('reader/data/rite.json'))
rows, docs, book = [], [], []
for key, a, b, en, ar, near in SEASONS:
    s = len(rows)
    for p in range(a, b + 1):
        for r in json.load(open('reader/tools/book/tx/p%03d.json' % p)):
            r = dict(r, pg=p)
            if key == 'cymbals' and r.get('kind') == 'heading' and len(rows) == s: continue
            rows.append(r)
            if r.get('cop') and r.get('ar') and not r.get('kind'): book.append((key, near, r))
    docs.append(('book-chants-' + key, s, len(rows), {'en': en, 'ar': ar}))
sec = next((x for x in D['sections'] if x['id'] == 'book-chants'), None)
if sec is None: sec = dict({k: v for k, v in next(x for x in D['sections'] if x['id'] == 'dc-seasonal-responses').items() if k != 'rows'}, id='book-chants'); D['sections'].append(sec)
sec['rows'] = rows
if 'title' in sec: sec['title'] = {'en': 'Seasonal Chants', 'ar': 'الألحان الموسمية'} if isinstance(sec['title'], dict) else 'Seasonal Chants'
heads = lambda s, e: [[i, r['en']] for i, r in enumerate(rows[s:e], 0) if r.get('kind') == 'heading']
X = L['docs']
for k in [k for k in X if k.startswith('book-chants')]: del X[k]
for id, s, e, t in docs: X[id] = {'file': 'deacon.json', 'parent': 'book-chants', 'start': s, 'end': e, 'title': t, 'heads': heads(s, e)}
L['nodes']['book-chants'] = {'id': 'book-chants', 'title': {'en': 'Seasonal Chants', 'ar': 'الألحان الموسمية'}, 'icon': 'cymbals', 'view': 'list', 'items': [{'doc': d[0]} for d in docs]}
for n, before in (('melodies', 'responses'), ('matins', 'seasonal-doxology-list'), ('vespers', 'seasonal-doxology-list')):
    it = L['nodes'][n]['items']
    if not any(i.get('node') == 'book-chants' for i in it): it.insert(next(i for i, x in enumerate(it) if x.get('node') == before), {'node': 'book-chants'})

for n, d in (('tamgeed', 'book-chants-veneration'), ('hierarch-responses', 'book-chants-prelate')):
    it = L['nodes'][n]['items']
    if not any(i.get('doc') == d for i in it): it.insert(0, {'doc': d})

# ---- Arabic for the same verses in the services and the deacon's book
def norm(s):
    s = unicodedata.normalize('NFD', s or '').lower(); s = re.sub('[̀-ͯ︤-︦]', '', s)
    s = s.replace('+', ' ⲡⲓⲥⲧⲁⲩⲣⲟⲥ ').replace(' ⲍ ', ' ϣⲁϣϥ ')
    for a, b in (('ⲁⲗ', 'ⲁⲗⲗⲏⲗⲟⲩⲓⲁ'), ('ⲓⲏⲥ', 'ⲓⲏⲥⲟⲩⲥ'), ('ⲓⲭⲥ', 'ⲓⲏⲥⲟⲩⲥ'), ('ⲡⲭⲥ', 'ⲡⲓⲭⲣⲓⲥⲧⲟⲥ'), ('ⲓⲱⲁ', 'ⲓⲱⲁⲛⲛⲏⲥ')): s = re.sub(r'(?<![Ⲁ-⳿Ϣ-ϯ])%s(?![Ⲁ-⳿Ϣ-ϯ])' % a, b, s)
    for a, b in (('ϭⲥ', 'ϭⲟⲓⲥ'), ('ⲉⲑⲩ', 'ⲉⲑⲟⲩⲁⲃ'), ('ⲫϯ', 'ⲫⲛⲟⲩϯ'), ('ⲇ)', 'ⲇ) ')): s = re.sub(r'%s(?![Ⲁ-⳿Ϣ-ϯ])' % re.escape(a), b, s)
    n = s.count('ⲁⲗⲗⲏⲗⲟⲩⲓⲁ') + (3 if '(ⲇ)' in s else 0)
    n = 0 if n == 1 else n
    s = re.sub(r'\(.*?\)|ⲥⲱϯ\s*(\.|…)+', '', s).replace('ⲁⲗⲗⲏⲗⲟⲩⲓⲁ', '')
    return n, re.sub('[^Ⲁ-⳿Ϣ-ϯ]', '', s)
B = [(k, near, r) + norm(r['cop']) for k, near, r in book]
def walk(o, path=()):
    if isinstance(o, dict):
        if o.get('cop') and not o.get('ar') and not o.get('kind'): yield path, o
        for a, b in o.items(): yield from walk(b, path + (str(a),))
    elif isinstance(o, list):
        for i, b in enumerate(o): yield from walk(b, path + (str(i),))
todo = [(('S',) + p, r) for p, r in walk(T['seasons'])] + [(('K',) + p, r) for p, r in walk(T.get('kiahkWeeks', {}))]
for s in D['sections']:
    if s['id'] in ('dc-seasonal-responses', 'dc-seasonal-doxologies', 'dc-holy-communion-seasonal-hymns', 'dc-glorification-tamgeed'): todo += [((s['id'],) + p, r) for p, r in walk(s['rows'])]
done = 0
x = next(s for s in D['sections'] if s['id'] == 'dc-seasonal-doxologies')['rows'][29]  # its Coptic words were out of order
if x['en'].startswith('The Cross is our sword') and x['cop'].startswith('Ⲡⲓⲥ̀ⲧⲁⲩⲣⲟⲥ ⲡⲉⲛϩⲟⲗⲡⲟⲛ ⲧⲉⲛ'): x['cop'] = next(r['cop'] for _, _, r in book if r['en'].startswith('The Cross is our weapon'))
for path, r in todo:
    n, c = norm(r['cop'])
    if len(c) < 12: continue
    al = 'lleluia' in (r.get('en') or '')
    best = max(((difflib.SequenceMatcher(None, c, bc, autojunk=False).ratio() - .06 * (bn != n) + .005 * (path[0] == 'K' and 'K' in near or len(path) > 1 and path[1] in near), i) for i, (k, near, b, bn, bc) in enumerate(B) if al == ('الليلويا' in b['ar'])), default=(0, 0))
    b, bn = B[best[1]][2], B[best[1]][3]
    en = r.get('en') or ''; x4 = re.search(r'\(x(\d)\)', en)
    if x4 and x4[1] == '4' or 'lleluia alleluia : alleluia alleluia' in en: ok = bn == 4                                   # its Coptic writes the four Alleluias in different ways
    else: ok = bn == n
    floor = .845 if re.match(r'\+? ?(Pray|Intercede|Alleluia)', en) and not re.search('ⲣⲁ[ⲫϥ]ⲁⲏⲗ|ⲥⲟⲩⲣⲓⲏⲗ', c) else .9
    if best[0] < floor or not ok:
        if best[0] > .84 and '-v' in sys.argv: print('  no %.2f %s | %s | p%s %s' % (best[0], '/'.join(path), r.get('en', '')[:70], b['pg'], b['en'][:70]))
        continue
    ar = b['ar']
    if not re.search('ⲥⲱϯ', r['cop']): ar = re.sub(r'[\s.،]*خلصنا\.*$', '.', ar)
    if 'scend' not in en: ar = re.sub(r'، صعد\.+$', '.', ar)
    if not re.search(r'3', en): ar = ar.replace(' (٣)', '')
    r['ar'] = ar; done += 1
    if '+' in r['cop']: r['cop'] = b['cop']  # the deacon's book prints a small cross for the word ⲡⲓⲥⲧⲁⲩⲣⲟⲥ
    if '-v' in sys.argv: print('%.2f %s | %s | %s' % (best[0], '/'.join(path), r.get('en', '')[:90], ar[:110]))
json.dump(D, open('reader/data/deacon.json', 'w'), ensure_ascii=False, separators=(',', ':')); json.dump(L, open('reader/data/library.json', 'w'), ensure_ascii=False, indent=1)
raw = open('reader/data/rite.json').read(); json.dump(T, open('reader/data/rite.json', 'w'), ensure_ascii=False, **({'indent': 1} if '\n' in raw[:40] else {'separators': (',', ':')}))
sp = [r for r in rows if not r.get('kind')]; print(len(rows), 'rows', len(sp), 'spoken', sum(not (r.get('cop') and r.get('ar')) for r in sp), 'incomplete; Arabic filled in', done, 'of', len(todo))
