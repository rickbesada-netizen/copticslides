"""Midnight Praises: Coptic words the old PDF split into single letters, joined again (and three lost first letters)."""
import json, os, re
P = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'midnight.json')
M = json.load(open(P))
FIX = {  # (section, start of the broken text) -> (broken piece, fixed piece)
 (0, 'Ⲙⲁⲣⲉⲛⲥ ⲙ̀ⲟⲩ ⲉ̀Ⲡ̅ⲟ̅ⲥ̅ ⲛ̀ⲥⲏⲟⲩ'): [('Ⲙⲁⲣⲉⲛⲥ ⲙ̀ⲟⲩ', 'Ⲙⲁⲣⲉⲛⲥ̀ⲙⲟⲩ'), ('ⲟ ⲩ ⲟ ϩ ⲛ̀ ⲧ ⲉ ⲛ ϯ ⲱ̀ ⲟ ⲩ ⲛ̀ ⲧ ⲉ ϥ ⲁ̀ⲛ ⲁ ⲥ ⲧ ⲁⲥ ⲓ ⲥ : ϫ ⲉ ', 'ⲟⲩⲟϩ ⲛ̀ⲧⲉⲛϯⲱ̀ⲟⲩ ⲛ̀ⲧⲉϥⲁ̀ⲛⲁⲥⲧⲁⲥⲓⲥ: ϫⲉ ')],
 (0, 'Ⲡ ⲉ ⲕ ⲙ ⲁ'): [('Ⲡ ⲉ ⲕ ⲙ ⲁ ̅ ⲉ ̅ ⲑ̅ ⲩ Ⲡ ̅ ⲟ ̅ ⲥ ', 'Ⲡⲉⲕⲙⲁ ⲉ̅ⲑ̅ⲩ̅ Ⲡ̅ⲟ̅ⲥ̅ ')],
 (0, 'Ϩ ⲓ ⲧ ⲉ ⲛ ⲛ ⲓ ⲡ̀ ⲣ ⲉ ⲥ ⲃ ⲓ ⲁ̀ ⲛ̀ⲧⲉ'): [('Ϩ ⲓ ⲧ ⲉ ⲛ ⲛ ⲓ ⲡ̀ ⲣ ⲉ ⲥ ⲃ ⲓ ⲁ̀ ', 'Ϩⲓⲧⲉⲛ ⲛⲓⲡ̀ⲣⲉⲥⲃⲓⲁ̀ '), (' ̅ⲉ̅ⲑⲩ ', ' ⲉ̅ⲑ̅ⲩ̅ ')],
 (0, 'Ⲙ ⲁ ⲣ ⲉ ⲛ ⲟ ⲩ ⲱ ⲛ ϩ'): [('Ⲙ ⲁ ⲣ ⲉ ⲛ ⲟ ⲩ ⲱ ⲛ ϩ ⲉ̀ ⲃ ⲟ ⲗ ', 'Ⲙⲁⲣⲉⲛⲟⲩⲱⲛϩ ⲉ̀ⲃⲟⲗ '), ('ⲡⲓⲡ̀ⲣⲟⲫⲏⲧⲏⲥ .', 'ⲡⲓⲡ̀ⲣⲟⲫⲏⲧⲏⲥ.')],
 (0, 'Ϩ ⲓ ⲧ ⲉ ⲛ ⲛ ⲓ ⲡ̀ ⲣ ⲉ ⲥ ⲃ ⲓ ⲁ̀ :'): [('Ϩ ⲓ ⲧ ⲉ ⲛ ⲛ ⲓ ⲡ̀ ⲣ ⲉ ⲥ ⲃ ⲓ ⲁ̀ :', 'Ϩⲓⲧⲉⲛ ⲛⲓⲡ̀ⲣⲉⲥⲃⲓⲁ̀:'), (' ̅ⲉ̅ⲑ̅ⲩ̅ ', ' ⲉ̅ⲑ̅ⲩ̅ ')],
 (0, 'Ⲁⲣⲓⲡⲣⲉⲥⲃⲉⲩⲓⲛ ⲉϩ̀ⲣⲏⲓ ⲉϫⲱⲛ ⲡⲓ̅ⲇ ⲛ̀ ⲍ'): [('ⲛ̀ ⲍ ⲱ ⲟ ⲛ ⲛ̀ ⲁ ⲥ ⲱ ⲙ ⲁ ⲧ ⲟ ⲥ ', 'ⲛ̀ⲍⲱⲟⲛ ⲛ̀ⲁⲥⲱⲙⲁⲧⲟⲥ ')],
 (0, 'Ⲕⲩⲣⲓ Ⲕⲩⲣⲓ Ⲕⲗⲁⲩⲇⲓⲟⲥ ⲛⲉⲙ Ⲕ ⲗ'): [('Ⲕ ⲗ ⲁ ⲩ ⲇ ⲓ ⲟ ⲥ ⲛ ⲉ ⲙ ', 'Ⲕⲗⲁⲩⲇⲓⲟⲥ ⲛⲉⲙ ')],
 (0, 'Ⲙⲁⲣⲟⲩⲥ̀ⲙⲟⲩ ⲉ̀ⲡⲉϥⲣⲁⲛ ̅ⲉ̅ⲑⲩ ϧⲉⲛ ⲟⲩⲭⲟⲣⲟⲥ'): [(' ⲛ ⲉ ⲙ ⲟ ⲩ ⲯ ⲁ ⲗ ⲧ ⲏ ⲣ ⲓ ⲟ ⲛ ', ' ⲛⲉⲙ ⲟⲩⲯⲁⲗⲧⲏⲣⲓⲟⲛ ')],
 (1, 'Ⲯⲱⲧⲏⲣ ⲙ̀ⲡⲓⲕⲟⲥⲙⲟⲥ'): [('ⲙ̀ ⲡ ⲉ ⲕ ⲗ ⲁ ⲟ ⲥ : ⲥ̀ ⲙ ⲟ ⲩ ', 'ⲙ̀ⲡⲉⲕⲗⲁⲟⲥ: ⲥ̀ⲙⲟⲩ ')],
 (1, 'Ⲕⲉ ⲅⲁⲣ ⲁⲓϣⲁⲛⲥⲁϫⲓ'): [('ⲉ ϥ ⲉ̀ ⲣ ⲁ ϣ ⲓ : ', 'ⲉϥⲉ̀ⲣⲁϣⲓ: ')],
 (1, 'Ⲝⲥⲁⲙⲁⲣⲱⲟⲩⲧ ⲁⲗⲏⲑⲱⲥ'): [('ⲙ̀ ⲡ ⲓ ⲥ ⲧ ⲟ ⲥ : ', 'ⲙ̀ⲡⲓⲥⲧⲟⲥ: ')],
 (1, 'Ⲧⲟⲧⲉ ⲉⲕⲉ ⲧ̀ⲟⲩⲃⲟ'): [('ⲟ ⲩ ⲭ ⲓ ⲱ ⲛ : ', 'ⲟⲩⲭⲓⲱⲛ: ')],
 (1, 'Ⲭⲟⲩⲁⲃ ⲭ̀ⲟⲩⲁⲃ ⲭ̀ⲟⲩⲁⲃ'): [('ⲉ ⲑ ⲟ ⲩ ⲁ ⲃ : ', 'ⲉⲑⲟⲩⲁⲃ: ')],
 (1, 'Ⲯⲉⲡⲓ ⲙ̀ⲡⲉⲛⲅⲉⲛⲟⲥ'): [('Ⲡ ⲁ ̅ ⲟ ̅ ⲥ : ', 'Ⲡⲁ̅ⲟ̅ⲥ̅: ')],
 (1, 'ⲱⲙⲁⲥ ⲛⲉⲙ Ⲓⲁⲕⲱⲃⲟⲥ'): [('ⲱⲙⲁⲥ ⲛⲉⲙ', 'Ⲑⲱⲙⲁⲥ ⲛⲉⲙ'), ('Ⲥ ⲓ ⲙ ⲱ ⲛ ⲡ ⲓ ⲣ ⲉ ϥ ⲭ ⲟ ϩ : ', 'Ⲥⲓⲙⲱⲛ ⲡⲓⲣⲉϥⲭⲟϩ: ')],
 (1, 'ⲱ ⲛⲁⲛ ⲉ̀ⲃⲟⲗ ⲛ̀ⲛⲉⲛⲛⲟⲃⲓ'): [('ⲱ ⲛⲁⲛ ⲉ̀ⲃⲟⲗ', 'Ⲭⲱ ⲛⲁⲛ ⲉ̀ⲃⲟⲗ'), ('ⲛ ⲉ ⲛ ⲁ̀ ⲛ ⲟ ⲙ ⲓ ⲁ̀ : ϧ ⲉ ⲛ ', 'ⲛⲉⲛⲁ̀ⲛⲟⲙⲓⲁ̀: ϧⲉⲛ '), ('ⲛⲟⲩⲡ̀ⲣⲉⲥⲃⲓⲁ .̀', 'ⲛⲟⲩⲡ̀ⲣⲉⲥⲃⲓⲁ̀.')],
 (1, 'ⲉⲡⲓ ⲙ̀ⲡⲉⲕⲗⲁⲟⲥ'): [('ⲉⲡⲓ ⲙ̀ⲡⲉⲕⲗⲁⲟⲥ', 'Ⲯⲉⲡⲓ ⲙ̀ⲡⲉⲕⲗⲁⲟⲥ')],
 (1, 'Ⲗ ⲁ ⲟ ⲥ ⲛ̀ ⲛ ⲓ ⲡ ⲓ ⲥ ⲧ ⲟ ⲥ'): [('Ⲗ ⲁ ⲟ ⲥ ⲛ̀ ⲛ ⲓ ⲡ ⲓ ⲥ ⲧ ⲟ ⲥ : ', 'Ⲗⲁⲟⲥ ⲛ̀ⲛⲓⲡⲓⲥⲧⲟⲥ: ')],
 (1, 'Ⲟⲩⲣⲁϣⲓ ⲛⲉⲙ ⲟⲩⲑⲉⲗⲏⲗ'): [('ⲛ̀ Ⲉ ⲙ ⲙ ⲁ ⲛ ⲟ ⲩ ⲏ ⲗ : Ⲡ ̅ ⲟ ̅ ⲥ ', 'ⲛ̀Ⲉⲙⲙⲁⲛⲟⲩⲏⲗ: Ⲡ̅ⲟ̅ⲥ̅ ')],
 (1, 'Ϧ ⲟ ⲙ ϧ ⲉ ⲙ'): [('Ϧ ⲟ ⲙ ϧ ⲉ ⲙ ⲛ̀ ⲛ ⲉ ⲛ ϫ ⲁ ϫ ⲓ : ', 'Ϧⲟⲙϧⲉⲙ ⲛ̀ⲛⲉⲛϫⲁϫⲓ: ')],
}
done = 0
for (si, start), reps in FIX.items():
    rows = [r for r in M['sections'][si]['rows'] if (r.get('cop') or '').startswith(start) and any(a in r['cop'] for a, b in reps)]
    assert rows, (si, start)
    for r in rows:
        for a, b in reps:
            r['cop'] = r['cop'].replace(a, b)
        r['cop'] = r['cop'].replace('ⲁ ϥ ⲟ ⲩ ⲱ ⲣ ⲡ', 'ⲁϥⲟⲩⲱⲣⲡ')
        done += 1
