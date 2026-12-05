"""Midnight Praises (Tasbeha) from the St Mary (Ottawa) "Midnight Praise Book" (Sunday), a booklet PDF:
each PDF page holds two book pages side by side (rotated), each with English | Coptic | Arabic.

Half pages are put back in book order by their printed page numbers, split into paragraphs per
column, aligned across columns, and written to data/midnight.json:
  mp-1  Sunday Midnight Praises (the book's main order)
  mp-2  Seasonal Psalis and Theotokias (feasts and fasts)

usage: python build_midnight.py Sunday_Midnight_Praise.pdf
"""
import json, os, re, sys, unicodedata
import pdfplumber
sys.path.insert(0, os.path.dirname(__file__))
from coptic_fonts import convert
from build_rites import text_ltr, text_rtl, join_lines

D = os.path.join(os.path.dirname(__file__), '..', 'data')
AR = re.compile(r'[؀-ۿﭐ-﻿]')


J, O = '\u0300', '\u0305'
BK = dict(zip('abgdezhciklmnxoprstuvwfqj[+,2', 'ⲁⲃⲅⲇⲉⲍⲏⲑⲓⲕⲗⲙⲛϩⲟⲡⲣⲥⲧⲩⲫⲱϥϧϫϭϯⲭⲯ'))
BK.update(zip('ABGDEZYHIKLMN3OPRCTUV<"WF4J[{}0:^', 'ⲀⲂⲄⲆⲈⲌⲎϨⲒⲔⲖⲘⲚⲜⲞⲠⲢⲤⲦⲨⲪⲬⲮⲰϤϦϪϬϬϮϢⲐⲊ'))
BK.update({'@': ':', '1': '', '*': ''})
BK_IJ = {'s': 'ϣ', 'x': 'ⲝ', 'q': 'Ϣ', ',': ':'}


def book_coptic(chars):
    out, pend = [], False
    for c in chars:
        t = c['text']
        if 'Athanasius' in c['fontname']:
            out.append(convert(t, 'Athanasius')); continue
        if t == '8': pend = True; continue
        if t == "'":
            if out: out[-1] += O
            continue
        ch = BK_IJ.get(t, t) if '+' in c['fontname'] and c['fontname'].split('+')[0].endswith('IJ') else BK.get(t, t)
        if pend and ch.strip():
            ch = ch[0] + J + ch[1:]; pend = False
        out.append(ch)
    s = ''.join(out)
    # Ⲡ̅ⲟ̅ⲥ̅ style abbreviations: overline the last letter too
    s = re.sub(r'((?:\w\u0305){2})(\w)', lambda m: m.group(1) + m.group(2) + O, s)
    return s


def cfont(c):
    f = c['fontname']
    return 'CS Avva Shenouda' if 'Avva' in f else 'Athanasius' if 'Athanasius' in f else None


def kind(c):
    if cfont(c): return 'cop'
    if AR.match(c['text']): return 'ar'
    return 'en'


def text_cop(line):
    out, prev = [], None
    for c in line:
        if prev is not None and c['x0'] - prev['x1'] > c['size'] * 0.2 and c['text'] != ' ' and prev['text'] != ' ':
            out.append({'text': ' ', 'fontname': c['fontname']})
        out.append(c); prev = c
    return re.sub(r'\s+', ' ', book_coptic(out)).strip()


def _old_text_cop(line):
    out, run, font = [], [], None
    def flush():
        if run: out.append(convert(''.join(x['text'] for x in run), font) if font else ''.join(x['text'] for x in run))
    prev = None
    for c in line:
        f = cfont(c)
        gap = prev is not None and c['x0'] - prev['x1'] > c['size'] * 0.25 and c['text'] != ' '
        if f != font or gap:
            flush(); run = []
            if gap and out and not out[-1].endswith(' '): out.append(' ')
            font = f
        run.append(c); prev = c
    flush()
    return ''.join(out)


def lines_of(chars, tol=2.5):
    out = []
    for c in sorted(chars, key=lambda c: (round(c['bottom'], 1), c['x0'])):
        if out and abs(out[-1][0]['bottom'] - c['bottom']) <= tol: out[-1].append(c)
        else: out.append([c])
    return [sorted(l, key=lambda c: c['x0']) for l in out if ''.join(c['text'] for c in l).strip()]


