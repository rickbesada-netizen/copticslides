import json, re, collections, unicodedata
R={int(k):v for k,v in json.load(open('rows.json')).items()}
S=[(3,'Arise, O Children of the Light','قوموا يا بني النور','Ⲧⲉⲛ ⲑⲏⲛⲟⲩ'),
(12,"The Kiahk Ode",'الهوس الكيهكي','Ϩⲱⲥ ⲉ̀Ⲡϭⲟⲓⲥ'),
(36,'Amen Alleluia','آمين الليلويا',''),
(53,'The First Hoos (First Canticle)','الهوس الأول','Ⲧⲟⲧⲉ ⲁϥϩⲱⲥ'),
(68,'Hymn after the First Hoos','مديح يقال بعد لبش الهوس الأول',''),
(80,'Hymn before the Monday Theotokia','مديح على ثيؤطوكية يوم الاثنين',''),
(92,'Hymn before the Tuesday Theotokia','مديح على ثيؤطوكية يوم الثلاثاء',''),
(99,'Psali Adam on the Second Hoos','إبصالية آدم على الهوس الثاني',''),
(108,'The Second Hoos (Second Canticle)','الهوس الثاني','Ⲟⲩⲱⲛϩ ⲉ̀ⲃⲟⲗ'),
(123,'Hymn after the Second Hoos','مديح يقال بعد لبش الهوس الثاني',''),
(133,'Hymn before the Wednesday Theotokia','مديح على ثيؤطوكية يوم الأربعاء',''),
(144,'Hymn before the Thursday Theotokia','مديح على ثيؤطوكية يوم الخميس',''),
(164,'Psali Adam on the Third Hoos','إبصالية آدم على الهوس الثالث',''),
(172,'The Third Hoos (Third Canticle)','الهوس الثالث','Ⲕ̀ⲥ̀ⲙⲁⲣⲱⲟⲩⲧ Ⲡϭⲟⲓⲥ'),
(187,'The Praise of the Three Young Men','إبصالية الثلاثة فتية','Ⲁⲣⲓⲯⲁⲗⲓⲛ'),
(200,'Hymn after the Praise of the Three Young Men','مديح بعد إبصالية الثلاثة فتية',''),
(219,'The Song of the Three Saintly Children','فمن ثم نقدم الذبيحة','Ⲧⲉⲛⲉⲛ ⲟ̀ⲑⲉⲛ'),
(221,'Psali Batos for the Three Saintly Children','نتبعك بكل قلوبنا','Ⲧⲉⲛⲟⲩⲉϩ ⲛ̀ⲥⲱⲕ'),
(224,'The Commemoration of the Saints','المجمع','Ⲁⲣⲓⲡ̀ⲣⲉⲥⲃⲉⲩⲓⲛ'),
(250,'Praise for the Saints','مدائح القديسين',''),
(251,'Praise for St. Anthony the Great','مديح بنيوت آفا أنطونيوس',''),
(259,'Praise for Saints Maximos and Domadios','مديح مكسيموس ودوماديوس',''),
(266,'Praise for St. Samuel the Confessor','مديح للأنبا صموئيل المعترف',''),
(277,'The Doxologies','الذكصولوجيات',''),
(278,'Doxology for Kiahk','ذكصولوجية كيهك','Ⲕⲉ ⲅⲁⲣ ⲁⲓϣⲁⲛⲥⲁϫⲓ'),
(287,'Doxology of the Archangel Gabriel for Kiahk','ذكصولوجية الملاك غبريال لكيهك',''),
(312,'The Fourth Hoos (Fourth Canticle)','الهوس الرابع',''),
(327,'Hymn after the Fourth Hoos (I praise a virgin)','امدح عذراء وبتول',''),
(338,'The Sunday Psali','إبصالية الأحد','Ⲁⲓⲕⲱϯ'),
(350,'I Open My Mouth with Praise','أفتتح فاي بالتسبيح',''),
(369,'Loipon','ليبون','Ⲗⲟⲓⲡⲟⲛ'),
(371,'The Sunday Theotokia — Part 1','ثيؤطوكية يوم الأحد — القطعة الأولى','Ⲥⲉⲙⲟⲩϯ ⲉ̀ⲣⲟ'),
(377,'The First Explanation','التفسير الأول',''),
(385,'The Sunday Theotokia — Part 2','القطعة الثانية من الثيؤطوكية',''),
(390,'The Second Explanation','التفسير الثاني',''),
(398,'The Sunday Theotokia — Part 3','القطعة الثالثة من الثيؤطوكية',''),
(402,'The Third Explanation','التفسير الثالث',''),
(410,'The Sunday Theotokia — Part 4','القطعة الرابعة من الثيؤطوكية',''),
(414,'The Fourth Explanation','التفسير الرابع',''),
(422,'The Sunday Theotokia — Part 5','القطعة الخامسة من الثيؤطوكية',''),
(427,'The Fifth Explanation','التفسير الخامس',''),
(435,'The Sunday Theotokia — Part 6','القطعة السادسة من الثيؤطوكية',''),
(440,'The Sixth Explanation','التفسير السادس',''),
(447,'The Gospel according to St. Luke','الإنجيل بحسب القديس لوقا',''),
(448,'The Sunday Theotokia — Part 7 (Hail to you, Mary)','القطعة السابعة من الثيؤطوكية','Ⲭⲉⲣⲉ ⲛⲉ Ⲙⲁⲣⲓⲁ'),
(450,'The Sunday Theotokia — Part 7 (Semouti)','القطعة السابعة من الثيؤطوكية','Ⲥⲉⲙⲟⲩϯ'),
(453,'The Seventh Explanation','التفسير السابع',''),
(459,'A Hymn on “Hail to you, Mary”','مديح على السلام لك يا مريم','Ⲭⲉⲣⲉ ⲛⲉ Ⲙⲁⲣⲓⲁ'),
(468,'The Sunday Theotokia — Part 8','القطعة الثامنة من الثيؤطوكية','Ⲍ̀ ⲛ̀ⲥⲟⲡ'),
(478,'O M-A-R-Y (Ya Mem Reh Yeh Mem)','يا م ر ي م',''),
(503,'The Sunday Theotokia — Part 9','القطعة التاسعة من الثيؤطوكية',''),
(505,'Psali Adam “Ainahos”','إبصالية آدم استوجبتي','Ⲁⲓⲛⲁϩⲱⲥ'),
(514,'The Hymn “I Praise the Virgin”','أمدح في البتول',''),
(530,'The Sunday Theotokia — Part 10','القطعة العاشرة من الثيؤطوكية','Ⲧⲉⲟⲓ ⲛ̀ϩⲓⲕⲁⲛⲟⲥ'),
(550,'Conclusion of the Adam Theotokias','ختام الثيؤطوكيات الآدام','Ⲛⲉⲕⲛⲁⲓ ⲱ̀'),
(557,'Your Mercies, O My God','مراحمك يا إلهي',''),
(567,'The Conclusion of the Midnight Praise','ختام تسبحة نصف الليل',''),
(573,'The Morning Doxology','ذكصولوجية باكر',''),
]
starts=[s[0] for s in S]+[572]
rows=[{'kind':'note','en':'The Annual & Kiahk Holy Psalmody — shown automatically during the month of Kiahk.','ar':'التسبحة السنوية والكيهكية — تُعرض تلقائياً خلال شهر كيهك.'}]
heads=[]
for i,(p,en,ar,cop) in enumerate(S):
    end=starts[i+1]
    if p==573: end=596
    h={'kind':'heading','en':en,'ar':ar}
    if cop: h['cop']=cop
    heads.append([len(rows),en]); rows.append(h)
    for q in range(p,end):
        if q==572: continue
        for r in R.get(q,[]):
            if not any(r.get(k) for k in ('en','cop','ar')): continue
            # drop stray single chars / page markers
            if sum(len(r.get(k,'')) for k in ('en','cop','ar'))<3: continue
            rows.append(r)
json.dump(dict(rows=rows,heads=heads),open('kiahk_rows.json','w'),ensure_ascii=False)
print(len(rows))
for q in (12,36,53,99,250,277,327,338,371,573): print(q, R.get(q))
