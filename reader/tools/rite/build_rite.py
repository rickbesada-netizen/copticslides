"""Fill missing Coptic/Arabic from verified texts already in the library, tag the rows whose use
depends on the day, and write data/rite.json (seasonal responses). Run once on the pre-rite data.

Nothing here composes Coptic: every inserted row is a copy of a row from one of the library's own books.
Row tags read by js/rite.js:  w = when this row is said,  g = its group of alternatives,  kind 'slot' = place for the day's hymns.
"""
import json, re, os, glob, copy, collections, difflib, unicodedata
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data') + '/'
TX = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'book', 'tx') + '/'
load = lambda p: json.load(open(p, encoding='utf-8'))
files = {}
for f in sorted(glob.glob(D + '*.json') + glob.glob(D + 'pascha/*.json')):
    d = load(f)
    if isinstance(d, dict) and isinstance(d.get('sections'), list) and any('rows' in s for s in d['sections']): files[f] = d
SEC = {s['id']: s for d in files.values() for s in d['sections'] if 'rows' in s}
before = {k: copy.deepcopy(s['rows']) for k, s in SEC.items()}
BAS, DEA, INC, GRE, CYR, EXT, SEA = ('dc-liturgy-of-st-basil', 'dc-basil-deacon', 'dc-offering-of-incense-vespers-matins', 'dc-liturgy-of-st-gregory', 'dc-liturgy-of-st-cyril', 'dc-extra-reconciliation-prayers', 'dc-seasonal-responses')
R = {k: s['rows'] for k, s in SEC.items()}
SRC = {'B': BAS, '4': 'pro-4', '3': 'pro-3', '2': 'pro-2', 'A': 'apo-3', 'L': 'lqe-1', 'K': 'lqe-2', 'G': 'glor-stephanos'}
ROLE = {'Priest:': 'PRIEST', 'Deacon:': 'DEACON', 'People:': 'PEOPLE'}
for k, rows in R.items():
    for r in rows:
        if r.get('kind') == 'role' and not r.get('role'): r['role'] = ROLE.get((r.get('en') or '').strip(), 'ALL')
for i, r in enumerate(R[BAS]): r['_o'] = i

def ref(spec):
    out = []
    for part in spec.split():
        a, b = (part[1:].split('-') + [None])[:2]
        for i in range(int(a), int(b or a) + 1):
            x = before[SRC[part[0]]][i]
            assert not x.get('kind') and x.get('cop'), (part, i, x)
            out.append({k: x[k] for k in ('en', 'cop', 'ar') if x.get(k)})
    return out
