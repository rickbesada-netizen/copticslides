# Rebuilds the Unction (Qandil) rite in data/pascha/last-friday.json from the scanned book: seven complete prayers,
# each with its wick, opening, litany, Epistle, Trisagion, Litany of the Gospel, Psalm, Gospel and prayer.
# The shared parts (opening, Thanksgiving, Psalm 50, Trisagion, Litany of the Gospel, three litanies, Creed) come from the Baptism / Laqan rites.
import json, re, copy, sys
P = 'data/pascha/last-friday.json'
d = json.load(open(P)); sec = [s for s in d['sections'] if s['id'] == 'last-friday-22'][0]
R = sec['rows']
if (R[0].get('en') or '').startswith('The Sacrament of Holy Unction'): sys.exit('already rebuilt')
old, tail = R[:181], R[181:]
bap = [s for s in json.load(open('data/baptism.json'))['sections'] if s['id'] == 'bap-1'][0]['rows']
lqe = [s for s in json.load(open('data/laqan-epiphany.json'))['sections'] if s['id'] == 'lqe-1'][0]['rows']
cp = lambda rows: [copy.deepcopy(r) for r in rows]
OPEN, THANKS, PS50 = bap[3:19], bap[19:50], lqe[123:131]
TRIS, GOSP, LIT3 = bap[66:72], bap[73:98], bap[139:238]

def H(en, ar, lat): return {'kind': 'heading', 'en': en, 'ar': ar, 'ar_lat': lat}
def RB(en, ar, lat): return {'kind': 'rubric', 'en': en, 'ar': ar, 'ar_lat': lat}

def clean_ar(a):
    a = re.sub(r'[\u200e\u200f]', '', a)
    a = re.sub(r'\s+[6٠]\s+', '، ', a); a = re.sub(r'\s*[+»]\s+', '، ', a); a = re.sub(r'؛»', '،', a)
    a = a.replace(' ْ ', ' ').replace(' ,', '،').replace('( فلان )', '(فلان)').replace(') فلان', '(فلان)')
    return re.sub(r'\s{2,}', ' ', a).strip()
def clean_lat(t):
    t = re.sub(r'[\u200e\u200f]', '', t)
    t = re.sub(r'\s+[60]\s+', ', ', t); t = re.sub(r'\s*[+»]\s+', ', ', t)
    return re.sub(r'\s{2,}', ' ', t).strip()

ROLE = [(r'^PRIEST\s*:\s*', 'PRIEST'), (r'^DEACON\s*:\s*', 'DEACON'), (r'^(?:CONGREGATION|PEOPLE)\s*:\s*', 'PEOPLE')]
AR_ROLE = r'^(?:ثم\s+)?(?:يقول|يكمل)\s+(?:الكاهن|الشماس|الشعب)\s*(?:هذه\s+الطلب[ةه]\s*)?:?\s*|^الكاهن\s+'
LAT_ROLE = r"^(?:Thomma\s+)?(?:Yaqool|Yokmel)\s+(?:el-kahen|esh-shammas|esh-sh[ae]'b)\s*(?:hazehi\s+et-tal[a]?ba[h]?\s*)?:?\s*|^El-kahen\s+"
def body(r):
    """tidy a scanned row and split an inline 'PRIEST: …' into a role row and the text"""
    r = dict(r)
    if r.get('ar'): r['ar'] = clean_ar(r['ar'])
    if r.get('ar_lat'): r['ar_lat'] = clean_lat(r['ar_lat'])
    en = r.get('en') or ''
    for pat, role in ROLE:
        if re.match(pat, en) and r.get('kind') not in ('rubric', 'heading'):
            r['en'] = re.sub(pat, '', en).strip()
            if r.get('ar'): r['ar'] = re.sub(AR_ROLE, '', r['ar'])
            if r.get('ar_lat'):
                l = re.sub(LAT_ROLE, '', r['ar_lat']); r['ar_lat'] = l[:1].upper() + l[1:]
            return [{'kind': 'role', 'role': role}, r]
    return [r]

ORD = [('First', 'الأولى', 'el-oola'), ('Second', 'الثانية', 'eth-thanya'), ('Third', 'الثالثة', 'eth-thaletha'), ('Fourth', 'الرابعة', "er-rabe'a"),
       ('Fifth', 'الخامسة', 'el-khamesa'), ('Sixth', 'السادسة', 'es-sadesa'), ('Seventh', 'السابعة', "es-sabe'a")]
