import json,re
d=json.load(open('agpeya_dedup.json'))
TAIL=re.compile(r'\s*(Thok-?\s?sa-?patri|Ke-?\s?neen|Keneen)\b.*$',re.I)
GLORY={'en':'Glory be to the Father, and to the Son, and to the Holy Spirit, now and ever and unto the ages of all ages. Amen.',
 'cop':'Ⲇⲟⲝⲁ Ⲡⲁⲧⲣⲓ ⲕⲉ Ⲩⲓⲱ ⲕⲉ ⲁ̀ⲅⲓⲱ Ⲡ̀ⲛⲉⲩⲙⲁⲧⲓ: ⲕⲉ ⲛⲩⲛ ⲕⲉ ⲁ̀ⲓ̀ ⲕⲉ ⲓⲥ ⲧⲟⲩⲥ ⲉ̀ⲱ̀ⲛⲁⲥ ⲧⲱⲛ ⲉ̀ⲱ̀ⲛⲱⲛ ⲁ̀ⲙⲏⲛ.',
 'ar':'المجد للآب والابن والروح القدس، الآن وكل أوان وإلى دهر الدهور. آمين.','cls':'resp'}
NOW={'en':'Now and forever and unto the ages of all ages. Amen.','cop':'Ⲕⲉ ⲛⲩⲛ ⲕⲉ ⲁ̀ⲓ̀ ⲕⲉ ⲓⲥ ⲧⲟⲩⲥ ⲉ̀ⲱ̀ⲛⲁⲥ ⲧⲱⲛ ⲉ̀ⲱ̀ⲛⲱⲛ ⲁ̀ⲙⲏⲛ.',
 'ar':'الآن وكل أوان وإلى دهر الدهور. آمين.','cls':'resp'}
RESP={1:GLORY,2:NOW,3:NOW,4:GLORY,5:NOW}
EVA={'Luke':('Luke','لوقا'),'John':('John','يوحنا'),'Matthew':('Matthew','متى'),'Mark':('Mark','مرقس')}
WC={'kind':'wc','en':'We worship You, O Christ, with Your good Father and the Holy Spirit, for You {V} and saved us.',
 'cop':'Ⲧⲉⲛⲟⲩⲱϣⲧ ⲙ̀ⲙⲟⲕ ⲱ̀ Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ: ⲛⲉⲙ Ⲡⲉⲕⲓⲱⲧ ⲛ̀ⲁ̀ⲅⲁⲑⲟⲥ ⲛⲉⲙ Ⲡⲓⲡ̀ⲛⲉⲩⲙⲁ ⲉⲑⲟⲩⲁⲃ: ϫⲉ {C} ⲁⲕⲥⲱϯ ⲙ̀ⲙⲟⲛ.',
 'ar':'نسجد لك أيها المسيح مع أبيك الصالح والروح القدس لأنك {A} وخلصتنا.'}
count=0
for s in d['sections']:
    R=s['rows']; out=[]; i=0
    while i<len(R):
        r=R[i]
        if not(r.get('kind')=='heading' and r.get('en')=='The Gospel'): out.append(r); i+=1; continue
        j=i+1; ref=None; ev=None
        if j<len(R) and re.match(r'\((\w+)',R[j].get('en','')): ref=R[j]; ev=re.match(r'\((\w+)',ref['en']).group(1); j+=1
        k=j
        while k<len(R) and R[k].get('kind')=='rubric' and re.match(r'(A chapter|according to|may his)',R[k].get('en',''),re.I): k+=1
        if not ev or k==j: out.append(r); i+=1; continue
        # gospel text up to "Glory be to God forever"
        g=k
        while g<len(R) and 'Glory be to God forever' not in (R[g].get('en') or '') and R[g].get('kind')!='heading': g+=1
        if g>=len(R) or R[g].get('kind')=='heading': out.append(r); i+=1; continue
        e,a=EVA.get(ev,(ev,ev))
        out += [r, ref, {'en':f'A reading from the Holy Gospel according to Saint {e}. May his blessings be with us all. Amen.',
                         'ar':f'فصل من بشارة الإنجيل المقدس بحسب القديس {a} البشير. بركاته علينا. آمين.','cls':'gintro'}]
        out += R[k:g+1]
        out.append(dict(WC))
        # litanies
        m=g+1; lit=[]
        while m<len(R):
            x=R[m]; t=(x.get('en') or '').strip()
            if x.get('kind')=='heading' or '41 times' in t or (x.get('kind')=='rubric' and not re.match(r'(Father, the Son|\(Now and)',t)) or 'Glory be to God forever' in t: break
            m+=1
            if x.get('kind')=='rubric': continue          # "(Glory be to the Father…)" fragments of the book
            t=TAIL.sub('',t); t=re.sub(r'\s*\(Glory be to the\s*$','',t).strip()
            if not t or re.match(r'^(touse|E-onas|ke-is)',t,re.I): continue
            if lit and (t[0].islower() or not re.search(r'[.!?”"]\s*$',lit[-1])): lit[-1]=lit[-1].rstrip()+' '+t
            else: lit.append(t)
        for n,t in enumerate(lit,1):
            out.append({'en':f'{n}. {t}','cls':'litany'})
            if n in RESP: out.append(dict(RESP[n]))
        count+=1; i=m
    s['rows']=out
print('gospel blocks rebuilt',count)
json.dump(d,open('/home/claude/copticslides/reader/data/agpeya.json','w'),ensure_ascii=False,separators=(',',':'))