# ---- 1. prayers without Coptic -> the same prayer from a verified book
MAP = {DEA: {24: 'B65-67', 32: 'B84 B87', 36: 'B92', 40: 'B97', 60: 'B134-135', 61: 'B136', 67: 'B142-143', 73: 'B151', 74: 'B152 B154 B156 B158-162', 80: 'B198-203', 81: '', 82: '',
    176: 'B357-358', 177: 'B359-360', 183: 'B366-369', 187: 'B393', 189: 'B395', 206: 'B409', 233: 'B467-468', 239: 'B474-477', 240: 'B478-480', 244: 'B486-487', 250: 'B499-500', 251: 'B501-504', 252: 'B507-509',
    256: 'B515-516 B518', 262: 'B525 B527 B529', 263: 'B530-532', 264: 'B533-534', 268: 'B539 B541', 288: 'B581-582', 289: 'B583', 295: 'B589-590', 296: 'B591-593', 305: 'B597-598', 306: 'B599', 307: 'B602-603', 308: 'B600', 309: 'B601', 310: '',
    328: 'B665-667', 329: 'B668-671', 333: 'B675', 337: 'B679', 347: 'B700-702', 348: 'B703-705', 352: 'B710-712', 353: 'B713-715', 357: 'B719-721', 363: 'B727 B729', 367: 'B734', 371: 'B739 B742', 384: 'B758 B760', 388: 'B765 B768',
    401: 'B784 B786 B788', 405: 'B793 B795 B797', 409: 'B802-803', 417: 'B820', 421: 'B828', 425: 'B834', 431: 'B840-841 B844', 437: 'B851-852 B854', 443: 'B865-866', 449: 'B872', 453: 'B877', 459: 'B884', 461: 'B909', 467: 'B916-919', 468: 'B920-921', 473: 'B926',
    480: 'B933-935', 481: 'B936-937', 482: 'B938', 483: 'B939-940', 484: 'B941-942', 485: 'B944', 486: 'B945', 488: 'B946', 494: 'B969', 495: 'B978', 509: 'B998-999', 513: 'B1005-1006', 520: 'B1013-1015', 543: 'B1042-1045', 544: 'B1046-1049', 545: 'B1050-1052',
    568: 'B1109 B1111', 576: 'B1123', 580: 'B1127', 584: 'B1131', 588: 'B1135', 589: 'B1136-1137', 590: 'B1138-1140', 114: 'B248', 115: 'B250 B252', 116: 'B258'},
  INC: {1: '43-4', 2: '4389', 4: '47-8', 15: '422-23', 16: '424', 22: '430-32', 28: '439', 29: '440-45', 91: '3239-240', 98: '3247-248', 99: '3249-251', 100: '3252-254', 101: '3255-257', 104: '4376', 105: '4377', 106: '4378-379', 107: '4380',
    110: '2586-587', 116: '2593-594', 117: '2595-596', 118: '2597-598', 123: '2603', 129: '2609-610', 130: '2611-613', 134: '3262', 140: '3268-270', 141: '3271-272', 142: '3273-275', 151: '4376', 152: '4377', 153: '4378-379', 154: '4380', 156: '4383-385', 157: '4386-387', 158: '4388-389',
    166: '4492', 167: '4493', 174: '4510', 178: '4514', 182: '4518', 186: '4522', 199: '4214-215', 200: '4216', 206: '4222-224', 210: 'B393', 212: 'B395', 229: 'B409', 250: '4287-288', 254: '4294 4307 4309', 260: 'B499 2661', 270: '2645', 276: '2652-654', 277: '2655-656', 281: '4345',
    287: '4352 4354 4356-357', 288: '4358-360', 289: '4361-362', 293: '4367 4369', 295: '47-8', 302: 'A822-823', 303: 'A824-826', 304: 'A827', 305: 'A828-829', 324: 'G314-317', 325: 'G318-320', 326: 'G321-323', 327: 'G324-325', 332: 'G338-339', 334: '47-8'},
  CYR: {19: 'B624', 30: 'B624', 33: 'A120-122', 37: 'B602-603', 58: 'B673', 62: 'B677', 73: 'B699', 90: 'B731', 94: 'B736', 96: 'B739 B742', 109: 'B758 B760', 111: 'B762', 113: 'B765', 126: 'B784 B786 B788', 128: 'B790', 130: 'B793 B795 B797', 132: 'B799-800', 137: 'K53', 141: '4526', 159: 'B820',
    203: 'B468', 205: 'B470', 211: 'L436', 226: 'B499-504', 242: 'L302', 256: '4333', 260: '4337-338', 264: '4526', 277: '2645', 279: '2647', 283: '2652-654', 284: '2655-656', 288: '3262', 290: 'B296', 294: 'B301-303', 295: 'B304-305', 296: 'B306-308', 316: '3247-249', 321: 'B1006'},
  EXT: {2: 'B628-631', 3: 'B632-634', 9: 'B635-637', 27: 'B591-592', 33: 'K106-107'}}
# the day's alternatives, tagged on the old row numbers (copied onto whatever replaces the row)
def tag(sec, idx, **kw):
    for i in idx: R[sec][i].update(kw)
