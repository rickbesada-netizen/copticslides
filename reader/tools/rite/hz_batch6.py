# Batch 6 of the Tasbeha / Hazzat cross-check: Lazarus Saturday (a new 'lazarus' season).
# Coptic, English letters and Arabic as printed on tasbeha.org (1680-1686); English and Franco-Arabic are our own.
import json, os
D = os.path.join(os.path.dirname(__file__), '..', '..', 'data')
def V(en, cop, lat, ar, ar_lat): return {'en': en, 'cop': cop, 'cop_lat': lat, 'ar': ar, 'ar_lat': ar_lat}
hail = V('Hail to Lazarus, whom He raised : after four days : raise my heart, O my Lord Jesus : which the evil one has slain.',
 'Ⲭⲉⲣⲉ Ⲗⲁⲍⲁⲣⲟⲥ ⲫⲏⲉ̀ⲧⲁϥⲧⲟⲩⲛⲟⲥϥ: ⲙⲉⲛⲉⲛⲥⲁ ϥ̀ⲧⲟⲟⲩ ⲛ̀ⲉ̀ϩⲟⲟⲩ: ⲙⲁⲧⲟⲩⲛⲟⲥ ⲡⲁϩⲏⲧ Ⲡⲁϭⲟⲓⲥ Ⲓⲏⲥⲟⲩⲥ: ⲫⲏⲉ̀ⲧⲁϥϧⲟⲑⲃⲉϥ ⲛ̀ϫⲉ ⲡⲓⲡⲉⲧϩⲱⲟⲩ.',
 'Shere Lazaros fee-etaftounosf: menensa eftoou enehoou: matounos paheet Pashois Ieesous: fee-etafkhothvef enje pipethoou.',
 'السلام للعازر الذي أقامه، بعد أربعة أيام، أقم قلبي يا ربي يسوع، الذي قتله الشرير.',
 "Es-salam lel'azar allazi aqamah, ba'd arba'at ayyam, aqem qalby ya rabby yasoo', allazi qatalaho esh-shereer.")
tovh = V('Pray to the Lord on our behalf : O shepherd of Christ : Lazarus the bishop : that He may forgive us our sins.',
 'Ⲧⲱⲃϩ ⲙ̀Ⲡ̀ϭⲟⲓⲥ ⲉ̀ϩ̀ⲣⲏⲓ ⲉ̀ϫⲱⲛ: ⲱ̀ ⲡⲓⲙⲁⲛⲉ̀ⲥⲱⲟⲩ ⲛ̀ⲧⲉ Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ: Ⲗⲁⲍⲁⲣⲟⲥ ⲡⲓⲉ̀ⲡⲓⲥⲕⲟⲡⲟⲥ: ⲛ̀ⲧⲉϥⲭⲁ ⲛⲉⲛⲛⲟⲃⲓ ⲛⲁⲛ ⲉ̀ⲃⲟⲗ.',
 'Tovh emepshois e-ehree egon: o pimanesoou ente Pi-ekhristos: Lazaros pi-episkopos: entefka nennovi nan evol.',
 'أطلب من الرب عنا، أيها الراعي الذي للمسيح، لعازر الأسقف، ليغفر لنا خطايانا.',
 "Otlob men er-rabb anna, ayyoha er-ra'y allazi lel-maseeh, la'azar el-osqof, leyaghfer lana khatayana.")
zeosh = V('Many are the wonders : that He has done : I believe in His might : for He is the King of glory.',
 'Ⲍⲉⲱϣ ⲛ̀ⲧⲉ ϩⲁⲛϣ̀ⲫⲏⲣⲓ: ⲛⲏⲉ̀ⲧⲁⲩⲓ̀ⲣⲓ ⲙ̀ⲙⲱⲟⲩ: ϯⲛⲁϩϯ ⲉ̀ⲧⲁϥⲙⲉⲧϫⲱⲣⲓ: ϫⲉ ⲛ̀ⲑⲟϥ ⲡⲉ Ⲡ̀ⲟⲩⲣⲟ ⲛ̀ⲧⲉ ⲡ̀ⲱ̀ⲟⲩ.',
 'Zeosh ente haneshfeeri: nee-etaviri emmoou: tinahti etafmetgori: je enthof pe epouro ente epoou.',
 'كثيرة الأعاجيب، التي صنعها، أؤمن بجبروته، لأنه هو الملك المجد.',
 "Katheera el-a'ageeb, allati sana'aha, o'men begabarooteh, le'annaho howa malek el-magd.")
