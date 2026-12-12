# English saint name -> (Arabic, Coptic)
N = {
'John':('يوحنا','Ⲓⲱⲁⲛⲛⲏⲥ'),'Peter':('بطرس','Ⲡⲉⲧⲣⲟⲥ'),'Paul':('بولس','Ⲡⲁⲩⲗⲟⲥ'),'James':('يعقوب','Ⲓⲁⲕⲱⲃⲟⲥ'),'Jacob':('يعقوب','Ⲓⲁⲕⲱⲃ'),
'Andrew':('أندراوس','Ⲁⲛⲇⲣⲉⲁⲥ'),'Philip':('فيلبس','Ⲫⲓⲗⲓⲡⲡⲟⲥ'),'Bartholomew':('برثولماوس','Ⲃⲁⲣⲑⲟⲗⲟⲙⲉⲟⲥ'),'Thomas':('توما','Ⲑⲱⲙⲁⲥ'),
'Matthew':('متى','Ⲙⲁⲧⲑⲉⲟⲥ'),'Matthias':('متياس','Ⲙⲁⲧⲑⲓⲁⲥ'),'Luke':('لوقا','Ⲗⲟⲩⲕⲁⲥ'),'Mark':('مرقس','Ⲙⲁⲣⲕⲟⲥ'),'Simon':('سمعان','Ⲥⲓⲙⲱⲛ'),
'Simeon':('سمعان','Ⲥⲩⲙⲉⲱⲛ'),'Thaddeus':('تداوس','Ⲑⲁⲇⲇⲉⲟⲥ'),'Barnabas':('برنابا','Ⲃⲁⲣⲛⲁⲃⲁⲥ'),'Timothy':('تيموثاوس','Ⲧⲓⲙⲟⲑⲉⲟⲥ'),'Titus':('تيطس','Ⲧⲓⲧⲟⲥ'),
'Stephen':('إسطفانوس','Ⲥⲧⲉⲫⲁⲛⲟⲥ'),'Mina':('مينا','Ⲙⲏⲛⲁ'),'George':('جرجس','Ⲅⲉⲱⲣⲅⲓⲟⲥ'),'Theodore':('تادرس','Ⲑⲉⲟⲇⲱⲣⲟⲥ'),'Victor':('بقطر','Ⲃⲓⲕⲧⲱⲣ'),
'Boctor':('بقطر','Ⲃⲓⲕⲧⲱⲣ'),'Macarius':('مقاريوس','Ⲙⲁⲕⲁⲣⲓⲟⲥ'),'Antony':('أنطونيوس','Ⲁⲛⲧⲱⲛⲓⲟⲥ'),'Anthony':('أنطونيوس','Ⲁⲛⲧⲱⲛⲓⲟⲥ'),'Antonius':('أنطونيوس','Ⲁⲛⲧⲱⲛⲓⲟⲥ'),
'Athanasius':('أثناسيوس','Ⲁⲑⲁⲛⲁⲥⲓⲟⲥ'),'Cyril':('كيرلس','Ⲕⲩⲣⲓⲗⲗⲟⲥ'),'Dioscorus':('ديسقورس','Ⲇⲓⲟⲥⲕⲟⲣⲟⲥ'),'Severus':('ساويرس','Ⲥⲉⲩⲏⲣⲟⲥ'),
'Shenouda':('شنودة','Ϣⲉⲛⲟⲩϯ'),'Bishoy':('بيشوي','Ⲡⲓϣⲱⲓ'),'Pachomius':('باخوميوس','Ⲡⲁϧⲱⲙ'),'Paphnutius':('بفنوتيوس','Ⲡⲁⲫⲛⲟⲩⲧⲓⲟⲥ'),
'Samuel':('صموئيل','Ⲥⲁⲙⲟⲩⲏⲗ'),'Moses':('موسى','Ⲙⲱⲩⲥⲏⲥ'),'Isaiah':('إشعياء','Ⲏⲥⲁⲏⲁⲥ'),'Jeremiah':('إرميا','Ⲓⲉⲣⲉⲙⲓⲁⲥ'),'Ezekiel':('حزقيال','Ⲓⲉⲍⲉⲕⲓⲏⲗ'),
'Daniel':('دانيال','Ⲇⲁⲛⲓⲏⲗ'),'David':('داود','Ⲇⲁⲩⲓⲇ'),'Elijah':('إيليا','Ⲏⲗⲓⲁⲥ'),'Elisha':('أليشع','Ⲉⲗⲓⲥⲉⲟⲥ'),'Jonah':('يونان','Ⲓⲱⲛⲁⲥ'),
'Joel':('يوئيل','Ⲓⲱⲏⲗ'),'Amos':('عاموس','Ⲁⲙⲱⲥ'),'Hosea':('هوشع','Ⲱⲥⲏⲉ'),'Micah':('ميخا','Ⲙⲓⲭⲁⲓⲁⲥ'),'Nahum':('ناحوم','Ⲛⲁⲟⲩⲙ'),
'Habakkuk':('حبقوق','Ⲁⲙⲃⲁⲕⲟⲩⲙ'),'Zephaniah':('صفنيا','Ⲥⲟⲫⲟⲛⲓⲁⲥ'),'Haggai':('حجي','Ⲁⲅⲅⲉⲟⲥ'),'Zechariah':('زكريا','Ⲍⲁⲭⲁⲣⲓⲁⲥ'),
'Zacharias':('زكريا','Ⲍⲁⲭⲁⲣⲓⲁⲥ'),'Malachi':('ملاخي','Ⲙⲁⲗⲁⲭⲓⲁⲥ'),'Obadiah':('عوبديا','Ⲁⲃⲇⲓⲟⲩ'),'Abraham':('إبراهيم','Ⲁⲃⲣⲁⲁⲙ'),
'Abraam':('أبرآم','Ⲁⲃⲣⲁⲁⲙ'),'Isaac':('إسحق','Ⲓⲥⲁⲁⲕ'),'Joseph':('يوسف','Ⲓⲱⲥⲏⲫ'),'Joshua':('يشوع','Ⲓⲏⲥⲟⲩ'),'Job':('أيوب','Ⲓⲱⲃ'),
'Gideon':('جدعون','Ⲅⲉⲇⲉⲱⲛ'),'Aaron':('هارون','Ⲁⲁⲣⲱⲛ'),'Hannah':('حنة','Ⲁⲛⲛⲁ'),'Anna':('حنة','Ⲁⲛⲛⲁ'),'Elizabeth':('أليصابات','Ⲉⲗⲓⲥⲁⲃⲉⲧ'),
'Gregory':('غريغوريوس','Ⲅⲣⲏⲅⲟⲣⲓⲟⲥ'),'Basil':('باسيليوس','Ⲃⲁⲥⲓⲗⲓⲟⲥ'),'Basilius':('باسيليوس','Ⲃⲁⲥⲓⲗⲓⲟⲥ'),'Chrysostom':('ذهبي الفم','ⲡⲓⲭ̀ⲣⲩⲥⲟⲥⲧⲟⲙⲟⲥ'),
'Ignatius':('إغناطيوس','Ⲓⲅⲛⲁⲧⲓⲟⲥ'),'Clement':('أكليمنضس','Ⲕⲗⲏⲙⲏⲥ'),'Nicholas':('نيقولاوس','Ⲛⲓⲕⲟⲗⲁⲟⲥ'),'Demetrius':('ديمتريوس','Ⲇⲏⲙⲏⲧⲣⲓⲟⲥ'),
'Theophilus':('ثاوفيلس','Ⲑⲉⲟⲫⲓⲗⲟⲥ'),'Mercurius':('مرقوريوس','Ⲙⲉⲣⲕⲟⲩⲣⲓⲟⲥ'),'Sergius':('سرجيوس','Ⲥⲉⲣⲅⲓⲟⲥ'),'Bacchus':('واخس','Ⲃⲁⲕⲭⲟⲥ'),
'Cosmas':('قزمان','Ⲕⲟⲥⲙⲁⲥ'),'Damian':('دميان','Ⲇⲁⲙⲓⲁⲛⲟⲥ'),'Abanoub':('أبانوب','Ⲁⲡⲁ Ⲛⲟⲩⲃ'),'Barsoum':('برصوم','Ⲃⲁⲣⲥⲱⲙⲁ'),'Abakir':('أباكير','Ⲁⲡⲁ Ⲕⲩⲣⲟⲥ'),
'Cyrus':('أباكير','Ⲕⲩⲣⲟⲥ'),'Hor':('حور','Ϩⲱⲣ'),'Agathon':('أغاثون','Ⲁⲅⲁⲑⲱⲛ'),'Arsenius':('أرسانيوس','Ⲁⲣⲥⲉⲛⲓⲟⲥ'),'Poemen':('بيمن','Ⲡⲟⲓⲙⲏⲛ'),
'Poemin':('بيمن','Ⲡⲟⲓⲙⲏⲛ'),'Pishoy':('بيشوي','Ⲡⲓϣⲱⲓ'),'Ammonius':('أمونيوس','Ⲁⲙⲙⲱⲛⲓⲟⲥ'),'Hilarion':('هيلاريون','Ⲓⲗⲁⲣⲓⲱⲛ'),'Onuphrius':('أبو نفر','Ⲟⲛⲟⲫⲣⲓⲟⲥ'),
'Benjamin':('بنيامين','Ⲃⲉⲛⲓⲁⲙⲓⲛ'),'Michael':('ميخائيل','Ⲙⲓⲭⲁⲏⲗ'),'Gabriel':('غبريال','Ⲅⲁⲃⲣⲓⲏⲗ'),'Raphael':('رافائيل','Ⲣⲁⲫⲁⲏⲗ'),'Suriel':('سوريال','Ⲥⲟⲩⲣⲓⲏⲗ'),
'Mary':('مريم','Ⲙⲁⲣⲓⲁ'),'Marina':('مارينا','Ⲙⲁⲣⲓⲛⲁ'),'Barbara':('بربارة','Ⲃⲁⲣⲃⲁⲣⲁ'),'Juliana':('يوليانة','Ⲓⲟⲩⲗⲓⲁⲛⲏ'),'Thecla':('تكلا','Ⲑⲉⲕⲗⲁ'),
'Sophia':('صوفيا','Ⲥⲟⲫⲓⲁ'),'Anastasia':('أنسطاسيا','Ⲁⲛⲁⲥⲧⲁⲥⲓⲁ'),'Justina':('يوستينة','Ⲓⲟⲩⲥⲧⲓⲛⲁ'),'Cyprian':('كبريانوس','Ⲕⲩⲡⲣⲓⲁⲛⲟⲥ'),'Pelagia':('بيلاجية','Ⲡⲉⲗⲁⲅⲓⲁ'),
'Euphemia':('أوفيمية','Ⲉⲩⲫⲏⲙⲓⲁ'),'Catherine':('كاترين','Ⲕⲁⲧⲉⲣⲓⲛⲏ'),'Febronia':('فبرونيا','Ⲫⲉⲃⲣⲱⲛⲓⲁ'),'Hilaria':('هيلارية','Ⲓⲗⲁⲣⲓⲁ'),'Irene':('إيريني','Ⲓⲣⲏⲛⲏ'),
'Theodora':('ثيؤدورا','Ⲑⲉⲟⲇⲱⲣⲁ'),'Martha':('مرثا','Ⲙⲁⲣⲑⲁ'),'Susanna':('سوسنة','Ⲥⲟⲩⲥⲁⲛⲛⲁ'),'Sarah':('سارة','Ⲥⲁⲣⲣⲁ'),'Rebecca':('رفقة','Ⲣⲉⲃⲉⲕⲕⲁ'),
'Apollo':('أبوللو','Ⲁⲡⲟⲗⲗⲱ'),'Abib':('أبيب','Ⲁⲡⲓⲃ'),'Maximus':('مكسيموس','Ⲙⲁⲝⲓⲙⲟⲥ'),'Domatius':('دوماديوس','Ⲇⲟⲙⲉⲧⲓⲟⲥ'),'Behnam':('بهنام','Ⲃⲉϩⲛⲁⲙ'),
'Abadir':('أبادير','Ⲁⲡⲁⲧⲏⲣ'),'Apater':('أبادير','Ⲁⲡⲁⲧⲏⲣ'),'Eraee':('إيرائي','Ϩⲏⲣⲁⲓ'),'Julius':('يوليوس','Ⲓⲟⲩⲗⲓⲟⲥ'),'Eustathius':('أسطاثيوس','Ⲉⲩⲥⲧⲁⲑⲓⲟⲥ'),
'Anianus':('أنيانوس','Ⲁⲛⲓⲁⲛⲟⲥ'),'Isidore':('إيسيذوروس','Ⲓⲥⲓⲇⲱⲣⲟⲥ'),'Longinus':('لونجينوس','Ⲗⲟⲅⲅⲓⲛⲟⲥ'),'Panteleimon':('بندلايمون','Ⲡⲁⲛⲧⲉⲗⲉⲏⲙⲱⲛ'),
'Pisora':('بسورة','Ⲡⲓⲥⲟⲩⲣⲁ'),'Yousab':('يوساب','Ⲓⲱⲥⲏⲫ'),'Yusab':('يوساب','Ⲓⲱⲥⲏⲫ'),'Abraamius':('أبرآم','Ⲁⲃⲣⲁⲁⲙ'),'Christodoulos':('خريستوذولوس','Ⲭⲣⲓⲥⲧⲟⲇⲟⲩⲗⲟⲥ'),
'Felix':('فيلكس','Ⲫⲏⲗⲓⲝ'),'Silvester':('سلفستروس','Ⲥⲓⲗⲃⲉⲥⲧⲣⲟⲥ'),'Heraclas':('ياروكلاس','Ⲏⲣⲁⲕⲗⲁⲥ'),'Theonas':('ثاؤنا','Ⲑⲉⲱⲛⲁⲥ'),'Marcianus':('مركيانوس','Ⲙⲁⲣⲕⲓⲁⲛⲟⲥ'),
'Andronicus':('أندرونيقوس','Ⲁⲛⲇⲣⲟⲛⲓⲕⲟⲥ'),'Anastasius':('أنسطاسيوس','Ⲁⲛⲁⲥⲧⲁⲥⲓⲟⲥ'),'Zacharias':('زكريا','Ⲍⲁⲭⲁⲣⲓⲁⲥ'),'Cornelius':('كرنيليوس','Ⲕⲟⲣⲛⲏⲗⲓⲟⲥ'),
'Timon':('تيمون','Ⲧⲓⲙⲱⲛ'),'Prochorus':('بروخورس','Ⲡⲣⲟⲭⲟⲣⲟⲥ'),'Quadratus':('كوادراتوس','Ⲕⲟⲩⲁⲇⲣⲁⲧⲟⲥ'),'Cleopas':('كليوباس','Ⲕⲗⲉⲟⲡⲁ'),'Ananias':('حنانيا','Ⲁⲛⲁⲛⲓⲁⲥ'),
'Lazarus':('لعازر','Ⲗⲁⲍⲁⲣⲟⲥ'),'Nicodemus':('نيقوديموس','Ⲛⲓⲕⲟⲇⲏⲙⲟⲥ'),'Mark':('مرقس','Ⲙⲁⲣⲕⲟⲥ'),'Sarapamon':('صرابامون','Ⲥⲁⲣⲁⲡⲁⲙⲱⲛ'),'Pijimi':('بيجيمي','Ⲡⲓϫⲓⲙⲓ'),
'Matruna':('مطرونة','Ⲙⲁⲧⲣⲱⲛⲁ'),'Basilides':('باسيليدس','Ⲃⲁⲥⲓⲗⲓⲇⲏⲥ'),'Basilissa':('باسيليسا','Ⲃⲁⲥⲓⲗⲓⲥⲥⲁ'),'Severianus':('ساويريانوس','Ⲥⲉⲩⲏⲣⲓⲁⲛⲟⲥ'),'Melitina':('ميليتينا','Ⲙⲉⲗⲓⲧⲓⲛⲏ'),
'Agabus':('أغابوس','Ⲁⲅⲁⲃⲟⲥ'),'Archelaus':('أرخيلاوس','Ⲁⲣⲭⲉⲗⲁⲟⲥ'),'Paese':('بائيسة','Ⲡⲁⲓⲥⲓ'),'Takla':('تكلا','Ⲧⲉⲕⲗⲁ'),'Haymanot':('هيمانوت','Ϩⲁⲓⲙⲁⲛⲟⲧ'),
'Bisada':('بسادة','Ⲡⲓⲥⲁⲇⲓ'),'Psote':('بسادة','Ⲯⲟⲧⲉ'),'Hedra':('هدرا','Ϩⲏⲇⲣⲁ'),'Pamo':('بموا','Ⲡⲁⲙⲱ'),'Bessarion':('بصاريون','Ⲃⲏⲥⲥⲁⲣⲓⲱⲛ'),
'Yoannis':('يوأنس','Ⲓⲱⲁⲛⲛⲏⲥ'),'Gabrielus':('غبريال','Ⲅⲁⲃⲣⲓⲏⲗ'),'Matthias':('متياس','Ⲙⲁⲧⲑⲓⲁⲥ'),'Sylvanus':('سلوانس','Ⲥⲓⲗⲟⲩⲁⲛⲟⲥ'),'Silas':('سيلا','Ⲥⲓⲗⲁⲥ'),
'Philemon':('فليمون','Ⲫⲓⲗⲏⲙⲱⲛ'),'Onesimus':('أنسيمس','Ⲟⲛⲏⲥⲓⲙⲟⲥ'),'Polycarp':('بوليكاربوس','Ⲡⲟⲗⲩⲕⲁⲣⲡⲟⲥ'),'Epiphanius':('أبيفانيوس','Ⲉⲡⲓⲫⲁⲛⲓⲟⲥ'),
'Ephraim':('أفرام','Ⲉⲫⲣⲉⲙ'),'Ephrem':('أفرام','Ⲉⲫⲣⲉⲙ'),'Jacob':('يعقوب','Ⲓⲁⲕⲱⲃ'),'Pigol':('بيجول','Ⲡⲓϫⲟⲗ'),'Zeno':('زينون','Ⲍⲏⲛⲱⲛ'),
'Peter':('بطرس','Ⲡⲉⲧⲣⲟⲥ'),'Alexander':('ألكسندروس','Ⲁⲗⲉⲝⲁⲛⲇⲣⲟⲥ'),'Achillas':('أرشيلاوس','Ⲁⲭⲓⲗⲗⲁⲥ'),'Kyrillos':('كيرلس','Ⲕⲩⲣⲓⲗⲗⲟⲥ'),'Abram':('أبرآم','Ⲁⲃⲣⲁⲁⲙ'),
'Isidorus':('إيسيذوروس','Ⲓⲥⲓⲇⲱⲣⲟⲥ'),'Eusebius':('أوسابيوس','Ⲉⲩⲥⲉⲃⲓⲟⲥ'),'Paphnute':('بفنوتي','Ⲡⲁⲫⲛⲟⲩϯ'),'Abraham':('إبراهيم','Ⲁⲃⲣⲁⲁⲙ'),'Moussa':('موسى','Ⲙⲱⲩⲥⲏⲥ'),
}
STOP=set('St Sts Saint Saints Abba Anba Pope Bishop Martyr Martyrs His Her Their Mother Sister Sisters Brother Brothers Children Companions Sons Son Two Three Seven Four Fifty Forty Virgin Virgins The Great Holy Righteous Honorable Father Monk Hermit Anchorite Ascetic Stylite Prophet Prophetess Apostle Evangelist Patriarch Archbishop Abbot King Soldier Prince Priest Deacon Confessor Elder Wonder Worker Physician Theologian Friend Wife One Seventy Disciples Disciple Daughter Upright Archpriest Hegumen Relics Relocation Body Head Departure Martyrdom Commemoration Translocation Of Miracle Performed Mar Mari Amir Emir Bishops Popes Persian Roman Egyptian Ethiopian Second Third First And I II III IV V VI VII Bishops Monks Men Women Elders Owner Transfer It Also Jacobite Golden Gospel Christians Archangel Church Churches Dedicated Altar Sanctuaries Patriarchs Apostles Bishops Lord God Apostolic Companion Priests Mangled Minister Cross Angel Announcer Wilderness Christ Empress Armenian Young Hour Writer Mount Incorporeal Beasts Centurion Seal Poor Biographies Slain Order Caesarea Cana Worshipper Fighter Many Others Them Him Syrian Lycia Israelite Governor Glorious Raising Consultation Crucifixion Emperor Constantine Veiled Relies Raid Decius Grandfather Ibn Ebn Turaik Deaconess Slave Vizier Hebrew Golgotha Master Tutor Emperors Zealot Layman Bodies Closing Opening Enthronement Early Arab Rule Confession Reign Sign Manifested During Papacy Known Monastery Christians Arrival Short Naked Thanksgiving To Cappadocia Baptist Cyprus Eunich Archimandrite Elrahawy Kabeer El Abbah Twenty-Four Forty-Nine Thousand Thirty Eighty Hundred Hundredth Kama Colobos Chrysostom Haymanot Ebn-Zaraa El-Mishreke El-Maqari El-Gohari El-Tahawy El-Bahnasawy El-Siriakousy El-Soriani El-Souriani El-Defrawi El-Kabeer Bahnasawy Abu'.split())
LAT2COP=[('eu','ⲉⲩ'),('th','ⲑ'),('ph','ⲫ'),('ch','ⲭ'),('kh','ⲭ'),('ps','ⲯ'),('sh','ϣ'),('ou','ⲟⲩ'),('oo','ⲟⲩ'),('ee','ⲏ'),('x','ⲝ'),
 ('a','ⲁ'),('b','ⲃ'),('c','ⲕ'),('d','ⲇ'),('e','ⲉ'),('f','ⲫ'),('g','ⲅ'),('h','ϩ'),('i','ⲓ'),('j','ϫ'),('k','ⲕ'),('l','ⲗ'),('m','ⲙ'),('n','ⲛ'),
 ('o','ⲟ'),('p','ⲡ'),('q','ⲕ'),('r','ⲣ'),('s','ⲥ'),('t','ⲧ'),('u','ⲟⲩ'),('v','ⲃ'),('w','ⲟⲩ'),('y','ⲓ'),('z','ⲍ')]
