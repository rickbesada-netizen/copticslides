"""Feast and season hymns from the deacon's books, placed where they are sung (run once).
Source of the order: Al-Asas fi Khidmat al-Shammas (Alber Gamal Mikhail, 3rd ed. 2012).
Texts: the library's own Deacon's Chant Book (deacon.json, section book-chants), and for the Nativity
hymns that book lacks, the Coptic and Arabic as printed in Al-Asas pp. 294-297 (English: our translation).

New places ('slot' rows):  Vespers/Matins incense: cymb (verses of the cymbals of the season), cymbEnd (their
conclusion on feasts of the Lord), doxo (the season's doxologies), incGosp (Gospel response).
Liturgy: dist (hymns during the Distribution, after Psalm 150).  Existing actsResp / catholic / gosp are widened."""
import json, os, copy
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data') + '/'
dea = json.load(open(D + 'deacon.json')); rite = json.load(open(D + 'rite.json')); lib = json.load(open(D + 'library.json'))
SEC = {s['id']: s for s in dea['sections']}
if any(r.get('slot') == 'dist' for r in SEC['dc-liturgy-of-st-basil']['rows']): raise SystemExit('already done')
BC = SEC['book-chants']['rows']
HEAD = [i for i, r in enumerate(BC) if r.get('kind') == 'heading']
def block(h, w=None):
    """the chant under heading h, without notes and without lines the book only abbreviates ('Holy, holy, holy ....')"""
    assert BC[h].get('kind') == 'heading', h
    end = next((x for x in HEAD if x > h), len(BC)); out = []
    for r in BC[h + 1:end]:
        if r.get('kind'): continue
        if (r.get('en') or '').rstrip().endswith(('....', '...')) and len(r.get('en')) < 60: continue
        x = {k: r[k] for k in ('en', 'cop', 'ar', 'ar_lat') if r.get(k)}
        if w: x['w'] = w
        out.append(x)
    return out
def titled(h, w=None):
    """a hymn with its own name: its title, then its verses"""
    t = BC[h]; return [dict({k: t[k] for k in ('en', 'ar', 'ar_lat') if t.get(k)}, kind='heading', cls='sub')] + block(h, w)
def R(en, cop, ar, lat): return {'en': en, 'cop': cop, 'ar': ar, 'ar_lat': lat}

# ---- Nativity, after the Praxis (Al-Asas pp. 293-297)
I_GENESIS = [dict(kind='heading', cls='sub', en='Your Birth (Ⲏ ⲅⲉⲛⲛⲏⲥⲓ)', ar='Ⲏ ⲅⲉⲛⲛⲏⲥⲓ'),
 R('Your Nativity, O Christ our God, has made the light of knowledge shine upon the world;',
   'Ⲏ ⲅⲉⲛⲛⲏⲥⲓ ⲥⲟⲩ Ⲭⲣⲓⲥⲧⲉ ⲟ̀ Ⲑⲉⲟⲥ ⲏ̀ⲙⲱⲛ: ⲁ̀ⲛⲉⲧⲓⲗⲉ ⲧⲱ ⲕⲟⲥⲙⲱ ⲧⲱ ⲫⲱⲥ ⲧⲱ ⲧⲏⲥ ⲅⲛⲱⲥⲉⲱⲥ:',
   'ميلادك أيها المسيح إلهنا قد أشرق نور المعرفة للعالم،',
   "Miladak ayyoha el-Maseeh elahana qad ashraq noor el-ma'refa lel-'alam,"),
 R('for in it those who worshipped the stars were taught by a star to worship You, the Sun of Righteousness, and to know You, the Dayspring from on high. O Lord, glory to You.',
   'ⲉⲛ ⲁⲩⲧⲏ ⲅⲁⲣ ⲓ̀ ⲧⲓⲥ ⲁⲥⲧⲣⲓⲥ ⲗⲁⲧⲣⲉⲩⲟⲛⲧⲉⲥ: ⲩ̀ⲡⲟ ⲁⲥⲧⲉⲣⲟⲥ ⲉ̀ⲇⲓⲇⲁⲥⲕⲟⲛⲧⲟ: ⲥⲉ ⲡ̀ⲣⲟⲥⲕⲩⲛⲓⲛ ⲧⲟⲛ ⲏ̀ⲗⲓⲟⲛ ⲧⲏⲥ ⲇⲓⲕⲉⲟⲥⲩⲛⲏⲥ: ⲕⲉ ⲥⲉ ⲅⲓⲛⲱⲥⲕⲓⲛ ⲉⲝ ⲩ̀ⲯⲟⲩⲥ ⲁ̀ⲛⲁⲧⲟⲗⲏⲛ: Ⲕⲩⲣⲓⲉ̀ ⲇⲟⲝⲁ ⲥⲓ.',
   'لأن الساجدين للنجوم فيه تعلموا من النجم السجود لك يا شمس العدل، وعرفوا أنك المشرق الذي من العلاء. يا رب المجد لك.',
   "Le'ann es-sagedeen len-nogoom feeh ta'allamoo men en-nagm es-sogood lak ya shams el-'adl, wa 'arafoo annak el-mashreq allazee men el-'ala'. Ya Rabb el-magd lak.")]
