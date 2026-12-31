# Batch 2 of the Tasbeha / Hazzat cross-check: the Paramoun of Theophany (10 Tobi) and Pa-shois for Theophany.
# Coptic, English letters and Arabic as printed on tasbeha.org (ids in the comments); English and Franco-Arabic are our own.
import json, os
P = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'rite.json')
r = json.load(open(P))
S = r['seasons']

def V(en, cop, lat, ar, ar_lat):
    return {'en': en, 'cop': cop, 'cop_lat': lat, 'ar': ar, 'ar_lat': ar_lat}
def H(en, ar, ar_lat):
    return {'kind': 'heading', 'cls': 'sub', 'en': en, 'ar': ar, 'ar_lat': ar_lat}

rof = V('The mouth of God bore witness : to you, O Baptist : that none is like you : among those born of women.',
   'Ⲣⲱϥ ⲙ̀Ⲫ̀ϯ ⲁϥⲉⲣⲙⲉⲑⲣⲉ: ϧⲁⲣⲟⲕ ⲱ̀ ⲡⲓⲣⲉϥϯⲱⲙⲥ: ϫⲉ ⲙ̀ⲙⲟⲛ ⲫⲏⲉⲧⲧⲉⲛⲑⲱⲛⲧ ⲉ̀ⲣⲟⲕ: ϧⲉⲛ ⲛⲓⲙⲓⲥⲓ ⲛ̀ⲧⲉ ⲛⲓϩⲓⲟⲙⲓ.',
   'Rof emefnoti afermethre: kharok o pireftioms: je emmon fee-ettenthont erok: khen nimisi ente nihiomi.',
   'فم الله شهد لك، أيها المعمدان، "ليس مَنْ يشبهك، في مواليد النساء."',
   'Famm allah shahed lak, ayyoha el-ma\'medan, "laysa man yoshbehak, fee mawaleed en-nesaa."')
gosp = V('John bore witness : in the four Gospels : “I have baptized my Saviour : in the waters of the Jordan.”',
   'Ⲁϥⲉⲣⲙⲉⲑⲣⲉ ⲛ̀ϫⲉ Ⲓⲱⲁⲛⲛⲏⲥ: ϧⲉⲛ ⲡⲓϥ̀ⲧⲟⲟⲩ ⲛ̀ⲉⲩⲁⲅⲅⲉⲗⲓⲟⲛ: ϫⲉ ⲁⲓϯⲱⲙⲥ ⲙ̀Ⲡⲁⲥⲱⲧⲏⲣ: ϧⲉⲛ ⲛⲓⲙⲱⲟⲩ ⲛ̀ⲧⲉ Ⲡⲓⲓⲟⲣⲇⲁⲛⲏⲥ.',
   'Afermethre enje Yoannees: khen pi-eftoou enevangelion: je aitioms empasoteer: khen nimoou ente Piordanees.',
   'شهد يوحنا، في الأناجيل الأربع، "أني عمدَّت مخلصي، في مياه الأردن."',
   'Shahed yoohanna, fee el-anageel el-arba\', "anny \'ammadt mokhallesy, fee meyah el-ordon."')

