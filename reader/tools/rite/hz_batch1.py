# Batch 1 of the Tasbeha / Hazzat cross-check: Paramoun of the Nativity, the Nativity, the Circumcision.
# Coptic, English letters and Arabic as printed on tasbeha.org (ids in the comments); English and Franco-Arabic are our own.
import json, os
P = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'rite.json')
r = json.load(open(P))
S = r['seasons']

def V(en, cop, lat, ar, ar_lat):
    return {'en': en, 'cop': cop, 'cop_lat': lat, 'ar': ar, 'ar_lat': ar_lat}
def H(en, ar, ar_lat):
    return {'kind': 'heading', 'cls': 'sub', 'en': en, 'ar': ar, 'ar_lat': ar_lat}
def has(rows, cop):
    return any((x.get('cop') or '')[:25] == cop[:25] for x in rows)
def put(season, slot, rows, at=None):
    sl = S[season].setdefault('slots', {})
    cur = sl.setdefault(slot, [])
    new = [x for x in rows if x.get('kind') == 'heading' and not any(y.get('en') == x['en'] for y in cur) or x.get('cop') and not has(cur, x['cop'])]
    if not new: return
    if at is None: cur.extend(new)
    else: cur[at:at] = new

# --- Paramoun of the Nativity: verses of the cymbals (tasbeha 2192) ---
put('natparamoun', 'cymb', [
 V('Hail to Gabriel : the great archangel : hail to him who brought the good news : to Mary the Virgin.',
   'Ⲭⲉⲣⲉ Ⲅⲁⲃⲣⲓⲏⲗ: ⲡⲓⲛⲓϣϯ ⲛ̀ⲁ̀ⲣⲭⲏⲁ̀ⲅⲅⲉⲗⲟⲥ: ⲭⲉⲣⲉ ⲫⲏⲉ̀ⲧⲁϥϩⲓϣⲉⲛⲛⲟⲩϥⲓ: ⲙ̀Ⲙⲁⲣⲓⲁ ϯⲠⲁⲣⲑⲉⲛⲟⲥ.',
   'Shere Ghabrieel: pinishti enarshee-angelos: shere fee-etafhishennoufi: emmaria tiparthenos.',
   'السلام لغبريال رئيس الملائكة العظيم السلام للذي بشَّر مريم العذراء.',
   "Es-salam leghebreyal ra'ees el-mala'eka el-azeem, es-salam lellazi bashshar maryam el-azraa."),
 V('O the divine birth pangs : that are marvelled at : of the Theotokos Mary : the ever-virgin.',
   'Ⲱ̀ ⲛⲓⲛⲁⲕϩⲓ ⲛ̀ⲛⲟⲩϯ: ⲟⲩⲟϩ ⲛ̀ϣⲟⲩⲉⲣ ϣ̀ⲫⲏⲣⲓ ⲙ̀ⲙⲱⲟⲩ: ⲛ̀ⲧⲉ Ϯⲑⲉⲟ̀ⲧⲟⲕⲟⲥ Ⲙⲁⲣⲓⲁ: ⲉⲧⲟⲓ ⲙ̀ⲡⲁⲣⲑⲉⲛⲟⲥ ⲛ̀ⲥⲏⲟⲩ ⲛⲓⲃⲉⲛ.',
   'O ninakhi ennoti: o-woh enshower eshfeeri emmoou: ente Tithe-otokos Maria: etoi emparthenos enseeou niven.',
   'يا للطلقات الإلهية، المتعجب منها، التي لوالدة الإله مريم، العذراء كل حين.',
   "Ya lel-talaqat el-elaheyya, el-mota'aggab menha, allati lewaledat el-elah maryam, el-azraa koll heen."),
])