GENETHLION = [dict(kind='heading', cls='sub', en='A Wondrous Birth (Ⲅⲉⲛⲉⲑⲗⲓⲟⲛ)', ar='Ⲅⲉⲛⲉⲑⲗⲓⲟⲛ — ميلاد عجيب'),
 R('A wondrous birth and a great Nativity: the master builder beheld the Lord become man.',
   'Ⲅⲉⲛⲉⲑⲗⲓⲟⲛ ⲧⲉ ⲑⲁⲩⲙⲁⲥⲧⲟⲛ: ⲅⲉⲛⲛⲏⲧⲟⲛ ⲙⲉⲅⲓⲥⲧⲟⲛ ⲉ̀ⲱⲣⲁⲕⲉⲛ: ⲁⲣⲭⲏⲧⲉⲕⲧⲱⲛ: Ⲕⲩⲣⲓⲉ̀ ⲕⲩⲣⲓⲟⲛ ⲧⲉ ⲁ̀ⲛⲑⲣⲱⲡⲟⲛ.',
   'ميلاد عجيب ومولد عظيم، رأى الرئيس النجار رباً متأنساً.',
   "Milad 'ageeb wa mawled 'azeem, ra'a er-ra'ees en-naggar Rabban mota'annesan."),
 R('A heavenly conception, and a union without a man: a hidden place and a field for the Son of the true God.',
   'Ⲕⲩⲟⲫⲟⲣⲟⲛ ⲉ̀ⲡⲟⲩⲣⲁⲛⲓⲟⲛ: ⲅⲁⲙⲏⲗⲓⲟⲛ ⲕⲉ ⲁ̀ⲛⲁⲛⲇⲣⲟⲥ: ⲙⲏ ⲭⲱⲣⲓⲥ ⲥⲉ ⲭⲱⲣⲓⲟⲛ: Ⲩⲓⲟⲩ Ⲑⲉⲟⲩ ⲁ̀ⲗⲏⲑⲓⲛⲟⲩ.',
   'حبل سمائي، وانحضار بغير رجل، موضعاً مخفياً، وحقلاً لابن الله الحقيقي.',
   "Habal samawee, wenhedar beghayr ragol, mawde'an makhfeyyan, wa haqlan lebn Allah el-haqeeqee."),
 R('All the teachers of Rome and the wise men of Antioch gathered together in Caesarea, telling of the honour of the holy Mary.',
   'Ⲁ̀ⲛⲓⲥⲁϧ ⲧⲏⲣⲟⲩ ⲛ̀ⲧⲉ ϯⲢⲱⲙⲉⲛⲓⲁ̀: ⲛⲉⲙ ⲛⲓⲥⲟⲫⲟⲥ ⲛ̀ⲧⲉ Ϯⲁⲛⲧⲓⲟⲭⲓⲁ̀: ⲑⲱⲟⲩϯ ⲧⲏⲣⲟⲩ ⲉ̀Ⲕⲉⲥⲁⲣⲓⲁ̀: ⲉⲩϫⲱ ⲙ̀ⲡ̀ⲧⲁⲓⲟ ⲛ̀ⲑⲏⲉ̀ⲑⲟⲩⲁⲃ Ⲙⲁⲣⲓⲁ̀.',
   'كل معلمي رومية، وحكماء أنطاكية، اجتمعوا كلهم إلى قيصرية، ينطقون بكرامة القديسة مريم.',
   "Koll mo'allemee Roomeya, wa hokama' Antakeya, egtama'oo kollohom ela Qaysareya, yantoqoon bekaramet el-qeddeesa Maryam."),
 R('They pondered in their wisdom and spoke of the glory of her virginity, her prayers and her fasts, and called her the all-holy.',
   'Ⲁⲩⲙⲟⲕⲙⲉⲕ ⲉ̀ⲃⲟⲗϧⲉⲛ ⲧⲟⲩⲥⲟⲫⲓⲁ̀: ⲁⲩⲥⲁϫⲓ ⲙ̀ⲡ̀ⲱ̀ⲟⲩ ⲛ̀ⲧⲉ ⲧⲉⲥⲡⲁⲣⲑⲉⲛⲓⲁ̀: ⲛⲉⲙ ⲛⲉⲥϣ̀ⲗⲏⲗ ⲛⲉⲙ ⲛⲉⲥⲛⲏⲥⲧⲓⲁ̀: ⲁⲩⲙⲟⲩϯ ⲉ̀ⲣⲟⲥ ϫⲉ ⲡⲁⲛⲁ̀ⲅⲓⲁ̀.',
   'فكروا في حكمتهم، ونطقوا بمجد بتوليتها، وصلواتها وأصوامها، ودعوها الكلية القداسة.',
   "Fakkaroo fee hekmatehom, wa nataqoo bemagd batooleyyateha, wa salawateha wa aswameha, wa da'awha el-kolleyya el-qadasa."),
 R('All the teachers of the Church saw the beauty of her ways and the purity of her virginity, and called her name Mary.',
   'Ⲁ̀ⲛⲓⲥⲁϧ ⲧⲏⲣⲟⲩ ⲛ̀ⲧⲉ ϯⲉⲕⲕ̀ⲗⲏⲥⲓⲁ̀: ⲛⲁⲩ ⲉ̀ⲡⲥⲁⲓ ⲛ̀ⲛⲉⲥⲡⲟⲗⲏⲧⲓⲁ̀: ⲛⲉⲙ ⲡ̀ⲧⲟⲩⲃⲟ ⲛ̀ⲧⲉⲥⲡⲁⲣⲑⲉⲛⲓⲁ̀: ⲁⲩⲙⲟⲩϯ ⲉ̀ⲡⲉⲥⲣⲁⲛ ϫⲉ Ⲙⲁⲣⲓⲁ̀.',
   'كل معلمي الكنيسة، نظروا جمال فضائلها، وطهارة بتوليتها، ودعوا اسمها مريم.',
   "Koll mo'allemee el-kaneesa, nazaroo gamal fada'eleha, wa taharet batooleyyateha, wa da'aw esmaha Maryam."),
 R('The wise men of old and the orders of the Church sang the hymn and the Alleluia, as befits her, unto the end.',
   'Ⲁ̀ⲛⲓⲥⲟⲫⲟⲥ ⲛ̀ⲧⲉ ϯⲡⲉⲗⲉⲁ̀: ⲛⲉⲙ ⲛⲓⲧⲁⲅⲙⲁ ⲛ̀ⲧⲉ ϯⲉⲕⲕ̀ⲗⲏⲥⲓⲁ̀: ϫⲱ ⲙ̀ⲡⲓϩⲩⲙⲛⲟⲥ ⲛⲉⲙ ⲡⲓⲁⲗ̅: ⲕⲁⲧⲁ ⲡⲉⲧⲥⲉⲙ ⲡ̀ϣⲁⲛⲁⲥ ϣⲁ ϯⲥⲩⲛⲧⲉⲗⲓⲁ̀.',
   'حكماء العتيقة، وطغمات الكنيسة، رتلوا التسبحة والهلليلويا، كما يليق بها إلى الانقضاء.',
   "Hokama' el-'ateeqa, wa toghmat el-kaneesa, rattaloo et-tasbeha wel-halleloya, kama yaleeq beha ela el-enqeda'."),
 R('The master of the musical harp spoke in the Psalm of the True One, who came and saved us.',
   'Ⲫⲁ ϯⲕⲩⲑⲁⲣⲁ ⲙ̀ⲙⲟⲩⲥⲓⲕⲟⲛ: ⲁϥⲥⲁϫⲓ ϧⲉⲛ ⲡⲓⲯⲁⲗⲧⲏⲣⲓⲟⲛ: ⲉⲑⲃⲉ ⲡⲓⲁ̀ⲗⲏⲑⲓⲛⲟⲛ: ⲉⲧⲁϥⲓ̀ ⲁϥⲥⲱϯ ⲙ̀ⲙⲟⲛ.',
   'صاحب القيثارة الموسيقية تكلم في المزمور من أجل الحقيقي الذي أتى وخلصنا.',
   "Saheb el-qeethara el-moseeqeyya takallam fel-mazmoor men agl el-haqeeqee allazee ata wa khallasana."),
 R('I bow down beneath your feet, O Lady of us all, the Theotokos: ask Christ for us, that He may forgive us our sins.',
   'Ϯⲡ̀ⲣⲟⲥⲕⲩⲛⲓⲛ ϧⲁ ⲛⲉϭⲁⲗⲁⲩϫ: ⲱ̀ ⲧⲉⲛϭⲟⲓⲥ ⲛ̀ⲛⲏⲃ ⲧⲏⲣⲉⲛ ϯⲑⲉⲟ̀ⲧⲟⲕⲟⲥ: ⲙⲁϯϩⲟ ⲉ̀Ⲡⲓⲭⲣⲓⲥⲧⲟⲥ ⲉ̀ϩ̀ⲣⲏⲓ ⲉ̀ϫⲱⲛ: ⲛ̀ⲧⲉϥⲭⲁ ⲛⲉⲛⲛⲟⲃⲓ ⲛⲁⲛ ⲉ̀ⲃⲟⲗ.',
   'أسجد تحت قدميك يا سيدتنا كلنا والدة الإله. أطلبي إلى المسيح عنا، ليغفر لنا خطايانا.',
   "Asgod taht qadamaykee ya sayyedatana kollena waledat el-elah. Otlobee ela el-Maseeh 'anna, leyaghfer lana khatayana.")]