# the four that have a correct copy elsewhere in the app
import glob, unicodedata
L = '[\u2c80-\u2cff\u03e2-\u03ef][\u0300-\u036f\ufe24-\ufe26]*'
pat = re.compile(r'(?:%s ){4,}%s' % (L, L))
def N(s):
    s = unicodedata.normalize('NFD', s); return re.sub(r'[^\u2c80-\u2cff\u03e2-\u03ef]', '', ''.join(c for c in s if not unicodedata.combining(c))).lower()
clean = {}
def walk(o):
    if isinstance(o, dict):
        c = o.get('cop')
        if isinstance(c, str) and c and not pat.search(c): clean.setdefault(N(c), c)
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
D = os.path.dirname(P)
for f in glob.glob(D + '/**/*.json', recursive=True):
    if '/bible-' not in f:
        try: walk(json.load(open(f)))
        except Exception: pass
walk(M)
for s in M['sections']:
    for r in s['rows']:
        c = r.get('cop') or ''
        if pat.search(c) and N(c) in clean: r['cop'] = clean[N(c)]; done += 1
left = [r['cop'][:40] for s in M['sections'] for r in s['rows'] if pat.search(r.get('cop') or '')]
open(P, 'w').write(json.dumps(M, ensure_ascii=False, separators=(',', ':')))
print('fixed', done, 'still spaced', left)
