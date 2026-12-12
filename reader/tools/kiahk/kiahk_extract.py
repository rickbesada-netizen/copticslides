import pdfplumber, re, sys, json, unicodedata
sys.path.insert(0,'/home/claude/copticslides/reader/tools')
from coptic_fonts import convert
AR=re.compile(r'[؀-ۿﭐ-﷿ﹰ-﻿�]')
LK=json.load(open('links.json'))
def cls(c):
    if 'Athanasius' in c['fontname']: return 'cop'
    if AR.search(c['text']): return 'ar'
    if re.search(r'[A-Za-z]',c['text']): return 'en'
    return None
def inrect(c,rects):
    x=(c['x0']+c['x1'])/2; y=(c['top']+c['bottom'])/2
    return any(r[0]<=x<=r[2] and r[1]<=y<=r[3] for r in rects)
def page_lines(p,rects):
    cs=[c for c in p.chars if c['top']<518 and c['text']!='' and not inrect(c,rects)]
    for i,c in enumerate(cs): c['i']=i
    for c in cs: c['k']=cls(c); c['cx']=(c['x0']+c['x1'])/2
    known=[c for c in cs if c['k']]
    for c in cs:
        if c['k']: continue
        same=[k for k in known if abs(k['top']-c['top'])<3 and abs(k['size']-c['size'])<2] or [k for k in known if abs(k['top']-c['top'])<6]
        c['k']=min(same,key=lambda k:abs(k['cx']-c['cx']))['k'] if same else 'en'
    out=[]
    for k in ('en','cop','ar'):
        lines=[]
        for c in [c for c in cs if c['k']==k]:
            for L in lines:
                if abs(L['top']-c['top'])<max(3,c['size']*.4) and abs(L['size']-c['size'])<6: L['cs'].append(c); break
            else: lines.append(dict(top=c['top'],size=c['size'],cs=[c]))
        for L in lines:
            ch=sorted(L['cs'],key=lambda c:c['x0'],reverse=True) if k=='ar' else L['cs']
            s=''; prev=None
            for c in ch:
                if k=='en' and prev and c['x0']-prev['x1']>c['size']*0.3 and c['x0']>prev['x0'] and c['text']!=' ' and not s.endswith(' '): s+=' '
                s+=c['text']; prev=c
            if k=='cop': s=convert(s,'Athanasius')
            elif k=='ar':
                s=unicodedata.normalize('NFKC',s.replace('�','').replace('ـ',''))
                s=s.replace('(','\0').replace(')','(').replace('\0',')')
                s=re.sub(r'[0-9\u0660-\u0669\u06f0-\u06f9]+',lambda m:m.group(0)[::-1],s)
                s=re.sub(r'\s+(?=[\u064b-\u0652])','',s); s=re.sub(r'(?<=\S) (اً|ًا)(?=\s|[.:،]|$)',r'\1',s)
            s=re.sub(r'\s+',' ',s).strip()
            if not s or re.fullmatch(r'[\s.\-_:>]*',s): continue
            out.append(dict(cs=ch,k=k,top=min(c['top'] for c in ch),bottom=max(c['bottom'] for c in ch),size=max(c['size'] for c in ch),bold=all('Bold' in c['fontname'] for c in ch if c['text'].strip()),t=s))
    return out
def rows_of(lines):
    lines=sorted(lines,key=lambda l:l['top'])
    blocks=[]
    for k in ('en','cop','ar'):
        cur=None
        for l in [l for l in lines if l['k']==k]:
            if cur and l['top']-cur['bottom']<0.45*l['size']: cur['ls'].append(l); cur['bottom']=max(cur['bottom'],l['bottom'])
            else: cur=dict(k=k,top=l['top'],bottom=l['bottom'],ls=[l]); blocks.append(cur)
    blocks.sort(key=lambda b:b['top'])
    rows=[]
    for b in blocks:
        for r in rows:
            if b['top']<r['bottom']-2 and b['bottom']>r['top']+2:
                r['bs'].append(b); r['top']=min(r['top'],b['top']); r['bottom']=max(r['bottom'],b['bottom']); break
        else: rows.append(dict(top=b['top'],bottom=b['bottom'],bs=[b]))
    # merge rows transitively
    changed=True
    while changed:
        changed=False; rows.sort(key=lambda r:r['top'])
        for i in range(len(rows)-1):
            a,b=rows[i],rows[i+1]
            if b['top']<a['bottom']-2:
                a['bs']+=b['bs']; a['bottom']=max(a['bottom'],b['bottom']); rows.pop(i+1); changed=True; break
    out=[]
    for r in rows:
        d={}
        poem=not any(b['k']=='cop' for b in r['bs'])
        for k in ('en','cop','ar'):
            ls=[l for b in r['bs'] if b['k']==k for l in b['ls']]
            if not ls: continue
            if k=='ar': d[k]=('\n' if poem else ' ').join(l['t'] for l in sorted(ls,key=lambda l:l['top'])).strip()
            else:
                chars=sorted([(c['i'],id(l),c['text']) for l in ls for c in l['cs']])
                t=''; pl=None
                for i,lid,tx in chars:
                    if k=='en' and pl is not None and lid!=pl and t:
                        if poem: t=t.rstrip()+'\n'; tx=tx.lstrip()
                        elif not t.endswith((' ','-')) and tx!=' ': t+=' '
                    t+=tx; pl=lid
                if k=='cop': t=convert(t,'Athanasius')
                d[k]='\n'.join(re.sub(r'[ \t]+',' ',x).strip() for x in t.split('\n') if x.strip())
        enl=[l for b in r['bs'] for l in b['ls'] if l['k']=='en']
        if 'en' in d and enl and all(l['bold'] for l in enl) and len(d['en'].split())<=7 and r['top']<45 and len(d.get('cop',''))<40 and not d['en'].endswith(('.',',',':')):
            d['kind']='heading'
        out.append(d)
    return out
if __name__=='__main__':
    pdf=pdfplumber.open(sys.argv[1]); pages=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(1,len(pdf.pages)+1)
    res={}
    for n in pages:
        res[n]=rows_of(page_lines(pdf.pages[n-1],LK['rects'][str(n-1)]))
    json.dump(res,open('rows.json' if len(sys.argv)<=2 else 'rows_test.json','w'),ensure_ascii=False,indent=0)