OUSIO = [dict(kind='heading', cls='sub', en='A Star Shone (Ⲟⲩⲥⲓⲟⲩ ⲁϥϣⲁⲓ)', ar='Ⲟⲩⲥⲓⲟⲩ ⲁϥϣⲁⲓ'),
 R('A star shone in the East; a King was born in Bethlehem. Wise men brought Him gifts; they fell down and worshipped Him.',
   'Ⲟⲩⲥⲓⲟⲩ ⲁϥϣⲁⲓ ϧⲉⲛ ⲛⲓⲙⲁⲛϣⲁⲓ: ⲟⲩⲟⲩⲣⲟ ⲁⲩⲙⲁⲥϥ ϧⲉⲛ Ⲃⲏⲑⲗⲉⲉⲙ: ϩⲁⲛⲙⲁⲅⲟⲥ ⲁⲩⲉⲛ ϩⲁⲛⲇⲱⲣⲟⲛ ⲛⲁϥ: ⲁⲩϩⲓⲧⲟⲩ ⲉ̀ϧ̀ⲣⲏⲓ ⲁⲩⲟⲩⲱϣⲧ ⲙ̀ⲙⲟϥ.',
   'نجم أشرق في المشارق. ملك ولد في بيت لحم. ومجوس قدموا له قرابين، وخروا وسجدوا له.',
   "Nagm ashraq fel-mashareq. Malek woled fee bayt lahm. Wa magoos qaddamoo lah qarabeen, wa kharroo wa sagadoo lah."),
 dict(kind='heading', cls='sub', en='Paralex: They Offered Him (Ⲁⲩⲓ̀ⲛⲓ ⲛⲁϥ)', ar='باراليكس: Ⲁⲩⲓ̀ⲛⲓ ⲛⲁϥ'),
 R('They offered Him frankincense as God, gold as King, and myrrh telling of His life-giving death.',
   'Ⲁⲩⲓ̀ⲛⲓ ⲛⲁϥ ⲛ̀ⲟⲩⲗⲓⲃⲁⲛⲟⲥ ϩⲱⲥ ⲛⲟⲩϯ: ⲛⲉⲙ ⲟⲩⲛⲟⲩⲃ ϩⲱⲥ ⲟⲩⲣⲟ: ⲛⲉⲙ ⲟⲩϣⲁⲗ ⲉϥϯⲙⲏⲓⲛⲓ ⲉ̀ⲡⲉϥⲙⲟⲩ ⲛ̀ⲣⲉϥⲧⲁⲛϧⲟ.',
   'قدموا له لباناً كإله، وذهباً كملك، ومراً يدل على موته المحيي.',
   "Qaddamoo lah lobanan ka'elah, wa zahaban kamalek, wa morran yadoll 'ala mawteh el-mohyee.")]