rg = lambda a, b: range(a, b + 1)
slot = collections.defaultdict(list)   # (sec, after old index) -> slots
# St Basil
tag(BAS, [72, 76, 79, 221, 224, 226], g='alt', w='never'); tag(BAS, [74, 75], g='offertory', w='annual'); tag(BAS, [77, 78], g='offertory', w='fast'); tag(BAS, [80, 81], g='offertory', w='lent')
tag(BAS, [223], g='censer', w='cAnnual'); tag(BAS, [225], g='censer', w='cFast'); tag(BAS, [227], g='censer', w='lent')
tag(BAS, rg(18, 22), w='feastish'); tag(BAS, [165], w='lent'); tag(BAS, rg(290, 310), w='notSunFeast')
tag(BAS, [313], w='actsStd'); tag(BAS, [341, 342, 343], w='trisStd'); tag(BAS, [450, 451, 452], w='gospStd'); tag(BAS, [448], w='never'); tag(BAS, [453], w='never')
tag(BAS, [597, 598], w='adamStd'); tag(BAS, rg(599, 603), w='adamEnd'); tag(BAS, [594], w='never'); tag(BAS, [687, 689], w='watosStd'); tag(BAS, [688], w='watosStd', sub='bless'); tag(BAS, [686], w='watosStd'); tag(BAS, rg(690, 696), w='never')
tag(BAS, [885, 886, 893, 900, 907, 914], w='never'); tag(BAS, rg(887, 892), w='waters', g='creation'); tag(BAS, rg(894, 899), w='seeds', g='creation'); tag(BAS, rg(901, 906), w='air', g='creation'); tag(BAS, rg(908, 913), w='never')
tag(BAS, rg(957, 967), w='never'); tag(BAS, [1225], w='notCovenant'); tag(BAS, rg(1230, 1232), w='covenant'); tag(BAS, [1251], sub='bless'); tag(BAS, [1271, 1272], w='sunday'); tag(BAS, [1273], w='feastfast'); tag(BAS, [1205], w='never')
for a, n in ((227, 'fay'), (229, 'i:mary'), (230, 'i:angels'), (231, 'i:apostles'), (232, 'i:mark'), (234, 'i:martyrs'), (270, 'catholic'), (313, 'acts'), (335, 'actsResp'), (340, 'tris'), (425, 'psalm'), (452, 'gosp'), (596, 'adam'), (1188, 'ps150'), (1250, 'concl')): slot[BAS, a].append(n)
PRE = re.compile(r'^\*?\s*(?:(?:if|in the presence of|after reading the psalm, the deacon says the following if)\b.*(?:pope|bishop|metropolitan)|said by the pope)', re.I)
def prelates(rows):
    i = 0
    while i < len(rows):
        r = rows[i]
        if r.get('kind') == 'rubric' and PRE.match(r.get('en') or '') and not r.get('w'):
            r['w'] = 'prelate'; one = (r['en'] or '').lower().startswith(('*', 'said')); j = i + 1
            if not one:
                if j < len(rows) and rows[j].get('kind') == 'role': rows[j]['w'] = 'prelate'; j += 1
                while j < len(rows) and not rows[j].get('kind') and not re.match(r'and for our orthodox', rows[j].get('en') or '', re.I): rows[j]['w'] = 'prelate'; j += 1
            i = j
        else: i += 1
prelates(R[BAS]); tag(BAS, [247, 248, 257, 258], w='prelate')
# deacon book
tag(DEA, [28], g='offertory', w='annual'); tag(DEA, [29, 88, 89], w='never'); tag(DEA, [30], g='offertory', w='fast'); tag(DEA, [77, 78, 84, 85, 103, 113, 114, 115, 116, 124, 219, 220, 309, 310], w='prelate')
tag(DEA, [87], g='censer', w='cAnnual'); tag(DEA, [90], g='censer', w='cFast'); tag(DEA, [94, 99, 100, 134, 135, 216, 217, 218], w='saints'); tag(DEA, rg(144, 160), w='saints'); tag(DEA, [133], w='actsStd'); tag(DEA, rg(162, 164), w='trisStd'); tag(DEA, [214, 215], w='gospStd'); tag(DEA, [305], w='adamStd'); tag(DEA, rg(306, 308), w='adamEnd'); tag(DEA, [342, 343], w='watosStd')
for a, n in ((90, 'fay'), (92, 'i:mary'), (93, 'i:angels'), (95, 'i:apostles'), (97, 'i:mark'), (98, 'i:martyrs'), (125, 'catholic'), (135, 'acts'), (143, 'actsResp'), (161, 'tris'), (204, 'psalm'), (215, 'gosp'), (304, 'adam'), (597, 'ps150')): slot[DEA, a].append(n)
# offering of incense
tag(INC, rg(32, 34), g='cymbals', w='watos'); tag(INC, rg(35, 39), g='cymbals', w='adam'); tag(INC, [45, 51, 53, 54], w='saints'); tag(INC, [56], sub='verb'); tag(INC, [57], w='never'); tag(INC, rg(58, 80), w='nativity'); tag(INC, rg(109, 120), w='notSaturday'); tag(INC, rg(133, 144), w='offering'); tag(INC, rg(121, 132), w='notSunFeast')
tag(INC, rg(146, 149), w='morning'); tag(INC, rg(150, 154), w='evening'); tag(INC, [313], sub='bless'); tag(INC, rg(316, 322), w='prelate'); slot[INC, 311].append('concl')

