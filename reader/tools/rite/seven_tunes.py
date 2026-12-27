"""The Hymn of the Seven Tunes (the rest of the Adam morning doxology, from Ⲡⲓⲟⲩⲱⲓⲛⲓ ⲛ̀ⲧⲁⲫ̀ⲙⲏⲓ), sung at Matins of the
Nativity, Theophany and Resurrection after the morning litanies (Al-Asas pp. 271-279). Text: the library's Kiahk Psalmody copy."""
import json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data') + '/'
mid = json.load(open(D + 'midnight.json')); dea = json.load(open(D + 'deacon.json')); rite = json.load(open(D + 'rite.json')); lib = json.load(open(D + 'library.json'))
src = [s for s in mid['sections'] if s['id'] == 'mp-kiahk'][0]['rows']
a = next(i for i, r in enumerate(src) if (r.get('cop') or '').startswith('Ⲡⲓⲟⲩⲱⲓⲛⲓ ⲛ̀ⲧⲁⲫⲙⲏⲓ'))
b = next(i for i in range(a, len(src)) if (src[i].get('cop') or '').startswith('Ϩⲓⲧⲉⲛ ⲛⲟⲩⲉⲩⲭⲏ : ⲁ̀ⲣⲓϩ̀ⲙⲟⲧ'))
rows = [{'kind': 'heading', 'cls': 'sub', 'en': 'The Hymn of the Seven Tunes', 'ar': 'لحن السبع طرائق', 'ar_lat': "Lahn es-sab' tara'eq"},
        {'kind': 'rubric', 'en': 'The rest of the Adam morning doxology, sung in the seven tunes.', 'ar': 'وهو باقي ذكصولوجية باكر الآدام.', 'ar_lat': "Wa howa baqee zoksolojeyyet baker el-adam."}]
rows += [{k: (r[k].replace('روح النبوة', 'روح البنوة') if k == 'ar' else r[k]) for k in ('en', 'cop', 'ar', 'ar_lat') if r.get(k)} for r in src[a:b + 1]]   # 'Spirit of Sonship'
rows += [{'kind': 'rubric', 'en': 'Then the conclusion of the Adam Theotokias (Ⲛⲉⲕⲛⲁⲓ ⲱ̀ Ⲡⲁⲛⲟⲩϯ), ending with “O King of Peace” (Ⲡⲟⲩⲣⲟ ⲛ̀ⲧⲉ ϯϩⲓⲣⲏⲛⲏ).',
          'ar': 'ثم يقال ختام الثيؤطوكيات الآدام (نيك ناي أو بانوتي) ويختم بلحن (إبؤرو).', 'ar_lat': "Thomma yoqal khetam eth-theotokeyyat el-adam (Nek nai o Panoti) wa yokhtam belahn (Ep-ouro)."}]
for k in ('nativity', 'theophany', 'resurrection'): rite['seasons'][k]['slots']['seven'] = rows
open(D + 'rite.json', 'w').write(json.dumps(rite, ensure_ascii=False, indent=2) + '\n')
sid = 'dc-offering-of-incense-vespers-matins'; INC = [s for s in dea['sections'] if s['id'] == sid][0]['rows']
if not any(r.get('slot') == 'seven' for r in INC):
    at = next(i for i, r in enumerate(INC) if r.get('kind') == 'heading' and (r.get('en') or '').strip() == 'THE GLORIA')
    INC[at:at] = [{'kind': 'slot', 'slot': 'seven', 'w': 'morning'}]
    for did, d in lib['docs'].items():
        if (d.get('parent') or did) == sid and d.get('file') == 'deacon.json':
            for key in ('start', 'end'):
                if d.get(key) is not None and d[key] >= at: d[key] += 1
            s0 = d.get('start') or 0; e0 = len(INC) if d.get('end') is None else d['end']
            if 'heads' in d: d['heads'] = [[i - s0, (INC[i].get('en') or INC[i].get('cop') or '').strip()] for i in range(s0, e0) if INC[i].get('kind') == 'heading']
    json.dump(dea, open(D + 'deacon.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump(lib, open(D + 'library.json', 'w'), ensure_ascii=False, indent=2)
print(len(rows), 'rows')
