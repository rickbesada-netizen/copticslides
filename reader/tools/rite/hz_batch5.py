# Batch 5 of the Tasbeha / Hazzat cross-check: Great Lent.
#  - the weekday concluding canon (Somatos), which takes the place of "Amen. Alleluia..." (tasbeha 43)
#  - another doxology of the Fast (tasbeha 683), the second Aspasmos Watos (tasbeha 273)
# Coptic, English letters and Arabic as printed on tasbeha.org; English and Franco-Arabic are our own.
import json, os
D = os.path.join(os.path.dirname(__file__), '..', '..', 'data')
def V(en, cop, lat, ar, ar_lat): return {'en': en, 'cop': cop, 'cop_lat': lat, 'ar': ar, 'ar_lat': ar_lat}

# --- the liturgy: a 'canon' slot; the year's ending is said when the day has none ---
dp = os.path.join(D, 'deacon.json'); d = json.load(open(dp)); rows = d['sections'][5]['rows']
if not any(r.get('slot') == 'canon' for r in rows):
    i = next(j for j, r in enumerate(rows) if r.get('kind') == 'slot' and r.get('slot') == 'concl')
    assert rows[i - 1]['en'].startswith('Amen. Alleluia.') and rows[i - 2].get('kind') == 'role'
    for j in (i - 1, i, i + 1, i + 2, i + 3):
        assert not rows[j].get('w'); rows[j]['w'] = 'canonStd'
    rows.insert(i - 1, {'kind': 'slot', 'slot': 'canon'})
    lp = os.path.join(D, 'library.json'); L = json.load(open(lp)); top = 'dc-liturgy-of-st-basil'; at = i - 1
    for k, v in L['docs'].items():
        if v.get('file') != 'deacon.json' or not (k == top or v.get('parent') == top): continue
        s0 = v.get('start', 0)
        for h in v.get('heads', []):
            if h[0] + s0 >= at and not ('start' in v and s0 >= at): h[0] += 1
        if 'start' in v and v['start'] >= at: v['start'] += 1
        if v.get('end') is not None and v['end'] >= at: v['end'] += 1
    json.dump(L, open(lp, 'w'), ensure_ascii=False, indent=2)
    json.dump(d, open(dp, 'w'), ensure_ascii=False, separators=(',', ':'))