counts = collections.Counter()
newrows, remap = {}, {}
for sec in (BAS, DEA, INC, CYR, EXT):
    out, mp = [], {}
    for i, r in enumerate(R[sec]):
        mp[i] = len(out); m = MAP.get(sec, {}).get(i); keep = {k: r[k] for k in ('w', 'g', 'sub') if k in r}
        if m is None: out.append(r)
        else:
            assert not r.get('cop') or sec == CYR or i in (114, 115, 116), (sec, i)
            got = ref(m)
            for x in got: out.append(dict(x, **keep)); counts[sec] += 1
        if sec == DEA and i == 30: out += [dict(x, g='offertory', w='lent') for x in ref('B80-81')]
        if sec == DEA and i == 90: out += [dict(x, g='censer', w='lent') for x in ref('B227')]
        for n in slot.get((sec, i), []): out.append({'kind': 'slot', 'slot': n})
    mp[len(R[sec])] = len(out); newrows[sec], remap[sec] = out, mp
# St Gregory: the printed book (pp. 253-296) replaces the first part; the rest keeps the deacon book, filled where the prayer is shared
tx = []
for p in range(253, 297):
    for x in load(TX + 'p%03d.json' % p):
        x = {k: v for k, v in x.items() if v not in (None, '')}; x['pg'] = p
        if x.get('kind') == 'role': x['role'] = ROLE[x['en'].strip()]
        tx.append(x)
tx.pop(); tx += [dict(x) for x in ref('B918-921')]           # p. 296 breaks off inside this prayer; it is the one in St Basil
tx += [{'kind': 'role', 'role': 'PEOPLE'}, ref('B923')[0]]
prelates(tx); cre = None
for x in tx:
    e = x.get('en') or ''
    if x.get('kind') == 'rubric':
        cre = 'waters' if e.startswith('From Paoni 12') else 'seeds' if e.startswith('From Paapi 10') else 'air' if e.startswith('From Tobi 11') else 'never' if e.startswith('The three prayers') else None
        if cre or e.startswith('After any one of these three'): x['w'] = 'never'
    elif cre: x['w'] = cre; x.update({} if cre == 'never' else {'g': 'creation'})
# the deacon book's optional verses for this place ("if praying the Saint Basil Liturgy") are kept; shown with every option
at = next(i for i, x in enumerate(tx) if (x.get('en') or '').startswith('Grant Your people oneness')) - 1
tx[at:at] = [dict(r, w='never') for r in R[GRE][229:238]]
GMAP = {273: '2661', 283: 'B934-935', 284: 'B936-937', 285: 'B938-939', 286: 'B940-941', 287: 'B942 B944', 288: 'B945-946', 303: 'B1006'}
tail, gm = [], {}
for i in range(249, 337):
    r = R[GRE][i]; gm[i] = len(tx) + len(tail); e = r.get('en') or ''
    if r.get('kind') == 'heading' and 'Basilian Mass Page' in e: continue
    if e.startswith('CONGREGATION : ( Lord have mercy'):
        three = 'x3' in e or r is R[GRE][271]; tail += [{'kind': 'role', 'role': 'PEOPLE'}, dict(ref('B837' if False else 'B923')[0])]
        if three: tail[-1] = {k: ' '.join([v] * 3) for k, v in tail[-1].items()}
        continue
    if i == 259: r = dict(r, en='Help to the widows; those in poverty, give them with abundance.')
    tail += ref(GMAP[i]) if i in GMAP else [r]
h = lambda t: next(i for i, x in enumerate(tx) if x.get('kind') == 'heading' and x['en'] == t)
heads_g = {'rec': 0, 'ana': h('The Anaphora'), 'inst': h('The Institution Narrative'), 'lit': h('The Short Litanies')}
newrows[GRE] = tx + tail; gm[337] = len(newrows[GRE])
first = {0: 0, 18: heads_g['ana'], 74: heads_g['inst'], 142: heads_g['lit']}
first[238] = next(i for i, x in enumerate(tx) if (x.get('en') or '').startswith('Grant Your people oneness')) - 1
remap[GRE] = {**{i: None for i in range(337)}, **first, **gm}
for k, v in newrows.items(): SEC[k]['rows'] = v; R[k] = v

