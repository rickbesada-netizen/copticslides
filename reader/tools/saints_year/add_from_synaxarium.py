"""Add every saint of the current Synaxarium (data/synaxarium-2026.json) to data/saints-year.json,
so each saint of the day gets the composed Aspasmos, melody and responses. Existing entries are kept as they are.
English name from the English title, Arabic name from the official Arabic title, Coptic transliterated."""
import json, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from names import name_pair
DATA = os.path.join(HERE, '..', '..', 'data')
syn = json.load(open(os.path.join(DATA, 'synaxarium-2026.json')))['days']
SY = json.load(open(os.path.join(DATA, 'saints-year.json')))
saints = SY['saints']
SAINTLY = re.compile(r'\bSts?\.|\b(Saints?|Anba|Abba|Pope|Prophet|Apostle|Martyrs?|Righteous|Bishop|Patriarch|Hegumen|Anchorite|Monk|Mari)\b')
SKIP = re.compile(r'\b(Feast|Council|Assembly|Nayrouz|Synod|Healing|Annunciation|Nativity|Circumcision|Theophany|Entrance|Ascension|Pentecost|Transfiguration|Resurrection|Wedding|Flight|Entry|Presentation|Fast|Lent|Covenant|Paramoun|Opening|Three Major Feasts|Archangel|Virgin St\. Mary|Theotokos|Four Incorporeal|Twenty-Four Presbyters|Cathedral|Soldiers|Six|Seven|Forty|Hundred|Thousand)\b')
CAT = [('pope', re.compile(r'\b(Pope|Patriarch)\b')), ('bishop', re.compile(r'\b(Bishop|Archbishop|Metropolitan)\b')),
       ('apostle', re.compile(r'\b(Apostle|Evangelist|Seventy)\b')), ('prophet', re.compile(r'\b(Prophet|Prophetess)\b')),
       ('martyr', re.compile(r'Martyr', re.I)), ('monk', re.compile(r'\b(Monk|Hermit|Anchorite|Ascetic|Stylite|Abbot|Hegumen|Archimandrite|Departure)\b'))]
CURATED = re.compile(open(os.path.join(HERE, 'extract.py')).read().split("CURATED=re.compile(r'")[1].split("')")[0])
FEM = set(open(os.path.join(HERE, 'extract.py')).read().split("FEM=set('''")[1].split("'''")[0].split())
EN_CAT = {'martyr': 'the holy martyr', 'pope': 'our holy father Pope', 'bishop': 'our holy father Abba', 'apostle': 'Saint',
          'prophet': 'the holy prophet', 'monk': 'our holy father Abba', 'saint': 'Saint'}
COP_CAT = {'martyr': 'ⲡⲓⲙⲁⲣⲧⲩⲣⲟⲥ ⲉⲑⲟⲩⲁⲃ', 'pope': 'ⲡⲉⲛⲓⲱⲧ ⲉⲑⲟⲩⲁⲃ ⲡⲓⲁⲣⲭⲏⲉⲣⲉⲩⲥ ⲁⲃⲃⲁ', 'bishop': 'ⲡⲉⲛⲓⲱⲧ ⲉⲑⲟⲩⲁⲃ ⲡⲓⲉ̀ⲡⲓⲥⲕⲟⲡⲟⲥ ⲁⲃⲃⲁ',
           'apostle': 'ⲡⲓⲁ̀ⲡⲟⲥⲧⲟⲗⲟⲥ ⲉⲑⲟⲩⲁⲃ', 'prophet': 'ⲡⲓⲡ̀ⲣⲟⲫⲏⲧⲏⲥ ⲉⲑⲟⲩⲁⲃ', 'monk': 'ⲡⲉⲛⲓⲱⲧ ⲉⲑⲟⲩⲁⲃ ⲁⲃⲃⲁ', 'saint': 'ⲡⲓⲁ̀ⲅⲓⲟⲥ'}
COP_FEM = {'martyr': 'ϯⲙⲁⲣⲧⲩⲣⲟⲥ ⲉⲑⲟⲩⲁⲃ', 'monk': 'ϯⲁ̀ⲅⲓⲁ', 'saint': 'ϯⲁ̀ⲅⲓⲁ', 'apostle': 'ϯⲁ̀ⲅⲓⲁ', 'prophet': 'ϯⲡ̀ⲣⲟⲫⲏⲧⲏⲥ ⲉⲑⲟⲩⲁⲃ', 'pope': 'ϯⲁ̀ⲅⲓⲁ', 'bishop': 'ϯⲁ̀ⲅⲓⲁ'}