# --- Paramoun of the Nativity: its own doxology, before the Kiahk ones (tasbeha 238) ---
put('natparamoun', 'doxo', [
 H('The Doxology of the Paramoun', 'ذكصولوجية البرامون', 'Zooksooloogeyyet el-baramoon'),
 V('I saw all creation today : shining with a great light : because of the great vision of God : that was revealed to us.',
   'Ⲁⲓⲛⲁⲩ ⲉ̀ϯⲕ̀ⲧⲏⲥⲓⲥ ⲧⲏⲣⲥ ⲙ̀ⲫⲟⲟ̀ⲩ: ⲥ̀ⲉⲣⲗⲁⲙⲡⲓⲛ ϧⲉⲛ ⲟ̀ⲩⲛⲓϣϯ ⲛ̀ⲟ̀ⲩⲱ̀ⲓⲛⲓ: ⲉⲑⲃⲉ ϯⲛⲓϣϯ ⲛ̀ⲑⲉⲱ̀ⲣⲓⲁ: ⲉ̀ⲧⲁⲩⲟ̀ⲩⲱ̀ⲛϩ ⲛⲁⲛ ⲉ̀ⲃⲟⲗ.',
   'Ainav eti-ekteesis teers emfo-ou: eserlampin khen ounishti enowoini: ethve tinishti enthe-oria: etavowonh nan evol.',
   'رأيت الخليقة كلها اليوم مضيئة بلمعان عظيم، من اجل الظهور الإلهى، الذى اعلن لنا.',
   "Ra'ayt el-khaleeqa kollaha el-yawm modee'a beloma'an azeem, men agl ez-zohoor el-elahy, allazi o'len lana."),
 V('For the One without flesh took flesh : the Virgin gave birth to Him : as every one is born : being God and being man.',
   'Ϫⲉ ⲡⲓⲁ̀ⲧⲥⲁⲣⲍ ⲁϥϭⲓⲥⲁⲣⲝ: ⲁⲥⲙⲁⲥϥ ⲛ̀ϫⲉ ϯⲠⲁⲣⲑⲉⲛⲟⲥ: ⲙ̀ⲫ̀ⲣⲏϯ ⲛ̀ⲟ̀ⲩⲟ̀ⲛ ⲛⲓⲃⲉⲛ: ⲉϥⲟ̀ⲓ ⲛ̀ⲛⲟⲩϯ ⲉϥⲟ̀ⲓ ⲛ̀ⲣⲱⲙⲓ.',
   'Je pi-atsarz afchisarks: asmasf enje tiparthenos: emefreeti enowon niven: efoi ennoti efoi enromi.',
   'لأن غير المتجسد تجسد، ولدته العذراء، مثل كل احد، إلهاً وانسانا.',
   "Le'anna ghayr el-motagassed tagassad, waladat-ho el-azraa, mesl koll ahad, elahan wa ensanan."),
 V('Bethlehem, the city of David : boasts with rejoicing : for she carried in the body : Him Who is upon the Cherubim.',
   'Ⲃⲏⲑⲗⲉⲉⲙ ⲑ̀ⲃ̀ⲁⲕⲓ ⲛ̀Ⲇⲁⲩⲓⲇ: ϣⲟⲩϣⲟⲩ ⲙ̀ⲙⲟⲥ ϧⲉⲛ ⲟ̀ⲩⲑⲉⲗⲏⲗ: ϫⲉ ⲁⲥϥⲁⲓ ⲥⲱⲙⲁⲧⲓⲕⲟⲥ: ϧⲁ ⲫⲏⲉ̀ⲧϩⲓϫⲉⲛ ⲛⲓⲬⲉⲣⲟⲩⲃⲓⲙ.',
   'Veethle-em ethevaki endavid: shoushou emmos khen outheleel: je asfai somatikos: kha fee-ethijen nisherouvim.',
   'بيت لحم مدينة داود، تفتخر بتهليل، لأنها حملت جسديا، الذى على الشاروبيم.',
   'Bayt lahm madeenat dawood, taftakher betahleel, le\'anaha hamalat gasadeyyan, allazi ala esh-sharoobeem.'),
 V('He Who is and Who was : the only Creator : Who breaks the bonds of sin : was wrapped in swaddling cloths.',
   'Ⲫⲏⲉ̀ⲧϣⲟⲡ ⲫⲏⲉ̀ⲛⲁϥϣⲟⲡ: ⲟⲩⲟϩ ⲡⲓⲢⲉϥⲥⲱⲛⲧ ⲙ̀ⲙⲁⲩⲁⲧϥ: ⲫⲏⲉ̀ⲧⲥⲱⲗⲡ ⲛ̀ⲥ̀ⲛⲁⲩϩ ⲛ̀ⲧⲉ ⲫ̀ⲛⲟⲃⲓ: ⲁⲩⲕⲟⲩⲗⲱⲗϥ ⲛ̀ϩⲁⲛⲧⲱⲓⲥⲓ.',
   'Fee-etshop fee-enafshop: o-woh pirefsont emmavatf: fee-etsolp enesnavh ente efnovi: avkoulolf enhantoisi.',
   'الكائن الذى كان، والمبدع وحده، القاطع رباط الخطية، لُف بخرق.',
   "El-ka'en allazi kan, wel-mobde' wahdah, el-qate' rebat el-khatee'a, loffa bekhereq."),
 V('The Virgin Mary : with Joseph and Salome : marvelled greatly : at what they saw.',
   'ϮⲠⲁⲣⲑⲉⲛⲟⲥ Ⲙⲁⲣⲓⲁⲙ: ⲛⲉⲙ Ⲓⲱⲥⲏⲫ ⲛⲉⲙ Ⲥⲁⲗⲱⲙⲓ: ⲁⲩⲉ̀ⲣϣ̀ⲫⲏⲣⲓ ⲉ̀ⲙⲁϣⲱ: ⲉⲑⲃⲉ ⲛⲏⲉ̀ⲧⲁⲩⲛⲁⲩ ⲉ̀ⲣⲱⲟ̀ⲩ.',
   'Tiparthenos Mariam: nem Yoseef nem Salomi: avereshfeeri emasho: ethve nee-etavnav ero-ou.',
   'العذراء مريم، ويوسف وسالومى، تعجبوا جداً، ممن رأوه.',
   "El-azraa maryam, wa yoosef wa saloomy, ta'aggabo geddan, memman ra'awh."),
 V('The armies of the heavens : sing praise upon the earth : chanting this holy hymn : crying out and saying,',
   'Ⲛⲓⲥ̀ⲧⲣⲁⲧⲓⲁ ⲛ̀ⲧⲉ ⲛⲓⲫⲏⲟⲩⲓ̀: ⲉⲩⲉ̀ⲣϩⲩⲙⲛⲟⲥ ϩⲓϫⲉⲛ ⲡⲓⲕⲁϩⲓ: ⲉⲩϫⲱ ⲛ̀ⲧⲁⲓ ϩⲩⲙⲛⲟⲥ ⲉ̅ⲑ̅ⲩ̅: ⲉⲩⲱϣ ⲉ̀ⲃⲟⲗ ⲉⲩϫⲱ ⲙ̀ⲙⲟⲥ.',
   'Ni-estratia ente nifeeoui: everhimnos hijen pikahi: evgo entai himnos ethowab: evosh evol evgo emmos.',
   'العساكر السماوية، تسبح على الأرض منشده، بهذا التسبيح المقدس، صارخه قائلة.',
   "El-asaker es-samaweyya, tosabbeh ala el-ard monsheda, behaza et-tasbeeh el-moqaddas, sarekha qa'ela."),
 V('“Glory to God in the highest : and peace upon the earth : and good will among men : for He has come and saved us.”',
   'Ϫⲉ ⲟ̀ⲩⲱ̀ⲟ̀ⲩ ϧⲉⲛ ⲛⲏⲉ̀ⲧϭⲟⲥⲓ ⲙ̀Ⲫϯ: ⲛⲉⲙ ⲟ̀ⲩϩⲓⲣⲏⲛⲏ ϩⲓϫⲉⲛ ⲡⲓⲕⲁϩⲓ: ⲛⲉⲙ ⲟ̀ⲩϯⲙⲁϯ ϧⲉⲛ ⲛⲓⲣⲱⲙⲓ: ϫⲉ ⲁϥⲓ̀ ⲟⲩⲟϩ ⲁϥⲥⲱϯ ⲙ̀ⲙⲟⲛ.',
   'Je o-o-ou khen nee-etchosi emefnoti: nem ouhireenee hijen pikahi: nem outimati khen niromi: je afi o-woh afsoti emmon.',
   'المجد لله فى الأعالى، وعلى الأرض السلام، وفى الناس المسرة، لأنه اتى وخلصنا.',
   "El-magd lellah fee el-a'aly, wa ala el-ard es-salam, wa fee en-nas el-masarra, le'annaho ata wa khallasana."),
 V('The shepherds in the field : came and worshipped Him : we too worship Him : and bear witness to Him.',
   'Ⲛⲓⲙⲁⲛⲉ̀ⲥⲱⲟ̀ⲩ ⲉⲧϧⲉⲛ ⲧ̀ⲕⲟⲓ: ⲁⲩⲓ̀ ⲟⲩⲟϩ ⲁⲩⲟ̀ⲩⲱ̀ϣⲧ ⲙ̀ⲙⲟϥ: ⲁ̀ⲛⲟⲛ ϩⲱⲛ ⲧⲉⲛⲟ̀ⲩⲱ̀ϣⲧ ⲙ̀ⲙⲟϥ: ⲟⲩⲟϩ ⲛ̀ⲧⲉⲛⲉ̀ⲣⲙⲉⲑⲣⲉ ϧⲁⲣⲟϥ.',
   'Nimaneso-ou etkhen etkoi: avi o-woh avowosht emmof: anon hon tenowosht emmof: o-woh entenermethre kharof.',
   'الرعاة الذين فى الحقل، اتوا وسجدوا له، ونحن ايضاً نسجد له، ونشهد له.',
   "Er-ro'ah allazeen fee el-haql, ataw wa sagado lah, wa nahno aydan nasgod lah, wa nash-had lah."),
 V('For He came into the world : was born of the Virgin : and saved our race : from the wicked devil.',
   'Ϫⲉ ⲛ̀ⲑⲟϥ ⲁϥⲓ̀ ⲉ̀ⲡⲓⲕⲟⲥⲙⲟⲥ: ⲁϥⲙⲁⲥϥ ⲉ̀ⲃⲟⲗ ϧⲉⲛ ϯⲠⲁⲣⲑⲉⲛⲟⲥ: ⲟⲩⲟϩ ⲁϥⲥⲱϯ ⲙ̀ⲡⲉⲛⲅⲉⲛⲟⲥ: ⲉ̀ⲃⲟⲗ ϩⲁ ⲡⲓⲇⲓⲁⲃⲟⲗⲟⲥ ⲉⲧϩⲱⲟ̀ⲩ.',
   'Je enthof afi epikosmos: afmasf evol khen tiparthenos: o-woh afsoti empengenos: evol ha pithiavolos etho-ou.',
   'انه اتى الى العالم، ووُلد من العذراء، وخلص جنسنا، من إبليس الشرير.',
   "Ennaho ata ela el-'alam, wa wolid men el-azraa, wa khallas gensana, men eblees esh-shereer."),
 V('We praise Him and glorify Him : and exalt Him above all : as the Good One and Lover of mankind : have mercy on us according to Your great mercy.',
   'Ⲧⲉⲛϩⲱⲥ ⲉ̀ⲣⲟϥ ⲧⲉⲛϯⲱ̀ⲟ̀ⲩ ⲛⲁϥ: ⲧⲉⲛⲉ̀ⲣϩⲟⲩⲟ̀ ϭⲓⲥⲓ ⲙ̀ⲙⲟϥ: ϩⲱⲥ ⲁ̀ⲅⲁⲑⲟⲥ ⲟⲩⲟϩ ⲙ̀ⲙⲁⲓⲣⲱⲙⲓ: ⲛⲁⲓ ⲛⲁⲛ ⲕⲁⲧⲁ ⲡⲉⲕⲛⲓϣϯ ⲛ̀ⲛⲁⲓ.',
   'Tenhos erof tenti-o-ou naf: tenerhowo chisi emmof: hos aghathos o-woh emmairomi: nai nan kata peknishti ennai.',
   'نسبحه ونمجده، ونزيده علواً، كصالح ومحب البشر، ارحمنا كعظيم رحمتك.',
   "Nosabbehoh wa nomaggedoh, wa nazeedoh oloowan, kasaleh wa moheb el-bashar, erhamna ka'azeem rahmatak."),
], at=0)

