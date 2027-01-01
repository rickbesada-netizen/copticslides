"""Agpeya: the Veil and the Midnight Prayer rebuilt in their proper order with every psalm written out (the printed book
only refers to them by page), and the Arabic of the Agpeya added beside the English through the whole book.

Arabic: as printed in the Arabic Agpeya (github.com/michaelfarah27/AgpeyaXMLFiles, one file per hour).
English: the app's own text (the C.O.P.T. Sydney Agpeya, NKJV psalms); a prayer the English book only gives once is
copied from where it first appears. Run from reader/:  python3 tools/agpeya_arabic.py <dir with the Arabic XML files>
"""
import json, re, copy, sys, os

SRC = sys.argv[1] if len(sys.argv) > 1 else '/tmp/agp/michaelfarah27_AgpeyaXMLFiles'
P = os.path.join(os.path.dirname(__file__), '..', 'data', 'agpeya.json')
A = json.load(open(P))
AR_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
GLORY_AR = 'المجد للآب والابن والروح القدس، الآن وكل أوان وإلى دهر الدهور. آمين.'
NOW_AR = 'الآن وكل أوان وإلى دهر الدهور. آمين.'
# the printed book lets the next hour's title page spill into the hour before it (and into the psalms copied from there)
SPILL = re.compile(r'^(The (First|Third|Sixth|Ninth|Eleventh|Twelfth) Hour$|\((Prime|Terce|Sext|None|Compline|Morning Prayer|Sunset Prayer|Prayer Before Sleeping|Special for Monks)\)$|Instituted to commemorate|The Prayer of the (Eleventh|Twelfth) Hour$|The Prayer of the Veil$|Midnight Prayer$)')
_inst = {}
for _si in range(1, 7):
    _s = A['sections'][_si]; keep = []; _hour = None
    for i, r in enumerate(_s['rows']):
        en = r.get('en', '').strip()
        if i > 8 and r.get('kind') == 'rubric' and en == 'The Lord’s Prayer Page 1': continue
        if i > 3 and r.get('kind') != 'heading' and SPILL.search(en):
            m = re.match(r'The (Eleventh|Twelfth) Hour$', en)
            if m: _hour = {'Eleventh': 5, 'Twelfth': 6}[m.group(1)]
            if en.startswith('Instituted') and _hour: _inst.setdefault(_hour, r)   # that hour's own note
            continue
        keep.append(r)
    _s['rows'] = keep
for _si, r in _inst.items():
    rows = A['sections'][_si]['rows']
    if not any(x.get('en', '').startswith('Instituted') for x in rows[:4]): rows.insert(2, r)


def prayers(name):
    x = open(os.path.join(SRC, 'Arabic-%s.xml' % name), encoding='utf-8').read()
    out = []
    for t, c in re.findall(r'<prayer>\s*<title>(.*?)</title>\s*<content>(.*?)</content>', x, re.S):
        ps = [re.sub(r'\s+', ' ', re.sub(r'([\.،])(?=[\u0600-\u06FF])', r'\1 ', p.replace('¨', '').replace('\u200d', ''))).strip() for p in re.split(r'\n\s*\n', c)]
        out.append((t.strip(), [p for p in ps if p]))
    return out


def psalm_no(title):
    m = re.match(r'مزمور\s*([٠-٩0-9]+)', title)
    return int(m.group(1).translate(AR_DIGITS)) if m else None


def part_no(title):
    m = re.search(r'الجز[^\s٠-٩0-9]*\s*([٠-٩0-9]+)', title)
    return int(m.group(1).translate(AR_DIGITS)) if m else None


def coptic_no(h):
    m = re.match(r'Psalm (\d+)(?::[\d\-]+)?(?:\s*\((\d+)\))?', h or '')
    return int(m.group(2) or m.group(1)) if m else None


def units(s):
    """Arabic split at sentence ends (then at commas if a piece is still long)"""
    u = [x.strip() for x in re.split(r'(?<=[\.؟!:؛])\s+', s) if x.strip()]
    return u


