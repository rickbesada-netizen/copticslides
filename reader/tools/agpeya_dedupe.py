import json,re,sys
d=json.load(open('/home/claude/copticslides/reader/data/agpeya.json'))
def dedupe(R):
    seen=set(); out=[]
    for r in R:
        t=(r.get('en') or '').strip()
        k=(r.get('kind'),t)
        if r.get('kind')!='heading' and len(t)>25 and t in seen: continue
        if len(t)>25: seen.add(t)
        out.append(r)
    # drop a heading repeated within the last few headings (page-break repeats), with the short rows that repeat after it
    tmp=[]; heads=[]; skipping=False; win=set()
    for r in out:
        t=(r.get('en') or '').strip()
        if r.get('kind')=='heading':
            if t in heads[-3:]: skipping=True; continue
            heads.append(t); skipping=False; win=set()
        elif skipping and len(t)<=40 and (t in win or t.startswith('(') or t.startswith('according to') or t.startswith('A chapter') or t.startswith('may his')): continue
        else: skipping=False
        win.add(t); tmp.append(r)
    out=tmp
    # drop headings followed directly by another heading (emptied) or that repeat the previous kept heading
    res=[]
    for i,r in enumerate(out):
        if r.get('kind')=='heading':
            nxt=out[i+1] if i+1<len(out) else None
            if nxt is None or nxt.get('kind')=='heading': continue
        res.append(r)
    return res
for s in d['sections']:
    if s['id'] in ('ag-psindex','ag-selected'): continue
    n=len(s['rows']); s['rows']=dedupe(s['rows']); print(s['id'],n,'->',len(s['rows']))
json.dump(d,open('/home/claude/work/ag/agpeya_dedup.json','w'),ensure_ascii=False)