rp = os.path.join(D, 'rite.json'); r = json.load(open(rp)); S = r['seasons']
S['lentwk']['slots']['canon'] = [
 V('Having received the Body and the Blood : of the only-begotten God : let us give thanks.',
   'Ⲥⲱⲙⲁⲧⲟⲥ ⲕⲉ Ⲉ̀ⲙⲁⲧⲟⲥ ⲙⲟⲛⲟⲅⲉⲛⲏⲥ Ⲑⲉⲟⲩ: ⲙⲉⲧ ⲁ̀ⲗⲁⲃⲟⲛⲧⲉⲥ ⲁⲩⲧⲱ: ⲉⲩⲭⲁⲣⲓⲥⲧⲏⲥⲱⲙⲉⲛ.',
   'Somatos ke Ematos monogenees Theou: met alavontes avto: evkharisteesomen.',
   'جسد ودم الإله الوحيد، اللذان تناولنا منهما، فلنشكره.',
   "Gasad wa dam el-elah el-waheed, allazan tanawalna menhoma, falnashkoroh."),
 V('Glory to the Father and to the Son and to the Holy Spirit.',
   'Ⲇⲟⲝⲁ Ⲡⲁⲧⲣⲓ ⲕⲉ Ⲩ̀ⲓⲱ ⲕⲉ Ⲁ̀ⲅⲓⲟ Ⲡ̀ⲛⲉⲩⲙⲁⲧⲓ.', 'Thoksa Patri ke I-io ke Agio Epnevmati.',
   'المجد للآب الإبن والروح القدس.', 'El-magd lel-ab wel-ebn wer-rooh el-qodos.'),
 V('Having received the Body and the Blood : of the only-begotten God : let us give thanks.',
   'Ⲥⲱⲙⲁⲧⲟⲥ ⲕⲉ Ⲉ̀ⲙⲁⲧⲟⲥ ⲙⲟⲛⲟⲅⲉⲛⲏⲥ Ⲑⲉⲟ̀ⲩ: ⲙⲉⲧ ⲁ̀ⲗⲁⲃⲟⲛⲧⲉⲥ ⲁⲩⲧⲱ: ⲉⲩⲭⲁⲣⲓⲥⲧⲏⲥⲱⲙⲉⲛ.',
   'Somatos ke Ematos monogenees The-ou: met alavontes avto: evkharisteesomen.',
   'جسد ودم ...', 'Gasad wa dam...'),
 V('Now and ever and unto the ages of ages. Amen.',
   'Ⲕⲉ ⲛⲩⲛ ⲕⲉ ⲁ̀ⲓ̀ ⲕⲉ ⲓⲥ ⲧⲟⲩⲥ ⲉ̀ⲱ̀ⲛⲁⲥ ⲧⲟⲛ ⲉ̀ⲱ̀ⲛⲱⲛ. Ⲁ̀ⲙⲏⲛ.', 'Ke nin ke a-i ke is tous e-onas ton e-onon. Ameen.',
   'الآن وكل أوان وإلي دهر الدهور. آمين.', 'El-an wa koll awan wa ela dahr ed-dohoor. Ameen.'),
 V('This is the Body and the Blood of the only-begotten God, of which we have partaken. Let us give thanks to Him, and let us praise with the angels, the ranks on high and the choirs of the righteous, crying out and saying:',
   'Ⲫⲁⲓ ⲡⲉ Ⲡⲓⲥⲱⲙⲁ ⲛⲉⲙ Ⲡⲓⲥ̀ⲛⲟϥ ⲛ̀ⲧⲉ ⲡⲓⲙⲟⲛⲟⲅⲉⲛⲏⲥ ⲛ̀Ⲛⲟⲩϯ: ⲛⲁⲓ ⲉ̀ⲧⲁⲛϭⲓ ⲉ̀ⲃⲟⲗ ⲛ̀ϧⲏⲧⲟⲩ. Ⲙⲁⲣⲉⲛ-ϣⲉⲡϩ̀ⲙⲟⲧ ⲛ̀ⲧⲟⲧϥ: ⲙⲁⲣⲉⲛϩⲱⲥ ⲛⲉⲙ ⲛⲓⲁⲅⲅⲉⲗⲟⲥ ⲛⲉⲙ ⲛⲓⲧⲁⲅⲙⲁ ⲛ̀ⲧⲉ ⲡ̀ϭⲓⲥⲓ ⲛⲉⲙ ⲡ̀ⲭⲟⲣⲟⲥ ⲛ̀ⲧⲉ ⲛⲓⲑ̀ⲙⲏⲓ ⲉⲛⲱϣ ⲉ̀ⲃⲟⲗ ⲉⲛϫⲱ ⲙ̀ⲙⲟⲥ:',
   'Fai pe Pisoma nem Pi-esnof ente pimonogenees ennoti: nai etanchi evol enkheetou. Maren-shepehmot entotf: marenhos nem niangelos nem nitaghma ente epchisi nem epkhoros ente ni-ethmee enosh evol engo emmos:',
   'هذا هو جسد ودم الإله الوحيد اللذان تناولنا منهما. فلنشكره، ولنسبح مع الملائكه وطغمات العلا وصفوف الأبرار صارخين قائلين،',
   "Haza howa gasad wa dam el-elah el-waheed allazan tanawalna menhoma. Falnashkoroh, wa lenosabbeh ma'a el-mala'eka wa tagamat el-'ola wa sofoof el-abrar sarekheen qa'eleen,"),
 V('“O You Who fasted for us forty days and forty nights, accept our fasting and forgive us our iniquities, through the supplications and intercessions of our Lady, the Lady of us all, Mary. Save us and have mercy on us.”',
   'Ϫⲉ ⲫⲏⲉ̀ⲧⲁϥⲉⲣⲛⲏⲥⲧⲉⲩⲓⲛ ⲉ̀ϩ̀ⲣⲏⲓ ⲉ̀ϫⲟⲛ ⲛ̀ϩ̀ⲙⲉ ⲛ̀ⲉ̀ϩⲟⲟⲩ ⲛⲉⲙ ϩ̀ⲙⲉ ⲛ̀ⲉ̀ϫⲱⲣϩ: ϣⲟⲡ ⲉ̀ⲣⲟⲕ ⲛ̀ⲧⲉⲛⲛⲏⲥⲧⲓⲁ ⲭⲱ ⲛⲁⲛ ⲉ̀ⲃⲟⲗ ⲛ̀ⲛⲉⲛⲁ̀ⲛⲟⲙⲓⲁ: ϩⲓⲧⲉⲛ ⲛⲓⲧⲱⲃϩ ⲛⲉⲙ ⲛⲓⲡ̀ⲣⲉⲥⲃⲓⲁ ⲛ̀ⲧⲉ ⲧⲉⲛϭⲟⲓⲥ ⲛ̀ⲛⲏⲃ Ⲙⲁⲣⲓⲁ. Ⲥⲱϯ ⲙ̀ⲙⲟⲛ ⲟⲩⲟϩ ⲛⲁⲓ ⲛⲁⲛ.',
   'Je fee-etaferneestevin e-ehree egon enehme enehoou nem ehme enegorh: shop erok entenneestia ko nan evol ennenanomia: hiten nitovh nem ni-epresvia ente tenshois enneeb Maria. Soti emmon o-woh nai nan.',
   '"يا مَنْ صام عنا أربعين يوماً وأربعين ليلة، إقبل إليك صومنا وإغفر لنا أثامنا، بطلبات وشفاعات سيدتنا القديسة مريم. خلصنا وإرحمنا."',
   '"Ya man sam anna arba\'een yawman wa arba\'een layla, eqbal elayk sawmana waghfer lana asamana, betalabat wa shafa\'at sayyedatena el-qeddeesa maryam. Khallesna warhamna."'),
 V('Lord have mercy. Lord have mercy. Lord, bless. Amen. Bless me, bless me. Here is the metanoia. Forgive me. Say the blessing.',
   'Ⲕⲩⲣⲓⲉ ⲉ̀ⲗⲉⲏ̀ⲥⲟⲛ: Ⲕⲩⲣⲓⲉ ⲉ̀ⲗⲉⲏ̀ⲥⲟⲛ: Ⲕⲩⲣⲓⲉ ⲉⲩⲗⲟⲅⲏⲥⲟⲛ ⲁ̀ⲙⲏⲛ. Ⲥ̀ⲙⲟⲩ ⲉ̀ⲣⲟⲓ: ⲥ̀ⲙⲟⲩ ⲉ̀ⲣⲟⲓ: ⲓⲥ ϯⲙⲉⲧⲁⲛⲟⲓⲁ: ⲭⲱ ⲛⲏⲓ ⲉ̀ⲃⲟⲗ: ϫⲱ ⲙ̀ⲡⲓⲥ̀ⲙⲟⲩ.',
   'Kirie ele-eeson: Kirie ele-eeson: Kirie evlogeeson ameen. Esmou eroi: esmou eroi: is timetanoia: ko nee evol: go empi-esmou.',
   'يا رب إرحم، يا رب إرحم، يا رب بارك آمين. باركوا عليَّ، باركوا عليَّ، ها مطانية، إغفروا لي، قُل البركة.',
   "Ya rabb erham, ya rabb erham, ya rabb barek ameen. Barako alayya, barako alayya, ha metanya, eghfero ly, qol el-baraka."),
]
for x in S['lentwk']['slots'].get('concl', []): x['w'] = 'canonStd'   # its line is inside the canon

