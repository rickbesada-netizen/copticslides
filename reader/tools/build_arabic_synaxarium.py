"""Arabic Synaxarium from the Arabic Katameros-with-Synaxarium PDFs (one per month, e.g. Hathor),
merged into data/synaxarium.json as days[key]['ar'] = {'titles': [...], 'paras': [...]}.

The PDFs use old Arabic fonts: pdftotext gives the text in reading order but with stray spaces
where vowel marks were. A letter printed in its initial or medial form joins the next letter,
so any space or line break after it is removed before the text is normalised.

usage: python build_arabic_synaxarium.py month_no file.pdf [month_no file.pdf ...]
"""
import json, os, re, subprocess, sys, unicodedata
D = os.path.join(os.path.dirname(__file__), '..', 'data')
ORD = {'الأول': 1, 'الثاني': 2, 'الثالث': 3, 'الرابع': 4, 'الخامس': 5, 'السادس': 6, 'السابع': 7, 'الثامن': 8, 'التاسع': 9,
       'العاشر': 10, 'الحادي عشر': 11, 'الثاني عشر': 12, 'الثالث عشر': 13, 'الرابع عشر': 14, 'الخامس عشر': 15,
       'السادس عشر': 16, 'السابع عشر': 17, 'الثامن عشر': 18, 'التاسع عشر': 19, 'العشرون': 20, 'العشرين': 20,
       'الحادي والعشرون': 21, 'الحادي والعشرين': 21, 'الثاني والعشرون': 22, 'الثاني والعشرين': 22, 'الثالث والعشرون': 23,
       'الثالث والعشرين': 23, 'الرابع والعشرون': 24, 'الرابع والعشرين': 24, 'الخامس والعشرون': 25, 'الخامس والعشرين': 25,
       'السادس والعشرون': 26, 'السادس والعشرين': 26, 'السابع والعشرون': 27, 'السابع والعشرين': 27, 'الثامن والعشرون': 28,
       'الثامن والعشرين': 28, 'التاسع والعشرون': 29, 'التاسع والعشرين': 29, 'الثلاثون': 30, 'الثلاثين': 30}
HARAKAT = re.compile('[ً-ْٰـ-]')


def joining(ch):
    try: n = unicodedata.name(ch)
    except ValueError: return False
    return 'ARABIC' in n and ('INITIAL FORM' in n or 'MEDIAL FORM' in n)


def clean(raw):
    raw = re.sub('[‪-‮‎‏]', '', raw)
    out, i = [], 0
    while i < len(raw):
        ch = raw[i]; out.append(ch); i += 1
        if joining(ch):
            j = i
            while j < len(raw) and (raw[j] in ' \n' or HARAKAT.match(raw[j]) or unicodedata.category(raw[j]) == 'Mn'):
                if raw[j] not in ' \n': out.append(raw[j])
                j += 1
            i = j
    t = unicodedata.normalize('NFKC', ''.join(out))
    t = HARAKAT.sub('', t)
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r' ([.,،:؛!؟)])', r'\1', t)
    t = re.sub(r'\s*\.(?=\S)', '. ', t)
    t = re.sub(r'\s*،(?=\S)', '، ', t)
    t = re.sub(r'(\S) ا(?=[\s.،:؛!؟"]|$)', r'\1ا', t)            # alef of a dropped tanween
    return t


def month_days(pdf, month):
    raw = subprocess.run(['pdftotext', '-enc', 'UTF-8', pdf, '-'], capture_output=True, text=True).stdout
    t = clean(raw)
    res = {}
    heads = list(re.finditer(r'السنكسار\s*\n\s*اليوم ([^\n]+?) من شهر [^\n]+\n', t))
    for k, m in enumerate(heads):
        day = ORD.get(re.sub(r'\s+', ' ', m.group(1)).strip())
        if not day: continue
        end_next = heads[k + 1].start() if k + 1 < len(heads) else len(t)
        body = t[m.end():end_next]
        stop = re.search(r'\n\s*(?:من مزامير|المزمور|من إنجيل|القطمارس)', body)
        if stop: body = body[:stop.start()]
        body = re.sub(r'@+', '', body).replace('\f', '\n')
        lines = [l.strip() for l in body.split('\n')]
        # paragraphs: blank lines separate; numbered openings (١ـ ٢ـ) start new ones
        paras, cur = [], []
        for l in lines:
            if not l:
                continue
            if re.match(r'^[١٢٣٤٥٦٧٨٩٠\d]+\s*[ـ-]', l) and cur:
                paras.append(' '.join(cur)); cur = []
            cur.append(l)
            if re.search(r'(?:آمين|امين)\s*\.?$', l): paras.append(' '.join(cur)); cur = []
        if cur: paras.append(' '.join(cur))
        paras = [re.sub(r'\s+', ' ', p).strip() for p in paras if len(p.strip()) > 2]
        # titles: the numbered list before the first story ("في هذا اليوم ...")
        titles = []
        if paras:
            m2 = re.search(r'(?:[١1]\s*[ـ-]?\s*)?في ه\s*ـ*\s*ذا الي\s*ـ*\s*وم', paras[0])
            if m2 and m2.start() > 0:
                head, paras[0] = paras[0][:m2.start()], paras[0][m2.start():]
                titles = [x.strip(' .') for x in re.split(r'\.\s*(?=[١٢٣٤٥٦٧٨٩])', '.' + head) if x.strip(' .')]
                titles = [re.sub(r'^([١٢٣٤٥٦٧٨٩])\s*', r'\1. ', x) for x in titles]
        # the titles are set in a bold font that prints kaf as alef-madda
        titles = [x.replace('آ', 'ك') for x in titles]
        if paras and not titles and len(paras[0]) > 0:
            m3 = re.match(r'^(تذ[كآ]ار [^.]{3,80}?)\.\s*(?=في)', paras[0])
            if m3: titles = [m3.group(1).replace('آ', 'ك')]; paras[0] = paras[0][m3.end():]
        paras = [re.sub(r'^([١٢٣٤٥٦٧٨٩])\s*[ـ-]?\s*', r'\1. ', x) for x in paras]
        res[f'{month}-{day}'] = {'titles': titles, 'paras': paras}
    return res


def main(args):
    p = os.path.join(D, 'synaxarium.json')
    S = json.load(open(p, encoding='utf-8'))
    for month, pdf in zip(args[::2], args[1::2]):
        got = month_days(pdf, int(month))
        for k, v in got.items():
            S['days'].setdefault(k, {'titles': [], 'paras': []})['ar'] = v
        print('month', month, ':', len(got), 'days', sorted(got, key=lambda x: int(x.split('-')[1])))
    json.dump(S, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))


if __name__ == '__main__':
    main(sys.argv[1:])
