import json
P={"kind":"role","en":"Priest:","cop":"Ⲡⲓⲡ̀ⲣⲉⲥⲃⲩⲧⲉⲣⲟⲥ:","ar":"يقول الكاهن:"}
Ps={"kind":"role","en":"Priest:","cop":"Ⲡⲓⲡ̀ⲣⲉⲥⲃⲩⲧⲉⲣⲟⲥ:","ar":"يقول الكاهن (سراً):"}
L={"kind":"role","en":"People:","cop":"Ⲡⲓⲗⲁⲟⲥ:","ar":"يقول الشعب:"}
D={"kind":"role","en":"Deacon:","cop":"Ⲡⲓⲇⲓⲁ̀ⲕⲱⲛ:","ar":"يقول الشماس:"}
def T(e,c,a): return {"en":e,"cop":c,"ar":a}
def R(e,a): return {"kind":"rubric","en":e,"ar":a}
def H(e,a,c=None):
    r={"kind":"heading","en":e,"ar":a}
    if c: r["cop"]=c
    return r
def save(n,rows): json.dump(rows,open('/home/claude/lit/tx/p%03d.json'%n,'w'),ensure_ascii=False); print('saved',n,len(rows))
