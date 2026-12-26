"""Builds data/aspasmos.json: the seasonal Aspasmos (Adam / Watos) the liturgies show automatically
before the Anaphora (Heavenly Hymn).

- Kiahk Sundays 1-4: transcribed from "Rites of the Fast of Nativity and the Month of Kiahk"
  (Fr. Jacob Nadian, St. Bishoy Coptic Orthodox Church), pp. 98-101.
- Nativity, Lent, Resurrection, Ascension, Pentecost, Apostles' Fast: from the deacon's
  Seasonal Responses already in data/deacon.json; Feast of the Apostles from data/apostles.json.
- Saints without a book Aspasmos: the app composes an Aspasmos Watos in the pattern of the
  Apostles' Watos ("Hail to ..."), using the Commemoration's intercession phrase and the
  Church's fixed Watos lines (Alleluia + seasonal blessing, "May Your mercy", "Agios").
"""
import json, os
D = os.path.join(os.path.dirname(__file__), '..', 'data')
R = lambda cop, en, ar: {'cop': cop, 'en': en, 'ar': ar}

ALLEL = R('Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ̀. Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ̀. Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ̀: Ⲡⲓⲙⲓⲥⲓ ⲉ̀ⲃⲟⲗ ϧⲉⲛ Ⲫⲓⲱⲧ ϧⲁϫⲱⲟⲩ ⲛ̀ⲛⲓⲉ̀ⲱⲛ ⲧⲏⲣⲟⲩ: ⲥⲱϯ ⲙ̀ⲙⲟⲛ ⲟⲩⲟϩ ⲛⲁⲓ ⲛⲁⲛ.',
          'Alleluia. Alleluia. Alleluia. The Begotten of the Father before all ages. Save us and have mercy upon us.',
          'هلليلويا. هلليلويا. هلليلويا. المولود من الآب قبل كل الدهور خلصنا وارحمنا.')
AGIOS = R('Ϫⲉ ⲁ̀ⲅⲓⲟⲥ ⲁ̀ⲅⲓⲟⲥ ⲁ̀ⲅⲓⲟⲥ: Ⲕⲩⲣⲓⲟⲥ ⲥⲁⲃⲁⲱⲑ: ⲡ̀ⲗⲏⲣⲏⲥ ⲟ̀ ⲟⲩⲣⲁⲛⲟⲥ ⲕⲉ ⲏ̀ ⲅⲏ ⲧⲏⲥ ⲁ̀ⲅⲓⲁⲥ ⲥⲟⲩ ⲇⲟⲝⲏⲥ.',
          'Holy, Holy, Holy: Lord of Hosts: Heaven and earth are full of Your holy glory.',
          'قدوس قدوس قدوس. رب الصباؤوت. السماء والأرض مملوءتان. من مجدك الأقدس.')
MERCY = R('Ⲙⲁⲣⲉ ⲡⲉⲕⲛⲁⲓ ⲛⲉⲙ ⲧⲉⲕϩⲓⲣⲏⲛⲏ ⲟⲓ ⲛ̀ⲥⲟⲃⲧ ⲙ̀ⲡⲉⲕⲗⲁⲟⲥ.', 'May Your mercy and Your peace be a fortress to Your people.', 'فلتكن رحمتك وسلامك حصنا لشعبك.')
BLESS = {  # Alleluia line of the saints' Watos, by the season of the year
    'waters': R('Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ̀. Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ̀. Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ̀: ⲥ̀ⲙⲟⲩ ⲉ̀ⲛⲓⲙⲱⲟⲩ ⲙ̀ⲫ̀ⲓⲁⲣⲟ.', 'Alleluia. Alleluia. Alleluia: bless the waters of the river.', 'هلليلويا. هلليلويا. هلليلويا. بارك مياه النهر.'),
    'seeds': R('Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ̀. Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ̀. Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ̀: ⲥ̀ⲙⲟⲩ ⲉ̀ⲛⲓⲥⲓϯ ⲛⲉⲙ ⲛⲓⲥⲓⲙ.', 'Alleluia. Alleluia. Alleluia: bless the seeds and the herbs.', 'هلليلويا. هلليلويا. هلليلويا. بارك الزروع والعشب.'),
    'air': R('Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ̀. Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ̀. Ⲁⲗⲗⲏⲗⲟⲩⲓⲁ̀: ⲥ̀ⲙⲟⲩ ⲉ̀ⲛⲓⲁⲏⲣ ⲛ̀ⲧⲉ ⲧ̀ⲫⲉ.', 'Alleluia. Alleluia. Alleluia: bless the air of heaven.', 'هلليلويا. هلليلويا. هلليلويا. بارك أهوية السماء.'),
}
ADAM = lambda n: {'kind': 'heading', 'en': f'Aspasmos Adam — {n}', 'ar': f'الأسبسمس الآدام — {AR_N[n]}'}
WATOS = lambda n: {'kind': 'heading', 'en': f'Aspasmos Watos — {n}', 'ar': f'الأسبسمس الواطس — {AR_N[n]}'}
AR_N = {'First Sunday of Kiahk': 'الأحد الأول من كيهك', 'Second Sunday of Kiahk': 'الأحد الثاني من كيهك',
        'Third Sunday of Kiahk': 'الأحد الثالث من كيهك', 'Fourth Sunday of Kiahk': 'الأحد الرابع من كيهك'}