def spread(ar_paras, rows):
    """put the Arabic beside the English rows, in proportion to the length of the English"""
    tx = [r for r in rows if not r.get('kind') and r.get('en')]
    if not tx or not ar_paras: return
    if len(ar_paras) == len(tx):
        for r, a in zip(tx, ar_paras): r['ar'] = a
        return
    u = [x for p in ar_paras for x in units(p)]
    if len(u) < len(tx):  # too few sentences: split at commas
        u = [y.strip() for x in u for y in re.split(r'(?<=،)\s+', x) if y.strip()]
    el = [len(r['en']) for r in tx]; tot_e = sum(el); al = [len(x) for x in u]; tot_a = sum(al)
    out = [[] for _ in tx]; k = 0; acc_a = 0; acc_e = 0
    for i, r in enumerate(tx):
        acc_e += el[i]
        target = tot_a * acc_e / tot_e
        left_rows = len(tx) - i - 1
        while k < len(u) and (not out[i] or (acc_a + al[k] / 2 <= target and len(u) - k > left_rows)):
            out[i].append(u[k]); acc_a += al[k]; k += 1
    out[-1] += u[k:]
    for r, a in zip(tx, out): r['ar'] = ' '.join(a)


def clean(rows):
    """join back text that the printed book split into the 'Glory be to You O Lover of mankind' lines"""
    out = []
    for r in rows:
        r = dict(r)
        if r.get('kind') == 'rubric' and out and not out[-1].get('kind') and 'lover of mankind' in r.get('en', '').lower():
            joined = out[-1]['en'].rstrip() + ' ' + r['en'].strip()
            m = re.search(r'Glory be to You,? O’? ?lover of mankind', joined, re.I)
            if m:
                out[-1]['en'] = joined[:m.start()].strip()
                out.append({'kind': 'rubric', 'en': 'Glory be to You, O Lover of mankind. (Thoksa si philanthrope)', 'ar': 'المجد لك يا محب البشر. (ذوكصا سي فيلانثروبي)'})
                continue
        if not r.get('kind') and out and not out[-1].get('kind') and out[-1].get('en') and re.match(r'[a-z]', r.get('en', '')):
            out[-1]['en'] = out[-1]['en'].rstrip() + ' ' + r['en'].strip()   # a line the book broke in mid-sentence
            continue
        out.append(r)
    return out


def segment(rows, j):
    seg = []
    for x in rows[j + 1:]:
        if x.get('kind') == 'heading': break
        seg.append(x)
    return seg


# ---- English psalms, as the hours print them ----
LIB = {}
for si in range(1, 9):
    rows = A['sections'][si]['rows']
    for j, r in enumerate(rows):
        if r.get('kind') == 'heading':
            n = coptic_no(r.get('en'))
            if n is not None and n not in LIB:
                LIB[n] = (r['en'], clean(segment(rows, j)))
# Psalm 119 (118) in its 22 parts
PARTS = {}
h, seg = LIB[118]; cur = None
for r in seg:
    m = re.match(r'(\d+)\.\s', r.get('en', '')) if not r.get('kind') else None
    if m: cur = int(m.group(1)); PARTS[cur] = []
    if cur and not (r.get('kind') == 'rubric' and r.get('en') == 'Alleluia.'): PARTS[cur].append(r)


def psalm_rows(n, ar):
    h, seg = LIB[n]
    rows = [{'kind': 'heading', 'cls': 'sub', 'en': h, 'ar': 'مزمور %s' % str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))}] + copy.deepcopy(seg)
    spread(ar, rows)
    return rows


def part_rows(p, ar):
    rows = copy.deepcopy(PARTS[p])
    spread(ar, [r for r in rows if r.get('kind') != 'rubric'])
    for r in rows:
        if r.get('kind') == 'rubric' and 'lover of mankind' in r['en'].lower(): r['ar'] = 'المجد لك يا محب البشر. (ذوكصا سي فيلانثروبي)'
    return rows


def T(en, ar, kind=None, **kw):
    r = {'en': en, 'ar': ar}
    if kind: r['kind'] = kind
    r.update(kw); return r


print('psalms', len(LIB), 'parts', len(PARTS))