# --- The Nativity: feast verses of the cymbals (tasbeha 2201) and their ending ---
put('nativity', 'cymb', [
 V('A virgin birth : and spiritual birth pangs : a wonder beyond understanding : as the prophetic voices foretold.',
   'Ⲡⲓϫⲓⲛⲙⲓⲥⲓ ⲙ̀ⲡⲁⲣⲑⲉⲛⲓⲕⲟⲛ: ⲟⲩⲟϩ ⲛⲓⲛⲁⲕϩⲓ ⲙ̀ⲡ̀ⲛⲉⲩⲙⲁⲧⲓⲕⲟⲛ: ⲟⲩϣ̀ⲫⲏⲣⲓ ⲙ̀ⲡⲁⲣⲁⲇⲟⲝⲟⲛ: ⲕⲁⲧⲁ ⲛⲓⲥ̀ⲙⲏ ⲙ̀ⲡ̀ⲣⲟⲫⲏⲧⲓⲕⲟⲛ.',
   'Pijinmisi emparthenikon: o-woh ninakhi emepnevmatikon: ou-eshfeeri emparathokson: kata ni-esmee emeprofeetikon.',
   'ميلاد بتولي و طلق روحي عجيب ممجد حسب الأخبار النبوية.',
   "Meelad batooly wa talq roohy, 'ageeb momaggad, hasab el-akhbar en-nabaweyya."),
 V('Hail to Bethlehem : the city of the prophets : in which Christ was born : the second Adam.',
   'Ⲭⲉⲣⲉ Ⲃⲏⲑⲗⲉⲉⲙ: ⲧ̀ⲡⲟⲗⲓⲥ ⲛ̀ⲛⲓⲡ̀ⲣⲟⲫⲏⲧⲏⲥ: ⲑⲏⲉ̀ⲧⲁⲩⲙⲉⲥ Ⲡⲭ̅ⲥ̅ ⲛ̀ϧⲏⲧⲥ: ⲡⲓⲙⲁϩⲥ̀ⲛⲁⲩ ⲛ̀Ⲁⲇⲁⲙ.',
   'Shere Veethle-em: etpolis enni-eprofeetees: thee-etavmes Pi-ekhristos enkheets: pimahesnav enadam.',
   'السلام لبيت لحم مدينة الأنبياء التي ولد فيها المسيح أدم الثاني.',
   'Es-salam lebayt lahm madeenat el-anbiyaa, allati wolid feeha el-maseeh adam et-tany.'),
 V('Hail to you, O martyr : hail to the evangelist : hail to the apostle : Abba Mark, the beholder of God.',
   'Ⲭⲉⲣⲉ ⲛⲁⲕ ⲱ̀ ⲡⲓⲙⲁⲣⲧⲩⲣⲟⲥ: ⲭⲉⲣⲉ ⲡⲓⲉ̀ⲩⲁ̀ⲅⲅⲉⲗⲓⲥⲧⲏⲥ: ⲭⲉⲣⲉ ⲡⲓⲁ̀ⲡⲟⲥⲧⲟⲗⲟⲥ: ⲁⲃⲃⲁ Ⲙⲁⲣⲕⲟⲥ ⲡⲓⲑⲉⲱ̀ⲣⲓⲙⲟⲥ.',
   'Shere nak o pimartiros: shere pi-evangelistees: shere pi-apostolos: abba Markos pithe-orimos.',
   'السلام لك أيها الشهيد السلام للانجيلى السلام للرسول مرقس ناظر الإله.',
   'Es-salam lak ayyoha esh-shaheed, es-salam lel-engeely, es-salam ler-rasool marqos nazer el-elah.'),
])
born = V('We worship You, O Christ, with Your good Father and the Holy Spirit, for You were born and saved us. (Have mercy on us.)',
   'Ⲧⲉⲛⲟ̀ⲩⲱ̀ϣⲧ ⲙ̀ⲙⲟⲕ ⲱ̀ Ⲡⲭ̅ⲥ̅ ⲛⲉⲙ Ⲡⲉⲕⲓⲱⲧ ⲛ̀ⲁ̀ⲅⲁⲑⲟⲥ: ⲛⲉⲙ ⲡⲓⲠ̀ⲛⲉⲩⲙⲁ ⲉ̅ⲑ̅ⲩ̅: ϫⲉ ⲁⲩⲙⲁⲥⲕ ⲁⲕⲥⲱϯ ⲙ̀ⲙⲟⲛ. (Ⲛⲁⲓ ⲛⲁⲛ)',
   'Tenowosht emmok o Pi-ekhristos nem Pekiot enaghathos: nem pi-epnevma ethowab: je avmask aksoti emmon. (Nai nan)',
   'نسجد لك ايها المسيح مع ابيك الصالح والروح القدس لأنك ولدت وخلصتنا. (ارحمنا)',
   "Nasgod lak ayyoha el-maseeh ma'a abeek es-saleh wer-rooh el-qodos, le'annak wolidt wa khallastana. (Erhamna)")