def to_cop(w):
    s=w.lower(); s=s[:-2]+'os' if s.endswith('us') else s
    out=''; i=0
    while i<len(s):
        for a,b in LAT2COP:
            if s.startswith(a,i): out+=b; i+=len(a); break
        else: i+=1
    if not out: return out
    c=out[0]; cp=ord(c)
    if (0x2C81<=cp<=0x2CE3 or 0x03E3<=cp<=0x03EF) and cp%2==1: c=chr(cp-1)
    return c+out[1:]
LAT2AR=[('eu','يو'),('th','ث'),('ph','ف'),('ch','خ'),('kh','خ'),('sh','ش'),('ou','و'),('oo','و'),('ee','ي'),('x','كس'),('a','ا'),('b','ب'),('c','ك'),('d','د'),('e','ي'),
 ('f','ف'),('g','ج'),('h','ه'),('i','ي'),('j','ج'),('k','ك'),('l','ل'),('m','م'),('n','ن'),('o','و'),('p','ب'),('q','ق'),('r','ر'),('s','س'),('t','ت'),('u','و'),('v','ف'),('w','و'),('y','ي'),('z','ز')]
def to_ar(w):
    s=w.lower(); out=''; i=0
    while i<len(s):
        for a,b in LAT2AR:
            if s.startswith(a,i):
                if a in 'aeiou' and i>0 and i<len(s)-1 and a not in ('ou','oo','ee') and b in 'اوي' and a in 'ei': b='ي' if a=='i' else ''
                out+=b; i+=len(a); break
        else: i+=1
    out=out.replace('اا','ا').replace('يي','ي').replace('وو','و')
    if out and out[0]=='ا': out='أ'+out[1:]
    if out and out[0] in 'يو' and s[0] in 'ei': out='إ'+out
    return out
def name_pair(w):
    if w in N: return N[w]
    return (to_ar(w), to_cop(w))