# ================= the Midnight Prayer =================
def build_midnight():
    S = A['sections'][8]; old = S['rows']; pr = prayers('MidnightPrayers')
    if old and old[0].get('_built'): return
    E = lambda j: copy.deepcopy(old[j])
    def holy(p):
        rows = [T('Holy Holy Holy', 'قدوس قدوس قدوس', 'heading', cls='sub')] + [E(j) for j in (103, 104, 105, 106)]
        rows[1]['ar'], rows[2]['ar'] = '', ''
        spread([p[1][0]], rows[1:3]); rows[3]['ar'] = p[1][1]; rows[4]['ar'] = p[1][2]
        return rows
    def litanies(p, en_rows):
        lit = [x for x in p[1] if not x.startswith('كير')]
        out = [E(88)]
        for i, (r, a) in enumerate(zip(en_rows, lit)):
            r = copy.deepcopy(r); r['ar'] = a; out.append(r)
        out.append(dict(E(101), ar='كيرياليسون (٤١ مرة)'))
        return out
    def gospel(ref_en, ref_ar, who_en, who_ar, text_rows, p):
        rows = [T('The Gospel', 'الإنجيل', 'heading', cls='sub'), T(ref_en, ref_ar),
                T('A reading from the Holy Gospel according to Saint %s. May his blessings be with us all. Amen.' % who_en,
                  'فصل شريف من الإنجيل المقدس بحسب القديس %s البشير، بركاته علينا. آمين.' % who_ar)]
        tr = [copy.deepcopy(r) for r in text_rows]; spread(p[1], tr)
        return rows + tr
    glory_fix = lambda r: dict(r, ar=GLORY_AR if r['en'].startswith('Glory be to the Father') else NOW_AR) if r['en'].startswith(('Glory be to the Father', 'Now and forever')) else r
    first_lit = [old[j] for j in (89, 91, 93, 95, 97, 99, 100)]
    rows = [dict(E(0), ar='صلاة نصف الليل', _built=1), dict(E(1)), T('Midnight Prayer', 'صلاة نصف الليل', 'heading'),
            T('The worshipper prays the Introductory Prayer: the Lord’s Prayer, the Prayer of Thanksgiving and Psalm 51 (50).',
              'يبدأ المصلي بمقدمة كل ساعة: الصلاة الربانية، وصلاة الشكر، والمزمور الخمسين.', 'rubric'),
            dict(E(8), ar=pr[3][1][0])]
    rows += psalm_rows(133, pr[4][1])
    x = [E(11), E(12)]; spread(pr[5][1], x); rows += x
    x = [E(13), E(14), E(15)]; spread(pr[6][1], x); rows += x
    rows += [T('“Our Father, who art in heaven…”', 'أبانا الذي في السموات...', 'rubric'),
             T('First Service', 'الخدمة الأولى', 'heading'), dict(E(18), ar=pr[7][1][0]),
             T('The worshipper prays the following psalms:', 'ثم يصلي المزامير الآتية:', 'rubric')]
    for k in range(8, 16): rows += psalm_rows(psalm_no(pr[k][0]), pr[k][1])
    rows.append(T('Psalm 119 (118)', 'مزمور ١١٨', 'heading', cls='sub'))
    for k in range(16, 38): rows += part_rows(part_no(pr[k][0]), pr[k][1])
    rows.append(T('Alleluia.', 'هلليلويا.', 'rubric'))
    rows += gospel('(Matthew 25:1-13)', '(متى ٢٥: ١-١٣)', 'Matthew', 'متى', [old[j] for j in (85, 86, 87)], pr[38])
    rows += litanies(pr[39], first_lit)
    rows += holy(pr[40])
    # second service
    rows += [T('Second Service', 'الخدمة الثانية', 'heading'), T('The worshipper prays the following psalms:', 'ثم يصلي المزامير الآتية:', 'rubric')]
    for k in range(41, 51): rows += psalm_rows(psalm_no(pr[k][0]), pr[k][1])
    rows += gospel('(Luke 7:36-50)', '(لوقا ٧: ٣٦-٥٠)', 'Luke', 'لوقا', [old[j] for j in range(109, 115)], pr[51])
    rows += litanies(pr[52], [old[j] for j in (115, 116, 117, 97, 99, 100)])
    rows += holy(pr[53])
    # third service
    rows += [T('Third Service', 'الخدمة الثالثة', 'heading'), T('The worshipper prays the following psalms:', 'ثم يصلي المزامير الآتية:', 'rubric')]
    for k in range(54, 66): rows += psalm_rows(psalm_no(pr[k][0]), pr[k][1])
    g3 = [old[123], dict(old[125], en=old[125]['en'])] + [old[j] for j in (126, 127, 128)]
    rows += gospel('(Luke 12:32-46)', '(لوقا ١٢: ٣٢-٤٦)', 'Luke', 'لوقا', g3, pr[66])
    hk = dict(old[132], en=old[132]['en'].rstrip() + ' ' + old[133]['en'].lstrip())
    rows += litanies(pr[67], [old[129], old[130], old[131], hk, old[99], old[100]])
    rows += holy(pr[68])
    rows += [T('The Song of Simeon', 'تسبحة سمعان الشيخ', 'heading', cls='sub'), T('(Luke 2:29-32)', '(لوقا ٢: ٢٩-٣٢)'), dict(E(134), ar=pr[69][1][0])]
    # the Creed, as the First Hour gives it
    pri = A['sections'][1]['rows']; ci = next(j for j, r in enumerate(pri) if r.get('kind') == 'heading' and r['en'].startswith('The Creed'))
    cr = [T('The Orthodox Creed', 'قانون الإيمان المقدس الأرثوذكسي', 'heading', cls='sub')] + copy.deepcopy(segment(pri, ci)); spread(pr[70][1], cr)
    rows += cr + holy(pr[71])
    ab = [T('Absolution', 'التحليل', 'heading', cls='sub'), E(139), E(140)]; spread(pr[72][1], ab); rows += ab
    cp = [T('Concluding Prayer', 'طلبة تصلى آخر كل ساعة', 'heading', cls='sub'), E(142), E(143), E(144)]; spread(pr[73][1], cp); rows += cp
    pa = next(c for t, c in prayers('OtherPrayers') if 'الكهنة' in t)
    pab = [T('The Priests’ Absolution', 'تحليل الكهنة', 'heading', cls='sub')] + [E(j) for j in range(147, 151)]; spread(pa, pab); rows += pab
    S['rows'] = [glory_fix(r) if not r.get('kind') and r.get('en', '').startswith(('Glory be to the Father', 'Now and forever')) else r for r in rows]
    for r in S['rows']: r.pop('_built', None)
    return S['rows']


