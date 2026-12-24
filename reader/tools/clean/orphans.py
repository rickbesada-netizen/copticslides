"""Join the stray last word(s) of a verse, split onto a row of their own by the PDF, back onto the verse."""
import json, sys, re
ROLES = {'الشماس', 'الكاهن', 'الشعب', 'المرتلون', 'الأسقف'}
def text(r, k): return (r.get(k) or '').strip()
n = 0
MAP = {}
for f in sys.argv[1:]:
    D = json.load(open(f))
    if not isinstance(D, dict): continue
    ch = 0
    for s in D.get('sections', []):
        out = []; m = MAP.setdefault(f.split('/')[-1], {}).setdefault(s['id'], [])
        for r in s.get('rows', []):
            m.append(len(out))
            p = next((x for x in reversed(out) if not x.get('kind')), None) if out and not out[-1].get('kind') else None
            if not r.get('kind') and p is not None:
                en, cop, ar = text(r, 'en'), text(r, 'cop'), text(r, 'ar')
                langs = [k for k in ('en', 'cop', 'ar') if text(r, k)]
                if len(langs) == 1:
                    k = langs[0]; v = text(r, k)
                    small = len(v.split()) <= 3 and not v.startswith('(') and v not in ROLES and not re.match(r'^\d', v) and (k != 'en' or re.match(r'^[a-z]', v))
                    if small and text(p, k):
                        p[k] = text(p, k) + ' ' + v
                        if k == 'ar' and r.get('ar_lat') and p.get('ar_lat'): p['ar_lat'] = p['ar_lat'].strip() + ' ' + r['ar_lat'].strip()
                        m[-1] = None; ch += 1; continue
            out.append(r)
        s['rows'] = out
    if ch: json.dump(D, open(f, 'w'), ensure_ascii=False, separators=(',', ':')); print(f, ch); n += ch

# keep library.json pointers (start/end/heads) on the same rows
L = json.load(open('data/library.json'))
def mv(fmap, sec, i):
    a = fmap.get(sec)
    if a is None or i is None or i >= len(a): return i if a is None or i is None else len([x for x in a if x is not None])
    while i < len(a) and a[i] is None: i += 1
    return a[i] if i < len(a) else len([x for x in a if x is not None])
for k, d in L['docs'].items():
    fm = MAP.get(d.get('file'))
    if not fm: continue
    sec = d.get('section') or d.get('parent') or k
    if sec not in fm: sec = k if k in fm else sec
    if sec not in fm: continue
    for key in ('start', 'end'):
        if isinstance(d.get(key), int): d[key] = mv(fm, sec, d[key])
    if d.get('heads'): d['heads'] = [[mv(fm, sec, h[0])] + h[1:] for h in d['heads']]
json.dump(L, open('data/library.json', 'w'), ensure_ascii=False, indent=2)