nat = rite['seasons']['nativity']['slots']
par, gin = nat['actsResp'][:2], nat['actsResp'][2:]
H = lambda en, ar: dict(kind='heading', cls='sub', en=en, ar=ar)
nat['actsResp'] = [H('Today the Virgin (Ⲏ Ⲡⲁⲣⲑⲉⲛⲟⲥ)', 'Ⲏ Ⲡⲁⲣⲑⲉⲛⲟⲥ')] + par + I_GENESIS + [H('The Virgin Birth (Ⲡⲓϫⲓⲛⲙⲓⲥⲓ)', 'Ⲡⲓϫⲓⲛⲙⲓⲥⲓ')] + gin + GENETHLION + OUSIO

S = rite['seasons']
def put(key, slot, rows, replace=False):
    if not rows: return
    sl = S[key]['slots']
    sl[slot] = rows if replace or slot not in sl else sl[slot] + rows
LORD = ['nayrouz', 'cross', 'theophany', 'circumcision', 'cana', 'temple', 'annunciation', 'egypt', 'transfiguration', 'palm', 'resurrection', 'ascension', 'pentecost']
# ---- incense: verses of the cymbals of the season (after the Adam/Watos opening), their conclusion, doxologies, Gospel response
for k, h in (('nayrouz', 9), ('cross', 39), ('kiahk', 81), ('theophany', 232), ('lentwk', 295), ('lentss', 295), ('resurrection', 523), ('ascension', 616), ('pentecost', 663)): put(k, 'cymb', block(h))
for k in LORD:
    if k in S: put(k, 'cymbEnd', block(0) if False else [{k2: r[k2] for k2 in ('en', 'cop', 'ar', 'ar_lat') if r.get(k2)} for r in BC[1:7]])
