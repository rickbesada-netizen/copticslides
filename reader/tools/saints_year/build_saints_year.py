import json, re, sys
sys.path.insert(0,'/home/claude/copticslides/reader/tools/saints_year')
from names import N, STOP, name_pair
exec(open('/home/claude/copticslides/reader/tools/saints_year/extract.py').read().split("json.dump(items")[0])
def subject(t):
    s=re.sub(r'\([^)]*\)','',t); s=re.sub(r'"','',s)
    s=re.sub(r'^\d+\.\s*','',s)
    s=re.sub(r'^(The\s+)?((Commemoration|Consecration|Construction|Departure|Martyrdom|Translocation|Translation|Transfer|Relocation|Discovery|Appearance|Return|Birth|Dormition|Preaching|Coming|Miracle)\s+(of\s+)?(the\s+)?(?:first\s+)?(?:Church(?:es)?\s+(?:of|for)\s+|church\s+of\s+|[Aa]ltar\s+(?:of|for)\s+(?:the\s+)?)?(Relics\s+of\s+|Body\s+of\s+|Head\s+of\s+|Martyrdom\s+of\s+|Departure\s+of\s+)?(the\s+)?)+','',s,flags=re.I)
    s=re.sub(r'\s+(?:in|at|from|to)\s+[A-Z][\w-]*(?:\s+[A-Z][\w-]*)*\s*$','',s)
    return re.sub(r'\s+',' ',s).strip(' .,')
def names_in(subj):
    subj=re.sub(r"\b(the\s+)?(Friend|Brother|Disciple|Slave|Tutor|wife|Wife|cousin|Mother|mother|Son|son|Companion|Grandfather|Sister|sister|disciple|brother|friend)\s+of\s+(the\s+)?(St\.|Saint|Anba|Abba)?\s*[A-Z][\w'-]*(\s+the\s+\w+)?",'',subj)
    subj=re.sub(r'\bMagdalene\b','',subj)
    s=re.sub(r'\bof\s+(the\s+)?[A-Z][\w\'-]*(\s+[A-Z][\w\'-]*)*','',subj)   # drop "of Place"
    s=re.sub(r'\b(the|of|and|his|her|their)\b',' ',s,flags=re.I)
    toks=[w for w in re.findall(r"[A-Z][a-zA-Z'-]+",s) if w not in STOP and not re.fullmatch(r'[IVX]+',w) and not re.search(r'(teenth|tieth|th|ieth|nd|rd|st)$',w) or w in N]
    toks=[w for w in toks if w not in STOP and not re.match(r'(Twenty|Thirty|Forty|Fifty|Sixty|Seventy|Eighty|Ninety|El-)',w) and not w.endswith('-')]
    out=[]
    for w in toks:
        w=w.replace("'",'')
        if w not in out: out.append(w)
    return out[:5]
AR_CAT={'martyr':('الشهيد','الشهيدة','الشهداء'),'pope':('البابا','البابا','الآباء البطاركة'),'bishop':('الأنبا','الأنبا','الآباء الأساقفة'),
 'apostle':('القديس','القديسة','الرسل القديسين'),'prophet':('النبي','النبية','الأنبياء'),'monk':('القديس الأنبا','القديسة','القديسين'),
 'saint':('القديس','القديسة','القديسين'),'angel':('رئيس الملائكة','رئيس الملائكة','الملائكة')}
AR_TAIL={'pope':' البطريرك','bishop':' الأسقف','apostle':' الرسول'}
COP_CAT={'martyr':('ⲡⲓⲙⲁⲣⲧⲩⲣⲟⲥ ⲉⲑⲟⲩⲁⲃ','ϯⲙⲁⲣⲧⲩⲣⲟⲥ ⲉⲑⲟⲩⲁⲃ','ⲛⲓⲙⲁⲣⲧⲩⲣⲟⲥ ⲉⲑⲟⲩⲁⲃ'),'pope':('ⲡⲉⲛⲓⲱⲧ ⲉⲑⲟⲩⲁⲃ ⲡⲓⲁⲣⲭⲏⲉⲣⲉⲩⲥ ⲁⲃⲃⲁ',)*2+('ⲛⲉⲛⲓⲟϯ ⲉⲑⲟⲩⲁⲃ ⲛ̀ⲁⲣⲭⲏⲉⲣⲉⲩⲥ',),
 'bishop':('ⲡⲉⲛⲓⲱⲧ ⲉⲑⲟⲩⲁⲃ ⲡⲓⲉ̀ⲡⲓⲥⲕⲟⲡⲟⲥ ⲁⲃⲃⲁ',)*2+('ⲛⲉⲛⲓⲟϯ ⲉⲑⲟⲩⲁⲃ ⲛ̀ⲉ̀ⲡⲓⲥⲕⲟⲡⲟⲥ',),'apostle':('ⲡⲓⲁ̀ⲡⲟⲥⲧⲟⲗⲟⲥ ⲉⲑⲟⲩⲁⲃ','ϯⲁ̀ⲅⲓⲁ','ⲛⲓⲁ̀ⲡⲟⲥⲧⲟⲗⲟⲥ ⲉⲑⲟⲩⲁⲃ'),
 'prophet':('ⲡⲓⲡ̀ⲣⲟⲫⲏⲧⲏⲥ ⲉⲑⲟⲩⲁⲃ','ϯⲡ̀ⲣⲟⲫⲏⲧⲏⲥ ⲉⲑⲟⲩⲁⲃ','ⲛⲓⲡ̀ⲣⲟⲫⲏⲧⲏⲥ ⲉⲑⲟⲩⲁⲃ'),'monk':('ⲡⲉⲛⲓⲱⲧ ⲉⲑⲟⲩⲁⲃ ⲁⲃⲃⲁ','ϯⲁ̀ⲅⲓⲁ','ⲛⲉⲛⲓⲟϯ ⲉⲑⲟⲩⲁⲃ'),
 'saint':('ⲡⲓⲁ̀ⲅⲓⲟⲥ','ϯⲁ̀ⲅⲓⲁ','ⲛⲏⲉⲑⲟⲩⲁⲃ'),'angel':('ⲡⲓⲁⲣⲭⲏⲁⲅⲅⲉⲗⲟⲥ ⲉⲑⲟⲩⲁⲃ',)*2+('ⲛⲓⲁⲅⲅⲉⲗⲟⲥ ⲉⲑⲟⲩⲁⲃ',)}
