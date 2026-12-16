"""The Paralex (Mohayar): the hymn of the season between the Synaxarium and the Trisagion -> slot 'paralex' in rite.json.
Run after build_rite.py and chants.py; safe to rerun.
Feasts and Great Lent: the red book, pp. 502-562 (section 'book-chants'). Palm Sunday and Nayrouz: full Coptic text still to be found.
Koiahk is not in the book. Coptic: tasbeha.org hymn library no. 113 (line 2 as printed in the book's Koiahk Batos Aspasmos, p. 496);
Arabic: stgeorgesaman.com, "Mohaier shahr Kiahk". Place of the hymn: st-takla.org ("before Agios"). The English is our own translation."""
import json
P = 'reader/data/'
dk = json.load(open(P + 'deacon.json', encoding='utf-8')); rite = json.load(open(P + 'rite.json', encoding='utf-8'))
sec = {s['id']: s['rows'] for s in dk['sections']}
B = sec['book-chants']
clean = lambda r: {k: r[k] for k in ('en', 'cop', 'ar') if r.get(k)}
def after(start, n):
    """n rows after the heading at/after which `start` begins (found by text, so reruns of chants.py cannot shift it)"""
    i = next(i for i, r in enumerate(B) if (r.get('cop') or '').startswith(start[0]) and start[1] in (r.get('en') or ''))
    return [clean(r) for r in B[i:i + n]]
LORD = 'Ⲡⲁϭⲟⲓⲥ Ⲓⲏⲥⲟⲩⲥ Ⲡⲓⲭⲣⲓⲥⲧⲟⲥ'
nat = after(('Ⲁ Ⲡⲉⲛϭⲟⲓⲥ', 'who was born of the Virgin'), 3)
cross = next(r for r in B if 'trample Satan under our feet' in (r.get('en') or '') and 'My Lord Jesus Christ' in r['en'])
c_cop = cross['cop'][cross['cop'].index(LORD):].rsplit(': ', 1)[0] + '.'
assert c_cop.endswith('ϭⲁⲗⲁⲩϫ.')
kiahk = [
  {'en': 'O my Lord Jesus Christ, begotten of the Father before all the ages, have mercy on us according to Your great mercy.',
   'cop': 'Ⲡⲁϭⲟⲓⲥ Ⲓⲏⲥⲟⲩⲥ Ⲡⲓⲭⲣⲓⲥⲧⲟⲥ: ⲡⲓⲙⲓⲥⲓ ⲉ̀ⲃⲟⲗϧⲉⲛ Ⲫ̀ⲓⲱⲧ: ϧⲁϫⲱⲟⲩ ⲛ̀ⲛⲓⲉ̀ⲱⲛ ⲧⲏⲣⲟⲩ: ⲛⲁⲓ ⲛⲁⲛ ⲕⲁⲧⲁ ⲡⲉⲕⲛⲓϣϯ ⲛ̀ⲛⲁⲓ.',
   'ar': 'يا ربي يسوع المسيح، المولود من الآب، قبل كل الدهور، ارحمنا كعظيم رحمتك.'},
  {'en': 'The cherubim bow down to You, and the seraphim give You glory, crying out and saying, “Holy, and again holy!”',
   'cop': 'Ⲛⲓⲭⲉⲣⲟⲩⲃⲓⲙ ⲥⲉⲟⲩⲱϣⲧ ⲙ̀ⲙⲟⲕ: ⲛⲓⲥⲉⲣⲁⲫⲓⲙ ⲥⲉϯⲱ̀ⲟⲩ ⲛⲁⲕ: ⲉⲩⲱϣ ⲉ̀ⲃⲟⲗ ⲉⲩϫⲱ ⲙ̀ⲙⲟⲥ: ϫⲉ ⲭ̀ⲟⲩⲁⲃ ⲟⲩⲟϩ ⲭ̀ⲟⲩⲁⲃ.',
   'ar': 'الشاروبيم يسجدون لك، والسارافيم يمجدونك، صارخين قائلين: قدوس قدوس.'},
  {'en': 'Holy are You, O Lord, among the thousands, and honored among the ten thousands. You are incense, O my Savior, for You have come and saved us.',
   'cop': 'Ⲭ̀ⲟⲩⲁⲃ Ⲡ̀ϭⲟⲓⲥ ϧⲉⲛ ⲛⲓⲁ̀ⲛⲁⲛϣⲟ: ⲕ̀ⲧⲁⲓⲏⲟⲩⲧ ϧⲉⲛ ⲛⲓⲁ̀ⲛⲁⲛⲑ̀ⲃⲁ: ⲛ̀ⲑⲟⲕ ⲟⲩⲥ̀ⲑⲟⲓⲛⲟⲩϥⲓ ⲡⲉ Ⲡⲁⲥⲱⲧⲏⲣ: ϫⲉ ⲁⲕⲓ̀ ⲁⲕⲥⲱϯ ⲙ̀ⲙⲟⲛ.',
   'ar': 'قدوس رب الألوف، مكرم بالربوات، أنت بخور يا مخلصي، لأنك أتيت وخلصتنا.'}]