TOP = [('for the sick', 'أوشية المرضى', 'Awsheyat el-marda'), ('for travellers', 'أوشية المسافرين', 'Awsheyat el-mosafereen'),
       ('for the fruits of the earth', 'أوشية الأثمار', 'Awsheyat el-athmar'), ('for the rulers', 'أوشية الرؤساء', "Awsheyat er-ro'asa'"),
       ('for the departed', 'أوشية الراقدين', 'Awsheyat er-raqedeen'), ('for the oblations', 'أوشية القرابين', 'Awsheyat el-qarabeen'),
       ('for the catechumens', 'أوشية الموعوظين', "Awsheyat el-maw'oozeen")]
# scanned rows: litany start, end, epistle, Trisagion rubric, psalm, gospel, prayer
PR = [(2, 54, 34, 38, 39, 40, 45), (54, 71, 60, 62, 63, 64, 67), (73, 94, 78, 82, 83, 84, 87), (95, 113, 99, 102, 103, 104, 107),
      (115, 137, 124, 127, 128, 129, 135), (138, 157, 145, 148, 149, 150, 155), (157, 178, 162, 165, 168, 169, 172)]
o = [dict(r) for r in old]
def put(i, **kw): o[i] = dict(o[i], **kw)
# ---- repairs to the scan ----
put(53, ar=o[53]['ar'].split('\n(')[0], ar_lat=o[53]['ar_lat'].split('\n(')[0])
put(54, en='PRIEST: ' + o[54]['en'].split('PRIEST:\n', 1)[1],
    ar='وأيضاً فلنسأل الله ضابط الكل، ربنا وإلهنا ومخلصنا يسوع المسيح، ونطلب من صلاحك يا محب البشر: اذكر يا رب آباءنا وإخوتنا المسافرين.',
    ar_lat="Wa aydan falnas'al Allah dabet el-koll, rabbana wa elahana wa mokhallesana Yasoo' el-Maseeh, wa natlob men salahak ya mohebb el-bashar: ozkor ya Rabb aba'ana wa ekhwatana el-mosafereen.")
put(25, kind='rubric')
put(63, ar=o[63]['ar'].replace('101:01 2', '101: 1، 2'), ar_lat=o[63]['ar_lat'].replace('101:01 2', '101: 1, 2'))
put(11, ar='يقول الكاهن هذه الطلبة، ويرد الشعب في كل مرة: يا رب ارحم.', ar_lat="Yaqool el-kahen hazehi et-talba, wa yarodd esh-sha'b fee koll marra: Ya Rabb erham.")
for i in (73, 95):
    put(i, ar=re.sub(r'^أوشية \S+ ', '', o[i]['ar']), ar_lat=re.sub(r'^Awsheya \S+ ', '', o[i]['ar_lat']))
    o[i]['ar_lat'] = o[i]['ar_lat'][:1].upper() + o[i]['ar_lat'][1:]
put(81, ar='كل شيء، وتصدق كل شيء، وترجو كل شيء، وتصبر على كل شيء. المحبة لا تسقط أبداً. وأما النبوات فستبطل، والألسنة فستنتهي، والعلم فسيبطل. نعمة الله الآب تحل على جميعنا. آمين.',
    ar_lat="Koll shay', wa tosadde' koll shay', wa targoo koll shay', wa tasber ala koll shay'. El-mahabba la tasqot abadan. Wa amma en-nobowwat fasatobtal, wal-alsena fasatantahee, wal-elm fasayobtal. Ne'mat Allah el-ab tahell ala gamee'ena. Ameen.")
put(115, en='PRIEST: ' + o[115]['en'],
    ar='وأيضاً فلنسأل الله ضابط الكل أبا ربنا وإلهنا ومخلصنا يسوع المسيح، نسأل ونطلب من صلاحك يا محب البشر: اذكر يا رب أنفس عبيدك آبائنا وإخوتنا الذين رقدوا.',
    ar_lat="Wa aydan falnas'al Allah dabet el-koll aba rabbena wa elahana wa mokhallesena Yasoo' el-Maseeh, nas'al wa natlob men salahak ya mohebb el-bashar: ozkor ya Rabb anfos abeedak aba'ena wa ekhwatena allazeena raqadoo.")