if 'cymbEnd' not in S['nativity']['slots']:
    S['nativity']['slots']['cymbEnd'] = [dict(x) for x in S['theophany']['slots']['cymbEnd'][:5]] + [born]

# --- The Nativity: Our Lord Jesus Christ (Apen-shois), before the Trisagion (tasbeha 86) ---
put('nativity', 'paralex', [
 H('Our Lord Jesus Christ (Ⲁⲡⲉⲛⲟ̅ⲥ̅ Ⲓⲏ̅ⲥ̅ Ⲡⲭ̅ⲥ̅)', 'أبين شويس', 'Apen-shois'),
 V('Our Lord Jesus Christ : Whom the Virgin bore : in Bethlehem of Judea : as the prophetic voices foretold.',
   'Ⲁⲡⲉⲛⲟ̅ⲥ̅ Ⲓⲏ̅ⲥ̅ Ⲡⲭ̅ⲥ̅: ⲫⲏⲉ̀ⲧⲁⲥ ⲙⲁⲥϥ ⲛ̀ϫⲉ ϯⲠⲁⲣⲑⲉⲛⲟⲥ: ϧⲉⲛ Ⲃⲏⲑⲗⲉⲉⲙ ⲛ̀ⲧⲉ ϯⲒⲟⲩⲇⲉⲁ̀: ⲕⲁⲧⲁ ⲛⲓⲥ̀ⲙⲏ ⲙ̀ⲡ̀ⲣⲟⲫⲏⲧⲓⲕⲟⲛ',
   'Apenshois Ieesous Pi-ekhristos: fee-etas masf enje tiparthenos: khen Veethle-em ente ti-ioude-a: kata ni-esmee emeprofeetikon',
   'يا ربنا يسوع المسيح، الذي ولدته العذراء، فى بيت لحم اليهودية، كالأصوات النبوية.',
   "Ya rabbena yasoo' el-maseeh, allazi waladat-ho el-azraa, fee bayt lahm el-yahoodeyya, kal-aswat en-nabaweyya."),
 V('The Cherubim and the Seraphim : the angels and the archangels : the hosts and the authorities : the thrones, dominions and powers',
   'ⲚⲓⲬⲉⲣⲟⲩⲃⲓⲙ ⲛⲉⲙ ⲛⲓⲤⲉⲣⲁⲫⲓⲙ: ⲛⲓⲁ̀ⲅⲅⲉⲗⲟⲥ ⲛⲉⲙ ⲛⲓⲁ̀ⲣⲭⲏⲁ̀ⲅⲅⲉⲗⲟⲥ: ⲛⲓⲥ̀ⲧⲣⲁⲧⲓⲁ ⲛⲉⲙ ⲛⲓⲉ̀ⲝⲟⲩⲥⲓⲁ: ⲛⲓⲑ̀ⲣⲟⲛⲟⲥ ⲛⲓⲙⲉⲧⲟ̅ⲥ̅ ⲛⲓϫⲟⲙ.',
   'Nisherouvim nem niserafim: ni-angelos nem ni-arshee-angelos: ni-estratia nem ni-eksousia: ni-ethronos nimetshois nigom.',
   'الشاروبيم والسيرافيم، الملائكة ورؤساء الملائكة، والعساكر والسلاطين، والكراسى والأرباب.',
   "Esh-sharoobeem wes-serafeem, el-mala'eka wa ro'asaa el-mala'eka, wel-asaker wes-salateen, wel-karasy wel-arbab."),
 V('cry out, saying : “Glory to God in the highest : and peace upon the earth : and good will among men.”',
   'Ⲉⲩⲱϣ ⲉ̀ⲃⲟⲗ ⲉⲩϫⲟ ⲙ̀ⲙⲟⲥ: ϫⲉ ⲟ̀ⲩⲱ̀ⲟ̀ⲩ ⲙ̀Ⲫϯ ϧⲉⲛ ⲛⲏⲉ̀ⲧϭⲟⲥⲓ: ⲛⲉⲙ ⲟⲩϩⲓⲣⲏⲛⲏ ϩⲓϫⲉⲛ ⲡⲓⲕⲁϩⲓ: ⲛⲉⲙ ⲟⲩϯⲙⲁϯ ϧⲉⲛ ⲛⲓⲣⲱⲙⲓ.',
   'Evosh evol evgo emmos: je o-o-ou emefnoti khen nee-etchosi: nem ouhireenee hijen pikahi: nem outimati khen niromi.',
   'صارخين قائلين، المجد لله في الأعالي، وعلي الارض السلام، وفى الناس المسرة.',
   "Sarekheen qa'eleen, el-magd lellah fee el-a'aly, wa ala el-ard es-salam, wa fee en-nas el-masarra."),
])