# ================= the Prayer of the Veil =================
def build_veil():
    S = A['sections'][7]; old = S['rows']; pr = prayers('VeilPrayers')
    E = lambda j: copy.deepcopy(old[j])
    pri = A['sections'][1]['rows']
    def from_prime(title, ar_paras, ar_head):
        ci = next(j for j, r in enumerate(pri) if r.get('kind') == 'heading' and r['en'].startswith(title))
        rows = [T(pri[ci]['en'], ar_head, 'heading', cls='sub')] + clean(copy.deepcopy(segment(pri, ci)))
        spread(ar_paras, rows); return rows
    rows = [dict(E(0), ar='صلاة الستار'), dict(E(1), ar='(خاصة بالرهبان)'),
            T('The Prayer of the Veil is read daily in the monasteries after the Twelfth Hour and before the Midnight Prayers.', 'تُصلى في الأديرة كل يوم بعد صلاة النوم وقبل صلاة نصف الليل.', 'rubric'),
            T('The worshipper prays the Introductory Prayer: the Lord’s Prayer, the Prayer of Thanksgiving and Psalm 51 (50).', 'يبدأ المصلي بمقدمة كل ساعة: الصلاة الربانية، وصلاة الشكر، والمزمور الخمسين.', 'rubric'),
            dict(E(6), ar=pr[4][1][0]), T('The worshipper prays the following psalms:', 'ثم يصلي المزامير الآتية:', 'rubric')]
    for k in range(5, 33): rows += psalm_rows(psalm_no(pr[k][0]), pr[k][1])
    rows.append(T('Psalm 119 (118)', 'مزمور ١١٨', 'heading', cls='sub'))
    for k in range(33, 36): rows += part_rows(part_no(pr[k][0]), pr[k][1])
    g = [T('The Gospel', 'الإنجيل', 'heading', cls='sub'), T('(John 6:15-23)', '(يوحنا ٦: ١٥-٢٣)'),
         T('A reading from the Holy Gospel according to Saint John. May his blessings be with us all. Amen.', 'فصل شريف من الإنجيل المقدس بحسب القديس يوحنا البشير، بركاته علينا. آمين.')]
    gt = clean([E(j) for j in (22, 23, 24, 25)]); spread(pr[36][1], gt); rows += g + gt
    lit = [x for x in pr[37][1] if not x.startswith('كير')]
    rows.append(E(26)); lrows = []
    for j in range(27, 35):
        r = E(j)
        if r['en'].startswith('Glory be to the Father'): r['ar'] = GLORY_AR
        elif r['en'].startswith('Now and forever'): r['ar'] = NOW_AR
        else: lrows.append(r)
        rows.append(r)
    for r, a in zip(lrows[:len(lit) - 1], lit): r['ar'] = a
    spread(lit[len(lrows[:len(lit) - 1]):], lrows[len(lit) - 1:])   # the book's last paragraph holds the last two
    rows.append(T('Lord have mercy (Kyrie eleison) 41 times.', 'كيرياليسون (٤١ مرة)'))
    rows += from_prime('The Trisagion', pr[38][1] + pr[39][1], 'الثلاث تقديسات')
    rows += from_prime('Introduction To the Creed', pr[40][1], 'بدء قانون الإيمان')
    rows += from_prime('The Creed', pr[41][1], 'قانون الإيمان المقدس الأرثوذكسي')
    rows += [T('“Our Father, who art in heaven…”', 'أبانا الذي في السموات...', 'rubric')]
    ab = [T('Absolution', 'التحليل', 'heading', cls='sub'), E(41), E(42)]; spread(pr[42][1], ab); rows += ab
    S['rows'] = rows
    return rows