EN_CAT={'martyr':('the holy martyr','the holy martyr','the holy martyrs'),'pope':('our holy father Pope',)*2+('our holy fathers the Patriarchs',),
 'bishop':('our holy father Abba',)*2+('our holy fathers the Bishops',),'apostle':('Saint',)*2+('the holy Apostles',),'prophet':('the holy prophet','the holy prophetess','the holy prophets'),
 'monk':('our holy father Abba','Saint','the holy fathers'),'saint':('Saint',)*2+('the saints',),'angel':('the Archangel',)*2+('the holy angels',)}
EN_TAIL={'bishop':' the Bishop','apostle':' the Apostle'}
def join(xs,sep,last): return xs[0] if len(xs)==1 else sep.join(xs[:-1])+last+xs[-1]
out=[]; seen=set()
for it in items:
    subj=subject(it['title']); ns=names_in(subj)
    if not ns: continue
    if it['cat']=='saint' and re.search(r'Theotokos|Virgin Mary|Lady',it['title']): continue
    pl=len(ns)>1 or bool(re.search(r'\b(Martyrs|Companions|Children|Sons|Brothers|Sisters|Virgins|Men|Women|Elders|Saints)\b',it['title']))
    fem=it['fem'] and not pl
    g=2 if pl else (1 if fem else 0)
    pairs=[name_pair(w) for w in ns]
    en_names=join(ns,', ',' and '); ar_names=join([a for a,c in pairs],' و',' و'); cop_names=join([c for a,c in pairs],' ⲛⲉⲙ ',' ⲛⲉⲙ ')
    cat=it['cat']
    E=(EN_CAT[cat][g]+' '+en_names+('' if pl else EN_TAIL.get(cat,''))).strip()
    if pl and re.search(r'Companions|Children|Sons|Brothers|Sisters|Virgins',it['title']): E+=' and their companions'
    A=AR_CAT[cat][g]+' '+ar_names+('' if pl else AR_TAIL.get(cat,''))
    if cat=='monk' and fem: A='القديسة '+ar_names
    C=COP_CAT[cat][g]+' '+cop_names+(' ⲡⲓⲁ̀ⲡⲟⲥⲧⲟⲗⲟⲥ' if cat=='apostle' and not pl and g==1 else '')
    key=(it['day'],en_names)
    if key in seen: continue
    seen.add(key)
    out.append(dict(id='sx-%s-%d'%(it['day'],len([o for o in out if o['day']==it['day']])+1),day=it['day'],title=it['title'],cat=cat,pl=pl,fem=fem,en=E,ar=A,cop=C))
for o in out:
    if 'Magdalene' in o['title']: o.update(en='Saint Mary Magdalene', ar='القديسة مريم المجدلية', cop='ϯⲁ̀ⲅⲓⲁ Ⲙⲁⲣⲓⲁ ϯⲙⲁⲅⲇⲁⲗⲏⲛⲏ', pl=False, fem=True, cat='saint')
json.dump(dict(note='Saints of the Synaxarium, with names in English, Arabic and Coptic. Coptic and Arabic names are transliterated where no traditional form was on file.',saints=out),
          open('/home/claude/copticslides/reader/data/saints-year.json','w'),ensure_ascii=False,indent=0)
print(len(out))
for o in out[::12]: print(o['day'],o['cat'],'|',o['en'],'|',o['ar'],'|',o['cop'])
