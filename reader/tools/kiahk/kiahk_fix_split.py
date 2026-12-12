import json, re, collections, unicodedata, glob
W=r'[Ⲁ-⳿Ϣ-ϯ̀̅]+'
def key(w):
    w=unicodedata.normalize('NFD',w); w=re.sub('[̀̅]','',w)
    return ''.join(chr(ord(c)+1) if (0x2C80<=ord(c)<=0x2CE3 or 0x03E2<=ord(c)<=0x03EF) and ord(c)%2==0 else c for c in w)
cnt=collections.Counter()
def walk(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='cop' and isinstance(v,str):
                for w in re.findall(W,v): cnt[key(w)]+=1
            else: walk(v)
    elif isinstance(o,list):
        for x in o: walk(x)
for f in glob.glob('/home/claude/copticslides/reader/data/*.json')+glob.glob('/home/claude/copticslides/reader/data/pascha/*.json'):
    try: walk(json.load(open(f)))
    except Exception as e: pass
D=json.load(open('kiahk_rows.json'))
walk(D['rows'])
print('vocab',len(cnt))
fixes=[]
def fix(text):
    toks=text.split(' '); out=[]
    for tok in toks:
        if out:
            a=out[-1]
            ka,kb=key(re.sub(r'[^Ⲁ-⳿Ϣ-ϯ]','',a)),key(re.sub(r'[^Ⲁ-⳿Ϣ-ϯ]','',tok))
            if ka and kb and re.fullmatch(W,a) and re.match(r'[Ⲁ-⳿Ϣ-ϯ]',tok):
                kj=ka+kb
                if cnt[kj]>=2 and (cnt[ka]<2 or cnt[kb]<2):
                    fixes.append((a,tok)); out[-1]=a+tok; continue
        out.append(tok)
    return ' '.join(out)
for r in D['rows']:
    if r.get('cop') and r.get('kind')!='heading': r['cop']='\n'.join(fix(l) for l in r['cop'].split('\n'))
D['rows']=[r for r in D['rows'] if r.get('en')!='TheDoxologies']
json.dump(D,open('kiahk_rows.json','w'),ensure_ascii=False)
print(len(fixes), fixes[:30])
unk=collections.Counter(w for r in D['rows'] for w in re.findall(W,r.get('cop','')) if cnt[key(w)]<2)
print(len(unk), unk.most_common(40))