put(117, ar=o[117]['ar'].replace(' خطايانا.', ' ليغفر لنا خطايانا.'))
put(138, en='PRIEST: We ask and entreat Your goodness, O Lover of mankind: remember, O Lord, the sacrifices, the oblations and the thanksgivings of those who have offered them to the honour and glory of Your holy name.')
o[157] = {'en': 'PRIEST: ' + o[157]['en'].split('PRIEST:\n', 1)[1], 'page': 40,
          'ar': 'وأيضاً فلنسأل الله ضابط الكل أبا ربنا وإلهنا ومخلصنا يسوع المسيح، نسأل ونطلب من صلاحك يا محب البشر: اذكر يا رب موعوظي شعبك، ارحمهم وثبتهم في الإيمان المستقيم بك.',
          'ar_lat': "Wa aydan falnas'al Allah dabet el-koll aba rabbena wa elahana wa mokhallesena Yasoo' el-Maseeh, nas'al wa natlob men salahak ya mohebb el-bashar: ozkor ya Rabb maw'oozee sha'bak, erhamhom wa thabbethom fel-eeman el-mostaqeem bak."}
put(168, en=o[168]['en'].replace('Psalm 24:17,18 ', 'Psalm 24:17,18 — '),
    ar='(مزمور 24: 17، 18) انظر إلى تواضعي وتعبي، واغفر لي جميع خطاياي. احفظ نفسي ونجني، لا تخزني فإني عليك توكلت. هلليلويا.',
    ar_lat="(Mazmoor 24: 17, 18) Onzor ela tawado'ee wa ta'abee, waghfer lee gamee' khatayay. Ehfaz nafsee wa naggenee, la tokhzenee fa'ennee alayk tawakkalt. Halleloya.")
lines = o[169]['en'].split('\n')
copA = 'ⲉϥⲉ̀ⲭⲱ ⲛⲱⲧⲉⲛ ⲉ̀ⲃⲟⲗ ⲛ̀ⲛⲟⲩⲡⲁⲣⲁⲡ̀ⲧⲱⲙⲁ : ' + '\n'.join(lines[2:5]).replace('ⲟⲩ ⲇⲉ Ⲡⲉⲧⲉⲛⲓⲱⲧ', 'ⲟⲩⲇⲉ Ⲡⲉⲧⲉⲛⲓⲱⲧ').replace('ⲛ̀ⲛⲟⲁⲣⲁⲡ̀ⲧⲱⲙⲁ : ', '')
copA = copA.replace(' ⲱⲡ ⲇⲉ', '')
copB = ' '.join(lines[5:] + o[170]['en'].split('\n')[:3]).replace('ⲙ̀ⲙⲟⲥ.ⲛⲱⲧⲉⲛ', 'ⲙ̀ⲙⲟⲥ ⲛⲱⲧⲉⲛ')
copB, copC = copB.split(' ⲉ̀ϣⲁⲩⲱ̀ⲕⲉⲙ', 1)
copB = 'Ⲉϣⲱⲡ ⲇⲉ ' + copB; copC = 'ⲉ̀ϣⲁⲩⲱ̀ⲕⲉⲙ' + copC + ' Ⲟⲩⲱϣⲧ ⲙ̀ⲡⲓⲉⲩⲁⲅⲅⲉⲗⲓⲟⲛ ⲉ̄ⲑ̄ⲩ̄.'
o[169] = {'page': 41, 'cop': copA,
          'en': 'Matthew 6:14-18 — For if you forgive men their trespasses, your heavenly Father will also forgive you. But if you do not forgive men their trespasses, neither will your Father forgive your trespasses.',
          'ar': '(متى 6: 14 - 18) فإنه إن غفرتم للناس زلاتهم، يغفر لكم أيضاً أبوكم السماوي. وإن لم تغفروا للناس زلاتهم، لا يغفر لكم أبوكم أيضاً زلاتكم.',
          'ar_lat': "(Matta 6: 14 - 18) Fa'ennaho en ghafartom len-nas zallatehom, yaghfer lakom aydan abookom es-samawee. Wa en lam taghferoo len-nas zallatehom, la yaghfer lakom abookom aydan zallatekom."}
o[170] = {'page': 41, 'cop': copB, 'en': 'Moreover, when you fast, do not be like the hypocrites, with a sad countenance.',
          'ar': 'ومتى صمتم فلا تكونوا عابسين كالمرائين، فإنهم يغيرون وجوههم لكي يظهروا للناس صائمين.',
          'ar_lat': "Wa mata somtom fala takoonoo abeseen kal-mora'een, fa'ennahom yoghayyeroon wogoohahom lekay yazharoo len-nas sa'emeen."}