dox = [
 ('Come and see our Saviour : the good Lover of mankind : He did the work of fasting : with His great humility.', 'Ⲁ̀ⲙⲱⲓⲛⲓ ⲁ̀ⲛⲁⲩ ⲉ̀ⲡⲉⲛⲤⲱⲧⲏⲣ: ⲡⲓⲘⲁⲓⲣⲱⲙⲓ ⲛ̀ⲁ̀ⲅⲁⲑⲟⲥ: ⲁϥⲓ̀ⲣⲓ ⲙ̀ⲡ̀ϩⲱⲃ ⲛ̀ϯⲛⲏⲥⲧⲓⲁ: ⲛⲉⲙ ⲡⲉϥⲛⲓϣϯ ⲛ̀ⲑⲉⲃⲓⲟ.', 'Amoini anav epensoteer: pimairomi enaghathos: afiri emephob entineestia: nem pefnishti enthevio.', 'تعالوا أنظروا مخلصنا، محب البشر الصالح، صنع فعل الصوم، بتواضعه العظيم.', "Ta'alaw onzoro mokhallesena, moheb el-bashar es-saleh, sana' fe'l es-sawm, betawado'eh el-'azeem."),
 ('On the high mountains : in bodily solitude : He taught us the way : that we might walk as He did.', 'Ⲥⲁⲡ̀ϣⲱⲓ ⲛ̀ⲛⲓⲧⲱⲟ̀ⲩ ⲉⲧϭⲟⲥⲓ: ϧⲉⲛ ⲟ̀ⲩⲱ̀ⲣϥ ⲛ̀ⲥⲁⲣⲕⲓⲕⲟⲛ: ⲁϥⲧⲁⲙⲟⲛ ⲉ̀ⲡⲓⲙⲁ ⲙ̀ⲙⲟϣⲓ: ϩⲓⲛⲁ ⲛ̀ⲧⲉⲛⲙⲟϣⲓ ⲙ̀ⲡⲉϥⲣⲏϯ.', 'Sa-epshoi ennito-ou etchosi: khen o-orf ensarkikon: aftamon epima emmoshi: hina entenmoshi empefreeti.', 'فوق الجبال العالية، بإنفراد جسدي، وعلمنا المسلك، لكي نسلك مثله.', "Fawq el-gebal el-'alya, beenferad gasady, wa 'allamana el-maslak, lekay naslok methlah."),
 ('He brought to nothing the power of the enemy : his wiles and his arguments : and the tempter : was put to shame before Him.', 'Ⲁϥⲕⲱⲣϥ ⲛ̀ⲧ̀ϫⲟⲙ ⲛ̀ⲧⲉ ⲡⲓϫⲁϫⲓ: ⲛⲉⲙ ⲛⲉϥⲕⲟⲧⲥ ⲛⲉⲙ ⲛⲉϥⲕⲉⲗⲱⲓϫⲓ: ⲟⲩⲟϩ ⲡⲓⲣⲉϥⲉⲣⲡⲓⲣⲁⲍⲓⲛ: ⲁϥϭⲓϣⲓⲡⲓ ⲙ̀ⲡⲉϥⲙ̀ⲑⲟ.', 'Afkorf enetgom ente pigaji: nem nefkots nem nefkeloiji: o-woh pireferpirazin: afchishipi empefemtho.', 'أبطل قوه العدو، وحيله وحججه، وأفتضح المجرب، أمامه.', "Abtal qowwat el-'adow, wa heyaloh wa hogagoh, waftadah el-mogarreb, amamah."),
 ('His own disciples : and the holy apostles : bore witness to His victory : over the arguments of the enemy.', 'Ⲛⲏⲉ̀ⲧⲉ ⲛⲟⲩϥ ⲙ̀ⲙⲁⲑⲏⲧⲏⲥ: ⲟⲩⲟϩ ⲛ̀ⲁ̀ⲡⲟⲥⲧⲟⲗⲟⲥ ⲉ̅ⲑ̅ⲩ̅: ⲉⲩⲉ̀ⲣⲙⲉⲑⲣⲉ ⲉ̀ⲡⲉϥϭⲣⲟ: ⲉ̀ϫⲉⲛ ⲛⲓⲗⲱⲓϫⲓ ⲛ̀ⲧⲉ ⲡⲓϫⲁϫⲓ.', 'Nee-ete nouf emmatheetees: o-woh enapostolos ethowab: evermethre epefchro: ejen niloiji ente pigaji.', 'والتلاميذ خواصه، والرسل الآطهار، شهدوا بغلبته، علي حجج العدو.', "Wet-talameez khawasso, wer-rosol el-at-har, shahado beghalabateh, ala hogag el-'adow."),
 ('A great and abundant gain : comes from fasting : it wipes away sins : and covers those who were defiled.', 'Ⲟ̀ⲩⲛⲓϣϯ ⲛ̀ϩⲏⲟⲩ ⲉ̀ⲛⲁϣⲱϥ: ϥ̀ϣⲟⲡ ⲉ̀ⲃⲟⲗϧⲉⲛ ϯⲛⲏⲥⲧⲓⲁ: ϥ̀ⲛⲁϥⲱϯ ⲛ̀ⲛⲓⲛⲟⲃⲓ: ϥ̀ⲉ̀ⲣⲥ̀ⲕⲉⲡⲁⲍⲓⲛ ⲛ̀ⲛⲏⲉ̀ⲧϭⲁϧⲉⲙ.', 'Ounishti enheeou enashof: efshop evolkhen tineestia: efnafoti enninovi: efereskepazin ennee-etchakhem.', 'ربح عظيم كثير، كائن في الصوم، يمحو الخطايا، ويستر للذين تدنسوا.', "Rebh 'azeem katheer, ka'en fee es-sawm, yamho el-khataya, wa yastor lellazeen tadannaso."),
 ('Leave behind carelessness : and take up diligence : seek brotherly love : and run after love.', 'Ⲭⲱ ⲙ̀ϯⲙⲉⲧⲁⲙⲉⲗⲏⲥ: ⲟⲩⲟϩ ϭⲓ ⲛ̀ϯⲙⲉⲧⲓⲏⲥ: ⲕⲱϯ ⲛ̀ⲥⲁ ϯⲙⲉⲧⲙⲁⲓⲥⲟⲛ: ⲟⲩⲟϩ ϭⲟϫⲓ ⲛ̀ⲥⲁ ϯⲁ̀ⲅⲁⲡⲏ.', 'Ko emtimetamelees: o-woh chi entimetiees: koti ensa timetmaison: o-woh choji ensa ti-aghapee.', 'اتركوا الكسل، وتنشطوا، اطلبوا المحبة الأخوية، وإسعوا نحو المودة.', "Otroko el-kasal, wa tanashshato, otlobo el-mahabba el-akhaweyya, was'aw nahw el-mawadda."),
 ('The fullness of humility : the righteousness of godliness : and the forgiveness of iniquities : come through fasting.', 'Ⲡ̀ϫⲱⲕ ⲙ̀ⲡⲓⲑⲉⲃⲓⲟ ⲉ̀ⲃⲟⲗ: ⲟⲩⲟϩ ϯⲙⲉⲑⲙⲏⲓ ⲛ̀ϯⲙⲉⲧⲉⲩⲥⲉⲃⲏⲥ: ⲡ̀ⲭⲱ ⲉ̀ⲃⲟⲗ ⲛ̀ⲛⲓⲁ̀ⲛⲟⲙⲓⲁ: ⲉ̀ⲃⲟⲗ ϩⲓⲧⲟⲧⲥ ⲛ̀ϯⲛⲏⲥⲧⲓⲁ.', 'Epgok empithevio evol: o-woh timethmee entimetevsevees: epko evol enni-anomia: evol hitots entineestia.', 'كمال التواضع، وبر التقوي، وغفران الآثام، من قِبَل الصوم.', "Kamal et-tawado', wa berr et-taqwa, wa ghofran el-asam, men qebal es-sawm."),
 ('Those who hold fast : to fasting and prayer : have swords and weapons : held firm in their hands.', 'Ⲛⲏⲉ̀ⲑⲛⲁⲁ̀ⲙⲟⲛⲓ ⲛ̀ⲧⲟⲧⲥ: ⲛ̀ϯⲛⲏⲥⲧⲓⲁ ⲛⲉⲙ ⲡⲓϣ̀ⲗⲏⲗ: ⲉ̀ⲣⲉ ϩⲁⲛⲥⲏϥⲓ ⲛⲉⲙ ϩⲁⲛϩⲟⲡⲗⲟⲛ: ⲉⲩⲙⲏⲛ ⲉ̀ⲃⲟⲗ ϧⲉⲛ ⲛⲟⲩϫⲓϫ.', 'Nee-ethna-amoni entots: entineestia nem pi-eshleel: ere hanseefi nem hanhoplon: evmeen evol khen noujig.', 'المتمسكون، بالصوم والصلاة دائماً، بأيديهم سيوف، وأسلحة.', "El-motamassekoon, bes-sawm wes-salah da'eman, be'aydeehem soyoof, wa asleha."),
 ('The King of peace : our Lord Jesus Christ : calls blessed the fast : and all who have kept it.', 'Ⲡ̀Ⲟⲩⲣⲟ ⲛ̀ⲧⲉ ϯϩⲓⲣⲏⲛⲏ: ⲡⲉⲛⲟ̅ⲥ̅ Ⲓⲏ̅ⲥ̅ Ⲡⲭ̅ⲥ̅: ⲉⲣⲙⲁⲕⲁⲣⲓⲍⲓⲛ ⲛ̀ϯⲛⲏⲥⲧⲓⲁ: ⲛⲉⲙ ⲟ̀ⲩⲟ̀ⲛ ⲛⲓⲃⲉⲛ ⲉ̀ⲧⲁⲩⲓ̀ⲣⲓ ⲙ̀ⲙⲟⲥ.', 'Epouro ente tihireenee: penshois Ieesous Pi-ekhristos: ermakarizin entineestia: nem o-on niven etaviri emmos.', 'ربنا يسوع المسيح، ملك السلام، يغبط الصوم، وكل من مارسه.', "Rabbena yasoo' el-maseeh, malek es-salam, yoghbet es-sawm, wa koll man marasah."),
 ('The race of the wicked ones : flee and perish : through prayer : and fasting and supplications.', 'Ⲡ̀ⲅⲉⲛⲟⲥ ⲛ̀ⲛⲓⲡⲟⲛⲏⲣⲟⲥ: ϣⲁⲩⲫⲱⲧ ϣⲁⲩⲧⲁⲕⲟ: ⲉ̀ⲃⲟⲗϩⲓⲧⲉⲛ ϯⲡ̀ⲣⲟⲥⲉ̀ⲩⲭⲏ: ⲛⲉⲙ ϯⲛⲏⲥⲧⲓⲁ ⲛⲉⲙ ⲛⲓⲧⲱⲃϩ.', 'Epgenos enniponeeros: shavfot shavtako: evolhiten ti-eprosevshee: nem tineestia nem nitovh.', 'جنس الأشرار، يهربون ويهلكون، بواسطة الصلاة، والطلبات مع الصوم.', "Gens el-ashrar, yahrobon wa yahlekon, bewasetat es-salah, wet-talabat ma'a es-sawm."),
 ('The martyrs of Christ : overcame the tortures : through fasting : and bearing them with patience.', 'Ⲛⲓⲙⲁⲣⲧⲩⲣⲟⲥ ⲛ̀ⲧⲉ Ⲡⲭ̅ⲥ̅: ⲁⲩϭⲣⲟ ⲛ̀ⲛⲓⲃⲁⲥⲁⲛⲟⲥ: ⲉ̀ⲃⲟⲗ ϩⲓⲧⲟⲧⲥ ⲛ̀ϯⲛⲏⲥⲧⲓⲁ ⲛⲉⲙ ⲡ̀ϥⲁⲓ ⲛ̀ⲧⲉⲥϩⲩⲡⲟⲙⲟⲛⲏ.', 'Nimartiros ente Pi-ekhristos: avchro ennivasanos: evol hitots entineestia nem epfai enteshipomonee.', 'شهداء المسيح، تغلبوا علي العذاب، بواسطة الصوم، وإحتمال صبره.', "Shohadaa el-maseeh, taghallabo ala el-'azab, bewasetat es-sawm, wehtemal sabroh."),
 ('The wise virgins : clothed with purity : had their lamps full of oil : through prayer and fasting.', 'Ⲛⲓⲥⲁⲃⲉⲩ ⲙ̀ⲡⲁⲣⲑⲉⲛⲟⲥ: ⲛⲏⲉ̀ⲧϫⲟⲗϩ ⲙ̀ⲡⲓⲧⲟⲩⲃⲟ: ⲛⲟⲩⲗⲁⲙⲡⲁⲥ ⲛⲁⲩⲙⲉϩ ⲛ̀ⲛⲉϩ: ⲉⲑⲃⲉ ⲡⲓϣ̀ⲗⲏⲗ ⲛⲉⲙ ϯⲛⲏⲥⲧⲓⲁ.', 'Nisavev emparthenos: nee-etgolh empitouvo: noulampas navmeh enneh: ethve pi-eshleel nem tineestia.', 'العذاري الحكيمات، المتسربلات بالطهارة، كانت مصابيحهن مملوءة زيتاً، بالصلاة والصوم.', "El-'azara el-hakeemat, el-motasarbelat bet-tahara, kanat masabeehohonna mamloo'a zaytan, bes-salah wes-sawm."),
 ('Those who pleased the Lord God : by their good works : loved the beauty of fasting : and the beauty of its patience.', 'Ⲛⲏⲉ̀ⲧⲁⲩⲣⲁⲛⲁϥ ⲙ̀Ⲡ̀ⲟ̅ⲥ̅ Ⲫ̀ϯ: ϧⲉⲛ ⲛⲟⲩϩ̀ⲃⲏⲟ̀ⲩⲓ̀ ⲉⲑⲛⲁⲛⲉⲩ: ⲁⲩⲙⲉⲛⲣⲉ ⲡ̀ⲥⲁⲓ ⲛ̀ϯⲛⲏⲥⲧⲓⲁ: ⲛⲉⲙ ⲡ̀ⲥⲁⲓ ⲛ̀ⲧⲉⲥϩⲩⲡⲟⲙⲟⲛⲏ.', 'Nee-etavranaf emepshois Efnoti: khen nou-ehvee-oui ethnanev: avmenre epsai entineestia: nem epsai enteshipomonee.', 'الذين أرضوا الرب الإله، بأعمالهم الصالحة، أحبوا بهاء الصوم، وإحتمال صبره.', "Allazeen ardaw er-rabb el-elah, bea'malehem es-saleha, ahabbo bahaa es-sawm, wehtemal sabroh."),
 ('David cried out : in the holy Psalter : “I will humble my soul : before You with fasting.”', 'Ⲁϥⲱ̀ϣ ⲉ̀ⲃⲟⲗ ⲛ̀ϫⲉ Ⲇⲁⲩⲓⲇ: ϧⲉⲛ ⲡⲓⲯ̀ⲁⲗⲧⲏⲣⲓⲟⲛ ⲉ̅ⲑ̅ⲩ̅: ϫⲉ ϯⲛⲁⲕⲟⲗϫ ⲛ̀ⲧⲁⲯ̀ⲩⲭⲏ: ⲙ̀ⲡⲉⲕⲙ̀ⲑⲟ ϧⲉⲛ ⲟ̀ⲩⲛⲏⲥⲧⲓⲁ.', 'Afosh evol enje David: khen pi-epsalteerion ethowab: je tinakolg enta-epsishee: empekemtho khen ouneestia.', 'صرخ داود في سفر، المزامير المقدس قائلاً، "إني أحنيت نفسي، أمامك بالصوم."', 'Sarakh dawood fee sefr, el-mazameer el-moqaddas qa\'elan, "enny ahnayt nafsy, amamak bes-sawm."'),
 ('Paul the apostle : the sweet-scented tongue, says : “In fasting and in watching : by day and by night.”', 'Ⲡⲁⲩⲗⲟⲥ ⲡⲓⲁ̀ⲡⲟⲥⲧⲟⲗⲟⲥ: ⲟⲩⲟϩ ⲫ̀ⲗⲁⲥ ⲙ̀ⲡⲓⲥ̀ⲑⲟⲓⲛⲟⲩϥⲓ: ϫⲉ ϧⲉⲛ ⲟ̀ⲩⲛⲏⲥⲧⲓⲁ ⲛⲉⲙ ⲟ̀ⲩϣ̀ⲣⲱⲓⲥ: ϧⲉⲛ ϩⲁⲛⲉ̀ϩⲟⲟ̀ⲩ ⲛⲉⲙ ϩⲁⲛⲉ̀ϫⲱⲣϩ.', 'Pavlos pi-apostolos: o-woh eflas empi-estoinoufi: je khen ouneestia nem ou-eshrois: khen haneho-ou nem hanegorh.', 'وبولس الرسول، لسان العطر يقول، "إني بصوم وسهر، في الأيام والليالي."', 'Wa boolos er-rasool, lesan el-\'etr yaqool, "enny besawm wa sahar, fee el-ayyam wel-layaly."'),
 ('“Our Father Who art in heaven : hallowed be Your name : Your kingdom come : for Yours is the glory forever. Amen.”', 'Ϫⲉ ⲡⲉⲛⲒⲱⲧ ⲉⲧϧⲉⲛ ⲛⲓⲫⲏⲟ̀ⲩⲓ̀: ⲙⲁⲣⲉϥⲧⲟⲩⲃⲟ ⲛ̀ϫⲉ ⲡⲉⲕⲣⲁⲛ: ⲙⲁⲣⲉⲥⲓ̀ ⲛ̀ϫⲉ ⲧⲉⲕⲙⲉⲧⲟ̀ⲩⲣⲟ: ϫⲉ ⲫⲱⲕ ⲡⲉ ⲡⲓⲱ̀ⲟ̀ⲩ ϣⲁ ⲛⲓⲉ̀ⲛⲉϩ ⲁ̀ⲙⲏⲛ.', 'Je peniot etkhen nifee-oui: mareftouvo enje pekran: maresi enje tekmetouro: je fok pe pi-o-ou sha ni-eneh ameen.', '"أبانا الذى فى السموات، ليتقدس إسمك، ليأت ملكوتك، لأن لك المجد إلى الأبد آمين."', '"Abana allazi fee es-samawat, leyataqaddas esmak, leya\'ty malakootak, le\'anna laka el-magd ela el-abad ameen."'),
]
H = {'kind': 'heading', 'cls': 'sub', 'en': 'A Third Doxology of the Great Fast', 'ar': 'ذكصولوجية ثالثة للصوم الكبير', 'ar_lat': 'Zooksooloogeyya talta les-som el-kebeer'}
for k in ('lentwk', 'lentss'):
    dx = S[k]['slots']['doxo']
    if not any(x.get('en') == H['en'] for x in dx):
        dx += [dict(H)] + [V(*t) for t in dox]