DOX = {'nayrouz': [11], 'cross': [42], 'kiahk': [84, 97, 106], 'natparamoun': [84, 97], 'nativity': [174], 'theophany': [238], 'jonah': [285],
       'lentss': [299], 'lentwk': [299, 318], 'resurrection': [530, 539], 'ascension': [530, 620], 'pentecost': [530, 667]}
for k, hs in DOX.items(): put(k, 'doxo', [x for h in hs for x in titled(h)])
put('nativity', 'incGosp', block(187, 'morning'))
put('resurrection', 'incGosp', block(550, 'morning'))
# ---- the liturgy: hymns after the Praxis, Distribution hymns
put('theophany', 'actsResp', block(266), replace=True)
put('resurrection', 'actsResp', titled(561) + block(565) + titled(583) + titled(586) + titled(588) + titled(590), replace=True)
put('ascension', 'actsResp', titled(639) + titled(644) + titled(648), replace=True)
put('pentecost', 'actsResp', titled(675) + titled(688), replace=True)
put('apostlesfast', 'catholic', block(719), replace=True)
put('kiahk', 'dist', titled(163))
put('resurrection', 'dist', titled(610))
put('lentwk', 'dist', titled(488)); put('lentss', 'dist', titled(498))
# St Mary: her feasts, the 21st of each month and her fast
S['maryfeast'] = {'en': 'a Feast of St Mary', 'ar': 'عيد السيدة العذراء', 'slots': {}}
MARY = dict(incGosp=block(742, 'evening') + block(745, 'morning'), gosp=block(748), dist=titled(757) + titled(769) + titled(778))
for k, v in MARY.items(): put('maryfeast', k, v); put('maryfast', k, v, replace=(k == 'gosp'))
open(D + 'rite.json', 'w').write(json.dumps(rite, ensure_ascii=False, indent=2) + '\n')