# --- The Circumcision (tasbeha 489, 1620; the Praxis response is the doxology's fourth verse, as hazzat.com has it) ---
c8 = V('On the eighth day : of His wondrous birth : He accepted circumcision : according to the custom of the Law.',
   'Ϧⲉⲛ ⲡⲓⲙⲁϩ ϣ̀ⲙⲏⲛ ⲛ̀ⲉ̀ϩⲟⲟ̀ⲩ: ⲛ̀ⲧⲉ ⲡⲉϥϫⲓⲛⲙⲓⲥⲓ ⲙ̀ⲡⲁⲣⲁⲇⲟⲝⲟⲛ: ⲁϥϣⲱⲡ ⲉ̀ⲣⲟϥ ⲙ̀ⲡⲓⲥⲉⲃⲓ: ⲕⲁⲧⲁ ⲡⲉⲧⲥ̀ϣⲉ ⲙ̀ⲡⲓⲛⲟⲙⲟⲥ.',
   'Khen pimah eshmeen eneho-ou: ente pefjinmisi emparathokson: afshop erof empisevi: kata petesshe empinomos.',
   'في اليوم الثامن لميلاده المجيد قبل إليه الختان كعاده الناموس.',
   "Fee el-yawm et-tamen lemeelado el-mageed, qabel elayh el-khetan, ka'adat en-namoos.")
