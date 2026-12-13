"""Splice transcribed book pages (tx/pNNN.json) into a deacon.json section.

usage: apply_book.py SECTION_ID START END PAGES_FROM PAGES_TO TXDIR
Replaces rows[START:END] of the section with the concatenated rows of the
book pages, then shifts start/end of every library doc that slices the
section past END, and recomputes `heads` for the section and its slices.
"""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', '..', 'data')

def load(p): return json.load(open(p, encoding='utf-8'))
def save(p, o): json.dump(o, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

def main(sec, a, b, p0, p1, tx):
    a, b, p0, p1 = int(a), int(b), int(p0), int(p1)
    rows = []
    for p in range(p0, p1 + 1):
        f = os.path.join(tx, 'p%03d.json' % p)
        if not os.path.exists(f): continue
        for r in load(f):
            r = {k: v for k, v in r.items() if v not in (None, '')}
            r['pg'] = p
            rows.append(r)
    dpath = os.path.join(DATA, 'deacon.json'); D = load(dpath)
    S = next(s for s in D['sections'] if s['id'] == sec)
    old = S['rows']; S['rows'] = old[:a] + rows + old[b:]
    delta = len(rows) - (b - a)
    save(dpath, D)
    lpath = os.path.join(DATA, 'library.json'); L = load(lpath)
    R = S['rows']
    def heads(s, e):
        e = len(R) if e is None else e
        return [[i - s, (R[i].get('en') or R[i].get('cop') or '').strip()] for i in range(s, e) if R[i].get('kind') == 'heading']
    for did, d in L['docs'].items():
        if did == sec:
            d['heads'] = heads(0, None); continue
        if d.get('parent') != sec: continue
        s, e = d.get('start', 0), d.get('end')
        if s >= b: s += delta
        elif s > a: s = a
        if e is not None:
            if e >= b: e += delta
            elif e > a: e = a  # a slice ending inside the replaced range now ends where the new pages begin
        d['start'], d['end'] = s, e
        d['heads'] = heads(s, e)
    json.dump(L, open(lpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('replaced', b - a, 'rows with', len(rows), 'delta', delta)

if __name__ == '__main__': main(*sys.argv[1:])