# ---- slot rows in the services (rows after the place move down; library ranges and headings follow)
def insert(sid, at, rows):
    s = SEC[sid]['rows']; s[at:at] = rows; n = len(rows)
    for did, d in lib['docs'].items():
        if (d.get('parent') or did) != sid or d.get('file') != 'deacon.json': continue
        for key in ('start', 'end'):
            if d.get(key) is not None and d[key] >= at: d[key] += n
SL = lambda *names: [{'kind': 'slot', 'slot': n} for n in names]
INC = SEC['dc-offering-of-incense-vespers-matins']['rows']
def find(rows, pred, after=0): return next(i for i in range(after, len(rows)) if pred(rows[i]))
g = find(INC, lambda r: (r.get('en') or '').startswith('Let us worship our Saviour'))
INC[g]['w'] = 'incGospStd'; insert('dc-offering-of-incense-vespers-matins', g, SL('incGosp'))
c = find(INC, lambda r: r.get('kind') == 'heading' and (r.get('en') or '').startswith('INTRODUCTION TO THE CREED'))
insert('dc-offering-of-incense-vespers-matins', c, SL('doxo'))
e = find(INC, lambda r: (r.get('en') or '').startswith('That we may praise You: with Your Good Father'))
insert('dc-offering-of-incense-vespers-matins', e + 1, SL('cymbEnd'))
o = find(INC, lambda r: r.get('kind') == 'heading' and (r.get('en') or '').startswith('Then continue with the following'))
insert('dc-offering-of-incense-vespers-matins', o + 1, SL('cymb'))
BAS = SEC['dc-liturgy-of-st-basil']['rows']
b = find(BAS, lambda r: (r.get('en') or '').startswith('O Jesus Christ, the Son of God, hear us and have mercy'), find(BAS, lambda r: r.get('slot') == 'ps150'))
insert('dc-liturgy-of-st-basil', b + 1, SL('dist'))
DEA = SEC['dc-basil-deacon']['rows']
b = find(DEA, lambda r: (r.get('en') or '').startswith('O Jesus Christ the Son of God, hear us'), find(DEA, lambda r: r.get('slot') == 'ps150'))
insert('dc-basil-deacon', b + 1, SL('dist'))
for did, d in lib['docs'].items():
    sid = d.get('parent') or did
    if sid in ('dc-offering-of-incense-vespers-matins', 'dc-liturgy-of-st-basil', 'dc-basil-deacon') and d.get('file') == 'deacon.json' and 'heads' in d:
        rows = SEC[sid]['rows']; s0 = d.get('start') or 0; e0 = len(rows) if d.get('end') is None else d['end']
        d['heads'] = [[i - s0, (rows[i].get('en') or rows[i].get('cop') or '').strip()] for i in range(s0, e0) if rows[i].get('kind') == 'heading']
json.dump(dea, open(D + 'deacon.json', 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(lib, open(D + 'library.json', 'w'), ensure_ascii=False, indent=2)
print('ok')
# Later correction (user): on the Nativity these hymns are sung after the Synaxarium, before the Mohayar, not after the Praxis.
# Applied to data/rite.json: seasons.nativity.slots.paralex = actsResp + paralex; actsResp removed.