S['theoparamoun'] = {'en': 'Paramoun of Theophany', 'ar': 'برامون الغطاس', 'ar_lat': 'Beramoon el-ghattas', 'slots': {
 'cymb': [rof],                                   # tasbeha 2344 (the other verses are the year's)
 'incGosp': [gosp], 'gosp': [dict(gosp)],         # tasbeha 2351
 'doxo': [                                        # tasbeha 2320
  H('The Doxology of the Paramoun of Theophany', 'ذكصولوجية برامون الغطاس', 'Zooksooloogeyyet beramoon el-ghattas'),
  V('A great mystery : was revealed to you : O John the forerunner : the son of Zacharias.',
    'Ⲟⲩⲛⲓϣϯ ⲙ̀ⲙⲩⲥⲧⲏⲣⲓⲟⲛ: ⲉ̀ⲧⲁϥⲟⲩⲟⲛϩϥ ⲛⲁⲕ ⲉ̀ⲃⲟⲗ: ⲱ̀ Ⲓⲱⲁⲛⲛⲏⲥ ⲡⲓⲡ̀ⲣⲟⲇⲣⲟⲙⲟⲥ: ⲡ̀ϣⲏⲣⲓ ⲛ̀Ⲍⲁⲭⲁⲣⲓⲁⲥ.',
    'Ounishti emmisteerion: etafowonhf nak evol: o Yoannees pi-eprothromos: epsheeri enzakharias.',
    'سِر عظيم، الذي أعلنه لك، يا يوحنا السابق، إبن زكريا.',
    'Serr azeem, allazi a\'lanaho lak, ya yoohanna es-sabeq, ebn zakarya.'),
  dict(rof),
  V('You are the fulfilment of the prophets : who came before our Saviour : you prepared His ways : as Isaiah said.',
    'Ⲛ̀ⲑⲟⲕ ⲡⲉ ⲡ̀ϫⲱⲕ ⲛ̀ⲛⲓⲡ̀ⲣⲟⲫⲏⲧⲏⲥ: ⲉ̀ⲧⲁⲩⲓ̀ ϧⲁϫⲱϥ ⲙ̀ⲡⲉⲛⲤⲱⲧⲏⲣ: ⲁⲕⲥⲟⲃϯ ⲛ̀ⲛⲉϥⲙⲁⲙ̀ⲙⲟϣⲓ: ⲕⲁⲧⲁ ⲡ̀ⲥⲁϫⲓ ⲛ̀Ⲏ̀ⲥⲁⲏ̀ⲁⲥ.',
    'Enthok pe epgok enni-eprofeetees: etavi khagof empensoteer: aksovti ennefma-emmoshi: kata epsaji eneesa-eeas.',
    'أنت هو كمال الأنبياء، الذين جاءوا قبل مخلصنا، لتعد طرقه، كقول أشعياء.',
    'Anta howa kamal el-anbiyaa, allazeen gaa\'o qabl mokhallesena, leto\'edd toroqah, kaqawl esh\'eyaa.'),
  V('You preached, saying : “I baptize you : with the water of repentance : for the forgiveness of sins.',
    'Ⲛⲁⲕ ϩⲓⲱⲓϣ ⲉⲕϫⲱ ⲙ̀ⲙⲟⲥ: ϫⲉ ⲁ̀ⲛⲟⲕ ⲙⲉⲛ ϯⲱⲙⲥ ⲙ̀ⲙⲱⲧⲉⲛ: ϧⲉⲛ ⲟⲩⲙⲱⲟⲩ ⲙ̀ⲙⲉⲧⲁⲛⲟⲓⲁ: ⲉ̀ⲡ̀ⲭⲱ ⲉ̀ⲃⲟⲗ ⲛ̀ⲧⲉ ⲛⲓⲛⲟⲃⲓ.',
    'Nak hioish ekgo emmos: je anok men tioms emmoten: khen oumoou emmetanoia: e-epko evol ente ninovi.',
    'وكنت تكرز قائلاً، "أما أنا فأعمدكم، بماء التوبة، لمغفرة الخطايا.',
    'Wa kont takrez qa\'elan, "ama ana fa\'o\'ammedokom, bemaa\' et-tawba, lemaghferat el-khataya.'),
  V('He who has two coats : let him give to him who has none : and he who has bread : let him do likewise.”',
    'Ⲡⲉⲧⲉ ⲟⲩⲟⲛ ⲧⲉϥ ϣ̀ⲑⲏⲛ ⲥ̀ⲛⲁⲩ: ⲉϥⲉ̀ϯ ⲙ̀ⲡⲉⲧⲉ ⲙ̀ⲙⲟⲛ ⲛ̀ⲧⲁϥ: ⲟⲩⲟϩ ⲡⲉⲧⲉ ⲟⲩⲟⲛ ⲧⲁϥ ⲛ̀ⲟⲩⲱⲓⲕ: ⲙⲁⲣⲉϥⲓ̀ⲣⲓ ⲟⲛ ⲙ̀ⲡⲁⲓⲣⲏϯ.',
    'Pete o-on tef eshteen esnav: efeti empete emmon entaf: o-woh pete o-on taf enowoik: marefiri on empaireeti.',
    'مَنْ له ثوبان، فليعط مَنْ ليس له، والذي عنده خبز، فليصنع هكذا أيضاً."',
    'Man laho thawban, falyo\'ti man laysa lah, wallazi endaho khobz, falyasna\' hakaza aydan."'),
  V('Therefore we sing praise : crying out with the prophet : “All flesh has seen : the salvation of God.”',
    'Ⲉⲑⲃⲉ ⲫⲁⲓ ⲧⲉⲛⲉⲣⲭⲱⲣⲉⲩⲓⲛ: ⲉⲛⲱϣ ⲉ̀ⲃⲟⲗ ⲛⲉⲙ ⲡⲓⲡ̀ⲣⲟⲫⲏⲧⲏⲥ: ϫⲉ ⲁⲩⲉ̀ⲛⲁⲩ ⲛ̀ϫⲉ ⲥⲁⲣⲝ ⲛⲓⲃⲉⲛ: ⲉ̀ⲡⲓⲤⲱⲧⲏⲣ ⲛ̀ⲧⲉ Ⲫ̀ϯ.',
    'Ethve fai tenerkhorevin: enosh evol nem pi-eprofeetees: je avenav enje sarks niven: episoteer ente Efnoti.',
    'لهذا نمدح صارخين، مع النبي قائلين، "كل جسد ينظر، خلاص الله."',
    'Lehaza namdah sarekheen, ma\'a en-nabi qa\'eleen, "koll gasad yanzor khalas allah."'),
  V('Let us worship our Saviour : the good Lover of mankind : for He had compassion on us : He came and saved us.',
    'Ⲙⲁⲣⲉⲛⲟⲩⲱϣⲧ ⲙ̀ⲡⲉⲛⲤⲱⲧⲏⲣ: ⲡⲓⲘⲁⲓⲣⲱⲙⲓ ⲛ̀ⲁ̀ⲅⲁⲑⲟⲥ: ϫⲉ Ⲛ̀ⲑⲟϥ ⲁϥϣⲉⲛϩⲏⲧ ϧⲁⲣⲟⲛ: ⲁϥⲓ̀ ⲟⲩⲟϩ ⲁϥⲥⲱϯ ⲙ̀ⲙⲟⲛ.',
    'Marenowosht empensoteer: pimairomi enaghathos: je Enthof afshenheet kharon: afi o-woh afsoti emmon.',
    'فلنسجد لمخلصنا، الصالح محب البشر، لأنه ترأف علينا، أتى وخلصنا.',
    'Falnasgod lemokhallesena, es-saleh moheb el-bashar, le\'annaho tara\'af alayna, ata wa khallasana.'),
  V('We praise Him and glorify Him : and exalt Him above all : as the Good One and Lover of mankind : have mercy on us according to Your great mercy.',
    'Ⲧⲉⲛϩⲱⲥ ⲉ̀ⲣⲟϥ ⲧⲉⲛϯⲱ̀ⲟ̀ⲩ ⲛⲁϥ: ⲧⲉⲛⲉ̀ⲣϩⲟⲩⲟ̀ ϭⲓⲥⲓ ⲙ̀ⲙⲟϥ: ϩⲱⲥ Ⲁ̀ⲅⲁⲑⲟⲥ ⲟⲩⲟϩ ⲙ̀Ⲙⲁⲓⲣⲱⲙⲓ: ⲛⲁⲓ ⲛⲁⲛ ⲕⲁⲧⲁ ⲡⲉⲕⲛⲓϣϯ ⲛ̀ⲛⲁⲓ.',
    'Tenhos erof tenti-o-ou naf: tenerhowo chisi emmof: hos Aghathos o-woh emmairomi: nai nan kata peknishti ennai.',
    'نسبحه ونمجده، ونزيده علواً، كصالح ومحب البشر، إرحمنا كعظيم رحمتك.',
    'Nosabbehoh wa nomaggedoh, wa nazeedoh oloowan, kasaleh wa moheb el-bashar, erhamna ka\'azeem rahmatak.'),
 ],
 'dist': [                                        # tasbeha 2352
  H('Communion hymn of the Paramoun of Theophany', 'مديح التوزيع لبرامون الغطاس', "Madeeh et-tawzee' lebaramoon el-ghattas"),
  V('John the son of Zacharias : the disciples of the Lord : spoke of you, saying : in the holy Gospel,',
    'Ⲓⲱⲁⲛⲛⲏⲥ ⲡ̀ϣⲏⲣⲓ ⲛ̀Ⲍⲁⲭⲁⲣⲓⲁⲥ: ⲁⲩⲥⲁϫⲓ ⲉⲑⲃⲏⲧϥ ⲉⲩϫⲱ ⲙ̀ⲙⲟⲥ: ⲛ̀ϫⲉ ⲛⲓⲙⲁⲑⲏⲧⲏⲥ ⲛ̀ⲧⲉ Ⲡ̀ϭⲟⲓⲥ: ϧⲉⲛ ⲡⲓⲉⲩⲁⲅⲅⲉⲗⲓⲟⲛ ⲉⲑⲟⲩⲁⲃ.',
    'Yoannees epsheeri enzakharias: avsaji ethveetf evgo emmos: enje nimatheetees ente Epshois: khen pievangelion ethowab.',
    'يوحنا إبن زكريا، تكلموا عنك قائلين، تلاميذ الرب، في الإنجيل المقدس.',
    'Yoohanna ebn zakarya, takallamo anak qa\'eleen, talameez er-rabb, fee el-engeel el-moqaddas.'),
  V('“Among all those born : of women there has not risen : one greater than John the Baptist : the son of Zacharias.”',
    'Ϫⲉ ⲙ̀ⲡⲉⲟⲩⲟⲛ ⲧⲱⲛϥ ϧⲉⲛ ⲛⲓϫⲓⲛⲙⲓⲥⲓ: ⲛ̀ⲧⲉ ⲛⲓϩⲓⲟⲙⲓ ⲧⲏⲣⲟⲩ: ⲉ̀ϩⲟⲧⲉ Ⲓⲱⲁⲛⲛⲏⲥ ⲡⲓⲣⲉϥϯⲱⲙⲥ: ⲡ̀ϣⲏⲣⲓ ⲛ̀Ⲍⲁⲭⲁⲣⲓⲁⲥ.',
    'Je empeowon tonf khen nijinmisi: ente nihiomi teerou: ehote Yoannees pireftioms: epsheeri enzakharias.',
    '"أنه لم يقم، بين كل مواليد النساء، أعظم من يوحنا المعمدان، إبن زكريا."',
    '"Annaho lam yaqom, bayn koll mawaleed en-nesaa, a\'zam men yoohanna el-ma\'medan, ebn zakarya."'),
  V('John the forerunner : of whom Isaiah spoke : “The voice of one crying in the wilderness : prepare the way of the Lord God.”',
    'Ⲓⲱⲁⲛⲛⲏⲥ ⲡⲓⲡ̀ⲣⲟⲇⲣⲟⲙⲟⲥ: Ⲏ̀ⲥⲁⲏ̀ⲁⲥ ⲥⲁϫⲓ ⲉⲑⲃⲏⲧϥ: ϫⲉ ⲧ̀ⲥ̀ⲙⲏ ⲙ̀ⲡⲉⲧⲱϣ ⲉ̀ⲃⲟⲗ ϩⲓⲡ̀ϣⲁϥⲉ: ϫⲉ ⲥⲉⲃⲧⲉⲙ ⲫ̀ⲙⲱⲓⲧ Ⲡ̀ϭⲟⲓⲥ Ⲫ̀ⲛⲟⲩϯ.',
    'Yoannees pi-eprothromos: Eesa-eeas saji ethveetf: je etesmee empetosh evol hi-epshafe: je sevtem efmoit Epshois Efnoti.',
    'يوحنا السابق، أشعياء تكلم عنه، "ها صوت صارخ في البرية، أعدوا طريق الرب الله."',
    'Yoohanna es-sabeq, esh\'eyaa takallam anh, "ha sawt sarekh fee el-bareyya, a\'eddo tareeq er-rabb allah."'),
  V('John the Baptist : the gladness of the wilderness : and the joy of the Jordan : the herald of godliness.',
    'Ⲓⲱⲁⲛⲛⲏⲥ ⲡⲓⲃⲁⲡⲧⲓⲥⲧⲏⲥ: ⲡⲉⲣⲟⲩⲟⲧ ⲛ̀ⲧⲉ ⲛⲓϣⲁϥⲉⲩ: ⲟⲩⲟϩ ⲫ̀ⲣⲁϣⲓ ⲛ̀ⲧⲉ Ⲡⲓⲓⲟⲣⲇⲁⲛⲏⲥ: ⲡⲓⲕⲩⲣⲓⲝ ⲛ̀ⲧⲉ ϯⲙⲉⲧⲉⲩⲥⲉⲃⲏⲥ.',
    'Yoannees pivaptistees: perowot ente nishafev: o-woh efrashi ente Piordanees: pikiriks ente timetevsevees.',
    'يوحنا المعمدان، سرور البراري، وفرح الأردن، المنادي بالخشوع.',
    'Yoohanna el-ma\'medan, soroor el-barary, wa farah el-ordon, el-monady bel-khoshoo\'.'),
  V('John the priest of God : the kinsman of Christ : the son of the priest : the son of the barren woman.',
    'Ⲓⲱⲁⲛⲛⲏⲥ ⲡⲓⲟⲩⲏⲃ ⲛ̀ⲧⲉ Ⲫ̀ⲛⲟⲩϯ: ⲡ̀ⲥⲩⲅⲅⲉⲛⲏⲥ ⲛ̀ⲧⲉ Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ: ⲟⲩⲟϩ ⲡ̀ϣⲏⲣⲓ ⲙ̀ⲡⲓⲟⲩⲏⲃ: ⲡ̀ϣⲏⲣⲓ ⲛ̀ϯⲁϭⲣⲏⲛ.',
    'Yoannees pioweeb ente Efnoti: epsingenees ente Pi-ekhristos: o-woh epsheeri empioweeb: epsheeri entiachreen.',
    'يوحنا كاهن الله، نسيب المسيح، وإبن الكاهن، إبن العاقر.',
    'Yoohanna kahen allah, naseeb el-maseeh, wabn el-kahen, ebn el-\'aqer.'),
  V('John the Baptist : the prophet of the Most High : whose name is honoured : above all the prophets.',
    'Ⲓⲱⲁⲛⲛⲏⲥ ⲡⲓⲣⲉϥϯⲱⲙⲥ: ⲡⲓⲡ̀ⲣⲟⲫⲏⲧⲏⲥ ⲛ̀ⲧⲉ Ⲫⲏⲉⲧϭⲟⲥⲓ: ⲫⲁ ⲡⲓⲣⲁⲛ ⲉⲧⲧⲁⲓⲏ̀ⲟⲩⲧ: ⲉ̀ϩⲟⲧⲉ ⲛ̀ⲛⲓⲡ̀ⲣⲟⲫⲏⲧⲏⲥ ⲧⲏⲣⲟⲩ.',
    'Yoannees pireftioms: pi-eprofeetees ente Fee-etchosi: fa piran ettai-eeout: ehote enni-eprofeetees teerou.',
    'يوحنا المعمدان، نبي العليْ، ذو الإسم المكرم، أكثر من الأنبياء كلهم.',
    'Yoohanna el-ma\'medan, nabi el-\'aly, zo el-esm el-mokarram, aksar men el-anbiyaa kollohom.'),
  V('At the ninth hour : of the night : our Saviour Jesus Christ came : to John the forerunner.',
    'Ϧⲉⲛ ⲫ̀ⲛⲁⲩ ⲛ̀ⲁϫⲡ ⲯⲓϯ (ⲑ̅): ⲛ̀ⲧⲉ ⲡⲓⲉ̀ϫⲱⲣϩ: ⲁϥⲓ̀ ⲛ̀ϫⲉ Ⲡⲉⲛⲥⲱⲧⲏⲣ Ⲓⲏⲥⲟⲩⲥ Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ: ϣⲁ Ⲓⲱⲁⲛⲛⲏⲥ ⲡⲓⲡ̀ⲣⲟⲇⲣⲟⲙⲟⲥ.',
    'Khen efnav enagp psiti (psit): ente pi-egorh: afi enje Pensoteer Ieesous Pi-ekhristos: sha Yoannees pi-eprothromos.',
    'في وقت الساعة التاسعة، ليلاً أتى، مخلصنا يسوع المسيح، إلى يوحنا السابق.',
    'Fee waqt es-sa\'a et-tase\'a, laylan ata, mokhallesena yasoo\' el-maseeh, ela yoohanna es-sabeq.'),
  V('Christ spoke with him : in meekness, saying : “Arise and come with me, O John : to the waters of the Jordan.',
    'Ⲁϥⲥⲁϫⲓ ⲛⲉⲙⲁϥ ⲉⲩϫⲱ ⲙ̀ⲙⲟⲥ: ϧⲉⲛ ⲟⲩⲙⲉⲧⲣⲉⲙⲣⲁⲩϣ: ⲛ̀ϫⲉ Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ ϫⲉ ⲧⲱⲛⲕ ⲛⲉⲙⲏⲓ ⲱ̀ Ⲓⲱⲁⲛⲛⲏⲥ: ϣⲁ ⲛⲓⲙⲱⲟⲩ ⲛ̀ⲧⲉ Ⲡⲓⲓⲟⲣⲇⲁⲛⲏⲥ.',
    'Afsaji nemaf evgo emmos: khen oumetremravsh: enje Pi-ekhristos je tonk nemee o Yoannees: sha nimoou ente Piordanees.',
    'تكلم المسيح معه، قائلاً بوداعة، "قُم معي يا يوحنا، إلى مياه الأردن.',
    'Takallam el-maseeh ma\'ah, qa\'elan bewada\'a, "qom ma\'ee ya yoohanna, ela meyah el-ordon.'),
  V('I am Jesus, the Son of God : you are John, the son of Zacharias : I am Jesus, the Son of the Virgin : you are John, the son of Elizabeth.”',
    'Ⲁ̀ⲛⲟⲕ ⲡⲉ Ⲓⲏⲥⲟⲩⲥ Ⲡ̀ϣⲏⲣⲓ ⲙ̀Ⲫ̀ⲛⲟⲩϯ: ⲛ̀ⲑⲟⲕ ⲡⲉ Ⲓⲱⲁⲛⲛⲏⲥ ⲡ̀ϣⲏⲣⲓ ⲛ̀Ⲍⲁⲭⲁⲣⲓⲁⲥ: ⲁ̀ⲛⲟⲕ ⲡⲉ Ⲓⲏⲥⲟⲩⲥ Ⲡ̀ϣⲏⲣⲓ ⲛ̀Ϯⲡⲁⲣⲑⲉⲛⲟⲥ: ⲛ̀ⲑⲟⲕ ⲡⲉ Ⲓⲱⲁⲛⲛⲏⲥ ⲡ̀ϣⲏⲣⲓ ⲛ̀Ⲉ̀ⲗⲓⲥⲁⲃⲉⲧ.',
    'Anok pe Ieesous Epsheeri emefnoti: enthok pe Yoannees epsheeri enzakharias: anok pe Ieesous Epsheeri entiparthenos: enthok pe Yoannees epsheeri enelisabet.',
    'أنا يسوع إبن الله، أنت يوحنا إبن زكريا، أنا يسوع إبن العذراء، أنت يوحنا إبن أليصابات."',
    'Ana yasoo\' ebn allah, anta yoohanna ebn zakarya, ana yasoo\' ebn el-azraa, anta yoohanna ebn alisabat."'),
  V('John said, “O Lord, I : am not worthy to baptize You.” : He said to him, “We must fulfil : all righteousness; obey Me.”',
    'Ⲡⲉϫⲉ Ⲓⲱⲁⲛⲛⲏⲥ ϫⲉ Ⲡ̀ϭⲟⲓⲥ ⲁ̀ⲛⲟⲕ: ⲉⲧⲙ̀ⲡ̀ϣⲁ ⲁⲛ ⲉ̀ϯⲱⲙⲥ ⲙ̀ⲙⲟⲕ: ⲡⲉϫⲁϥ ⲛⲁϥ ϫⲉ ϩⲱϯ ⲛ̀ⲧⲉⲛϫⲱⲕ: ⲙ̀ⲙⲉⲑⲙⲏⲓ ⲛⲓⲃⲉⲛ ⲥⲱⲧⲉⲛ ⲛ̀ⲥⲱⲓ.',
    'Peje Yoannees je Epshois anok: etemepsha an etioms emmok: pegaf naf je hoti entengok: emmethmee niven soten ensoi.',
    'يقول يوحنا "يا رب أنا، لست مستحقاً أن أعمَّدك، قال له "ينبغي أن نُكمل، كل بر أطعني."',
    'Yaqool yoohanna "ya rabb ana, last mostahaqqan an o\'ammedak", qal lah "yanbaghy an nokammel, koll berr, atey\'ny."'),
  V('Intercede on our behalf : O forerunner and Baptist : John who baptized : that He may forgive us our sins.',
    'Ⲁ̀ⲣⲓⲡ̀ⲣⲉⲥⲃⲉⲩⲓⲛ ⲉ̀ϩ̀ⲣⲏⲓ ⲉ̀ϫⲱⲛ: ⲱ̀ ⲡⲓⲡ̀ⲣⲟⲇⲣⲟⲙⲟⲥ ⲙ̀ⲃⲁⲡⲧⲓⲥⲧⲏⲥ: Ⲓⲱⲁⲛⲛⲏⲥ ⲡⲓⲣⲉϥϯⲱⲙⲥ: ⲛ̀ⲧⲉϥⲭⲁ ⲛⲉⲛⲛⲟⲃⲓ ⲛⲁⲛ ⲉ̀ⲃⲟⲗ.',
    'Ari-epresvevin e-ehree egon: o pi-eprothromos emvaptistees: Yoannees pireftioms: entefka nennovi nan evol.',
    'إشفع فينا، أيها السابق الصابغ، يوحنا المعمدان، ليغفر لنا خطايانا.',
    'Eshfa\' feena, ayyoha es-sabeq es-sabegh, yoohanna el-ma\'medan, leyaghfer lana khatayana.'),
 ]}}