json.dump(r, open(rp, 'w'), ensure_ascii=False, indent=2); open(rp, 'a').write('\n')

ap = os.path.join(D, 'aspasmos.json'); a = json.load(open(ap)); lent = a['seasons']['lent']
if not any((x.get('cop') or '').startswith('ⲠⲉⲛⲤⲱⲧⲏⲣ ⲛ̀ⲁ̀ⲅⲁⲑⲟⲥ') for x in lent):
    k = next(i for i, x in enumerate(lent) if (x.get('cop') or '').startswith('Ⲁ̀ⲅⲓⲟⲥ') or (x.get('en') or '').startswith('Holy, Holy'))
    lent[k:k] = [{'kind': 'heading', 'en': 'Or the second one — Great Lent', 'ar': 'أو الثاني — الصوم الكبير'},
     V('Our good Saviour fasted for us : forty days and forty nights : until He saved us from the devil.', 'ⲠⲉⲛⲤⲱⲧⲏⲣ ⲛ̀ⲁ̀ⲅⲁⲑⲟⲥ ⲁϥⲉ̀ⲣⲛⲏⲥⲧⲉⲩⲓⲛ ⲉ̀ϩ̀ⲣⲏⲓ ⲉ̀ϫⲱⲛ: ⲛ̀ϩ̀ⲙⲉ ⲛ̀ⲉ̀ϩⲟⲟ̀ⲩ ⲛⲉⲙ ϩ̀ⲙⲉ ⲛ̀ⲉ̀ϫⲱⲣϩ: ϣⲁ ⲛ̀ⲧⲉϥⲥⲟⲧⲧⲉⲛ ⲉ̀ⲃⲟⲗϩⲁ ⲡⲓⲆⲓⲁⲃⲟⲗⲟⲥ.', 'Pensoteer enaghathos aferneestevin e-ehree egon: enehme eneho-ou nem ehme enegorh: sha entefsotten evolha pithiavolos.', 'مخلصنا الصالح، صام عنا، أربعين يوماً وأربعين ليلة، حتي خلصنا من إبليس.', "Mokhallesena es-saleh, sam anna, arba'een yawman wa arba'een layla, hatta khallasana men eblees."),
     V('Let us pray and fast : in purity and righteousness : and He will give us a good reward in the kingdom of heaven.', 'Ⲙⲁⲣⲉⲛ ϣ̀ⲗⲏⲗ ⲛ̀ⲧⲉⲛⲉ̀ⲣⲛⲓⲥⲧⲉⲩⲓⲛ: ϧⲉⲛ ⲟ̀ⲩⲧⲟⲩⲃⲟ ⲛⲉⲙ ⲟ̀ⲩⲙⲉⲑⲙⲏⲓ: ⲟⲩⲟϩ ⲛ̀ⲧⲉϥϯ ⲛⲁⲛ ⲛ̀ⲟ̀ⲩⲃⲉⲭⲉ ⲛ̀ⲁ̀ⲛⲉϥ ϧⲉⲛ ⲑ̀ⲙⲉⲧⲟ̀ⲩⲣⲟ ⲛ̀ⲛⲓⲫⲏⲟ̀ⲩⲓ̀.', 'Maren eshleel entenernistevin: khen outouvo nem oumethmee: o-woh entefti nan enouveke enanef khen ethmetouro ennifee-oui.', 'فلنصلي ونصوم، بطهارة وبر، فيعطينا أجراً صالحاً، في ملكوت السماوات.', "Falnosally wa nasoom, betahara wa berr, faya'teena agran salehan, fee malakoot es-samawat."),
     V('Alleluia, alleluia, alleluia : Christ fasted for us : forty days and forty nights. Have mercy on us according to Your great mercy.', 'Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ ⲁ̅ⲗ̅ ⲁ̅ⲗ̅: Ⲡⲭ̅ⲥ̅ ⲁϥⲉ̀ⲣⲛⲏⲥⲧⲉⲩⲓⲛ ⲉ̀ϩ̀ⲣⲏⲓ ⲉ̀ϫⲱⲛ: ⲛ̀ϩ̀ⲙⲉ ⲛ̀ⲉ̀ϩⲟⲟ̀ⲩ ⲛⲉⲙ ϩ̀ⲙⲉ ⲛ̀ⲉ̀ϫⲱⲣϩ. Ⲛⲁⲓ ⲛⲁⲛ ⲕⲁⲧⲁ ⲡⲉⲕⲛⲓϣϯ ⲛ̀ⲛⲁⲓ.', 'Alleelouia alleelouia alleelouia: Pi-ekhristos aferneestevin e-ehree egon: enehme eneho-ou nem ehme enegorh. Nai nan kata peknishti ennai.', 'هلليلويا هلليلويا هلليلويا، المسيح صام عنا، أربعين يوماً وأربعين ليلة. ارحمنا كعظيم رحمتك.', "Hallelooya hallelooya hallelooya, el-maseeh sam anna, arba'een yawman wa arba'een layla. Erhamna ka'azeem rahmatak.")]
    json.dump(a, open(ap, 'w'), ensure_ascii=False, indent=0)
print('ok')
