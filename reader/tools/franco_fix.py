"""Song transliterations were typed in 'Franco' Arabic (2 = hamza, 3 = 'ain, 7 = h ...). Rewrite them in the plain
letters the rest of the app uses, so no numbers appear inside words. Counts such as x2, x3 and ordinals stay."""
import json, re, sys
KEEP = re.compile(r"^\(?x\d+\)?$|^\d+(st|nd|rd|th)$|^\d+$", re.I)
GUTT = set('7352')
def word(w):
    core = re.match(r"^([^\w']*)([\w'’]+?)([^\w']*)$", w)
    if not core: return w
    pre, t, post = core.groups()
    if KEEP.match(t) or not re.search(r'\d', t) or not re.search(r'[A-Za-z]', t): return w
    t = re.sub(r"3['’]", 'gh', t)
    out = ''
    for i, ch in enumerate(t):
        nxt = t[i + 1] if i + 1 < len(t) else ''
        if ch == '2':
            if i == 0: out += '' if nxt.lower() in 'aeiou' else ('a' if nxt in GUTT else 'e')
            else: out += "'"
        elif ch == '3': out += "'"
        elif ch == '7': out += 'h'
        elif ch == '5': out += 'kh'
        elif ch == '8': out += 'gh'
        elif ch == '9': out += 'q'
        elif ch == '6': out += 't'
        else: out += ch
    out = re.sub(r"^'+", "'", out)
    if t[:1].isupper() or (t[:1] in '23' and pre == '' and w[:1].isupper()): out = out[:1].upper() + out[1:]
    return pre + out + post
def fix(s):
    return re.sub(r"[^\s\-]+", lambda m: word(m.group(0)), s) if isinstance(s, str) else s
def walk(x):
    if isinstance(x, dict): return {k: (walk(v) if k in ('ar_lat', 'slides', 'title', 'label', 'verses', 'en_lat', 'lat') or isinstance(v, (list, dict)) else v) for k, v in x.items()}
    if isinstance(x, list): return [walk(v) for v in x]
    return fix(x)
for f in sys.argv[1:]:
    raw = open(f).read(); d = json.loads(raw)
    def go(o):
        if isinstance(o, dict):
            r = {}
            for k, v in o.items():
                if k in ('ar_lat', 'slides', 'title', 'label') : r[k] = walk(v)
                elif k == 'en' or k == 'ar' or k == 'src': r[k] = v
                else: r[k] = go(v)
            return r
        if isinstance(o, list): return [go(v) for v in o]
        return o
    n = go(d)
    indent = 2 if raw.startswith('{\n') else None
    sep = None if indent else (',', ':')
    out = json.dumps(n, ensure_ascii=False, indent=indent, separators=sep)
    if raw.endswith('\n'): out += '\n'
    open(f, 'w').write(out); print(f, 'done')