SRC = {'kind': 'rubric', 'en': 'From the Rites of the Fast of Nativity and the Month of Kiahk.', 'ar': 'من طقس صوم الميلاد وشهر كيهك.'}

kiahk = {
 '1': [ADAM('First Sunday of Kiahk'),
       R('Ⲍⲁⲭⲁⲣⲓⲁⲥ ⲡⲓⲟⲩⲏⲃ ⲡ̀ϣⲏⲣⲓ ⲙ̀Ⲃⲁⲣⲁⲭⲓⲁⲥ ⲉϥⲭⲏ ϧⲉⲛ ⲡⲓⲉⲣⲫⲉⲓ: ⲉϥⲧⲁⲗⲉ ⲟⲩⲥ̀ⲑⲟⲓⲛⲟⲩϥⲓ ⲉ̀ⲡ̀ϣⲱⲓ.', 'Zechariah the priest, the son of Barachias, was in the temple, offering up incense.', 'زكريا الكاهن ابن براخيا فيما هو في الهيكل يرفع البخور.'),
       R('Ⲉⲧⲁϥⲛⲁⲩ ⲉ̀ⲡⲓⲟⲩⲱⲓⲛⲓ: ⲉⲧⲭⲏ ϧⲉⲛ ⲡⲉϥϩⲟ ⲁϥⲉⲣϩⲟϯ ⲟⲩⲟϩ ⲁϥϩⲉⲓ ϧⲁⲣⲁⲧⲟⲩ ⲛ̀ⲛⲉϥϭⲁⲗⲁⲩϫ.', 'When he saw the light, which was before his face, he was terrified and fell down, under his feet.', 'لما رأى النور الكائن في وجهه خاف وسقط تحت رجليه.'),
       WATOS('First Sunday of Kiahk'),
       R('Ⲅⲁⲃⲣⲓⲏⲗ ⲡⲓⲁⲅⲅⲉⲗⲟⲥ ⲁϥϩⲓϣⲉⲛⲛⲟⲩϥⲓ ⲛ̀ϯⲡⲁⲣⲑⲉⲛⲟⲥ: ϫⲉ ⲭⲉⲣⲉ ⲑⲏⲉⲑⲙⲉϩ ⲛ̀ϩ̀ⲙⲟⲧ: ⲟⲩⲟϩ Ⲡ̀ϭⲟⲓⲥ ϣⲟⲡ ⲛⲉⲙⲉ.', 'Gabriel the angel announced to the Virgin: “Hail to you, O full of grace: the Lord is with you.”', 'غبريال الملاك بشر العذراء قائلاً: افرحي يا ممتلئة نعمة الرب معك.'),
       R('Ⲧⲉⲣⲉⲉ̀ⲣⲃⲟⲕⲓ ⲟⲩⲟϩ ⲛ̀ⲧⲉⲙⲓⲥⲓ ⲛ̀ⲟⲩϣⲏⲣⲓ: ⲉⲩⲉ̀ⲙⲟⲩϯ ⲉ̀ⲡⲉϥⲣⲁⲛ ϫⲉ Ⲓⲏⲥⲟⲩⲥ: ⲁⲥⲉⲣⲟⲩⲱ ⲛ̀ϫⲉ ϯⲥⲁⲃⲉ: ϫⲉ ⲡⲉⲧϩⲛⲁⲕ Ⲡ̀ϭⲟⲓⲥ ⲙⲁⲣⲉϥϣⲱⲡⲓ.', '“You will conceive and give birth to a Son: He will be named Jesus”: so the wise one answered: “Let it be according to Your will, O Lord.”', 'ستحبلين وتلدين ابناً ويدعى اسمه يسوع. فأجابت الحكيمة: لتكن مشيئتك يا رب.'),
       ALLEL, AGIOS],
 '2': [ADAM('Second Sunday of Kiahk'),
       R('Ⲛ̀ⲑⲟⲕ ⲟⲛ ⲁⲕϩⲱⲗ: ϣⲁ ⲑⲏⲉⲑⲟⲩⲁⲃ Ⲙⲁⲣⲓⲁ ⲁⲕϩⲓϣⲉⲛⲛⲟⲩϥⲓ ⲛⲁⲥ: ⲙ̀ⲫ̀ⲣⲁϣⲓ ⲙ̀ⲡⲓⲕⲟⲥⲙⲟⲥ.', 'You also flew to Saint Mary, and announced to her the joy of the world.', 'أنت أيضاً طرت إلى القديسة مريم، وبشرتها بفرح العالم.'),
       R('Ⲟⲩⲟϩ ⲁⲕⲱϣ ⲉ̀ⲃⲟⲗ ⲉ̀ⲣⲟⲥ ϧⲉⲛ ⲟⲩⲥ̀ⲙⲏ ⲛ̀ⲑⲉⲗⲏⲗ: ϫⲉ ⲭⲉⲣⲉ ⲑⲏⲉⲑⲙⲉϩ ⲛ̀ϩ̀ⲙⲟⲧ Ⲡ̀ϭⲟⲓⲥ ϣⲟⲡ ⲛⲉⲙⲉ.', 'And proclaimed to her in a voice of joy saying, “Hail to you, O full of grace, the Lord is with you.”', 'وصرخت إليها بصوت التهليل قائلاً: السلام لك يا ممتلئة نعمة، الرب معك.'),
       WATOS('Second Sunday of Kiahk'),
       R('Ⲡⲓⲁⲅⲅⲉⲗⲟⲥ ⲉⲑⲟⲩⲁⲃ Ⲅⲁⲃⲣⲓⲏⲗ: ⲁϥϩⲓϣⲉⲛⲛⲟⲩϥⲓ ⲛ̀ϯⲠⲁⲣⲑⲉⲛⲟⲥ: ⲙⲉⲛⲉⲛⲥⲁ ⲡⲓⲁⲥⲡⲁⲥⲙⲟⲥ ⲁϥⲧⲁϫⲣⲟ ⲙ̀ⲙⲟⲥ ϧⲉⲛ ⲡⲉϥⲥⲁϫⲓ.', 'Gabriel the holy angel announced to the Virgin, and after the greeting he strengthened her, saying:', 'الملاك المقدس غبريال بشّر العذراء، وبعد السلام قوّاها بقوله:'),
       R('Ϫⲉ ⲙ̀ⲡⲉⲣⲉⲣϩⲟϯ Ⲙⲁⲣⲓⲁⲙ: ⲁ̀ⲣⲉϫⲓⲙⲓ ⲅⲁⲣ ⲛ̀ⲟⲩϩ̀ⲙⲟⲧ: ϧⲁⲧⲉⲛ Ⲫⲛⲟⲩϯ ϩⲏⲡⲡⲉ ⲅⲁⲣ ⲧⲉⲣⲉⲉ̀ⲣⲃⲟⲕⲓ: ⲟⲩⲟϩ ⲛ̀ⲧⲉⲙⲓⲥⲓ ⲛ̀ⲟⲩϢⲏⲣⲓ.', '“Do not be afraid, Mary, for you have found favour with God; behold, you will conceive and bring forth a Son.”', 'لا تخافي يا مريم لأنك وجدت نعمة عند الله. ها ستحبلين وتلدين ابناً.'),
       ALLEL, AGIOS],
 '3': [{'kind': 'rubric', 'en': 'Aspasmos Adam for the Third Sunday: “Rejoice O Mary” (the annual Aspasmos above).', 'ar': 'الأسبسمس الآدام للأحد الثالث: "افرحي يا مريم" (الأسبسمس السنوي أعلاه).'},
       WATOS('Third Sunday of Kiahk'),
       R('Ⲟⲩⲟϩ Ⲍⲁⲭⲁⲣⲓⲁⲥ ⲡⲓⲟⲩⲏⲃ ⲛ̀ⲑⲟⲕ ⲁⲕϩⲓϣⲉⲛⲛⲟⲩϥⲓ ⲛⲁϥ ϧⲉⲛ ⲡ̀ϫⲓⲛⲙⲓⲥⲓ ⲙ̀ⲡⲓⲡ̀ⲣⲟⲇⲣⲟⲙⲟⲥ Ⲓⲱⲁⲛⲛⲏⲥ ⲡⲓⲣⲉϥϯⲱ̀ⲙⲥ.', 'And you also announced the birth of the forerunner John the Baptist to Zechariah the priest.', 'وزكريا الكاهن أنت بشرته بميلاد السابق يوحنا المعمدان.'),
       ALLEL, AGIOS],
 '4': [ADAM('Fourth Sunday of Kiahk'),
       R('Ⲟⲩⲟⲩⲱⲓⲛⲓ ⲡⲉ Ⲫⲛⲟⲩϯ: ⲉϥϣⲟⲡ ϧⲉⲛ ⲡⲓⲟⲩⲱⲓⲛⲓ: ϩⲁⲛⲁⲅⲅⲉⲗⲟⲥ ⲛ̀ⲟⲩⲱⲓⲛⲓ ⲉ̀ⲧⲉⲣϩⲩⲙⲛⲟⲥ ⲉ̀ⲣⲟϥ.', 'God is light, and dwells in light, and the angels of light praise Him.', 'الله هو نور وساكن في نور، وملائكة النور تسبحه.'),
       R('Ⲁ̀ⲡⲓⲟⲩⲱⲓⲛⲓ ϣⲁⲓ ⲉ̀ⲃⲟⲗ ϧⲉⲛ Ⲙⲁⲣⲓⲁ: Ⲉⲗⲓⲥⲁⲃⲉⲧ ⲙⲓⲥⲓ ⲙ̀ⲡⲓⲡ̀ⲣⲟⲇⲣⲟⲙⲟⲥ.', 'The Light shone from Mary, and Elizabeth gave birth to the forerunner.', 'النور أشرق من مريم وأليصابات ولدت السابق.')],
}
for k in kiahk: kiahk[k].insert(0, SRC)

