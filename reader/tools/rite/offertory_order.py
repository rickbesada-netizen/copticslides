# The Offertory: after the Hymn of the Blessing, the people's part before the Choosing of the Lamb, in the order
# tasbeha.org gives (Offertory > Full Prayer: 1960, 1961, 1962): Introduction to the Creed, the Creed, "O God have mercy
# upon us", Kyrie 41 with "Holy, holy, holy", "Loose, remit", Our Father; then the long "Alleluia" on the days of the
# censer "Tai shouri", or "Apinav shopi" on the days of "Ti shouri". Coptic/Arabic as printed; English our own.
import json, os, copy
D = os.path.join(os.path.dirname(__file__), '..', '..', 'data')
dp = os.path.join(D, 'deacon.json'); d = json.load(open(dp))
s0, s5 = d['sections'][0]['rows'], d['sections'][5]['rows']
if any(r.get('tag') == 'offertory-creed' for r in s5): raise SystemExit('already there')
def V(en, cop, lat, ar, ar_lat, w=None):
    x = {'en': en, 'cop': cop, 'cop_lat': lat, 'ar': ar, 'ar_lat': ar_lat}
    if w: x['w'] = w
    return x
people, priest = copy.deepcopy(s5[5]), copy.deepcopy(s5[27])
for x in (people, priest): x.pop('pg', None); x.pop('q', None)
i0 = next(j for j, r in enumerate(s0) if r.get('en') == 'INTRODUCTION TO THE CREED')
i1 = next(j for j in range(i0, len(s0)) if (s0[j].get('en') or '').startswith('Amen. Lord have mercy. (x3)'))
creed = [copy.deepcopy(r) for r in s0[i0 + 1:i1 + 1]]
for r in creed: r.pop('page', None); r.pop('w', None)
loose = [copy.deepcopy(s5[j]) for j in (1178, 1179)]
assert loose[0]['en'].startswith('Loose, remit')
for r in loose: r.pop('pg', None)
ourf = [copy.deepcopy(s0[j]) for j in (3, 5, 360, 361) if j < len(s0)]
for r in ourf: r.pop('page', None)
block = [
 {'kind': 'heading', 'tag': 'offertory-creed', 'en': 'Before the Choosing of the Lamb', 'ar': 'قبل اختيار الحمل', 'ar_lat': "Qabl ekhteyar el-hamal"},
 {'kind': 'heading', 'cls': 'sub', 'en': 'Introduction to the Creed', 'ar': 'مقدمة قانون الإيمان', 'ar_lat': "Moqaddemet qanoon el-eeman"},
 copy.deepcopy(people), *creed[:2],
 {'kind': 'heading', 'cls': 'sub', 'en': 'The Orthodox Creed', 'ar': 'قانون الإيمان', 'ar_lat': "Qanoon el-eeman"},
 *creed[2:],
 {'kind': 'heading', 'cls': 'sub', 'en': 'Lord have mercy (41 times)', 'ar': 'كيرياليسون (٤١ مرة)', 'ar_lat': "Kyrie eleison (wahed w arba'een marra)"},
 copy.deepcopy(people),
 V('Lord have mercy (forty-one times).', 'Ⲕⲩⲣⲓⲉ ⲉⲗⲉⲏ̀ⲥⲟⲛ (ⲙ̅ⲁ̅).', 'Kirie ele-eeson (ehme o-wai).', 'كيري لِيسون (٤١) (يا رب ارحم).', "Kyrie eleison (wahed w arba'een marra)."),
 V('Holy, holy, holy, Lord of Sabaoth; heaven and earth are full of Your glory and Your honour. Have mercy on us, O God the Father, the Pantocrator. O all-holy Trinity, have mercy on us. O Lord God of hosts, be with us, for we have no helper in our hardships and our afflictions but You.',
   'Ⲭ̀ⲟⲩⲁⲃ ⲭ̀ⲟⲩⲁⲃ ⲭ̀ⲟⲩⲁⲃ Ⲡⲟ̅ⲥ̅ ⲙ̀ⲡⲓⲥⲁⲃⲁⲱⲑ ⲧ̀ⲫⲉ ⲛⲉⲙ ⲡ̀ⲕⲁϩⲓ ⲙⲉϩ ⲉⲃⲟⲗϧⲉⲛ ⲡⲉⲕⲱⲟⲩ ⲛⲉⲙ ⲡⲉⲕⲧⲁⲓⲟ. Ⲉⲗⲉⲏ̀ⲥⲟⲛ ⲏ̀ⲙⲁⲥ ⲟ̀ Ⲑⲉⲟⲥ ⲟ̀ Ⲡⲁⲧⲏⲣ ⲟ̀ Ⲡⲁⲛⲧⲟⲕⲣⲁⲧⲱⲣ: ⲡⲁⲛⲁ̀ⲅⲓⲁ ⲧ̀ⲣⲓⲁⲥ ⲉ̀ⲗⲉⲏ̀ⲥⲟⲛ ⲏ̀ⲙⲁⲥ. Ⲡⲟ̅ⲥ̅ Ⲫϯ ⲛ̀ⲧⲉ ⲛⲓϫⲟⲙ ϣⲱⲡⲓ ⲛⲉⲙⲁⲛ ϫⲉ ⲙ̀ⲙⲟⲛ ⲛ̀ⲧⲁⲛ ⲛ̀ⲟⲩⲃⲟⲏⲑⲟⲥ ϧⲉⲛ ⲛⲉⲛ ⲑ̀ⲗⲓⲯⲓⲥ ⲛⲉⲙ ⲛ̀ϩⲟϫϩⲉϫ ⲉⲃⲏⲗ ⲉⲣⲟⲕ.',
   'Ekowab ekowab ekowab Epshois empisavaoth etfe nem epkahi meh evolkhen pekoou nem pektaio. Ele-eeson eemas o Theos o Pateer o Pantokrator: panagia etrias ele-eeson eemas. Epshois Efnoti ente nigom shopi neman je emmon entan enouvoeethos khen nen ethlipsis nem enhogheg eveel erok.',
   'قدوس، قدوس، قدوس، رب الصباؤوت. السماء والأرض مملوءتان من مجدك وكرامتك. ارحمنا يا الله الآب ضابط الكل. أيها الثالوث القدوس ارحمنا. أيها الرب إله القوات كن معنا، لأنه ليس لنا معين في شدائدنا وضيقاتنا سواك.',
   "Qoddoos, qoddoos, qoddoos, rabb es-saba'oot. Es-sama' wel-ard mamlo'atan men magdak wa karamatak. Erhamna ya allah el-ab dabet el-koll. Ayyoha et-thaloos el-qoddoos erhamna. Ayyoha er-rabb elah el-qowwat kon ma'ana, le'annaho laysa lana mo'een fee shada'edna wa deeqatna sewak."),
 *loose, *ourf,
 {'kind': 'rubric', 'w': 'cAnnual', 'en': 'On the days of the censer “Tai shouri” (This censer of pure gold), the people chant the long “Alleluia” while the Lamb is chosen:', 'ar': 'في الأيام التي يقال فيها لحن «تاي شوري» يرتل الشعب «هلليلويا» الطويلة أثناء اختيار الحمل:', 'ar_lat': "Fel-ayyam allati yoqal feeha lahn tai shouri yorattel esh-sha'b hallelooya et-taweela athnaa' ekhteyar el-hamal:"},
 dict(copy.deepcopy(people), w='cAnnual'),
 V('Alleluia.', 'Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ', 'Alleelouia', 'هلليلويا.', 'Hallelooya.', 'cAnnual'),
 {'kind': 'rubric', 'w': 'cNotAnnual', 'en': 'On the days of the golden censer “Ti shouri”, the people say “Apinav shopi”:', 'ar': 'في الأيام التي يقال فيها لحن «تي شوري» يقول الشعب «أبيناف شوبي»:', 'ar_lat': "Fel-ayyam allati yoqal feeha lahn tee shouri yaqool esh-sha'b apinav shopi:"},
 dict(copy.deepcopy(people), w='cNotAnnual'),
 V('The time has come; dismiss the multitudes. Let the teachers explain; let the wise gather to us, interpreting the holy Scriptures.',
   'Ⲁ̀ ⲡⲓⲛⲁⲩ ϣⲱⲡⲓ ⲭⲁ ⲛⲓⲙⲏϣ ⲉ̀ⲃⲟⲗ. Ⲙⲁⲣⲉ ⲛⲓⲥⲁϧ ⲫⲓⲣⲓ ⲉ̀ⲃⲟⲗ: ⲙⲁⲣⲉ ⲛⲓⲥⲟⲫⲟⲥ ⲑⲱⲟⲩϯ ϣⲁⲣⲟⲛ: ⲉⲩⲉⲣⲙⲏⲛⲉⲩⲓⲛ ϧⲉⲛ ⲛⲓⲅ̀ⲣⲁⲫⲏ ⲉ̅ⲑ̅ⲩ̅.',
   'A pinav shopi ka nimeesh evol. Mare nisakh firi evol: mare nisofos thoouti sharon: evermeenevin khen ni-eghrafee ethowab.',
   'قد حان الوقت أطلق الجميع. فليفسر المعلمون، فليجتمع الحكماء إلينا، مفسرين في الكتب المقدسة.',
   "Qad haan el-waqt atleq el-gamee'. Falyofasser el-mo'allemoon, falyagtame' el-hokamaa elayna, mofassereen fee el-kotob el-moqaddasa.", 'cNotAnnual'),
 V('And the blessing of the Holy Trinity, the Father and the Son and the Holy Spirit,',
   'Ⲉ̀ⲣⲉ ⲡⲓⲥ̀ⲙⲟⲩ ⲛ̀Ϯⲧ̀ⲣⲓⲁⲥ ⲉ̅ⲑ̅ⲩ̅: Ⲫ̀ⲓⲱⲧ ⲛⲉⲙ Ⲡ̀ϣⲏⲣⲓ ⲛⲉⲙ Ⲡⲓⲡ̀ⲛⲉⲩⲙⲁ ⲉ̅ⲑ̅ⲩ̅.',
   'Ere pi-esmou enti-etrias ethowab: Efiot nem Epsheeri nem Pi-epnevma ethowab.',
   'وبركة الثالوث الأقدس، الآب والابن والروح القدس.', 'Wa barakat et-thaloos el-aqdas, el-ab wel-ebn wer-rooh el-qodos.', 'cNotAnnual'),
 V('and the blessing of the Theotokos, Mary, the Mother of Jesus Christ,',
   'Ⲉ̀ⲣⲉ ⲡⲓⲥ̀ⲙⲟⲩ ⲛ̀Ϯⲑⲉⲟ̀ⲧⲟⲕⲟⲥ: Ⲙⲁⲣⲓⲁ Ⲑ̀ⲙⲁⲩ ⲛ̀Ⲓⲏ̅ⲥ̅ Ⲡⲭ̅ⲥ̅.',
   'Ere pi-esmou entithe-otokos: Maria Ethmav enieesous Pi-ekhristos.',
   'وبركة والدة الإله مريم أم يسوع المسيح.', "Wa barakat waledat el-elah maryam omm yasoo' el-maseeh.", 'cNotAnnual'),
 V('come upon all this people, kept safe in the Lord. Amen, so be it.',
   'Ⲉϥⲉ̀ⲓ̀ ⲉ̀ϩ̀ⲣⲏⲓ ⲉ̀ϫⲉⲛ ⲡⲁⲓⲗⲁⲟⲥ ⲧⲏⲣϥ ⲉⲩⲟ̀ⲩϫⲁⲓ ϧⲉⲛ Ⲡ̀ⲟ̅ⲥ̅. Ϫⲉ ⲁ̀ⲙⲏⲛ ⲉⲥⲉ̀ϣⲱⲡⲓ.',
   'Efe-i e-ehree ejen pailaos teerf evougai khen Epshois. Je ameen eseshopi.',
   'تحل على هذا لشعب كله معافين من الرب أمين يكون.', "Tahell ala haza esh-sha'b kolloh mo'afeen men er-rabb. Ameen yakoon.", 'cNotAnnual'),
]
at = next(j for j, r in enumerate(s5) if r.get('kind') == 'heading' and r.get('en') == 'The Prayer of Preparation')
assert s5[at - 1].get('kind') == 'rubric'
s5[at:at] = block
n = len(block)
lp = os.path.join(D, 'library.json'); L = json.load(open(lp)); top = 'dc-liturgy-of-st-basil'
for k, v in L['docs'].items():
    if v.get('file') != 'deacon.json' or not (k == top or v.get('parent') == top): continue
    st = v.get('start', 0)
    for h in v.get('heads', []):
        if h[0] + st >= at and not ('start' in v and st >= at): h[0] += n
    if 'start' in v and v['start'] >= at: v['start'] += n
    if v.get('end') is not None and v['end'] >= at: v['end'] += n
json.dump(L, open(lp, 'w'), ensure_ascii=False, indent=2)
json.dump(d, open(dp, 'w'), ensure_ascii=False, separators=(',', ':'))
print('inserted', n, 'rows at', at)