put(171, cop=copC, ar='الحق أقول لكم: إنهم قد استوفوا أجرهم. وأما أنت فمتى صمت فادهن رأسك واغسل وجهك، لكي لا تظهر للناس صائماً، بل لأبيك الذي في الخفاء. فأبوك الذي يرى في الخفاء يجازيك علانية. والمجد لله دائماً.',
    ar_lat="El-haqq aqool lakom: ennahom qad estawfaw agrahom. Wa amma anta famata somt fadhen ra'sak waghsel wag-hak, lekay la tazhar len-nas sa'eman, bal le'abeek allazee fel-khafa'. Fa'abook allazee yara fel-khafa' yogazeek alaneya. Wal-magd lellah da'eman.")

out, starts = [], []
out += [H('The Sacrament of Holy Unction (the Qandil)', 'سر مسحة المرضى (القنديل)', 'Serr meshat el-marda (el-qandeel)'),
        RB('A dish of pure oil with seven cotton wicks is placed in the middle. The priest lights one wick at the start of each of the seven prayers.',
           'يوضع في الوسط قنديل به زيت وسبع فتائل، وتوقد فتيلة واحدة في بداية كل صلاة من الصلوات السبع.',
           "Yooda' fel-wast qandeel beh zayt wa sab' fata'el, wa tooqad fateela wahda fee bedayat koll sala men es-salawat es-sab'.")]
def take(x, y):
    for i in range(x, y):
        r = o[i]
        if r.get('kind') == 'heading' and not (r.get('en') or r.get('ar')): continue
        out.extend(body(r))
for n, (a, b, ep, tr, ps, go, pr) in enumerate(PR):
    starts.append(len(out))
    (en_o, ar_o, lo), (en_t, ar_t, lt) = ORD[n], TOP[n]
    out.append(H('The %s Prayer — %s' % (en_o, en_t), 'الصلاة %s — %s' % (ar_o, ar_t), 'Es-sala %s — %s' % (lo, lt)))
    x = (', then the Prayer of Thanksgiving and Psalm 50', '، ثم صلاة الشكر والمزمور الخمسين', ', thomma salat esh-shokr wel-mazmoor el-khamseen') if n == 0 else ('', '', '')
    out.append(RB('The priest lights the %s wick and says “Have mercy on us, O God the Father…” and the Lord’s Prayer%s.' % (en_o.lower(), x[0]),
                  'يوقد الكاهن الفتيلة %s ويقول: «ارحمنا يا الله الآب…» والصلاة الربانية%s.' % (ar_o, x[1]),
                  'Yooqed el-kahen el-fateela %s wa yaqool: «Erhamna ya Allah el-ab…» wes-sala er-rabbaneya%s.' % (lo, x[2])))
    out += cp(OPEN)
    if n == 0:
        out += cp(THANKS) + cp(PS50)
        out.append(H('The Litany of the Sick', 'أوشية المرضى', 'Awsheyat el-marda')); take(a, 22)
        out.append(H('Hymn: God is light', 'لحن: الله نور', 'Lahn: Allah noor')); take(22, 25)
        out.append(H('The Blessing of the Oil', 'تقديس الزيت', 'Taqdees ez-zayt')); take(25, ep)
        out.append(H('The Catholic Epistle', 'الكاثوليكون', 'El-katholikon'))
    else:
        out.append(H('The Litany ' + en_t, ar_t, lt)); take(a, ep)
        out.append(H('The Pauline Epistle', 'البولس', 'El-boolos'))
    take(ep, tr); out += cp(TRIS) + cp(GOSP)
    out.append(H('The Psalm', 'المزمور', 'El-mazmoor')); take(ps, go)
    out.append(H('The Gospel', 'الإنجيل', 'El-engeel')); take(go, pr)
    if n == 0:
        out.append(RB('The priest prays the three short litanies and the Creed.', 'يصلي الكاهن الأواشي الثلاث الصغار وقانون الإيمان.',
                      'Yosallee el-kahen el-awashee eth-thalath es-seghar wa qanoon el-eeman.')); out += cp(LIT3); pr += 1
    out.append(H('The Prayer of the %s Wick' % en_o, 'طلبة الفتيلة %s' % ar_o, 'Talbat el-fateela %s' % lo)); take(pr, b)