# ================= the hours: Prime to Compline, fixed in place =================
KEY = [('تسبحة الملائكة', 'The Gloria', 'تسبحة الملائكة'), ('الثلاث تقديسات', 'The Trisagion', 'الثلاث تقديسات'),
       ('بدء قانون', 'Introduction To the Creed', 'بدء قانون الإيمان'), ('قانون الإيمان', 'The Creed', 'قانون الإيمان المقدس الأرثوذكسي'),
       ('قدوس قدوس', 'Holy Holy Holy', 'قدوس قدوس قدوس'), ('تحليل آخر', 'Another Absolution', 'تحليل آخر'),
       ('التحليل', 'Absolution', 'التحليل'), ('طلبة', 'Concluding Prayer', 'طلبة تصلى آخر كل ساعة'), ('البولس', 'The Pauline', 'البولس')]
INTRO_RUBRIC = T('The worshipper prays the Introductory Prayer: the Lord’s Prayer, the Prayer of Thanksgiving and Psalm 51 (50).',
                 'يبدأ المصلي بمقدمة كل ساعة: الصلاة الربانية، وصلاة الشكر، والمزمور الخمسين.', 'rubric')
AR_NO = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')


def tidy(rows):
    """drop what the printed book repeats at a page turn (the hour's title, 'page' references, the next hour's title)"""
    out = []; first = None
    for i, r in enumerate(rows):
        en = r.get('en', '')
        if r.get('kind') == 'heading':
            if first is None and not coptic_no(en): first = en
            elif en == first or en.startswith('This Page'):
                continue                              # the hour's title again at a page turn
            if coptic_no(en) and out:
                prevh = next((x for x in reversed(out) if x.get('kind') == 'heading'), None)
                if prevh and prevh.get('en') == en: continue   # the same psalm going on after the page turn
        if r.get('kind') == 'rubric' and re.search(r'\bPage \d+|^The Prayer of the (First|Third|Sixth|Ninth|Eleventh|Twelfth)', en) and i > 10:
            continue
        out.append(r)
    return clean(out)


