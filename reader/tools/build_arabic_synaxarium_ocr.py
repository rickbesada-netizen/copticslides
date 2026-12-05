"""Arabic Synaxarium from the OCR of the scanned revised Synaxarium (Monastery of the Syrians, 2012,
two volumes). Input: JSON lines from ocr_page.py, one per book page (pdf page number + half R/L,
running header, body text). Pages are put in reading order, grouped by the running header
("اليوم السادس من شهر توت المبارك"), cleaned, and stored as days[key]['ar'] in data/synaxarium.json.

usage: python build_arabic_synaxarium_ocr.py ocr1.jsonl [ocr2.jsonl ...]
"""
import json, os, re, sys
D = os.path.join(os.path.dirname(__file__), '..', 'data')
UNITS = [('الحاد', 1), ('الثان', 2), ('الثال', 3), ('الراب', 4), ('الخام', 5), ('الساد', 6), ('الساب', 7), ('الثام', 8), ('التاس', 9)]
MONTHS = [('توت', 1), ('بابه', 2), ('بابة', 2), ('هاتور', 3), ('كيهك', 4), ('طوبه', 5), ('طوبة', 5), ('أمشير', 6), ('امشير', 6),
          ('برمهات', 7), ('برموده', 8), ('برمودة', 8), ('بشنس', 9), ('بؤونه', 10), ('بؤونة', 10), ('بئونه', 10), ('أبيب', 11), ('ابيب', 11),
          ('مسرى', 12), ('مسري', 12), ('النسيء', 13), ('نسيء', 13), ('النسي', 13)]


def parse_header(h):
    h = re.sub(r'[^؀-ۿ ]', ' ', h or '')
    m = re.search(r'(?:اليوم|اليو|ليوم|الوم)\s+(.+?)\s+من\s+(?:شهر\s+|شهر)?(\S+)', h)
    if not m: return None
    words, mon = m.group(1), m.group(2)
    month = next((v for k, v in MONTHS if k in mon or mon in k and len(mon) > 2), None)
    if not month: return None
    d = None
    if 'الثلاثين' in words or 'الثلاثون' in words: d = 30
    elif 'العشرين' in words or 'العشرون' in words:
        d = 20 + next((v for k, v in UNITS if k in words), 0)
    elif 'عشر' in words:
        d = 10 + next((v for k, v in UNITS if k in words), 0)
    elif 'العاش' in words: d = 10
    elif 'الأول' in words or 'الاول' in words or 'الأو' in words: d = 1
    else: d = next((v for k, v in UNITS[1:] if words.startswith(k) or k in words), None)
    return (month, d) if d else None


def clean(t):
    t = re.sub('[‎‏‪-‮]', '', t)
    t = t.replace('»', '،').replace('«', '')
    t = re.sub(r"[”“'’‘|_]+", '', t)
    t = t.translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))
    t = re.sub(r'(?<!\S)[A-Za-z]{1,2}(?!\S)', '', t)        # stray Latin letters from footnote marks
    t = re.sub(r'\s*\(\s*\)\s*', ' ', t)
    t = re.sub(r'\.\s*\.(?!\.)', '.', t)
    t = re.sub(r'[ \t]+', ' ', t)
    return t.strip()