# ---- 2. exact repeats elsewhere (same speaker, same words), then Arabic from identical Coptic
STRIP = re.compile(r'[^a-z0-9 ]+')
ne = lambda s: ' '.join(STRIP.sub(' ', (s or '').lower().replace('’', '').replace('‘', '').replace('pantokrator', 'pantocrator').replace('honour', 'honor').replace('saviour', 'savior')).split())
ABB = [('ⲡϭ̅ⲥ̅', 'ⲡϭⲟⲓⲥ'), ('ϭ̅ⲥ̅', 'ϭⲟⲓⲥ'), ('ⲡⲭⲥ̅', 'ⲡⲓⲭⲣⲓⲥⲧⲟⲥ'), ('ⲭⲥ̅', 'ⲭⲣⲓⲥⲧⲟⲥ'), ('ⲓⲏⲥ̅', 'ⲓⲏⲥⲟⲩⲥ'), ('ⲫϯ', 'ⲫⲛⲟⲩϯ'), ('ⲉⲑ̅ⲩ̅', 'ⲉⲑⲟⲩⲁⲃ'), ('ⲁⲗ̅', 'ⲁⲗⲗⲏⲗⲟⲩⲓⲁ'), ('ⲡⲛ̅ⲁ̅', 'ⲡⲛⲉⲩⲙⲁ'), ('ⲡⲛⲁ̅', 'ⲡⲛⲉⲩⲙⲁ')]
def nc(s):
    s = (s or '').lower().replace('̀', '')
    for a, b in ABB: s = s.replace(a, b)
    return ''.join(ch for ch in s if 'Ⲁ' <= ch <= '⳿' or ch in 'ϣϥϧϩϫϭϯ')
byen, bycop, copen = {}, {}, {}
GOOD = [BAS, 'pro-4', 'pro-3', 'pro-2', 'apo-3', 'apo-2', 'apo-1', 'lqe-1', 'lqe-2', 'bap-3', GRE] + [k for k in R if k.startswith(('glor', 'mp-', 'res-', 'pro', 'apo', 'bap'))]
for k in GOOD:
    role = None
    for r in R.get(k, []):
        if r.get('kind') == 'role': role = r.get('role')
        if r.get('kind') or r.get('w') == 'never': continue
        if r.get('cop') and r.get('ar') and '...' not in r['cop'] and '…' not in r['cop']:
            c = nc(r['cop'])
            if len(c) >= 4: bycop.setdefault(c, r['ar'])
            if len(c) >= 8 and r.get('en') and not r.get('w'): copen.setdefault(c, r['en'])
            if r.get('en') and len(c) >= 4 and len(r['cop']) > .3 * len(r['en']): byen.setdefault((role, ne(r['en'])), r)
keys = collections.defaultdict(list)
for c in bycop: keys[c[:5]].append(c)
def arab(c):
    if c in bycop: return bycop[c]
    if len(c) < 12: return None
    best = max(((difflib.SequenceMatcher(None, c, k, autojunk=False).ratio(), k) for k in keys[c[:5]] if abs(len(k) - len(c)) < .12 * len(c)), default=(0, 0))
    return bycop[best[1]] if best[0] >= .93 else None
for k, rows in R.items():
    role = None
    for r in rows:
        if r.get('kind') == 'role': role = r.get('role')
        if r.get('kind') or r.get('cop_img'): continue
        if r.get('en') and not r.get('cop') and len(ne(r['en'])) >= 4:
            s = byen.get((role, ne(r['en'])))
            if s: r['cop'] = s['cop']; r.setdefault('ar', s['ar']); r['ar'] = r['ar'] or s['ar']; counts['exact'] += 1
        if r.get('cop') and not r.get('en') and k.startswith('dc-') and nc(r['cop']) in copen: r['en'] = copen[nc(r['cop'])]; counts['english'] += 1
        if r.get('cop') and not r.get('ar') and k.startswith('dc-'):
            a = arab(nc(r['cop']))
            if a: r['ar'] = a; counts['arabic'] += 1

# ---- 3. seasonal responses, from the Seasonal Responses book
S = R[SEA]
def pick(*ix, **kw):
    return [dict({k: S[i][k] for k in ('en', 'cop', 'ar') if S[i].get(k)}, **kw) for i in ix]
