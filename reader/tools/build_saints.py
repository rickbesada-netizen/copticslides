"""Glorification books (St Bishoy Coptic Orthodox Church) -> data/glorifications.json, and the saints
list -> data/saints.json with each saint's commemoration days found in the Synaxarium titles.

usage: python build_saints.py <folder of extracted glorification json files>
"""
import json, os, re, sys
D = os.path.join(os.path.dirname(__file__), '..', 'data')
src = sys.argv[1]
BOOKS = ['george', 'mark', 'mary', 'mary-michael', 'demiana', 'mina', 'moses', 'philopateer', 'bishoy-karas',
         'bishoy-paul', 'stephanos', 'maymar-michael']
secs = []
for b in BOOKS:
    s = json.load(open(os.path.join(src, b + '.json'), encoding='utf-8'))['sections'][0]
    rows = s['rows']
    # drop the cover and blessing pages: start at the second copy of the book's title heading
    heads = [i for i, r in enumerate(rows) if r.get('kind') == 'heading']
    first = rows[heads[0]].get('en') if heads else None
    again = [i for i in heads[1:] if rows[i].get('en') == first]
    if again: rows = rows[again[0]:]
    secs.append({'id': 'glor-' + b, 'title': s['title'], 'rows': rows})
json.dump({'source': 'St Bishoy Coptic Orthodox Church, Rites of Glorification (Coptic | English | Arabic)', 'sections': secs},
          open(os.path.join(D, 'glorifications.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

# saints: names for the general responses, the book with their hymns, and how to find their days
SAINTS = [
    ('mary', 'the holy Theotokos Saint Mary', 'والدة الإله القديسة مريم', 'Ϯⲑⲉⲟ̀ⲧⲟⲕⲟⲥ ⲉⲑⲟⲩⲁⲃ Ⲙⲁⲣⲓⲁ', 'glor-mary', r'Virgin,? (?:St\.? |Saint )?Mary|Theotokos|Lady,? the Virgin', 21),
    ('michael', 'the holy Archangel Michael', 'رئيس الملائكة الجليل ميخائيل', 'ⲡⲓⲁⲣⲭⲏⲁⲅⲅⲉⲗⲟⲥ ⲉⲑⲟⲩⲁⲃ Ⲙⲓⲭⲁⲏⲗ', 'glor-mary-michael', r'Archangel Michael|Michael,? the Archangel', 12),
    ('george', 'Saint George', 'الشهيد العظيم مارجرجس', 'ⲡⲓⲁ̀ⲅⲓⲟⲥ Ⲅⲉⲱⲣⲅⲓⲟⲥ', 'glor-george', r'(?:Saint|St\.?) George\b(?! of Alexandria)(?! (?:the )?(?:Mozahem|Muzahem|al-Muzahim))', None),
    ('mark', 'Saint Mark the Apostle', 'مارمرقس الرسول', 'ⲡⲓⲁ̀ⲅⲓⲟⲥ Ⲙⲁⲣⲕⲟⲥ ⲡⲓⲁ̀ⲡⲟⲥⲧⲟⲗⲟⲥ', 'glor-mark', r'(?:Saint|St\.?) Mark,? the (?:Apostle|Evangelist)|Mark,? the (?:Apostle|Evangelist)', None),
    ('demiana', 'Saint Demiana', 'القديسة دميانة', 'ϯⲁ̀ⲅⲓⲁ Ⲇⲏⲙⲓⲁⲛⲏ', 'glor-demiana', r'Dem[iy]ana', None),
    ('mina', 'Saint Mina', 'الشهيد مارمينا', 'ⲡⲓⲁ̀ⲅⲓⲟⲥ Ⲙⲏⲛⲁ', 'glor-mina', r'Mari-?Mina|Mina,? the Wonder|\bMenas\b|(?:Saint|St\.?) Mina\b(?!,? (?:the Deacon|Bishop|the Monk))', None),
    ('moses', 'Saint Moses the Black', 'القديس موسى الأسود', 'ⲡⲓⲁ̀ⲅⲓⲟⲥ Ⲙⲱⲩ̀ⲥⲏⲥ', 'glor-moses', r'Moses the (?:Black|Strong|Ethiopian)|Abba Moses\b', None),
    ('philopateer', 'Saint Philopateer Mercurius', 'القديس فيلوباتير مرقوريوس (أبي سيفين)', 'ⲡⲓⲁ̀ⲅⲓⲟⲥ Ⲫⲓⲗⲟⲡⲁⲧⲏⲣ Ⲙⲉⲣⲕⲟⲩⲣⲓⲟⲥ', 'glor-philopateer', r'Mercurius|Philopat[eh]e?r|Abu Saif', None),
    ('bishoy', 'Abba Bishoy', 'الأنبا بيشوي', 'ⲁⲃⲃⲁ Ⲡⲓϣⲱⲓ', 'glor-bishoy-karas', r'Bisho[iy]|Pisho[iy]', None),
    ('karas', 'Abba Karas', 'الأنبا كاراس', 'ⲁⲃⲃⲁ Ⲕⲁⲣⲁⲥ', 'glor-bishoy-karas', r'\bKaras\b', None),
    ('paul-tammoh', 'Abba Paul of Tammoh', 'الأنبا بولا الطموهي', 'ⲁⲃⲃⲁ Ⲡⲁⲩⲗⲉ', 'glor-bishoy-paul', r'Paul of Tam+o[uh]+|Tamoh|Tammoh', None),
    ('antony', 'our holy father Abba Antony', 'أبينا القديس الأنبا أنطونيوس', 'ⲡⲉⲛⲓⲱⲧ ⲉⲑⲟⲩⲁⲃ ⲁⲃⲃⲁ Ⲁⲛⲧⲱⲛⲓ', 'glor-stephanos', r'Ant(?:h)?ony the Great|\bSt\.? Ant(?:h)?ony\b|Anthony,? the Star of the Desert', None),
    ('stephen', 'Saint Stephen the Archdeacon', 'القديس اسطفانوس رئيس الشمامسة', 'ⲡⲓⲁⲣⲭⲏⲇⲓⲁⲕⲱⲛ Ⲥⲧⲉⲫⲁⲛⲟⲥ', 'glor-stephanos', r'Stephen,? the (?:Archdeacon|First Martyr|Protomartyr)|Archdeacon Stephen', None),
]
VOC = {'mary': ('سيدتنا والدة الإله القديسة مريم', 1), 'michael': ('رئيس الملائكة الجليل ميخائيل', 0), 'george': ('شهيد المسيح مارجرجس', 0),
       'mark': ('ناظر الإله الإنجيلي مرقس الرسول', 0), 'demiana': ('عروس المسيح القديسة دميانة', 1), 'mina': ('شهيد المسيح مارمينا', 0),
       'moses': ('أبانا القديس الأنبا موسى الأسود', 0), 'philopateer': ('شهيد المسيح أبي سيفين', 0), 'bishoy': ('أبانا القديس الأنبا بيشوي', 0),
       'karas': ('أبانا القديس الأنبا كاراس', 0), 'paul-tammoh': ('أبانا القديس الأنبا بولا الطموهي', 0),
       'antony': ('أبانا القديس الأنبا أنطونيوس', 0), 'stephen': ('رئيس الشمامسة اسطفانوس', 0)}
syn = json.load(open(os.path.join(D, 'synaxarium.json'), encoding='utf-8'))['days']
out = []
for sid, en, ar, cop, doc, rx, monthly in SAINTS:
    days = sorted({k for k, e in syn.items() if any(re.search(rx, t, re.I) for t in e['titles'])},
                  key=lambda k: tuple(map(int, k.split('-'))))
    out.append({'id': sid, 'en': en, 'ar': ar, 'cop': cop, 'doc': doc, 'days': days, 'monthly': monthly,
                'arv': VOC[sid][0], 'fem': bool(VOC[sid][1])})
    print(sid, len(days), days[:8], 'monthly' if monthly else '')
json.dump({'saints': out}, open(os.path.join(D, 'saints.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

# library: Saints' Glorifications under Special
L = json.load(open(os.path.join(D, 'library.json'), encoding='utf-8'))
for s in secs:
    heads = [[i, r.get('en') or r.get('ar', '')] for i, r in enumerate(s['rows']) if r.get('kind') == 'heading' and len(r.get('en', '')) < 90]
    L['docs'][s['id']] = {'file': 'glorifications.json', 'title': s['title'], 'heads': heads}
L['nodes']['saints'] = {'id': 'saints', 'title': {'en': "Saints' Glorifications", 'ar': 'تماجيد القديسين'}, 'icon': 'saints', 'view': 'list',
                        'items': [{'doc': s['id']} for s in secs]}
sp = L['nodes']['special']['items']
if not any(x.get('node') == 'saints' for x in sp): sp.insert(1, {'node': 'saints'})
json.dump(L, open(os.path.join(D, 'library.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