rej = V('Rejoice today : all you nations, with gladness : for Christ accepted : circumcision for our sake.',
   'Ⲑⲉⲗⲏⲗ ⲙ̀ⲙⲱⲧⲉⲛ ⲙ̀ⲫⲟⲟ̀ⲩ: ⲛⲏⲉ̀ⲑⲛⲟⲥ ⲧⲏⲣⲟⲩ ϧⲉⲛ ⲟ̀ⲩⲣⲁϣⲓ: ϫⲉ Ⲡⲭ̅ⲥ̅ ⲁϥϣⲱⲡ ⲉ̀ⲣⲟϥ: ⲙ̀ⲡⲓⲥⲉⲃⲓ ⲉ̀ϩ̀ⲣⲏⲓ ⲉ̀ϫⲱⲛ.',
   'Theleel emmoten emfo-ou: nee-ethnos teerou khen ourashi: je Pi-ekhristos afshop erof: empisevi e-ehree egon.',
   'تهللوا اليوم بفرح يا جميع الأمم لان المسيح قبل إليه الختان عنا.',
   "Tahallalo el-yawm befarah ya gamee' el-omam, le'anna el-maseeh qabel elayh el-khetan anna.")
put('circumcision', 'acts', [rej])
put('circumcision', 'cymb', [c8])
put('circumcision', 'doxo', [
 H('The Doxology of the Circumcision', 'ذكصولوجية عيد الختان', "Zooksooloogeyyet eid el-khetan"),
 V('Our Lord Jesus Christ : the true Son of God : Who took flesh of the Virgin : she bore Him as the Good One.',
   'Ⲁⲡⲉⲛⲟ̅ⲥ̅ Ⲓⲏ̅ⲥ̅ Ⲡⲭ̅ⲥ̅: ⲡ̀Ϣⲏⲣⲓ ⲙ̀Ⲫ̀ϯ ⲁ̀ⲗⲏⲑⲱⲥ: ⲫⲏⲉ̀ⲧⲁϥϭⲓⲥⲁⲣⲝ ϧⲉⲛ ϯⲠⲁⲣⲑⲉⲛⲟⲥ: ⲁⲥⲙⲓⲥⲓ ⲙ̀ⲙⲟϥ ϩⲱⲥ ⲁ̀ⲅⲁⲑⲟⲥ.',
   'Apenshois Ieesous Pi-ekhristos: epsheeri emefnoti aleethos: fee-etafchisarks khen tiparthenos: asmisi emmof hos aghathos.',
   'ربنا يسوع المسيح ابن الله الحقيقي الذي تجسد من العذراء ولدته كصالح.',
   "Rabbena yasoo' el-maseeh ebn allah el-haqeeqy, allazi tagassad men el-azraa, waladat-ho kasaleh."),
 dict(c8),
 V('Come, let us worship Him : for He is God in truth : and let us glorify the Virgin : who bore Him in the body.',
   'Ⲁⲙⲱⲓⲛⲓ ⲛ̀ⲧⲉⲛⲟ̀ⲩⲱ̀ϣⲧ ⲙ̀ⲙⲟϥ: ϫⲉ ⲛ̀ⲑⲟϥ ⲡⲉ Ⲫϯ ϧⲉⲛ ⲟ̀ⲩⲙⲉⲑⲙⲏⲓ: ⲛ̀ⲧⲉⲛϯⲱ̀ⲟ̀ⲩ ⲛ̀ϯⲠⲁⲣⲑⲉⲛⲟⲥ: ⲑⲏⲉ̀ⲧⲁⲥϫ̀ⲫⲉ ⲥⲱⲙⲁⲧⲓⲕⲟⲥ.',
   'Amoini entenowosht emmof: je enthof pe Efnoti khen oumethmee: ententi-o-ou entiparthenos: thee-etasegfe somatikos.',
   'تعالوا لنسجد له لأنه الإله الحقيقي فلنمجد العذراء التي ولدته جسدياً.',
   "Ta'alaw lenasgod lah le'annaho el-elah el-haqeeqy, falnomaggid el-azraa allati waladat-ho gasadeyyan."),
 dict(rej),
 V('That He might make us free : from the circumcision of the flesh : and give us His Holy Spirit : in fullness.',
   'Ϩⲓⲛⲁ ⲛ̀ⲧⲉϥⲁ̀ⲓⲧⲉⲛ ⲛ̀ⲣⲉⲙϩⲉ: ⲉ̀ⲃⲟⲗϩⲁ ⲡ̀ⲥⲉⲃⲓ ⲛ̀ⲧⲉ ϯⲥⲁⲣⲝ: ⲛ̀ⲧⲉϥϯ ⲛⲁⲛ ⲙ̀ⲠⲉϥⲠ̀ⲛⲉⲩⲙⲁ ⲉ̅ⲑ̅ⲩ̅: ϩⲓⲧⲉⲛ ⲡⲓϫⲱⲕ ⲉ̀ⲃⲟⲗ.',
   'Hina entefaiten enremhe: evolha epsevi ente tisarks: entefti nan empefepnevma ethowab: hiten pigok evol.',
   'لكي يصيرنا أحراراً من ختان الجسد ولكي يعطينا روحه القدوس بالكمال.',
   "Lekay yosayyerana ahraran men khetan el-gasad, wa lekay yo'teena rooho el-qoddoos bel-kamal."),
 V('Let all the unclean heretics : be shamed and disgraced : as they hear Paul say, : “I was circumcised on the eighth day.”',
   'Ⲙⲁⲣⲟⲩϭⲓϣⲓⲡⲓ ⲛ̀ⲥⲉϭⲓϣⲱϣ: ⲛ̀ϫⲉ ⲛⲓϩⲉⲣⲉⲥⲓⲥ ⲧⲏⲣⲟⲩ ⲉⲧⲥⲱϥ: ⲉⲩⲥⲱⲧⲉⲙ ⲙ̀Ⲡⲁⲩⲗⲟⲥ: ϫⲉ ⲁ̀ⲛⲟⲕ ⲟ̀ⲩⲥⲉⲃⲓ ϧⲉⲛ ⲡⲓⲙⲁϩ ϣ̀ⲙⲏⲛ ⲛ̀ⲉ̀ϩⲟⲟ̀ⲩ.',
   'Marouchishipi ensechishosh: enje niheresis teerou etsof: evsotem empavlos: je anok ousevi khen pimah eshmeen eneho-ou.',
   'ليخزي وليفتضح كل الهراطقة الأنجاس وليسمعوا بولس قائلاً أنا المختون في اليوم الثامن.',
   "Leyakhza wa leyaftadeh koll el-harateqa el-angas, wa leyasma'o boolos qa'elan ana el-makhtoon fee el-yawm et-tamen."),
 V('He shows us concerning Christ : that He accepted circumcision : on the eighth day : according to the Law of Moses.',
   'Ⲉϥϯⲙⲏⲓⲛⲓ ⲛⲁⲛ ⲉ̀ϫⲉⲛ Ⲡⲭ̅ⲥ̅: ϫⲉ ⲁϥϣⲱⲡ ⲉ̀ⲣⲟϥ ⲙ̀ⲡⲓⲥⲉⲃⲓ: ϧⲉⲛ ⲡⲓⲙⲁϩ ϣ̀ⲙⲏⲛ ⲛ̀ⲉ̀ϩⲟⲟ̀ⲩ: ⲕⲁⲧⲁ ⲫ̀ⲛⲟⲙⲟⲥ ⲙ̀Ⲙⲱⲩ̀ⲥⲏⲥ.',
   'Eftimeeini nan ejen Pi-ekhristos: je afshop erof empisevi: khen pimah eshmeen eneho-ou: kata efnomos emmo-isees.',
   'ويدلنا علي المسيح أنه قبل الختان في اليوم الثامن كناموس موسي.',
   'Wa yadollona ala el-maseeh, annaho qabel el-khetan fee el-yawm et-tamen, kanamoos moosa.'),
 V('Alleluia, alleluia : alleluia, alleluia : Jesus Christ, the Son of God : accepted circumcision.',
   'Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ ⲁ̅ⲗ̅: ⲁⲗⲗⲏⲗⲟⲩⲓⲁ ⲁ̅ⲗ̅: Ⲓⲏ̅ⲥ̅ Ⲡⲭ̅ⲥ̅ ⲡ̀Ϣⲏⲣⲓ ⲙ̀Ⲫ̀ϯ: ⲁϥϣⲱⲡ ⲉ̀ⲣⲟϥ ⲙ̀ⲡⲓⲥⲉⲃⲓ.',
   'Alleelouia alleelouia: alleelouia alleelouia: Ieesous Pi-ekhristos epsheeri emefnoti: afshop erof empisevi.',
   'هلليلويا هلليلويا هلليلويا هلليلويا يسو ع المسيح ابن الله قبل إليه الختان كما ينبغي بالناموس.',
   "Hallelooya hallelooya hallelooya hallelooya, yasoo' el-maseeh ebn allah qabel elayh el-khetan kama yanbaghy ben-namoos."),
])

json.dump(r, open(P, 'w'), ensure_ascii=False, indent=2); open(P, 'a').write('\n')
print('ok')