FULL = {'glory': 21}
def seas(en, ar, **sl): return dict(en=en, ar=ar, **sl)
std = lambda **k: k
T = {
 'nayrouz': seas('Coptic New Year', 'عيد النيروز', acts=[16], psalm=[18], gosp=[20, 21], ps150=[23], concl=[25]),
 'john': seas('St John the Baptist', 'القديس يوحنا المعمدان', angels=[29], acts=[31], gosp=[34], keep=['acts', 'gosp']),
 'cross': seas('Feast of the Cross', 'عيد الصليب', fay=[38, 39], martyrs=[42], acts=[44], psalm=[47], gosp=[49], concl=[52]),
 'kiahk': seas('Month of Kiahk', 'شهر كيهك', mary=[65], angels=[67, 68, 69], psalm=[82], concl=[96]),
 'raphael': seas('Archangel Raphael', 'رئيس الملائكة رافائيل', mary=[100], acts=[102], gosp=[104], keep=['acts', 'gosp']),
 'natparamoun': seas('Nativity Paramoun', 'برامون الميلاد', mary=[65], acts=[109], gosp=[112, 90], concl=[147], keep=['acts']),
 'nativity': seas('Feast of the Nativity', 'عيد الميلاد المجيد', angels=[121], acts=[124], actsResp=[127, 128, 129, 130, 131, 132], tris=[134], psalm=[137], gosp=[139, 141, 142], ps150=[145], concl=[147], keep=['acts']),
 'circumcision': seas('Circumcision of the Lord', 'عيد الختان', psalm=[150], gosp=[152, 153], ps150=[155]),
 'theophany': seas('Feast of Theophany', 'عيد الغطاس المجيد', angels=[158], acts=[160], tris=[164], psalm=[167], gosp=[169, 170, 171], ps150=[174], concl=[176]),
 'cana': seas('Wedding at Cana', 'عرس قانا الجليل', acts=[179], psalm=[181], gosp=[183, 21]),
 'souriel': seas('Archangel Souriel', 'رئيس الملائكة سوريال', mary=[189], acts=[191], gosp=[194], keep=['acts', 'gosp']),
 'jonah': seas('Jonah’s Fast', 'صوم يونان', apostles=[197]),
 'temple': seas('Entry of the Lord into the Temple', 'دخول المسيح الهيكل', psalm=[208], gosp=[210, 21], ps150=[214], concl=[216]),
 'lentss': seas('Great Lent, Saturdays and Sundays', 'سبوت وآحاد الصوم الكبير', acts=[220], actsResp=[223, 224, 225, 226, 227, 228], gosp=[230, 90], ps150=[235], concl=[237]),
 'lentwk': seas('Great Lent, weekdays', 'أيام الصوم الكبير', concl=[237]),
 'annunciation': seas('Feast of the Annunciation', 'عيد البشارة المجيد', mary=[241], acts=[244], psalm=[246], gosp=[248], ps150=[250], concl=[252], keep=['acts']),
 'palm': seas('Palm Sunday', 'أحد الشعانين', acts=[255], actsResp=[258, 259, 260, 261, 262], psalm=[270], gosp=[273, 274, 275, 276], ps150=[278], concl=[278]),
 'resurrection': seas('the Resurrection', 'القيامة المجيدة', mary=[283], apostles=[285], acts=[287], actsResp=[290, 291, 292], tris=[330], psalm=[336], gosp=[338, 21], ps150=[345], concl=[346]),
 'ascension': seas('the Ascension', 'الصعود المجيد', mary=[361], apostles=[363], acts=[365], actsResp=[373], tris=[375], psalm=[378], gosp=[379, 21], ps150=[385], concl=[387]),
 'pentecost': seas('Feast of Pentecost', 'عيد العنصرة', mary=[391], apostles=[393], acts=[395], actsResp=[430, 431], tris=[435], psalm=[438], gosp=[440, 21], ps150=[445], concl=[447]),
 'egypt': seas('Entry of the Lord into Egypt', 'دخول المسيح أرض مصر', psalm=[349], gosp=[351, 21], ps150=[355], concl=[357]),
 'apostlesfast': seas('Apostles’ Fast', 'صوم الرسل', catholic=[451, 452, 453, 454], acts=[457], gosp=[461], keep=['acts', 'gosp']),
 'transfiguration': seas('Feast of the Transfiguration', 'عيد التجلي', psalm=[468], gosp=[470, 21], ps150=[474], concl=[476]),
 'maryfast': seas('St Mary’s Fast', 'صوم السيدة العذراء', psalm=[479], gosp=[481, 90]),
 'm29': seas('29th of the Coptic month', 'اليوم التاسع والعشرون من الشهر القبطي', mary=[486, 487], angels=[489], mark=[491], acts=[493, 494, 495], psalm=[497], gosp=[499, 21], ps150=[502, 503, 504], concl=[506]),
}
W = {'1': dict(acts=[74], gosp=[84, 89, 90, 91, 92, 93, 94]), '2': dict(acts=[77], gosp=[84, 89, 90, 91, 92, 93, 94]), '3': dict(acts=[74], gosp=[87, 89, 90, 91, 92, 93, 94]), '4': dict(acts=[79, 77], gosp=[87, 89, 90, 91, 92, 93, 94])}
SL = ('fay', 'mary', 'angels', 'apostles', 'mark', 'martyrs', 'catholic', 'acts', 'actsResp', 'tris', 'psalm', 'gosp', 'ps150', 'concl')
old = before[SEA]
for d in [*T.values(), *W.values()]:
    for s in SL:
        for i in d.get(s, []): assert old[i].get('en') and (old[i].get('en') or '').strip() and not old[i].get('kind'), (s, i, old[i])