dc = json.load(open(os.path.join(D, 'deacon.json')))
sr = [s for s in dc['sections'] if s['id'] == 'dc-seasonal-responses'][0]['rows']
def take(i, name_en, name_ar):
    out = [{'kind': 'heading', 'en': 'Aspasmos Adam — ' + name_en, 'ar': 'الأسبسمس الآدام — ' + name_ar}]
    for r in sr[i + 1:]:
        if r.get('kind') == 'heading' or (r.get('en') or '').lstrip().startswith('- '): break
        out.append({k: v for k, v in r.items() if k in ('kind', 'en', 'cop', 'ar', 'cop_lat')})
    return out
seasons = {
    'nativity': take(114, 'Nativity', 'الميلاد'),
    'lent': take(232, 'Great Lent', 'الصوم الكبير'),
    'resurrection': take(341, 'the Resurrection', 'القيامة'),
    'ascension': take(381, 'the Ascension', 'الصعود'),
    'pentecost': take(442, 'Pentecost', 'العنصرة'),
}
ap = json.load(open(os.path.join(D, 'apostles.json')))
def ap_rows(sid, a, b):
    rows = [x for x in ap['sections'] if x['id'] == sid][0]['rows'][a:b]
    return [{k: v for k, v in r.items() if k in ('kind', 'en', 'cop', 'ar')} for r in rows]