def fill_hour(si, name):
    S = A['sections'][si]; pr = prayers(name)
    rows = tidy(S['rows'])
    # the opening rubrics that point to the Introductory Prayer become one line
    k = next(j for j, r in enumerate(rows) if r.get('kind') == 'rubric' and 'Introductory' in r.get('en', ''))
    e = k
    while e + 1 < len(rows) and rows[e + 1].get('kind') == 'rubric' and re.search(r'Page|Lord’s Prayer|Thanksgiving', rows[e + 1]['en']): e += 1
    rows[k:e + 1] = [copy.deepcopy(INTRO_RUBRIC)]
    heads = [j for j, r in enumerate(rows) if r.get('kind') == 'heading'] + [len(rows)]
    def seg(j): return rows[j + 1:heads[heads.index(j) + 1]]
    used = set()
    def take(cond):
        for i, (t, c) in enumerate(pr):
            if i not in used and cond(t): used.add(i); return t, c
        return None, None
    for j in heads[:-1]:
        h = rows[j]; en = h['en']; n = coptic_no(en); body = seg(j)
        if n is not None:
            t, c = take(lambda t: psalm_no(t) == n)
            h['ar'] = 'مزمور %s' % str(n).translate(AR_NO)
            if c: spread(c, body)
            continue
        if en == 'The Gospel':
            t, c = take(lambda t: 'إنجيل' in t)
            h['ar'] = 'الإنجيل'
            w = next((i for i, r in enumerate(body) if r.get('kind') == 'wc'), len(body))
            g = body[:w]
            if g and g[0]['en'].startswith('('):
                m = re.search(r'\((.*)\)', t or ''); g[0]['ar'] = '(%s)' % m.group(1).replace('إنجيل ', '').replace(' ص ', ' ') if m else ''
            intro = [r for r in g if r['en'].startswith('A reading from')]
            for r in intro:
                who = re.search(r'Saint (\w+)', r['en']); wa = {'John': 'يوحنا', 'Luke': 'لوقا', 'Matthew': 'متى', 'Mark': 'مرقس'}.get(who.group(1) if who else '', '')
                r['ar'] = 'فصل شريف من الإنجيل المقدس بحسب القديس %s البشير، بركاته علينا. آمين.' % wa
            if c: spread(c, [r for r in g if not r['en'].startswith(('(', 'A reading from'))])
            t2, lit = take(lambda t: t.startswith('القطع'))
            lr = [r for r in body[w + 1:] if not r.get('kind')]
            lits = [x for x in (lit or []) if not x.startswith('كير')]; own = []
            for r in lr:
                if r['en'].startswith('Glory be to the Father'): r['ar'] = GLORY_AR
                elif r['en'].startswith('Now and forever'): r['ar'] = NOW_AR
                elif r['en'].startswith('Lord have mercy') and '41' in r['en']: r['ar'] = 'كيرياليسون (٤١ مرة)'
                else: own.append(r)
            if lits:
                for r, a in zip(own[:len(lits) - 1], lits): r['ar'] = a
                spread(lits[len(own[:len(lits) - 1]):], own[len(lits) - 1:])
            continue
        for key, en_h, ar_h in KEY:
            if en.startswith(en_h):
                h['ar'] = ar_h
                t, c = take(lambda t: key in t)
                if en_h == 'The Trisagion':
                    t2, c2 = take(lambda t: t.startswith('السلام لك'))
                    hail = next((i for i, r in enumerate(body) if r.get('en', '').startswith('Hail to')), len(body))
                    if c: spread(c, body[:hail])
                    if c2: spread(c2, body[hail:])
                elif c:
                    for r in body:
                        if r.get('en', '').startswith('Lord have mercy') and '41' in r['en']: r['ar'] = 'كيرياليسون (٤١ مرة)'
                    spread(c, [r for r in body if not (r.get('en', '').startswith('Lord have mercy') and '41' in r['en'])])
                break
    # the opening prayer of the hour ("The Prayer of ... of this blessed day"), and Prime's own beginning
    begin = next((r for r in rows if not r.get('kind') and 'of this blessed day' in r.get('en', '')), None)
    t, c = take(lambda t: t.startswith('بدء'))
    if begin is not None and c: begin['ar'] = ' '.join(c)
    hi = next(j for j, r in enumerate(rows) if r is not begin and 'of this blessed day' not in r.get('en', '') and r.get('kind') == 'heading')
    rows[hi].setdefault('ar', {1: 'صلاة باكر', 2: 'صلاة الساعة الثالثة', 3: 'صلاة الساعة السادسة', 4: 'صلاة الساعة التاسعة', 5: 'صلاة الغروب', 6: 'صلاة النوم'}.get(si, ''))
    if si == 1:
        t, c = take(lambda t: 'هلم نسجد' in t); x = [r for r in rows[:20] if r.get('en', '').startswith(('O’ Come, let us worship', 'Our Lord Jesus Christ, the word'))]
        if c: spread(c, x)
        t, c = take(lambda t: 'إيمان الكنيسة' in t); x = [r for r in rows[:25] if r.get('en', '').startswith('One is God')]
        if c: spread(c, x)
        for r in rows[:25]:
            if r.get('en', '').startswith('(Ephesians'): r['ar'] = '(أفسس ٤: ١-٥) من رسالة معلمنا بولس الرسول إلى أهل أفسس.'
            if r.get('en', '').startswith('From our Orthodox Faith'): r['ar'] = 'من إيمان الكنيسة:'
            if r.get('en', '').startswith('The worshipper then says'): r['ar'] = 'ثم يقول:'
    for r in rows:
        if r.get('kind') == 'rubric' and not r.get('ar') and 'Our Father' in r.get('en', ''): r['ar'] = 'أبانا الذي في السموات...'
    # what the book only points to by page (the Trisagion, the Creed...) is written out, as the First Hour has it
    pri = A['sections'][1]['rows']; add = []
    for i, (t, c) in enumerate(pr):
        if i in used or i <= 3: continue
        for key, en_h, ar_h in KEY:
            if key in t:
                ci = next(j for j, r in enumerate(pri) if r.get('kind') == 'heading' and r['en'].startswith(en_h))
                body = clean(copy.deepcopy(segment(pri, ci)))
                if en_h == 'The Trisagion':
                    hail = next((k for k, r in enumerate(body) if r.get('en', '').startswith('Hail to')), len(body)); body = body[:hail]
                body = [r for r in body if not (r.get('en', '').startswith('Lord have mercy') and '41' in r['en'])]
                for r in body: r.pop('ar', None)
                spread(c, body); add += [T(pri[ci]['en'].rstrip('.'), ar_h, 'heading', cls='sub')] + body; used.add(i); break
        else:
            if t.startswith('السلام لك'):
                ci = next(j for j, r in enumerate(pri) if r.get('kind') == 'heading' and r['en'].startswith('The Trisagion'))
                body = clean(copy.deepcopy(segment(pri, ci))); hail = next((k for k, r in enumerate(body) if r.get('en', '').startswith('Hail to')), len(body))
                body = body[hail:]
                for r in body: r.pop('ar', None)
                spread(c, body); add += body; used.add(i)
    if add:
        hh = next(j for j, r in enumerate(rows) if r.get('kind') == 'heading' and r['en'] == 'Holy Holy Holy')
        rows[hh:hh] = add + [T('Lord have mercy (Kyrie eleison) 41 times.', 'كيرياليسون (٤١ مرة)')]
    S['rows'] = rows
    left = [t for i, (t, c) in enumerate(pr) if i not in used and i > 3]
    return rows, left