def build(d): return {**{k: v for k, v in d.items() if k not in SL}, 'slots': {s: pick(*d[s]) for s in SL if s in d}}
def clean(rows):
    for x in rows:
        x['en'] = re.sub(r'\s*Concluding Prayer :\s*$|\s*Gos(?:pel Response)?\s*:?\s*$', '', x['en']).strip()
rite = {'source': 'Seasonal Responses (Deacon’s Service Book) in this library', 'seasons': {k: build(v) for k, v in T.items()}, 'kiahkWeeks': {k: build(v) for k, v in W.items()}}
rite['seasons']['kiahk']['keep'] = ['acts']
for k in ('1', '2', '3'): pass
for g in (rite['seasons'], rite['kiahkWeeks']):
    for v in g.values():
        for rows in v['slots'].values(): clean(rows)
tag(SEA, [], w='')
# seasonal doxologies: one season per heading
SD = R['dc-seasonal-doxologies']; cur = None
KEY = [('FEAST OF THE CROSS', 'cross'), ('KIAHK', 'kiahk'), ('NATIVITY FEAST', 'nativity'), ('EPIPHANY', 'theophany'), ('LENT DOXOLOGY ( For W', 'lentwk'), ('LENT DOXOLOGY (For S', 'lentss'), ('PALM SUNDAY', 'palm'), ('RESURRECTION', 'resurrection|ascension|pentecost'), ('Circumcision', 'circumcision'), ('Saint Jonah', 'jonah'), ('Transfiguration', 'transfiguration')]
for i, r in enumerate(SD):
    if r.get('kind') == 'heading' and i: cur = next((v for k, v in KEY if k.lower() in r['en'].lower()), cur)
    if i == 0 or cur is None: r['w'] = 'never'
    else: r['w'] = 'season:' + cur

# ---- 4. write back: rows, library slices and headings, scripture row numbers
for k, rows in R.items():
    for r in rows: r.pop('_o', None)
L = load(D + 'library.json')
def heads(rows, s, e):
    e = len(rows) if e is None else e
    return [[i - s, (rows[i].get('en') or rows[i].get('cop') or '').strip()] for i in range(s, e) if rows[i].get('kind') == 'heading']
for did, d in L['docs'].items():
    sec = d.get('parent') or did
    if sec not in remap: continue
    if d.get('parent'):
        for key in ('start', 'end'):
            if d.get(key) is not None:
                v = remap[sec][d[key]]; assert v is not None, (did, key, d[key]); d[key] = v
    d['heads'] = heads(R[sec], d.get('start') or 0, d.get('end'))
J = load(D + 'scripture.json')
for e in J:
    if e['doc'] in remap: e['row'] = remap[e['doc']][e['row']] or 0
save = lambda p, o, **k: json.dump(o, open(p, 'w', encoding='utf-8'), ensure_ascii=False, **k)
for f, d in files.items(): save(f, d, separators=(',', ':'))
save(D + 'library.json', L, indent=1); save(D + 'scripture.json', J, separators=(',', ':')); save(D + 'rite.json', rite, separators=(',', ':'))
print(dict(counts))
def st(rows):
    q = [x for x in rows if not x.get('kind') and x.get('en')]; return len(q), sum(not x.get('cop') for x in q), sum(not x.get('ar') for x in q)
for k in R:
    if k.startswith(('dc-', 'ag-')): print(k, 'rows/noCoptic/noArabic before', st(before[k]), 'after', st(R[k]))