rp = os.path.join(D, 'rite.json'); r = json.load(open(rp))
r['seasons']['lazarus'] = {'en': 'Lazarus Saturday', 'ar': 'سبت لعازر', 'ar_lat': "Sabt la'azar", 'slots': {
 'acts': [dict(hail)], 'gosp': [dict(hail), dict(tovh)], 'incGosp': [zeosh, dict(tovh)], 'cymb': [dict(hail)],
 'martyrs': [V('Through the prayers : of our holy and righteous father : Abba Lazarus the bishop : O Lord, grant us the forgiveness of our sins.',
   'Ϩⲓⲧⲉⲛ ⲛⲓⲉⲩⲭⲏ: ⲛ̀ⲧⲉ ⲡⲉⲛⲓⲱⲧ ⲉⲑⲟⲩⲁⲃ ⲛ̀ⲇⲓⲕⲉⲟⲥ: ⲁⲃⲃⲁ Ⲗⲁⲍⲁⲣⲟⲥ ⲡⲓⲉ̀ⲡⲓⲥⲕⲟⲡⲟⲥ: Ⲡ̀ϭⲟⲓⲥ ⲁ̀ⲣⲓϩ̀ⲙⲟⲧ ⲛⲁⲛ ⲙ̀ⲡⲓⲭⲱ ⲉ̀ⲃⲟⲗ ⲛ̀ⲧⲉ ⲛⲉⲛⲛⲟⲃⲓ.',
   'Hiten nievshee: ente peniot ethowab enthikeos: abba Lazaros pi-episkopos: Epshois ari-ehmot nan empiko evol ente nennovi.',
   'بصلوات، أبينا القديس البار، أنبا لعازر الأسقف، يا رب أنعم لنا بمغفرة خطايانا.',
   "Besalawat, abeena el-qeddees el-barr, anba la'azar el-osqof, ya rabb an'em lana bemaghferat khatayana.")],
 'doxo': [{'kind': 'heading', 'cls': 'sub', 'en': 'The Doxology of Lazarus Saturday', 'ar': 'ذكصولوجية سبت لعازر', 'ar_lat': "Zooksooloogeyyet sabt la'azar"},
  {'kind': 'rubric', 'en': 'Said before the doxologies of the martyrs.', 'ar': '(تُقال قبل ذكصولوجيات الشهداء)'},
  V('Lazarus the bishop : the beloved of Christ : Whom He raised from the dead : after four days.',
    'Ⲗⲁⲍⲁⲣⲟⲥ ⲡⲓⲉ̀ⲡⲓⲥⲕⲟⲡⲟⲥ: ⲡⲓⲙⲉⲛⲣⲓⲧ ⲛ̀ⲧⲉ Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ: ⲫⲏⲉ̀ⲧⲁϥⲧⲟⲩⲛⲟⲥϥ ϧⲉⲛ ⲛⲏⲉⲑⲙⲱⲟⲩⲧ: ⲙⲉⲛⲉⲛⲥⲁ ⲡⲓϥ̀ⲧⲟⲟⲩ ⲛ̀ⲉ̀ϩⲟⲟⲩ.',
    'Lazaros pi-episkopos: pimenrit ente Pi-ekhristos: fee-etaftounosf khen nee-ethmoout: menensa pi-eftoou enehoou.',
    'لعازر الأسقف، حبيب المسيح، الذي أقامه من الأموات، بعد أربعة أيام.',
    "La'azar el-osqof, habeeb el-maseeh, allazi aqamaho men el-amwat, ba'd arba'at ayyam."),
  V('And he lived forty years : and became a bishop : upon the throne of Cyprus, and shepherded the flock of Christ.',
    'Ⲟⲩⲟϩ ⲁϥⲱⲛϧ ⲛ̀ϩ̀ⲙⲉ ⲛ̀ⲣⲟⲙⲡⲓ: ⲟⲩⲟϩ ⲁϥϣⲱⲡⲓ ⲛ̀ⲟⲩⲉ̀ⲡⲓⲥⲕⲟⲡⲟⲥ: ϩⲓϫⲉⲛ ⲡⲓⲑ̀ⲣⲟⲛⲟⲥ ⲛ̀ⲧⲉ Ⲕⲁϥⲁ̀ⲙⲟⲛⲓ ⲛⲓⲟ̀ϩⲓ ⲛ̀ⲧⲉ Ⲡⲭ̅ⲥ̅.',
    'O-woh afonkh enehme enrompi: o-woh afshopi enowepiskopos: hijen pi-ethronos ente Kafamoni ni-ohi ente Pi-ekhristos.',
    'وعاش أربعين سنة، وصار أسقفاً، علي كرسي قبرص، ورعى قطيع للمسيح.',
    "Wa 'aash arba'een sana, wa saar osqofan, ala korsy qobros, wa ra'a qatee'an lel-maseeh."),
  V('Blessed are you, our holy father : Lazarus the bishop : for you were found worthy of the voice of Jesus : the God of the living and the dead.',
    'Ⲱ̀ⲟⲩⲛⲓⲁⲧⲕ ⲡⲉⲛⲓⲱⲧ ⲉⲑⲟⲩⲁⲃ: Ⲗⲁⲍⲁⲣⲟⲥ ⲡⲓⲉ̀ⲡⲓⲥⲕⲟⲡⲟⲥ: ϫⲉ ⲁⲕⲉⲣⲡ̀ⲉⲙⲡ̀ϣⲁ ⲛ̀ⲧ̀ⲥ̀ⲙⲏ ⲛ̀ⲧⲉ Ⲓⲏⲥⲟⲩⲥ: Ⲫ̀ⲛⲟⲩϯ ⲛ̀ⲛⲏⲉⲧⲟⲛϧ ⲛⲉⲙ ⲛⲓⲣⲉϥⲙⲱⲟⲩⲧ.',
    'Oouniatk peniot ethowab: Lazaros pi-episkopos: je akerepemepsha enetesmee ente Ieesous: Efnoti ennee-etonkh nem nirefmoout.',
    'طوباك يا أبانا القديس، لعازر الأسقف، لأنك إستحققت صوت يسوع، إله الأحياء والأموات.',
    "Toobak ya abana el-qeddees, la'azar el-osqof, le'annak estahaqqayt sawt yasoo', elah el-ahyaa wel-amwat."),
  V('Rejoice, Lazarus the beloved : for you were found worthy of the episcopate : you shepherded the sheep : O great shepherd.',
    'Ⲣⲁϣⲓ Ⲗⲁⲍⲁⲣⲟⲥ ⲡⲓⲙⲉⲛⲣⲓⲧ: ϫⲉ ⲁⲕⲉⲙⲡ̀ϣⲁ ⲛ̀ϯⲙⲉⲧⲉ̀ⲡⲓⲥⲕⲟⲡⲟⲥ: ⲁⲕⲁ̀ⲙⲟⲛⲓ ⲛ̀ⲛⲓⲉ̀ⲥⲱⲟⲩ: ⲱ̀ ⲡⲓⲛⲓϣϯ ⲙ̀ⲙⲁⲛⲉ̀ⲥⲱⲟⲩ.',
    'Rashi Lazaros pimenrit: je akemepsha entimetepiskopos: akamoni enni-esoou: o pinishti emmanesoou.',
    'إفرح يا لعازر الحبيب، لأنك إستحققت الأسقفية، ورعيت الخراف، أيها الراعي العظيم.',
    "Efrah ya la'azar el-habeeb, le'annak estahaqqayt el-osqofeyya, wa ra'ayt el-khiraf, ayyoha er-ra'y el-'azeem."),
  V('We ask you, O our father : to intercede for us : before Christ Who loved you : and raised you from the dead.',
    'Ⲧⲉⲛⲧⲱⲃϩ ⲙ̀ⲙⲟⲕ ⲱ̀ ⲡⲁⲧⲏⲣ ⲩ̀ⲙⲱⲛ: ⲛ̀ⲧⲉⲕⲉⲣⲡ̀ⲣⲉⲥⲃⲉⲩⲓⲛ ⲉ̀ϫⲱⲛ: ⲛⲁϩⲣⲉⲛ Ⲡⲭ̅ⲥ̅ ⲫⲏⲉ̀ⲧⲁϥⲙⲉⲛⲣⲓⲧⲕ: ⲟⲩⲟϩ ⲁϥⲧⲟⲩⲛⲟⲥⲕ ϧⲉⲛ ⲛⲏⲉⲑⲙⲱⲟⲩⲧ.',
    'Tentovh emmok o pateer imon: entekerepresvevin egon: nahren Pi-ekhristos fee-etafmenritk: o-woh aftounosk khen nee-ethmoout.',
    'نطلب إليك يا أبانا، لكي تشفع فينا، أمام المسيح الذي أحبك، وأقامك من الأموات.',
    "Natlob elayk ya abana, lekay tashfa' feena, amam el-maseeh allazi ahabbak, wa aqamak men el-amwat."),
  dict(tovh)]}}
