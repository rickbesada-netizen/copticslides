import json,re,sys,time
from catt_tashkeel import CATTEncoderOnly
HAR=re.compile('[\u064B-\u0652\u0670\u0640]')
WORD=re.compile('[\u0621-\u064A\u064B-\u0652\u0670\u0640]+')
m=CATTEncoderOnly()
texts=[t for t in json.load(open('/home/claude/work/ar/texts.json')) if re.search('[\u064B-\u0652]',t)]
def vocal(w):
    b=HAR.sub('',w); cons=[c for c in b if c not in 'اوىيآ']
    return len(re.findall('[\u064B-\u0652]',w))>=max(2,len(cons))
def chunks(t):
    # split into pieces of at most ~300 chars at punctuation / spaces
    parts=re.split(r'([.،,؛;:!؟?\n()"«»\-]+)',t); out=[]; cur=''
    for p in parts:
        if len(cur)+len(p)>300 and cur: out.append(cur); cur=''
        cur+=p
    if cur: out.append(cur)
    res=[]
    for c in out:
        while len(c)>350:
            k=c.rfind(' ',0,330); k=k if k>0 else 330; res.append(c[:k]); c=c[k:]
        res.append(c)
    return res
jobs=[]  # (text index, chunk index, chunk, stripped words)
pieces={}
for ti,t in enumerate(texts):
    cs=chunks(t); pieces[ti]=cs
    for ci,c in enumerate(cs):
        ws=[HAR.sub('',w) for w in WORD.findall(c)]
        if ws: jobs.append((ti,ci,' '.join(ws)))
print('jobs',len(jobs),flush=True)
voc={}
B=64; t0=time.time()
for k in range(0,len(jobs),B):
    batch=jobs[k:k+B]
    try: outs=m.do_tashkeel_batch([j[2] for j in batch],batch_size=B,verbose=False)
    except Exception as e:
        outs=[]
        for j in batch:
            try: outs.append(m.do_tashkeel_batch([j[2]],batch_size=1,verbose=False)[0])
            except Exception: outs.append('')
    for j,o in zip(batch,outs): voc[(j[0],j[1])]=o
    if k%(B*50)==0: print(k,len(jobs),round(time.time()-t0),flush=True)
res={}
for ti,t in enumerate(texts):
    out=[]
    for ci,c in enumerate(pieces[ti]):
        o=voc.get((ti,ci),'')
        ow=WORD.findall(o)
        it=iter(ow)
        def rep(mm):
            w=mm.group(0)
            if vocal(w): 
                return w
            b=HAR.sub('',w)
            # find next output word with same base
            for cand in it:
                if HAR.sub('',cand)==b: return cand
                break
            return w
        # sequential alignment with resync
        iw=WORD.findall(c); bases=[HAR.sub('',x) for x in ow]; pos=0; parts=[]; last=0
        for mm in WORD.finditer(c):
            w=mm.group(0); b=HAR.sub('',w)
            parts.append(c[last:mm.start()]); last=mm.end()
            j=pos
            while j<len(bases) and j<pos+3 and bases[j]!=b: j+=1
            if j<len(bases) and bases[j]==b:
                parts.append(w if vocal(w) else ow[j]); pos=j+1
            else: parts.append(w)
        parts.append(c[last:]); out.append(''.join(parts))
    res[t]=''.join(out)
json.dump(res,open('/home/claude/work/ar/vocalized2.json','w'),ensure_ascii=False)
print('done',round(time.time()-t0),flush=True)