# Theophany: O my Lord Jesus Christ (Pa-shois), before the Trisagion (tasbeha 1633)
par = S['theophany']['slots'].setdefault('paralex', [])
if not any((x.get('cop') or '').startswith('Ⲡⲁϭⲟⲓⲥ Ⲓⲏ̅ⲥ̅') for x in par):
    par += [
     H('O my Lord Jesus Christ (Ⲡⲁϭⲟⲓⲥ Ⲓⲏ̅ⲥ̅ Ⲡⲭ̅ⲥ̅)', 'باشويس', 'Pa-shois'),
     V('O my Lord Jesus Christ : Who was baptized in the Jordan : purify our souls : from the defilement of sin.',
       'Ⲡⲁϭⲟⲓⲥ Ⲓⲏ̅ⲥ̅ Ⲡⲭ̅ⲥ̅: ⲫⲏⲉ̀ⲧⲁϥϭⲓⲱⲙⲥ ϧⲉⲛ Ⲡⲓⲓⲟⲣⲇⲁⲛⲏⲥ: ⲉⲕⲉ̀ⲧⲟⲩⲃⲟ ⲛ̀ⲛⲉⲛⲯⲩⲭⲏ: ⲉ̀ⲃⲟⲗϩⲁ ⲡ̀ⲑⲱⲗⲉⲃ ⲛ̀ⲧⲉ ⲫ̀ⲛⲟⲃⲓ.',
       'Pashois Ieesous Pi-ekhristos: fee-etafchioms khen Piordanees: eketouvo ennenpsishee: evolha eptholeb ente efnovi.',
       'يا ربي يسوع المسيح، الذي إعتمد في الأردن، طهر نفوسنا، من رباطات الخطية.',
       "Ya rabby yasoo' el-maseeh, allazi e'tamad fee el-ordon, tahher nofoosana, men rebatat el-khatee'a."),
     V('The Cherubim and the Seraphim : the angels and the archangels : the hosts and the authorities : the thrones, dominions and powers',
       'Ⲛⲓⲭⲉⲣⲟⲩⲃⲓⲙ ⲛⲉⲙ Ⲛⲓⲥⲉⲣⲁⲫⲓⲙ: ⲛⲓⲁⲅⲅⲉⲗⲟⲥ ⲛⲉⲙ ⲛⲓⲁⲣⲭⲏⲁⲅⲅⲉⲗⲟⲥ: ⲛⲓⲥ̀ⲧⲣⲁⲧⲓⲁ ⲛⲉⲙ ⲛⲓⲉⲝⲟⲩⲥⲓⲁ: ⲛⲓⲑ̀ⲣⲟⲛⲟⲥ ⲛⲓⲙⲉⲧϭⲟⲓⲥ ⲛⲓϫⲟⲙ.',
       'Nisherouvim nem Niserafim: niangelos nem niarsheeangelos: ni-estratia nem nieksousia: ni-ethronos nimetshois nigom.',
       'الشيروبيم والسيرافيم، الملائكة ورؤساء الملائكة، والعساكر والسلاطين، والكراسي والأرباب.',
       "Esh-sharoobeem wes-serafeem, el-mala'eka wa ro'asaa el-mala'eka, wel-asaker wes-salateen, wel-karasy wel-arbab."),
     V('cry out, saying : “Glory to God in the highest : and peace upon the earth : and good will among men.”',
       'Ⲉⲩⲱϣ ⲉ̀ⲃⲟⲗ ⲉⲩϫⲟ ⲙ̀ⲙⲟⲥ: ϫⲉ ⲟⲩⲱ̀ⲟⲩ ⲙ̀Ⲫ̀ⲛⲟⲩϯ ϧⲉⲛ ⲛⲏⲉⲧϭⲟⲥⲓ: ⲛⲉⲙ ⲟⲩϩⲓⲣⲏⲛⲏ ϩⲓϫⲉⲛ ⲡⲓⲕⲁϩⲓ: ⲛⲉⲙ ⲟⲩϯⲙⲁϯ ϧⲉⲛ ⲛⲓⲣⲱⲙⲓ.',
       'Evosh evol evgo emmos: je o-oou emefnoti khen nee-etchosi: nem ouhireenee hijen pikahi: nem outimati khen niromi.',
       'صارخين قائلين، "المجد لله في الأعالي، وعلى الأرض السلام، وفى الناس المسرة."',
       "Sarekheen qa'eleen, \"el-magd lellah fee el-a'aly, wa ala el-ard es-salam, wa fee en-nas el-masarra.\""),
    ]

json.dump(r, open(P, 'w'), ensure_ascii=False, indent=2); open(P, 'a').write('\n')
print('ok')
