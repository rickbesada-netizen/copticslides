import json,glob,re,sys
HAR=re.compile('[\u064B-\u0652\u0670]')
texts=set()
def walk(x):
    if isinstance(x,dict):
        if isinstance(x.get('ar'),str) and 'ar_lat' not in x: texts.add(x['ar'])
        for k,v in x.items():
            if k in('title',) and isinstance(v,str) and re.search('[\u0621-\u064A]',v): texts.add(v)
            if k=='paras' and isinstance(v,list): texts.update(p for p in v if isinstance(p,str) and re.search('[\u0621-\u064A]',p))
            walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
for f in glob.glob('/home/claude/copticslides/reader/data/**/*.json',recursive=True):
    if '/bible-' in f or f.endswith('/synaxarium.json'): continue
    walk(json.load(open(f)))
texts=[t for t in texts if re.search('[\u0621-\u064A]',t)]
json.dump(sorted(texts),open('/home/claude/work/ar/texts.json','w'),ensure_ascii=False)
print(len(texts), sum(map(len,texts)))