def main(files):
    # pages.json: book pages in reading order (deduplicated spreads, right page before left)
    R = json.load(open(files[0], encoding='utf-8'))
    order = lambda md: md[0] * 31 + md[1]
    def body_title(t):
        for line in t.split('\n')[:5]:
            if 'المبارك' in line or 'شهر' in line:
                h = parse_header(line)
                if h: return h
        return None
    parsed = []
    for i, r in enumerate(R):
        h = body_title(r['text']) or parse_header(r['header'])
        if h: parsed.append((i, h))
    DAYLEN = [30] * 12 + [6]
    def seq(h): return sum(DAYLEN[:h[0] - 1]) + h[1]          # day number in the year, 1..366
    def unseq(n):
        m = 1
        while n > DAYLEN[m - 1]: n -= DAYLEN[m - 1]; m += 1
        return (m, n)
    # chain of checkpoints: forward only, and at a believable rate of pages per day
    marks, cur = {}, None
    for k, (i, h) in enumerate(parsed):
        if cur is None:
            nxt = [h2 for _, h2 in parsed[k + 1:k + 4]]
            if any(0 <= seq(h2) - seq(h) <= 3 for h2 in nxt): marks[i] = h; cur = (i, h)
            continue
        dd, dp = seq(h) - seq(cur[1]), i - cur[0]
        if dd == 0 and dp <= 14 or dd > 0 and 0.6 * dd <= dp <= 9 * dd + 4:
            marks[i] = h; cur = (i, h)
    idx = sorted(marks)
    def ornament(t):
        # each day opens with its numbered titles and a decorative rule, which OCR turns into © < ج noise
        for line in t.split('\n'):
            if line.count('©') >= 3 or len(re.findall(r'(?:^|\s)ج(?:\s|$)|جه|جا', line)) >= 5 \
                    or re.search(r'(?:\b(?:و|م|ه|مم|وو|ووو|ممم|مومه|ومو)\b\s*){8,}', line):
                return True
        return False
    def looks_like_start(t):
        head = '\n'.join(t.split('\n')[:4])
        return ornament(t) or bool(re.search(r'المبارك|(?:^|\n)\s*[١1]\s*[-ـ–]\s*\S+.{5,80}\n', head))
    assign = {}
    for k, i in enumerate(idx):
        assign[i] = marks[i]
        j = idx[k + 1] if k + 1 < len(idx) else len(R)
        a_, b_ = seq(marks[i]), seq(marks[j]) if j in marks else seq(marks[i])
        gap = list(range(i + 1, j))
        need = b_ - a_                      # day changes inside (i, j]
        if need <= 0:
            for g in gap: assign[g] = marks[i]
            continue
        # day k+1 .. b_-1 start inside the gap; day b_ starts at j
        inner = need - 1
        cands = [g for g in gap if ornament(R[g]['text'])]
        if len(cands) < inner: cands = sorted(set(cands) | {g for g in gap if looks_like_start(R[g]['text'])})
        if len(cands) >= inner and inner > 0:
            # spread the starts: pick candidates as evenly as possible
            step = len(cands) / inner
            starts = [cands[int(t * step)] for t in range(inner)]
        elif inner > 0:
            starts = [i + 1 + round((t + 1) * len(gap) / (inner + 1)) for t in range(inner)] if gap else []
        else:
            starts = []
        # the page where day b_ starts: first start-looking page after the last inner start, else j
        day = a_
        for g in gap:
            while starts and g >= starts[0]: starts.pop(0); day += 1
            assign[g] = unseq(min(day, b_ - 1)) if inner > 0 else marks[i]
        if inner == 0 and gap:
            st = next((g for g in gap if ornament(R[g]['text'])), None) or next((g for g in gap if looks_like_start(R[g]['text'])), j)
            for g in gap: assign[g] = marks[i] if g < st else unseq(b_)
    days = {}
    for i, r in enumerate(R):
        if i in assign and r['text'].strip():
            m, d = assign[i]
            days.setdefault(f'{m}-{d}', []).append(r['text'])
    S = json.load(open(os.path.join(D, 'synaxarium.json'), encoding='utf-8'))
    n = 0
    for key, texts in days.items():
        raw = '\n\n'.join(texts)
        paras = []
        def good_line(x):
            x = x.strip()
            if len(x) < 4 or re.search(r'[©<>#\[\]{}]', x) or re.search(r'(?:\b(?:و|م|ه|مم|وو|ووو|ممم|مومه|ومو)\b\s*){5,}', x): return False
            letters = len(re.findall(r'[\u0621-\u064A]', x))
            if letters < 0.6 * len(re.sub(r'\s', '', x)): return False
            words = x.split()
            if len(words) >= 4 and len(set(words)) <= len(words) / 2: return False      # repeated border ornaments
            orn = [w for w in words if re.fullmatch(r'[ومهدتر]{1,6}', w)]
            if len(words) >= 5 and len(orn) >= 0.4 * len(words): return False         # the decorative border read as letters
            if re.fullmatch(r'.{0,8}(?:اليوم|ليوم|البوم|ايوم).{3,40}(?:المبارك|مبارك).{0,6}', x): return False   # the day's title
            return True
        for p in re.split(r'\n\s*\n', raw):
            p = clean(' '.join(x.strip() for x in p.split('\n') if good_line(x)))
            if len(p) > 3: paras.append(p)
        # the opening lines: a repeated day title and the numbered list of commemorations
        paras = [p for p in paras if not re.fullmatch(r'اليوم .{3,30} من شهر .{2,12}( المبارك)?\.?', p)]
        titles = []
        while paras and not re.search(r'في هذا اليوم|فى هذا اليوم|وفيه أيض', paras[0]) and len(paras[0]) < 200 and len(titles) < 6:
            titles.append(paras.pop(0))
        if not paras: paras, titles = titles, []
        S['days'].setdefault(key, {'titles': [], 'paras': []})['ar'] = {'titles': titles, 'paras': paras, 'src': 'ocr2012'}
        n += 1
    json.dump(S, open(os.path.join(D, 'synaxarium.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    L = [30] * 12 + [6]
    missing = [f'{m}-{d}' for m in range(1, 14) for d in range(1, L[m - 1] + 1) if f'{m}-{d}' not in days]
    print(n, 'days with Arabic; missing:', missing)


if __name__ == '__main__':
    main(sys.argv[1:])
