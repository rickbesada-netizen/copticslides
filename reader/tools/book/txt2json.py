"""Turns a compact transcription (TXT) into tx/pNNN.json page files.
usage: txt2json.py FILE.txt
# 297            start of a book page
P D L            Priest / Deacon / People;  Pq = the priest, inaudibly
K K3 A S N n     Lord have mercy / x3 / Amen / And with your spirit / now and at all times (N silent, n aloud)
=B 480-482       rows already in St Basil (=G St Gregory, =p300 3-7 a typed page)
w=seeds / w=     what follows is said only in that season / end
h| en | ar       heading      hq| = belongs to a silent prayer
r| en | ar       rubric       rq| = belongs to a silent prayer
[q ]en | cop | ar     a spoken row; a leading "q " marks a prayer said inaudibly; "-" = the book prints no Coptic"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); pages = {}; p = None
KE = 'Ⲕⲩⲣⲓⲉ̀ ⲉ̀ⲗⲉⲏ̀ⲥⲟⲛ'
NOW = ('now and at all times and unto the age of all ages. Amen.', 'Ϯⲛⲟⲩ ⲛⲉⲙ ⲛ̀ⲥⲏⲟⲩ ⲛⲓⲃⲉⲛ: ⲛⲉⲙ ϣⲁ ⲉ̀ⲛⲉϩ ⲛ̀ⲧⲉ ⲛⲓⲉ̀ⲛⲉϩ ⲧⲏⲣⲟⲩ: ⲁ̀ⲙⲏⲛ.', 'الآن وكلَّ أوانٍ وإلى دهرِ الدهورِ كلِّها. آمين.')
T = lambda t, **k: dict({'en': t[0], 'cop': t[1], 'ar': t[2]}, **k)
role = lambda r, en, cop, ar: dict(T((en, cop, ar)), kind='role', role=r)
S = {'P': role('PRIEST', 'Priest:', 'Ⲡⲓⲡ̀ⲣⲉⲥⲃⲩⲧⲉⲣⲟⲥ:', 'يقول الكاهن:'), 'D': role('DEACON', 'Deacon:', 'Ⲡⲓⲇⲓⲁ̀ⲕⲱⲛ:', 'يقول الشماس:'), 'L': role('PEOPLE', 'People:', 'Ⲡⲓⲗⲁⲟⲥ:', 'يقول الشعب:'),
     'K': T(('Lord have mercy.', KE + '.', 'يارب ارحم.')), 'K3': T((' '.join(['Lord have mercy.'] * 3), ': '.join([KE] * 3) + '.', 'يارب ارحم. يارب ارحم. يارب ارحم.')),
     'A': T(('Amen.', 'Ⲁ̀ⲙⲏⲛ.', 'آمين.')), 'S': T(('And with your spirit.', 'Ⲕⲉ ⲧⲱ ⲡ̀ⲛⲉⲩⲙⲁⲧⲓ ⲥⲟⲩ.', 'ولروحِك [أيضاً].')), 'n': T(NOW), 'N': T(NOW, q=1)}
# the people's "We worship You, O Christ ...", whose verb follows the season: the row St Basil uses
S['WC'] = next({k: v for k, v in r.items() if k in ('kind', 'en', 'cop', 'ar')} for x in json.load(open(os.path.join(HERE, '..', '..', 'data', 'deacon.json'), encoding='utf-8'))['sections'] if x['id'] == 'dc-liturgy-of-st-basil' for r in x['rows'] if r.get('kind') == 'wc' and r['en'].startswith('We worship You'))
S['Pq'] = dict(S['P'], ar='يقول الكاهن (سراً):', q=1)
W = ''
def put(r):
    r = dict(r)
    if W: r['w'] = W
    if W in ('waters', 'seeds', 'air'): r['g'] = 'creation'
    p.append(r)
SEC = {x['id']: x['rows'] for x in json.load(open(os.path.join(HERE, '..', '..', 'data', 'deacon.json'), encoding='utf-8'))['sections']}
for n, line in enumerate(open(sys.argv[1], encoding='utf-8'), 1):
    line = line.strip()
    if not line: continue
    if line.startswith('# '): p = pages.setdefault(int(line[2:]), []); continue
    if line.startswith('w='): W = line[2:]; continue                      # rows said only in one season, until the next w=
    if line in S: put(S[line]); continue
    if line.startswith('='):                                               # =B 480-482 rows of St Basil, =G of St Gregory, =p300 3-7 rows of a typed page
        src, rng = line[1:].split(); a, b = (rng.split('-') * 2)[:2] if '-' not in rng else rng.split('-')
        rows = json.load(open(os.path.join(HERE, 'tx', src + '.json'), encoding='utf-8')) if src[0] == 'p' else SEC[{'B': 'dc-liturgy-of-st-basil', 'G': 'dc-liturgy-of-st-gregory'}[src]]
        for r in rows[int(a):int(b) + 1]: put({k: v for k, v in r.items() if k in ('kind', 'role', 'en', 'cop', 'ar', 'q') or k == 'w' and v == 'prelate'})
        continue
    f = [x.strip() for x in line.split('|')]
    if f[0] in ('h', 'r', 'hq', 'rq'):
        assert len(f) == 3, (n, line); r = {'kind': 'heading' if f[0][0] == 'h' else 'rubric', 'en': f[1], 'ar': f[2]}
        if f[0].endswith('q'): r['q'] = 1
    else:
        assert len(f) == 3 and f[1] and f[2], (n, line); q = f[0].startswith('q '); r = T((f[0][2:] if q else f[0], '' if f[1] == '-' else f[1], f[2]))
        assert all(0x2c80 <= ord(c) < 0x2d00 or 0x3e2 <= ord(c) <= 0x3ef or c in ' :.…[]()*̀' for c in r['cop']), (n, f[1])
        if q: r['q'] = 1
    put({k: v for k, v in r.items() if v})
for k, rows in pages.items(): json.dump(rows, open(os.path.join(HERE, 'tx', 'p%03d.json' % k), 'w', encoding='utf-8'), ensure_ascii=False)
print({k: len(v) for k, v in pages.items()})
