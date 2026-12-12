import json, re
exec(open('/home/claude/copticslides/reader/tools/saints_year/parse.py').read().split("json.dump(res")[0])
FEM=set('''Sophia Basilissa Matruna Thecla Melitina Theopista Theognosta Justina Anastasia Pelagia Hannah Marina Barbara Juliana Demiana Euphemia Martha Elizabeth Anna Susanna Tosia Rebecca Dulagi Irene Erene Catherine Katherine Febronia Hilaria Christina Apollonia Sarah Theodora Athanasia Euphrosyne Eugenia Matra Mary Mariam Maria Eudoxia Helen Helena Helena Sousanna Arbsima Repsima Agathe Agatha Lucia Iraie Herai Eraee Taiis Thais Paesia Bisada Anysia Theodosia Verena Kyriaki Marcella Salome Mariamne Fabronia Juliet Julitta Dorothea Dorothy Domnina Archelaa Archelia Eupraxia Eumenia Mehraeel Paraskevi Xenia Sylvia Abraxia Tabitha Ruth Deborah Mehrael Rhipsime Shasha Nawna Dimiana Sufia Euphrosina Synclitica Melania Olympia Hripsime Philothea Natalia Kopia Tecla Tegla Basin Kalonia Alexandria'''.split())
POPE=re.compile(r'\b(Pope|Patriarch)\b',re.I); BISHOP=re.compile(r'\b(Bishop|Archbishop|Metropolitan)\b',re.I)
APOS=re.compile(r'\b(Apostle|Disciple|Disciples|Evangelist|the Seventy)\b'); PROPH=re.compile(r'\b(Prophet|Prophetess)\b')
MART=re.compile(r'\bMartyr',re.I); MONK=re.compile(r'\b(Monk|Hermit|Anchorite|Ascetic|Stylite|Abbot|Hegumen|Recluse|Archimandrite|Solitary|Monastery)\b',re.I)
ANGEL=re.compile(r'\b(Archangel|Angel)\b')
CURATED=re.compile(r'Virgin St\. Mary|Archangel Michael|St\. George\b|Mark the Apostle|St\. Mark\b|Demiana|St\. Mina\b|Mari Mina|Moses the Black|Mercurius|Philopateer|Abba Bishoy|St\. Bishoy|Karas|Paul of Tam|Great St\. Anthony|St\. Antony|St\. Anthony\b|Stephen the Archdeacon')
def name_of(p):
    q=re.sub(r'\([^)]*\)','',p)
    m=re.search(r"\b(?:Sts?\.|Saints?|Pope|Abba|Anba|Abu|Father|Prophet|Prophetess|Righteous|Patriarch|Bishop|Archangel)\s+(.*)",q)
    s=m.group(1) if m else re.sub(r'^(The\s+)?(Martyrdom|Departure|Commemoration|Translocation|Translation|Transfer|Relics|Appearance|Miracle)\s+(of\s+)?(the\s+)?','',q)
    s=re.sub(r'^(?:St\.|Saint|Abba|Anba)\s+','',s.strip())
    s=re.split(r',|\bthe\b|\bof the\b|\bwho\b|\bin the\b|\bfrom\b|\bwith\b|\bBishop\b|\bPope\b|\bPatriarch\b|\b\d',s)[0]
    s=re.sub(r'^(Departure|Martyrdom|Commemoration)\s+of\s+','',s).strip(' .')
    return s
items=[]
for k,p in res:
    if SKIP.search(p) or CURATED.search(p): continue
    if re.search(r'Consecration|Re-Opening|Construction',p) and not re.search(r'\b(St\.|Sts\.|Saint|Saints|Mari|Anba|Abba|Archangel|Martyrs)',p): continue
    nm=name_of(p)
    if not nm or len(nm)>60: nm=nm[:60]
    plural=bool(re.search(r'\bSts\.|\bSaints\b|\band\b|\bMartyrs\b|\bCompanions\b|\bChildren\b|\bSons\b|\bBrothers\b|\bSisters\b',p))
    first=re.findall(r'[A-Z][a-z]+',nm)
    fem=bool(re.search(r'\bVirgin\b|\bher\b|\bShe\b|\bWife\b',p) and not re.search(r'\bHis\b',p)) or (first and first[0] in FEM)
    cat=('angel' if ANGEL.search(p) else 'pope' if POPE.search(p) else 'bishop' if BISHOP.search(p) else 'apostle' if APOS.search(p)
         else 'prophet' if PROPH.search(p) else 'martyr' if MART.search(p) else 'monk' if MONK.search(p) else 'saint')
    if re.match(r'(The\s+)?Departure',p) and cat=='saint': cat='monk'
    items.append(dict(day=k,title=p,en=nm,cat=cat,pl=plural,fem=bool(fem)))
json.dump(items,open('/home/claude/work/syn/items2.json','w'),ensure_ascii=False,indent=0)
import collections; print(len(items), collections.Counter(i['cat'] for i in items), sum(i['pl'] for i in items), sum(i['fem'] for i in items))
for i in items: print(i['day'],'|',i['cat'],'pl' if i['pl'] else '','F' if i['fem'] else '','|',i['en'],'||',i['title'][:90])
