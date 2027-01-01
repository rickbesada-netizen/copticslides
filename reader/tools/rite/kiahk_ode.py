"""The Kiahk Ode (Midnight Praises, Kiahk): 42 verses as the user's book prints them."""
import json, os
D = os.path.join(os.path.dirname(__file__), '..', '..', 'data')
P = os.path.join(D, 'midnight.json'); M = json.load(open(P))
R = M['sections'][2]['rows']
assert R[28]['en'] == 'The Kiahk Ode' and R[33]['en'].startswith('The wings of a dove')
assert not any(r.get('en', '').startswith('The hill of God') for r in R[28:70]), 'already applied'
ALL = ' Alleluia.'
V6 = {'en': 'The hill of God is as the hill of Bashan, a high hill as the hill of Bashan. Why leap you, you high hills? This is the hill, which God desires to dwell in, the Lord will dwell in it forever.' + ALL,
      'ar': 'جبل الله الجبل الدسم. الجبل المتجمد الجبل الدسم. ما بالكم تظنون جبالاً مجبنة الجبل الذي سر الله أن يسكن فيه. فإن الرب يسكن فيه الى الأنقضاء. الليلويا.'}
V16 = {'en': 'HE who makes the clouds His chariot. Who walks upon the wings of the wind.' + ALL,
       'ar': 'الذي جعل مسالكه على السحاب. الماشى على أجنحة الرياح. الليلويا.'}
V17 = {'en': 'Bless the Lord, you His angels who excel in strength, who do His commandments. Bless you the Lord, all His hosts, you ministers of His, who do His pleasure. Bless the LORD from the heavens; Bless Him in the heights.' + ALL,
       'ar': 'باركوا الرب يا جميع ملائكته. الأشداء فى قوتهم الصانعين قوله. سبحوه يا جميع جنوده خدامه الصانعين إرادته باركوا الرب من السموات. باركوه فى الأعالى. الليلويا.'}
V19 = {'en': 'The heavens declare the glory of God and the firmament shows His great work. Day unto day utters speech and night unto night shows knowledge. There is neither speech nor language.' + ALL,
       'ar': 'السموات تنطق بمجد الله والفلك يخبر بعمل يديه يوماً يقول كلاماً ليوم. وليلاً يظهر علماً لليل. ليس من قول ولا من كلام. الليلويا.'}
V20 = {'en': 'Where their voice is not heard, their line is gone out through all the earth and their words to the end of the world.' + ALL,
       'ar': 'الذين لم يسمع لهم صوت. خرج صوتهم على الأرض كلها وبلغ كلامهم الى أقطار المسكونة. الليلويا.'}
V36 = {'en': 'Let them exalt Him in the church of His people, and praise Him in the seat of the elders, for He has made the family like a flock of sheep, the upright shall see and rejoice.' + ALL,
       'cop': 'Ⲙⲁⲣⲟⲩϭⲁⲥϥ ϧⲉⲛ ϯⲉⲕⲕ̀ⲗⲏⲥⲓⲁ̀ ⲛ̀ⲧⲉ ⲡⲉϥⲗⲁⲟⲥ: ⲟⲩⲟϩ ⲙⲁⲣⲟⲩⲥ̀ⲙⲟⲩ ⲉ̀ⲣⲟϥ ϩⲓ ϯⲕⲁⲑⲉⲇⲣⲁ ⲛ̀ⲧⲉ ⲛⲓⲡ̀ⲣⲉⲥⲃⲩⲧⲉⲣⲟⲥ: ϫⲉ ⲁϥⲭⲱ ⲛ̀ⲟⲩⲙⲉⲧⲓⲱⲧ ⲙ̀ⲫ̀ⲣⲏϯ ⲛ̀ϩⲁⲛⲉ̀ⲥⲱⲟⲩ: ⲉⲩⲉ̀ⲛⲁⲩ ⲛ̀ϫⲉ ⲛⲏⲉⲧⲥⲟⲩⲧⲱⲛ ⲟⲩⲟϩ ⲉⲩⲉ̀ⲟⲩⲛⲟϥ: ⲁⲗ̅.',
       'ar': 'فليَرفعوهُ في كَنيسةِ شعبِهِ، وليُبارِكوهُ على منابرِ الشُيوخِ، لأنَّهُ جعلَ أبوةً مِثلَ الخِرافِ، يُبصِرُ المُستقيمون ويفرحون. هلليلويا.'}
V37 = {'en': 'The Lord has sworn and will have no regret, “You are a priest forever, after the order of Melchizedek.”' + ALL,
       'cop': 'Ⲁϥⲱⲣⲕ ⲛ̀ϫⲉ Ⲡϭⲟⲓⲥ ⲟⲩⲟϩ ⲛ̀ⲛⲉϥⲟⲩⲱⲙ ⲛ̀ϩ̀ⲑⲏϥ: ϫⲉ ⲛ̀ⲑⲟⲕ ⲡⲉ ⲫ̀ⲟⲩⲏⲃ ϣⲁ ⲉ̀ⲛⲉϩ: ⲕⲁⲧⲁ ⲧ̀ⲧⲁⲝⲓⲥ ⲙ̀Ⲙⲉⲗⲭⲓⲥⲉⲇⲉⲕ: ⲁⲗ̅.',
       'ar': 'أقسم الرب ولن يندم، أنك أنت هو الكاهن إلى الأبد على طقس ملكيصادق. هلليلويا.'}