# ================= the Introductory Prayer, the Priests' Absolution, the Selected Prayers, titles =================
NOTES = {
 'The First Hour': 'الساعة الأولى', '(Prime)': '(باكر)', '(Morning Prayer)': '(صلاة الصباح)', 'The Third Hour': 'الساعة الثالثة', '(Terce)': '(الساعة الثالثة)',
 'The Sixth Hour': 'الساعة السادسة', '(Sext)': '(الساعة السادسة)', 'The Ninth Hour': 'الساعة التاسعة', '(None)': '(الساعة التاسعة)',
 '(Sunset Prayer)': '(صلاة الغروب)', '(Prayer Before Sleeping)': '(صلاة النوم)',
 'Instituted to commemorate the hour at which our Lord Jesus Christ rose': 'وُضعت تذكاراً للساعة التي قام فيها ربنا يسوع المسيح من بين الأموات. تُصلى في الصباح شكراً لله على بدء يوم جديد، وتمجيداً له على قيامته.',
 'Instituted to commemorate the hour at which our Lord Jesus Christ was condemned': 'وُضعت تذكاراً للساعة التي حُكم فيها على ربنا يسوع المسيح، وفي هذه الساعة أيضاً حلّ الروح القدس على التلاميذ.',
 'Instituted to commemorate the crucifixion': 'وُضعت تذكاراً لصلب ربنا يسوع المسيح.',
 'Instituted to commemorate the hour of death': 'وُضعت تذكاراً لساعة موت ربنا يسوع المسيح بالجسد، وللص اليمين الذي نال نعمة في عينيه.',
 'Instituted to commemorate the time when the body of Jesus': 'وُضعت تذكاراً لإنزال جسد يسوع عن الصليب وتكفينه بالأطياب ولفّه بالأكفان.',
 'Instituted to commemorate the laying down of the body': 'وُضعت تذكاراً لوضع جسد ربنا يسوع المسيح في القبر، ولأنها أيضاً آخر ساعة من حياة الإنسان في يومه، إذ يُعتبر النوم موتاً صغيراً.',
 'Instituted to commemorate the three times': 'وُضعت تذكاراً للمرات الثلاث التي صلّى فيها مخلصنا يسوع المسيح في بستان جثسيماني أثناء آلامه في أسبوع الآلام.',
}


def titles():
    for S in A['sections'][:11]:
        for r in S['rows'][:6]:
            if r.get('ar'): continue
            for k, v in NOTES.items():
                if r.get('en', '').startswith(k): r['ar'] = v; break