FIX = {  # the deacon's book interleaves transliteration with the English in these two
    'For you do not desire': ('For You do not desire the death of the sinner, but that he should repent and his soul live. Restore us, O God, to Your salvation, and deal with us according to Your goodness.', 'لأنك لا تشاء موت الخاطئ مثل أن يرجع وتحيا نفسه. ردنا يا الله إلى خلاصك، وعاملنا كصلاحك.'),
    'Come to us today': ('Come to us today, O our Master Christ, and enlighten us with Your most high divinity. Send upon us this great grace of Your Holy Spirit, the Paraclete.', 'تعال إلينا اليوم يا سيدنا المسيح، وأنر علينا بلاهوتك العالي. أرسل علينا هذه النعمة العظيمة، نعمة روحك القدوس المعزي.'),
}
for rows in seasons.values():
    for r in rows:
        for k, (en, ar) in FIX.items():
            if (r.get('en') or '').startswith(k): r['en'] = en; r['ar'] = ar; r.pop('cop_lat', None)
        if r.get('en', '').startswith('All souls are joyous'): r['en'] = 'All souls rejoice and sing with the angels, praising Christ the King.'; r['ar'] = 'كل النفوس تفرح وتتهلل مع الملائكة مسبحين المسيح الملك.'
        if r.get('en', '').startswith('Proclaiming and saying: ‘Glory'): r['en'] = 'Proclaiming and saying: “Glory to God in the highest, and on earth peace, goodwill toward men.”'; r['ar'] = 'صارخين قائلين: المجد لله في الأعالي، وعلى الأرض السلام، وفي الناس المسرة.'
        if r.get('en', '').startswith('Christ our God has risen from the dead : He was'): r['ar'] = 'المسيح إلهنا قام من الأموات، وهو باكورة الراقدين. من أجل هذا نمجده صارخين قائلين: مبارك أنت يا ربي يسوع لأنك قمت وخلصتنا.'
        if r.get('en', '').startswith('Christ our God has risen from the dead : and ascended'): r['ar'] = 'المسيح إلهنا قام من الأموات، وصعد إلى السموات، وجلس عن يمين أبيه.'
        if r.get('en', '').startswith('(‘That we may praise you’'): r['en'] = 'Then: “That we may praise You with the Cherubim and the Seraphim…”'; r['ar'] = 'ثم: "لكي نسبحك مع الشاروبيم والسارافيم..."'