H = lambda en, ar: {'kind': 'heading', 'en': en, 'ar': ar}
S = rite['seasons']
def put(k, rows, name): S[k]['slots']['paralex'] = [H('Paralex (Mohayar) — ' + name[0], 'البرلكس (المحير) — ' + name[1])] + rows
put('kiahk', kiahk, ('Koiahk', 'شهر كيهك'))
put('nativity', nat, ('Nativity', 'عيد الميلاد'))
put('theophany', after((LORD, 'baptized in the Jordan'), 3), ('Theophany', 'عيد الغطاس'))
put('cross', [{'en': 'O my Lord Jesus Christ, who was crucified upon the Cross, trample Satan under our feet.', 'cop': c_cop, 'ar': 'يا ربي يسوع المسيح، الذي صلب على الصليب، اسحق الشيطان تحت أرجلنا.'}] + nat[1:], ('Feast of the Cross', 'عيد الصليب'))
fast = next(i for i, r in enumerate(B) if r.get('kind') == 'heading' and (r.get('en') or '').startswith('Our Lord Jesus Christ Fasted'))
L = S['lentss']['slots']
mary = [r for r in L.get('actsResp', []) + L.get('paralex', []) if 'incense is Mary' in (r.get('en') or '') or 'worthy O Mary' in (r.get('en') or '')]
put('lentss', after(('Ⲙⲉⲅⲁⲗⲟⲩ', 'great High Priest'), 3) + [clean(r) for r in B[fast + 2:fast + 6]] + mary, ('Great Lent', 'الصوم الكبير'))
put('resurrection', after((LORD, 'raise us with Your power'), 3), ('Resurrection', 'القيامة'))
put('ascension', after((LORD, 'ascended into the heavens'), 3), ('Ascension', 'الصعود'))
pen = next(i for i, r in enumerate(B) if r.get('kind') == 'heading' and (r.get('en') or '').startswith('The Spirit of Comfort'))
pi = next(i for i in range(pen, len(B)) if (B[i].get('cop') or '').startswith(LORD))
put('pentecost', [clean(r) for r in B[pi:pi + 3]], ('Pentecost', 'العنصرة'))
# these verses used to stand before the Synaxarium, among the hymns after the Acts
n = S['nativity']['slots']['actsResp']; S['nativity']['slots']['actsResp'] = [r for r in n if not any(x in (r.get('en') or '') for x in ('who was born by the virgin', 'The Cherubim and the Seraphim', 'Proclaiming and saying'))]
S['lentss']['slots'].pop('actsResp', None)
i = next(i for i, r in enumerate(B) if r.get('kind') == 'heading' and (r.get('en') or '').startswith('A Proud Name'))
S['theophany']['slots']['actsResp'] = [clean(r) for r in B[i + 2:i + 5]]
json.dump(rite, open(P + 'rite.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for k, v in S.items():
    if 'paralex' in v['slots']: print(k, [(r.get('en') or '')[:60] + ('' if r.get('kind') or r.get('cop') else ' NO COPTIC') for r in v['slots']['paralex']])