json.dump(r, open(rp, 'w'), ensure_ascii=False, indent=2); open(rp, 'a').write('\n')
ap = os.path.join(D, 'aspasmos.json'); a = json.load(open(ap))
a['seasons']['lazarus'] = [{'kind': 'heading', 'en': 'Aspasmos Adam — Lazarus Saturday', 'ar': 'الأسبسمس الآدام — سبت لعازر'},
 V('Who among the gods : is like You, O Lord : You are the true God : Who works wonders.', 'Ⲛⲓⲙ ⲅⲁⲣ ϧⲉⲛ ⲛⲓⲛⲟⲩϯ: ⲉⲧⲟ̀ⲛⲓ ⲙ̀ⲙⲟⲕ Ⲡ̀ϭⲟⲓⲥ: ⲛ̀ⲑⲟⲕ ⲡⲉ Ⲫ̀ⲛⲟⲩϯ ⲙ̀ⲙⲏⲓ: ⲉⲧⲓ̀ⲣⲓ ⲛ̀ϩⲁⲛϣ̀ⲫⲏⲣⲓ.', 'Nim ghar khen ninoti: etoni emmok Epshois: enthok pe Efnoti emmee: etiri enhaneshfeeri.', 'مَنْ في الآلهة، يشبهك يا رب، أنت هو الإله الحقيقي، الصانع العجائب.', "Man fee el-aleha, yoshbehak ya rabb, anta howa el-elah el-haqeeqy, es-sane' el-'aga'eb."),
 V('Blessed are You indeed : O my Lord Jesus : with Your good Father : and the Holy Spirit.', 'Ⲕ̀ⲥ̀ⲙⲁⲣⲱⲟⲩⲧ ⲁ̀ⲗⲏⲑⲱⲥ: ⲱ̀ Ⲡⲁϭⲟⲓⲥ Ⲓⲏⲥⲟⲩⲥ: ⲛⲉⲙ Ⲡⲉⲕⲓⲱⲧ ⲛ̀ⲁ̀ⲅⲁⲑⲟⲥ: ⲛⲉⲙ Ⲡⲓⲡ̀ⲛⲉⲩⲙⲁ Ⲉⲑⲟⲩⲁⲃ.', 'Ekesmaroout aleethos: o Pashois Ieesous: nem Pekiot enaghathos: nem Pi-epnevma Ethowab.', 'مبارك أنت بالحقيقة، يا ربي يسوع، مع أبيك الصالح، والروح القدس.', "Mobarak anta bel-haqeeqa, ya rabby yasoo', ma'a abeek es-saleh, wer-rooh el-qodos."),
 {'kind': 'rubric', 'en': 'Then: “That we may praise You…”', 'ar': 'ثم: لكي نسبحك...'}]
json.dump(a, open(ap, 'w'), ensure_ascii=False, indent=0)
print('ok')
