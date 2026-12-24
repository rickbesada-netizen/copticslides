"""Tidy the English text of hymns: the book's half-verse colons, words broken across lines, spaced-out letters, stray punctuation."""
import json, re, sys, functools
from wordfreq import zipf_frequency
Z = functools.lru_cache(None)(lambda w: zipf_frequency(w.lower(), 'en'))
FIX = {'bol: ished': 'abolished', 'worYour': 'Your', 'Praise. Him': 'Praise Him', 'ex: ceedingly': 'exceedingly'}

def segment(s):
    # split a run of letters into the most likely English words
    n = len(s); best = [(0, 0)] * (n + 1); best[0] = (0, -1)
    for i in range(1, n + 1):
        cand = []
        for j in range(max(0, i - 18), i):
            w = s[j:i]; f = Z(w)
            if (len(w) > 1 and f > 0) or w.lower() in ('a', 'i', 'o'): cand.append((best[j][0] + f - 8, j))
        best[i] = max(cand) if cand else (best[i - 1][0] - 10, i - 1)
    out, i = [], n
    while i > 0: j = best[i][1]; out.append(s[j:i]); i = j
    return ' '.join(reversed(out))

def colon(m):
    a, b = m.group(1), m.group(2)
    j = a + b
    if Z(j) >= 2.5 and (Z(a) < 3 or Z(b) < 3): return j
    return a + ' ' + b

def hyph(m):
    a, b = m.group(1), m.group(2)
    return a + b if Z(a + b) >= 2.5 else m.group(0)

def clean(t):
    if not t or not re.search('[A-Za-z]', t) or re.search(r'[~#\]\[]|\w/\w', t): return t   # leave old-font Coptic mixed in alone
    for k, v in FIX.items(): t = t.replace(k, v)
    t = re.sub(r'\b(?:[A-Za-z] ){3,}[A-Za-z]\b', lambda m: segment(m.group(0).replace(' ', '')), t)
    t = re.sub(r'\b([A-Za-z]+)- ([a-z]+)\b', hyph, t)
    t = re.sub(r':{2,}', ':', t)
    for _ in range(3): t = re.sub(r'\b([A-Za-z]+): ([a-z][A-Za-z]*)\b', colon, t)
    t = re.sub(r'\b(the|of|to|and|in|a|an|for|with|from|by|my|your|our|his|her|their|is|are|was|that|unto|upon|on|at|as|all|O)\s*: (?=[A-Z])', r'\1 ', t)
    t = re.sub(r'\b([a-z]{2,}) ([a-z]{2,})\b', lambda m: m.group(1) + m.group(2) if ((Z(m.group(1)) < 2.6 and Z(m.group(2)) < 2.6) or Z(m.group(2)) < 1.5) and Z(m.group(1) + m.group(2)) >= 2.8 else m.group(0), t)
    t = re.sub(r'\bO\. (?=[A-Z])', 'O ', t)
    t = re.sub(r'[,:;]+\.', '.', t)
    t = re.sub(r'(?<!\.)\.\.(?!\.)', '.', t)
    t = re.sub(r'([,;])\s*:', r'\1', t)
    t = re.sub(r'\b(?!(?:St|Sts|Mr|Dr|etc|vs|Abba)\b)([A-Za-z]{2,})\. (?=[a-z])', r'\1 ', t)
    t = re.sub(r':\s*([,;])', r'\1', t)
    t = re.sub(r'\.[,:;]+(?=\s|$)', '.', t)
    t = re.sub(r',,+', ',', t)
    t = re.sub(r'\s?\.(\d{1,2})(?=\s|$)', '.', t)          # verse numbers mirrored by the PDF (".11 And …")
    t = re.sub(r'\. \.(?!\.)', '.', t)
    t = re.sub(r' +(?!\.\.)([,.;:!?])', r'\1', t)
    t = re.sub(r'(?<!\.)\.\.(?!\.)', '.', t)
    t = re.sub(r'([,;:])(?=[A-Za-z])', r'\1 ', t)
    t = re.sub(r'[ \t]{2,}', ' ', t)
    return t

if __name__ == '__main__':
    n = 0
    for f in sys.argv[1:]:
        D = json.load(open(f)); ch = 0
        if not isinstance(D, dict): continue
        for s in D.get('sections', []):
            for r in s.get('rows', []):
                if r.get('en'):
                    c = clean(r['en'])
                    if c != r['en']:
                        if '-v' in sys.argv[:1] or ch < 0: print(r['en'][:120], '=>', c[:120])
                        r['en'] = c; ch += 1
        if ch: json.dump(D, open(f, 'w'), ensure_ascii=False, separators=(',', ':')); print(f, ch); n += ch