def fill_intro():
    S = A['sections'][0]; rows = S['rows']; pr = {t: c for t, c in prayers('FirstHour')}
    rows = [r for r in rows if not r.get('en', '').startswith(('This Page', 'The Prayer of the First Hour'))]
    rows = clean(rows)
    hd = lambda en: next(j for j, r in enumerate(rows) if r.get('kind') == 'heading' and r['en'].startswith(en))
    rows[0]['ar'] = 'مقدمة كل ساعة'
    for r in rows:
        if r.get('en') == 'The Worshipper Prays': r['ar'] = 'يقول المصلي'
    def body(j):
        out = []
        for x in rows[j + 1:]:
            if x.get('kind') == 'heading': break
            out.append(x)
        return out
    first = [r for r in rows[:hd('The Lord')] if not r.get('kind')]
    spread(pr['مقدمة كل ساعة'], first)
    for en, ar_t, ar_h in (('The Lord', 'الصلاة الربانية', 'الصلاة الربانية'), ('The Prayer of Thanksgiving', 'صلاة الشكر', 'صلاة الشكر'), ('Psalm 51', 'المزمور الخمسون', 'المزمور الخمسون')):
        j = hd(en); rows[j]['ar'] = ar_h; spread(pr[ar_t], body(j))
    S['rows'] = rows


def fill_other():
    op = {t: c for t, c in prayers('OtherPrayers')}
    # the Priests' Absolution: the printed book repeats its end before its beginning
    S = A['sections'][9]; rows = S['rows']
    h = next(j for j, r in enumerate(rows) if r.get('kind') == 'heading')
    rows = clean([r for r in rows[h:] if not (r.get('kind') == 'rubric' and r.get('en') == 'Selected Prayers')])
    rows[0]['ar'] = 'تحليل الكهنة'; spread(op['صلاة تحليل الكهنة'], rows[1:]); S['rows'] = rows
    # the Selected Prayers: each once
    S = A['sections'][10]; rows = [r for r in S['rows'] if not re.search(r'\bp\d{3}\b', r.get('en', '')) and r.get('en') != 'Psalms Index']
    out = []; seen = set(); skip = False
    for r in clean(rows):
        if r.get('kind') == 'rubric' and out and not out[-1].get('kind'):
            out[-1]['en'] = out[-1]['en'].rstrip() + ' ' + r['en']; continue
        if r.get('kind') == 'heading':
            skip = r['en'] in seen; seen.add(r['en'])
        if not skip: out.append(r)
    MAP = [('Prayer of Repentance', 'صلاة للتوبة'), ('Prayer Before Confession', 'صلاة قبل الأعتراف'), ('Prayer After Confession', 'صلاة بعد الأعتراف'),
           ('Prayer Before Holy Communion', 'صلاة قبل التناول'), ('Prayer After Holy Communion', 'صلاة بعد التناول'), ('Prayer Before Meals', 'صلاة قبل الاكل'),
           ('Prayer For God', 'صلاة طلب مشورة الله قبل الشروع فى عمل')]
    hs = [j for j, r in enumerate(out) if r.get('kind') == 'heading'] + [len(out)]
    for a, b in zip(hs, hs[1:]):
        for en, ar in MAP:
            if out[a]['en'].startswith(en):
                out[a]['ar'] = ar.replace('الأعتراف', 'الاعتراف').replace('الاكل', 'الأكل').replace('فى', 'في'); spread(op[ar], out[a + 1:b])
    S['rows'] = out


if __name__ == '__main__':
    fill_intro(); fill_other()
    for si, nm in ((1, 'FirstHour'), (2, 'ThirdHour'), (3, 'SixthHour'), (4, 'NinthHour'), (5, 'EleventhHour'), (6, 'TwelfthHour')):
        rows, left = fill_hour(si, nm)
        miss = [r['en'][:50] for r in rows if not r.get('kind') and r.get('en') and not r.get('ar')]
        print(si, nm, len(rows), 'Arabic not placed:', left, '| lines without Arabic:', len(miss), miss[:6])


if __name__ == '__main__':
    rows = build_veil()
    miss = [r['en'][:60] for r in rows if not r.get('kind') and r.get('en') and not r.get('ar')]
    print('veil rows', len(rows), 'without Arabic:', len(miss), miss[:10])
    rows = build_midnight()
    miss = [r['en'][:60] for r in rows if not r.get('kind') and r.get('en') and not r.get('ar')]
    print('midnight rows', len(rows), 'without Arabic:', len(miss), miss[:10])
    titles()
    for i in (0, 9, 10):
        m = [r['en'][:50] for r in A['sections'][i]['rows'] if not r.get('kind') and r.get('en') and not r.get('ar')]
        print('section', i, len(A['sections'][i]['rows']), 'without Arabic:', m[:5])
    raw = open(P).read()
    json.dump(A, open(P, 'w'), ensure_ascii=False, indent=2 if raw.startswith('{\n') else None)