def en_name(t):
    s = re.sub(r'\([^)]*\)', '', t)
    m = re.search(r"\b(?:Sts?\.|Saints?|Saint|Anba|Abba|Pope|Prophet|Prophetess|Righteous|Mari|Father)\s+(.*)", s)
    s = m.group(1) if m else re.sub(r'^(The\s+)?\w+\s+of\s+(the\s+)?', '', s)
    s = re.sub(r'^(?:St\.|Saint|Anba|Abba|Mari)\s+', '', s.strip())
    s = re.split(r',|\s+(?:the|a|of|in|from|who|with|at|on|to|and his|and her|his|her)\s+|\s+\d', s)[0]
    return re.sub(r'\s+', ' ', s).strip(' .')
def ar_name(t):
    s = re.sub(r'^(?:إ|ا|أ)?ستشهاد|^نياحة|^تذكار\s+نقل\s+جسد|^نقل\s+جسد|^تذكار\s+تكريس\s+(?:كنيسة|بيعة)|^تكريس\s+(?:كنيسة|بيعة)|^تذكار', '', t).strip()
    s = re.split(r'\s+(?:من أهل|من|بجبل|ب(?:ناحية|مدينة|برية)|الذي|أسقف|البطريرك|بطريرك|أحد|احد|تلميذ|رفيق|الشهير|،)\s*', s)[0]
    return s.strip(' .،')
def covered(day, en):
    toks = [w for w in re.findall(r"[A-Z][a-z'-]{2,}", en)]
    return any(x['day'] == day and any(w in x['en'] or w in x.get('title', '') for w in toks) for x in saints)

added = []
for day, d in syn.items():
    for s in d['stories']:
        t = s['en']['title'] if 'en' in s else ''
        if not t or SKIP.search(t) or not SAINTLY.search(t): continue
        nm = en_name(t)
        if CURATED.search(t): continue        # these saints have their own hymns in the book
        nm = re.sub(r'\s+Bishop$', '', nm)
        if not nm or len(nm) > 40 or not re.match(r'[A-Z]', nm) or covered(day, nm): continue
        if re.search(r'\band\b|\bSts\.|Saints|Martyrs|Companions|Children|Virgins|Brothers|Sisters', t): continue   # groups: names too varied to compose
        cat = next((c for c, r in CAT if r.search(t)), 'saint')
        first = nm.split()[0]
        fem = first in FEM or bool(re.search(r'\b(She|her|Virgin)\b', t))
        words = [w for w in re.findall(r"[A-Z][\w'-]+", nm)]
        words = [w for w in words if not re.fullmatch(r'[IVX]+', w)]
        cop_names = ' '.join(name_pair(w)[1] for w in words)
        ar = ar_name(s['ar']['title']) if s.get('ar') else ''
        if not ar or ar.startswith('افتتاح'): continue
        en = (EN_CAT[cat] if not fem else ('Saint' if cat in ('monk', 'saint', 'apostle') else 'the holy ' + ('martyr' if cat == 'martyr' else 'prophetess'))) + ' ' + nm
        if cat == 'bishop': en += ' the Bishop'
        cop = (COP_FEM if fem else COP_CAT)[cat] + ' ' + cop_names
        n = len([x for x in saints if x['day'] == day]) + 1
        e = dict(id='sx-%s-%d' % (day, n), day=day, title=t, cat=cat, pl=False, fem=fem, en=en, ar=ar, cop=cop, src='synaxarium-2026')
        saints.append(e); added.append(e)
saints.sort(key=lambda x: tuple(map(int, x['day'].split('-'))))
json.dump(SY, open(os.path.join(DATA, 'saints-year.json'), 'w'), ensure_ascii=False, indent=0)
print('added', len(added))
for e in added[:: max(1, len(added) // 25)]: print(e['day'], e['cat'], '|', e['en'], '|', e['ar'], '|', e['cop'])
for e in added:
    if e['day'] in ('4-11', '4-10'): print('>>', e['day'], e['en'], '|', e['ar'], '|', e['cop'])
