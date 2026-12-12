import json, re, collections
d=json.load(open('/home/claude/copticslides/reader/data/synaxarium.json'))['days']
SKIP=re.compile(r'\b(Feast|Council|Earthquake|Eclipse|Consecration|Consecrat|Assembly|Nayrouz|Synod|Annunciation of|Appearance of the Cross|church of|Church of|Building|Nativity|Circumcision|Baptism|Theophany|Entrance|Ascension|Pentecost|Transfiguration|Resurrection|Wedding|Flight|Entry|Presentation|Fast|Lent|Covenant|Revelation|Massacre|Return of the Head|Hezekiah\'s|Recapture|Coming of the|Lamp)\b')
out=[]
def split(t):
    t=re.sub(r'\s+On this day.*','',t); t=re.sub(r'\s+(In the name of|The church celebrates|On this).*','',t)
    parts=re.split(r'(?:^|\s)\d{1,2}\.\s+',' '+t)
    return [p.strip(' .') for p in parts if p.strip(' .')]
for k in d:
    for t in d[k]['titles']:
        for p in split(t):
            if len(p)>170: p=p[:170]
            out.append((k,p))
seen=set(); res=[]
for k,p in out:
    if (k,p) in seen: continue
    seen.add((k,p)); res.append((k,p))
json.dump(res,open('/home/claude/work/syn/items.json','w'),ensure_ascii=False)
sk=[x for x in res if SKIP.search(x[1])]
print(len(res), 'skip',len(sk))
for x in sk: print('SKIP',x)