HEADFONT = re.compile(r'Zurich|Medina|Imprint|BlackChancery|AGAAbasan')


def is_head(c):
    f = c['fontname']
    if HEADFONT.search(f): return True
    if 'Bold' in f and ('Arial' in f or 'Times' in f) and c['size'] >= 13.5: return True
    if 'Tahoma,Bold' in f and c['size'] >= 15.5: return True
    if cfont(c) and c['size'] >= 17.5: return True
    return False


def clean_en(t):
    t = re.sub(r'\(cid:\d+\)', '', t)
    if re.search(r'[ÓìÛåßÝî¬ü]', t): return ''
    t = re.sub(r'\s+([.,;:!?])(?=\s|$)', r'\1', t)
    t = re.sub(r'(^|\s)[.\"(): ]+(?=\s)', ' ', ' ' + t + ' ')
    t = re.sub(r'\.\s*\.', '.', t)
    t = t.replace('*', '')
    t = re.sub(r'(?<=[a-z,;:])\.\s+(?=[a-z(])', ' ', t)
    t = re.sub(r'\b(of|the|and|to|in|our|for|from|by|with|a|my|Your|his|His)\.\s+', r'\1 ', t)
    return re.sub(r'\s+', ' ', t).strip(' "')


def half_rows(chars):
    # header (book title + page number) and footer ornaments are dropped
    body = [c for c in chars if c['top'] > 62 and c['top'] < 572]
    # headings: display fonts, often centred across the columns
    heads = [c for c in body if is_head(c)]
    hb = [(c['bottom'], c['x0']) for c in heads if not AR.match(c['text']) and not cfont(c)]
    heads += [c for c in body if c not in heads and 'Bold' in c['fontname'] and not AR.match(c['text']) and not cfont(c)
              and any(abs(b - c['bottom']) < 2.5 and abs(x - c['x0']) < 220 for b, x in hb)]
    rest = [c for c in body if not is_head(c)]
    cols = {'en': [c for c in rest if kind(c) == 'en'], 'cop': [c for c in rest if kind(c) == 'cop'], 'ar': [c for c in rest if kind(c) == 'ar']}
    items = []
    # paragraphs per column: a vertical gap larger than one line starts a new one
    for k, cs in cols.items():
        cur, last = [], None
        for l in lines_of(cs):
            top, bot = min(c['top'] for c in l), max(c['bottom'] for c in l)
            size = max(c['size'] for c in l)
            if cur and top - last > size * 0.75:
                items.append((k, cur)); cur = []
            cur.append(l); last = bot
        if cur: items.append((k, cur))
    for l in lines_of(heads, tol=4):
        items.append(('head', [l]))
    # align: English paragraphs (and headings) are anchors; Coptic/Arabic join the anchor nearest above
    counts = {k: sum(1 for kk, _ in items if kk == k) for k in ('en', 'cop', 'ar')}
    ak = max(counts, key=lambda k: (counts[k], k == 'en'))
    top = lambda l: min(c['top'] for c in l)
    rows = []
    for k, p in items:
        if k == 'head': rows.append({'_top': top(p[0]), '_bot': max(c['bottom'] for c in p[0]), '_k': 'head', 'en': p})
        elif k == ak: rows.append({'_top': top(p[0]), '_k': 'en', ak: p})
    rows.sort(key=lambda r: r['_top'])
    for k in ('en', 'cop', 'ar'):
        if k == ak: continue
        for l in sorted([l for kk, p in items if kk == k for l in p], key=top):
            t = top(l)
            cand = [r for r in rows if r['_top'] <= t + 6]
            best = max(cand, key=lambda r: r['_top']) if cand else None
            if best is None or (best['_k'] == 'head' and t > best['_bot'] + 4):
                after = [r for r in rows if r['_k'] == 'new' and r['_top'] <= t + 6 and (best is None or r['_top'] > best['_top'])]
                if after: best = max(after, key=lambda r: r['_top'])
                else:
                    best = {'_top': t, '_k': 'new'}; rows.append(best); rows.sort(key=lambda r: r['_top'])
            best.setdefault(k, []).append(l)
    out = []
    for r in rows:
        o = {}
        if r['_k'] == 'head':
            l = r['en'][0]
            arc = [c for c in l if AR.match(c['text'])]
            cpc = [c for c in l if cfont(c)]
            lat = [c for c in l if not AR.match(c['text']) and not cfont(c)]
            o = {'kind': 'heading', '_t': min(c['top'] for c in l), '_b': max(c['bottom'] for c in l)}
            en = clean_en(text_ltr(lat)) if lat else ''
            if re.search(r'[A-Za-z]', en): o['en'] = en
            if cpc: o['cop'] = text_cop(cpc)
            if arc: o['ar'] = text_rtl(arc)
            if r.get('cop') and 'cop' not in o: o['cop'] = join_lines(text_cop(l) for l in r['cop'])
            if r.get('ar') and 'ar' not in o: o['ar'] = join_lines(text_rtl(l) for l in r['ar'])
        else:
            en_lines = r.get('en', [])
            ital = [c for l in en_lines for c in l if 'Italic' in c['fontname']]
            allc = [c for l in en_lines for c in l if c['text'].strip()]
            if en_lines: o['en'] = clean_en(join_lines(re.sub(r'^[\s."]+(?=\S)', '', text_ltr(l)) for l in en_lines))
            if r.get('cop'): o['cop'] = join_lines(text_cop(l) for l in r['cop'])
            if r.get('ar'): o['ar'] = join_lines(text_rtl(l) for l in r['ar'])
            if allc and len(ital) > len(allc) * 0.6: o['kind'] = 'rubric'
            m = re.match(r'^(People|Priest|Deacon|Reader|All|Cantor|Congregation)\s*:\s*(.*)$', o.get('en', ''))
            if m:
                out.append({'kind': 'role', 'role': {'People': 'PEOPLE', 'Priest': 'PRIEST', 'Deacon': 'DEACON', 'Reader': 'READER', 'All': 'ALL', 'Cantor': 'PEOPLE', 'Congregation': 'PEOPLE'}[m.group(1)]})
                o['en'] = m.group(2)
                if o.get('ar'): o['ar'] = re.sub(r'^[^:]{1,15}:\s*', '', o['ar'])
                if o.get('cop'): o['cop'] = re.sub(r'^\S+\s*[:@]\s*', '', o['cop'])
        if not (any(o.get(x) for x in ('en', 'cop', 'ar')) or o.get('kind') == 'role'): continue
        if o.get('kind') == 'heading' and not o.get('en') and len((o.get('ar') or '') + (o.get('cop') or '')) < 8:
            o['kind'] = 'rubric'; o['cls'] = 'partno'
        if o.get('ar'): o['ar'] = re.sub(r'[٠-٩]+', lambda m: m.group()[::-1], o['ar'])
        if o.get('kind') == 'heading' and out and out[-1].get('kind') == 'heading' and (o['_t'] - out[-1]['_b'] < 26 or (
                not o.get('en') and not out[-1].get('ar') and o['_t'] - out[-1]['_b'] < 90)):
            for k in ('en', 'cop', 'ar'):
                if o.get(k): out[-1][k] = (out[-1].get(k, '') + ' ' + o[k]).strip()
            out[-1]['_b'] = o['_b']
            continue
        out.append(o)
    for o in out:
        o.pop('_t', None); o.pop('_b', None)
        if o.get('kind') == 'heading' and not o.get('en'): o['kind'] = 'rubric'
    return out


