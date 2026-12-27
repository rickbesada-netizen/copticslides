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

# ---- the tune of each part (St Bishoy Church, Mississauga, "Hymn of the Seven Tunes" hazzat booklet; St George, Nazlet el-Samman hymn library)
TUNES = [('Ⲡⲓⲟⲩⲱⲓⲛⲓ ⲛ̀ⲧⲁⲫⲙⲏⲓ', 'First tune — the festal tune', 'الطريقة الأولى — اللحن الفرايحي', "Et-taree'a el-oola — el-lahn el-farayhee"),
         ('Ϧⲉⲛ ⲡ̀ϫⲓⲛⲑ̀ⲣⲉϥⲓ̀', 'Second tune — to the tune of Ⲡⲓⲱⲓⲕ (Pi-oik)', 'الطريقة الثانية — على وزن لحن بي أويك', "Et-taree'a eth-thanya — 'ala wazn lahn Pi-oik"),
         ('Ⲥⲱⲧⲉⲙ ⲉ̀ⲧⲉⲛⲥ̀ⲙⲏ', 'Third tune — to the tune of “Rejoice, O Mary” (Ⲟⲩⲛⲟϥ ⲙ̀ⲙⲟ)', 'الطريقة الثالثة — على وزن افرحي يا مريم', "Et-taree'a eth-thaletha — 'ala wazn efrahee ya Maryam"),
         ('Ⲉⲑⲣⲉⲛⲉⲣⲡ̀ⲉⲙⲡ̀ϣⲁ', 'Fourth tune — to the tune of Ⲙⲁⲣⲉⲛⲟⲩⲱⲛϩ ⲉ̀ⲃⲟⲗ (the second Lobsh)', 'الطريقة الرابعة — على وزن مارين أوؤنه (لبش الهوس الثاني)', "Et-taree'a er-rabe'a — 'ala wazn Maren-ouonh (lobsh el-hoos eth-thanee)"),
         ('Ϩⲏⲡⲡⲉ ⲟⲩⲡⲉⲑⲛⲁⲛⲉϥ', 'Fifth tune — to the tune of Ϧⲉⲛ ⲟⲩϣⲱⲧ (the first Lobsh)', 'الطريقة الخامسة — على وزن خين أوشوت (لبش الهوس الأول)', "Et-taree'a el-khamesa — 'ala wazn Khen oushot (lobsh el-hoos el-awwal)"),
         ('Ⲛⲁⲓ ⲉ̀ⲧⲁϥϩⲟⲧⲡⲟⲩ', 'Sixth tune — to the tune of Ⲉ̀ⲃⲟⲗϩⲓⲧⲉⲛ', 'الطريقة السادسة — على وزن إيفول هيتين', "Et-taree'a es-sadesa — 'ala wazn Evol-heeten"),
         ('Ϧⲉⲛ ϩⲁⲛⲯⲁⲗⲙⲟⲥ', 'Seventh tune — to the tune of Ⲡⲟⲩⲣⲟ', 'الطريقة السابعة — على وزن بؤرو', "Et-taree'a es-sabe'a — 'ala wazn Ep-ouro"),
         ('Ⲛⲑⲟ ⲑ̀ⲙⲁⲩ ⲙ̀ⲡⲓⲟⲩⲱⲓⲛⲓ', 'From here to the end in the annual tune', 'ومن هنا إلى النهاية باللحن السنوي', "Wa men hona ela en-nehaya bel-lahn es-sanawee")]
def with_tunes(rows):
    rows = [r for r in rows if r.get('cls') != 'tune']; out = []
    for r in rows:
        for start, en, ar, lat in TUNES:
            if (r.get('cop') or '').replace(' ', '').startswith(start.replace(' ', '')): out.append({'kind': 'rubric', 'cls': 'tune', 'en': en, 'ar': ar, 'ar_lat': lat})
        out.append(r)
    return out
rite = json.load(open(D + 'rite.json'))
for k in ('nativity', 'theophany', 'resurrection'): rite['seasons'][k]['slots']['seven'] = with_tunes(rite['seasons'][k]['slots']['seven'])
open(D + 'rite.json', 'w').write(json.dumps(rite, ensure_ascii=False, indent=2) + '\n')
print('tunes marked', sum(r.get('cls') == 'tune' for r in rite['seasons']['nativity']['slots']['seven']))