for k in ('lent', 'pentecost', 'nativity'):
    seasons[k].append({'kind': 'rubric', 'en': 'Then: “That we may praise You with the Cherubim and the Seraphim…”', 'ar': 'ثم: "لكي نسبحك مع الشاروبيم والسارافيم..."'})
for k in ('apostles-fast', 'apostles'):
    for r in seasons.get(k, []):
        if r.get('kind') == 'heading': r['en'] = r['en'].replace(' )', '').replace(' ”)', '”'); r['ar'] = r.get('ar', '').rstrip(')').rstrip() + (')' if '(' in r.get('ar', '') else '')
seasons['apostles-fast'] = ap_rows('apo-1', 94, 105)
seasons['apostles'] = ap_rows('apo-2', 117, 127)
import re
for k in ('apostles-fast', 'apostles'):
    for r in seasons[k]:
        if r.get('kind') == 'heading':
            r['en'] = re.sub(r'\s*\)\s*$', '', r['en']).replace('“Nenio] `n`apoctoloc”', '“Our fathers the Apostles”').replace('“Nenio] e;ouab”', '“Our holy fathers”')
            r['ar'] = re.sub(r'\s*\($', '', r.get('ar', '').strip()) + (')' if r.get('ar', '').count('(') > r.get('ar', '').count(')') else '')

# The seasonal Aspasmos Watos (and the Adam of feasts not covered above) from the deacon's book of chants
bc = [x for x in dc['sections'] if x['id'] == 'book-chants'][0]['rows']
def chant(i, kind, name_en, name_ar):
    assert bc[i].get('kind') == 'heading' and 'Aspasmos' in bc[i]['en'], (i, bc[i].get('en'))
    out = [{'kind': 'heading', 'en': 'Aspasmos ' + kind + ' — ' + name_en, 'ar': 'الأسبسمس ' + ('الآدام' if kind == 'Adam' else 'الواطس') + ' — ' + name_ar}]
    for r in bc[i + 1:]:
        if r.get('kind') == 'heading': break
        if r.get('en', '').startswith('Holy, holy, holy'): out.append(dict(AGIOS)); continue
        out.append({k: v for k, v in r.items() if k in ('kind', 'en', 'cop', 'ar', 'ar_lat')})
    return out
seasons['nativity'] += chant(221, 'Watos', 'Nativity', 'الميلاد')
seasons['lent'] += chant(481, 'Watos', 'Great Lent', 'الصوم الكبير')
seasons['resurrection'] += chant(603, 'Watos', 'the Resurrection', 'القيامة')
seasons['ascension'] += chant(656, 'Watos', 'the Ascension', 'الصعود')
seasons['pentecost'] += chant(699, 'Watos', 'Pentecost', 'العنصرة')
seasons['nayrouz'] = chant(29, 'Adam', 'the Nayrouz', 'النيروز') + chant(32, 'Watos', 'the Nayrouz', 'النيروز')
seasons['cross'] = chant(72, 'Adam', 'the Feast of the Cross', 'عيد الصليب') + chant(74, 'Watos', 'the Feast of the Cross', 'عيد الصليب')
seasons['theophany'] = chant(275, 'Adam', 'Theophany', 'الغطاس') + chant(278, 'Watos', 'Theophany', 'الغطاس')
seasons['mary'] = chant(755, 'Watos', 'Saint Mary', 'السيدة العذراء')

out = {'kiahk': kiahk, 'seasons': seasons, 'common': {'allel': ALLEL, 'agios': AGIOS, 'mercy': MERCY, 'bless': BLESS}}
json.dump(out, open(os.path.join(D, 'aspasmos.json'), 'w'), ensure_ascii=False, indent=0)
print({k: len(v) for k, v in seasons.items()})