def main(pdf_path):
    pdf = pdfplumber.open(pdf_path)
    halves = []
    for pno, page in enumerate(pdf.pages, 1):
        W = page.width
        for x0, x1 in ((0, W / 2), (W / 2, W)):
            cs = [c for c in page.chars if x0 <= c['x0'] < x1]
            if len(cs) < 20: continue
            head = ''.join(c['text'] for c in sorted([c for c in cs if c['top'] < 60], key=lambda c: c['x0']))
            m = re.findall(r'\b(\d{1,3})\b', head)
            if not m: continue
            halves.append((int(m[-1] if head.rstrip()[-1:].isdigit() else m[0]), pno, half_rows(cs)))
    halves.sort(key=lambda h: h[0])
    seen = set(); book = []
    for n, pno, rows in halves:
        if n in seen: continue
        seen.add(n); book.append((n, rows))
    missing = [n for n in range(7, 270) if n not in seen]
    main_rows = [r for n, rows in book if 7 <= n < 158 for r in rows]
    seas_rows = [r for n, rows in book if 158 <= n < 269 for r in rows]
    FIX = {'PSALI ADAM @': 'PSALI ADAM', 'THE MARTYR BASHNOUNA THE ONK S OXOLOGY M ’ D': 'THE MARTYR BASHNOUNA THE MONK’S DOXOLOGY',
           'NATIVITY & RESURECTION ADAM PSALIE TH': 'NATIVITY & RESURRECTION ADAM PSALIE'}
    def tidy(rows):
        out = []
        for r in rows:
            if set(r) == {'en'} and re.sub(r'\([^)]*\)', '', r['en']).isupper() and out and out[-1].get('kind') == 'heading':
                m = re.search(r'\([^)]*\)', r['en'])
                if m: out[-1]['en'] += ' ' + m.group()
                continue
            if r.get('kind') == 'heading' and r.get('en') in FIX: r['en'] = FIX[r['en']]
            if r.get('kind') == 'heading' and out and out[-1].get('kind') == 'heading' and (
                    re.search(r'(THE|OF|SAINT|FOR|,|ANNUAL SUNDAY ADAM PSALIE|RESURECTION FEAST|ASCENSION FEAST)$', out[-1]['en'], re.I) or re.match(r'(LUKE|FEASTS AND|FOR \d|UNTIL)', r.get('en', ''), re.I)):
                for k in ('en', 'cop', 'ar'):
                    if r.get(k): out[-1][k] = (out[-1].get(k, '') + ' ' + r[k]).strip()
                continue
            if r.get('kind') == 'heading' and r.get('en', '').isupper():
                r['en'] = re.sub(r"[A-Z][A-Z’']*", lambda m: m.group() if m.group() in ('LORD', 'II') else m.group().capitalize(), r['en'])
                r['en'] = re.sub(r'\b(Of|The|For|And|To|At|In|Into|Until|Our)\b', lambda m: m.group().lower(), r['en'])
                r['en'] = r['en'][0].upper() + r['en'][1:]
            out.append(r)
        for r in out:
            if r.get('kind') != 'heading' or not r.get('en'): continue
            e = re.sub(r"\b[A-Z][A-Z’']+\b", lambda m: m.group() if m.group() in ('LORD', 'II') else m.group().capitalize(), r['en'])
            e = re.sub(r'(?<=\S )(Of|The|For|And|To|At|In|Into|Until|Our)\b', lambda m: m.group().lower(), e)
            e = e.replace('Saint (Lk. 2: 29-32) Luke', 'Saint Luke (Lk. 2: 29-32)').replace('Announciation,', 'Annunciation,').replace('Resurection', 'Resurrection')
            r['en'] = e
        return out
    main_rows, seas_rows = tidy(main_rows), tidy(seas_rows)
    first = next(i for i, r in enumerate(main_rows) if r.get('kind') == 'heading')
    main_rows = main_rows[first:]
    f2 = next(i for i, r in enumerate(seas_rows) if r.get('kind') == 'heading')
    main_rows += seas_rows[:f2]; seas_rows = seas_rows[f2:]
    secs = [{'id': 'mp-1', 'title': {'en': 'Sunday Midnight Praises', 'ar': 'تسبحة نصف الليل للأحد'}, 'rows': main_rows},
            {'id': 'mp-2', 'title': {'en': 'Seasonal Doxologies and Adam Psalis', 'ar': 'ذكصولوجيات وإبصاليات المناسبات'}, 'rows': seas_rows}]
    json.dump({'source': 'Midnight Praise Book, St Mary Coptic Orthodox Church, Ottawa', 'sections': secs},
              open(os.path.join(D, 'midnight.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    for s in secs:
        rs = s['rows']
        print(s['id'], len(rs), 'rows;', sum(1 for r in rs if r.get('kind') == 'heading'), 'headings;', sum(1 for r in rs if r.get('cop')), 'with Coptic')
    print('book pages found', len(book), '; pages without text (images):', missing)


if __name__ == '__main__':
    main(sys.argv[1])