starts.append(len(out))
out.append(H('The Anointing and Conclusion', 'المسحة والختام', 'El-masha wel-khetam'))
out.append(RB('The priest anoints the sick person with the oil and says:', 'يدهن الكاهن المريض بالزيت وهو يقول:', 'Yadhon el-kahen el-mareed bez-zayt wa howa yaqool:'))
out += [{'kind': 'role', 'role': 'PRIEST'},
        dict(o[178], en=o[178]['en'].split('says: ', 1)[1],
             ar='أيها القديسون الذين لكم ينبوع الشفاء بغير فضة، امنحوا الشفاء لكل الطالبين، لأن الرب قال لكم مع الرسل: ها أنا معكم إلى انقضاء الدهر. (المجد للآب…)',
             ar_lat="Ayyoha el-qeddeesoon allazeena lakom yanboo' esh-shefa' beghayr fedda, emnahoo esh-shefa' lekoll et-talebeen, le'ann er-Rabb qal lakom ma'a er-rosol: Ha ana ma'akom ela enqeda' ed-dahr. (El-magd lel-ab…)"),
        dict(o[179], ar='ها أنا أعطيكم سلطاناً على الأرواح النجسة لتخرجوها، وتشفوا كل مرض وكل سقم. مجاناً أخذتم مجاناً أعطوا. (الآن وكل أوان…) أيتها القديسة العذراء والدة الإله بغير زرع، اشفعي من أجل خلاص نفوسنا.',
             ar_lat="Ha ana o'teekom soltanan ala el-arwah en-nagesa letokhregooha, wa tashfoo koll marad wa koll saqam. Magganan akhaztom, magganan a'too. (El-an wa koll awan…) Ayyatoha el-qeddeesa el-azra' waledat el-elah beghayr zar', eshfa'ee men agl khalas nofoosena.")]
out.append(RB('Then the Gloria, the Lord’s Prayer, the Creed and Lord have mercy (41 times) are said. The priest says the three absolutions and the blessing, and anoints everyone present with the holy oil. The sick person is anointed with the oil for seven days.',
              'تقال تسبحة الملائكة والصلاة الربانية وقانون الإيمان وكيرياليسون 41 مرة، ويقول الكاهن التحاليل الثلاثة والبركة، ثم يرشم الحاضرين بالزيت المقدس. أما المريض فيدهن بالزيت سبعة أيام.',
              "Toqal tasbehat el-mala'eka wes-sala er-rabbaneya wa qanoon el-eeman wa Kyrie eleison 41 marra, wa yaqool el-kahen et-tahaleel eth-thalatha wel-baraka, thomma yarsham el-hadereen bez-zayt el-moqaddas. Amma el-mareed fayodhan bez-zayt sab'at ayyam."))
end = len(out)
tail = [r for r in tail if not (r.get('kind') == 'heading' and not r.get('en') and '#' in (r.get('ar') or ''))]
for r in tail:
    if r.get('kind') == 'heading' and re.search(r'قداس جمعة ختام الصوم - \d', r.get('ar') or ''):
        r['ar'] = 'قداس جمعة ختام الصوم'; r['ar_lat'] = "Qoddas gom'at khetam es-soom"
sec['rows'] = out + tail
open(P, 'w').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
L = json.load(open('data/library.json'))
L['docs']['unction-complete-rite']['end'] = end
ids = ['unction-prayer-0', 'unction-prayer-54', 'unction-prayer-71', 'unction-prayer-94', 'unction-prayer-113', 'unction-prayer-137', 'unction-prayer-157', 'unction-prayer-178']
for k, idd in enumerate(ids):
    m = L['docs'][idd]; m['start'] = 0 if k == 0 else starts[k]; m['end'] = starts[k + 1] if k + 1 < len(starts) else end
    if k < 7:
        m['title'] = {'en': '%s prayer — %s' % (ORD[k][0], TOP[k][0].replace('for the ', '').replace('for ', '')),
                      'ar': 'الصلاة %s — %s' % (ORD[k][1], TOP[k][1]), 'ar_lat': 'Es-sala %s — %s' % (ORD[k][2], TOP[k][2])}
open('data/library.json', 'w').write(json.dumps(L, ensure_ascii=False, indent=2))
print('rows', end, 'starts', starts)