V38 = {'en': 'God be merciful to us and bless us, and cause His face to shine upon us.' + ALL,
       'cop': 'Ⲫⲛⲟⲩϯ ⲉϥⲉ̀ϣⲉⲛϩⲏⲧ ϧⲁⲣⲟⲛ ⲉϥⲉ̀ⲥ̀ⲙⲟⲩ ⲉ̀ⲣⲟⲛ: ⲉϥⲉ̀ⲟⲩⲱⲛϩ ⲙ̀ⲡⲉϥϩⲟ ⲉ̀ϩ̀ⲣⲏⲓ ⲉ̀ϫⲱⲛ ⲟⲩⲟϩ ⲉϥⲉ̀ⲛⲁⲓ ⲛⲁⲛ: ⲁⲗ̅.',
       'ar': 'ليترأف الله علينا، ويباركنا، ويظهر وجهه علينا، ويرحمنا. هلليلويا.'}
V39 = {'en': 'Save Your people, and bless Your inheritance; shepherd them also, and bear them up forever.' + ALL,
       'cop': 'Ⲡϭⲟⲓⲥ ⲛⲟϩⲉⲙ ⲙ̀ⲡⲉⲕⲗⲁⲟⲥ: ⲥ̀ⲙⲟⲩ ⲉ̀ⲧⲉⲕⲕ̀ⲗⲏⲣⲟⲛⲟⲙⲓⲁ̀: ⲁ̀ⲙⲟⲛⲓ ⲙ̀ⲙⲱⲟⲩ ϭⲁⲥⲟⲩ ϣⲁ ⲉ̀ⲛⲉϩ: ⲁⲗ̅.',
       'ar': 'يا رب خلص شعبك، بارك ميراثك، إرعهم وارفعهم إلى الأبد. هلليلويا.'}
V40 = {'en': 'Whoever is wise will observe these things, and they will understand the lovingkindness of the Lord.' + ALL,
       'cop': 'Ⲛⲓⲙ ⲡⲉ ⲡⲓⲥⲁⲃⲉ ⲟⲩⲟϩ ⲛ̀ⲧⲉϥⲁ̀ⲣⲉϩ ⲉ̀ⲛⲁⲓ ⲟⲩⲟϩ ⲛ̀ⲥⲉⲕⲁϯ ⲉ̀ⲛⲓⲛⲁⲓ ⲛ̀ⲧⲉ Ⲡϭⲟⲓⲥ: ⲁⲗ̅.',
       'ar': 'مَنْ هو الحكيم فيحفظ هذه ويتفهم مراحم الرب. هلليلويا.'}
V41 = {'en': 'Bless me, bless me, behold the repentance, forgive me, my fathers and brothers, pray for me; in love I ask you to remember me.',
       'cop': 'Ⲥⲙⲟⲩ ⲉ̀ⲣⲟⲓ: ⲥ̀ⲙⲟⲩ ⲉ̀ⲣⲟⲓ: ⲓⲥ ϯⲙⲉⲧⲁ̀ⲛⲟⲓⲁ̀ ⲭⲱ ⲛⲏⲓ ⲉ̀ⲃⲟⲗ: ⲛⲁⲓⲟϯ ⲛⲉⲙ ⲛⲁⲥ̀ⲛⲏⲟⲩ ϣ̀ⲗⲏⲗ ⲉ̀ϩ̀ⲣⲏⲓ ⲉ̀ϫⲱⲓ: ϧⲉⲛ ⲟⲩⲁ̀ⲅⲁⲡⲏ ϯϯϩⲟ ⲉ̀ⲣⲱⲧⲉⲛ ⲁ̀ⲣⲓⲡⲁⲙⲉⲩⲓ̀.',
       'ar': 'باركوا عليَّ، باركوا عليَّ، ها مطانية، اغفروا لي يا آبائي وإخوتي، صلوا عليَّ، بالمحبة أسألكم اذكروني.'}

# verses 36-41 (rows 59-63) as the book prints them
i = next(j for j in range(50, 70) if R[j]['en'].startswith('Let them exalt Him'))
assert R[i + 4]['en'].startswith('Whoever is wise')
R[i:i + 5] = [V36, V37, V38, V39, V40, V41]
ins = []   # (row before which to insert, rows)
a20 = next(j for j in range(30, 60) if R[j]['en'].startswith('Before the angels'))
a16 = next(j for j in range(30, 60) if R[j]['en'].startswith('HE who makes His angels'))
a6 = next(j for j in range(30, 60) if R[j]['en'].startswith('The wings of a dove'))
for at, rows in ((a20 + 1, [V19, V20]), (a16 + 1, [V16, V17]), (a6 + 1, [V6])):
    R[at:at] = rows
json.dump(M, open(P, 'w'), ensure_ascii=False, separators=(',', ':')) if '\n' not in open(P).read(3000) else json.dump(M, open(P, 'w'), ensure_ascii=False, indent=2)

L = json.load(open(os.path.join(D, 'library.json')))
sid = M['sections'][2].get('id')
for k, v in L['docs'].items():
    if v.get('file') == 'midnight.json' and k == 'mp-kiahk':
        v['heads'] = [[j, r['en']] for j, r in enumerate(R) if r.get('kind') == 'heading']
json.dump(L, open(os.path.join(D, 'library.json'), 'w'), ensure_ascii=False, indent=2)
n = next(j for j in range(60, 90) if R[j].get('kind') == 'heading')
print('ode verses:', n - 29, '| section id', sid)
