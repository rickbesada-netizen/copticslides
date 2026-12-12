"""data/saint-hymns.json: Coptic-first templates the app fills with each saint's name to compose
Aspasmos Adam & Watos, praxis and gospel responses and a melody for every saint of the Synaxarium.
{C}/{E}/{A} = the saint's name phrase in Coptic / English / Arabic. Variants: m (one man), f (one woman), p (several)."""
import json, os
D = os.path.join(os.path.dirname(__file__), '..', '..', 'data')
T = lambda cop, en, ar: {'cop': cop, 'en': en, 'ar': ar}
H = {'m': 'Ⲭⲉⲣⲉ ⲛⲁⲕ', 'f': 'Ⲭⲉⲣⲉ ⲛⲉ', 'p': 'Ⲭⲉⲣⲉ ⲛⲱⲧⲉⲛ'}
R = {'m': 'ⲫⲏⲉⲧⲁϥ', 'f': 'ⲑⲏⲉⲧⲁⲥ', 'p': 'ⲛⲏⲉⲧⲁⲩ'}
AH = {'m': 'السلام لك يا {A}، الذي', 'f': 'السلام لكِ يا {A}، التي', 'p': 'السلام لكم يا {A}، الذين'}
# category stanza: Coptic tail after the relative prefix; English tail; Arabic verb (m, f, p) + rest
CAT = {
 'martyr': ('ϭⲓ ⲙ̀ⲡⲓⲭ̀ⲗⲟⲙ ⲛ̀ⲧⲉ ⲡⲓⲙⲁⲣⲧⲩⲣⲓⲟⲛ ⲉⲑⲃⲉ ⲫ̀ⲣⲁⲛ ⲙ̀Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ.', 'who received the crown of martyrdom for the name of Christ.', ('نال', 'نالت', 'نالوا'), 'إكليل الشهادة من أجل اسم المسيح.'),
 'pope': ('ⲁ̀ⲙⲟⲛⲓ ⲙ̀ⲡⲓⲟ̀ϩⲓ ⲛ̀ⲧⲉ Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ ϧⲉⲛ ⲟⲩⲙⲉⲑⲙⲏⲓ.', 'who shepherded the flock of Christ in truth.', ('رعى', 'رعت', 'رعوا'), 'رعية المسيح بالحق.'),
 'bishop': ('ⲁ̀ⲙⲟⲛⲓ ⲙ̀ⲡⲓⲟ̀ϩⲓ ⲛ̀ⲧⲉ Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ ϧⲉⲛ ⲟⲩⲙⲉⲑⲙⲏⲓ.', 'who shepherded the flock of Christ in truth.', ('رعى', 'رعت', 'رعوا'), 'رعية المسيح بالحق.'),
 'apostle': ('ϩⲓⲱⲓϣ ϧⲉⲛ ⲡⲓⲉⲩⲁⲅⲅⲉⲗⲓⲟⲛ ⲛ̀ⲧⲉ Ⲓⲏⲥⲟⲩⲥ Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ.', 'who preached the Gospel of Jesus Christ.', ('كرز', 'كرزت', 'كرزوا'), 'بإنجيل يسوع المسيح.'),
 'prophet': ('ⲥⲁϫⲓ ϧⲉⲛ ⲡⲓⲡ̀ⲛⲉⲩⲙⲁ ⲉⲑⲟⲩⲁⲃ.', 'who spoke by the Holy Spirit.', ('تكلم', 'تكلمت', 'تكلموا'), 'بالروح القدس.'),
 'monk': ('ϫⲉⲕ ⲡⲓⲇ̀ⲣⲟⲙⲟⲥ ⲉ̀ⲃⲟⲗ ϧⲉⲛ ⲟⲩⲛⲏⲥⲧⲓⲁ ⲛⲉⲙ ⲟⲩⲡ̀ⲣⲟⲥⲉⲩⲭⲏ.', 'who finished the course in fasting and prayer.', ('أكمل', 'أكملت', 'أكملوا'), 'السعي بالصوم والصلاة.'),
 'saint': ('ϫⲉⲕ ⲡⲓⲇ̀ⲣⲟⲙⲟⲥ ⲉ̀ⲃⲟⲗ ϧⲉⲛ ⲟⲩⲛⲁϩϯ ⲛⲉⲙ ⲟⲩⲁ̀ⲅⲁⲡⲏ.', 'who finished the course in faith and love.', ('أكمل', 'أكملت', 'أكملوا'), 'السعي بالإيمان والمحبة.'),
}
def cat_stanza(cat, g):
    if cat == 'angel':
        rel = 'ⲛⲏⲉⲧⲟ̀ϩⲓ ⲉ̀ⲣⲁⲧⲟⲩ' if g == 'p' else 'ⲫⲏⲉⲧⲟ̀ϩⲓ ⲉ̀ⲣⲁⲧϥ'
        return T(H[g] + ' ⲱ̀ {C}: ' + rel + ' ⲙ̀ⲡⲉⲙ̀ⲑⲟ ⲙ̀Ⲫⲛⲟⲩϯ.', 'Hail to you, O {E}, who stand' + ('' if g == 'p' else 's') + ' before God.',
                 ('السلام لكم يا {A}، القائمين' if g == 'p' else 'السلام لك يا {A}، القائم') + ' أمام الله.')
    c, e, v, a = CAT[cat]; i = 'mfp'.index(g)
    return T(H[g] + ' ⲱ̀ {C}: ' + R[g] + c, 'Hail to you, O {E}, ' + e, AH[g] + ' ' + v[i] + ' ' + a)
out = {'cat': {c: {g: cat_stanza(c, g) for g in 'mfp'} for c in list(CAT) + ['angel']},
 'tobh': {g: T('Ⲧⲱⲃϩ ⲉ̀Ⲡ̀ϭⲟⲓⲥ ⲉ̀ϩ̀ⲣⲏⲓ ⲉ̀ϫⲱⲛ ⲱ̀ {C}: ⲛ̀ⲧⲉϥⲭⲁ ⲛⲉⲛⲛⲟⲃⲓ ⲛⲁⲛ ⲉ̀ⲃⲟⲗ.', 'Pray to the Lord on our behalf, O {E}, that He may forgive us our sins.',
              {'m': 'اطلب', 'f': 'اطلبي', 'p': 'اطلبوا'}[g] + ' من الرب عنا يا {A}، ليغفر لنا خطايانا.') for g in 'mfp'},
 'ari': {g: T(H[g] + ' ⲱ̀ {C}: ⲁ̀ⲣⲓⲡ̀ⲣⲉⲥⲃⲉⲩⲓⲛ ⲉ̀ϩ̀ⲣⲏⲓ ⲉ̀ϫⲱⲛ: ⲛ̀ⲧⲉϥⲭⲁ ⲛⲉⲛⲛⲟⲃⲓ ⲛⲁⲛ ⲉ̀ⲃⲟⲗ.', 'Hail to you, O {E}: intercede on our behalf, that He may forgive us our sins.',
             {'m': 'السلام لك يا {A}، اشفع', 'f': 'السلام لكِ يا {A}، اشفعي', 'p': 'السلام لكم يا {A}، اشفعوا'}[g] + ' فينا ليغفر لنا خطايانا.') for g in 'mfp'},
 'hiten': T('Ϩⲓⲧⲉⲛ ⲛⲓⲡ̀ⲣⲉⲥⲃⲓⲁ ⲛ̀ⲧⲉ {C}: Ⲡ̀ϭⲟⲓⲥ ⲁ̀ⲣⲓϩ̀ⲙⲟⲧ ⲛⲁⲛ ⲙ̀ⲡⲓⲭⲱ ⲉ̀ⲃⲟⲗ ⲛ̀ⲧⲉ ⲛⲉⲛⲛⲟⲃⲓ.', 'Through the intercessions of {E}, O Lord, grant us the forgiveness of our sins.', 'بشفاعات {A}، يا رب أنعم لنا بمغفرة خطايانا.'),
 'feast': T('Ⲙⲁⲣⲉⲛϩⲱⲥ ⲉ̀Ⲫⲛⲟⲩϯ ϧⲉⲛ ⲡⲓⲉ̀ϩⲟⲟⲩ ⲛ̀ϣⲁⲓ ⲛ̀ⲧⲉ {C}.', 'Let us praise God on the feast of {E}.', 'فلنسبح الله في عيد {A}.'),
 'wonder': T('Ⲟⲩϣ̀ⲫⲏⲣⲓ ⲡⲉ Ⲫⲛⲟⲩϯ ϧⲉⲛ ⲛⲏⲉⲑⲟⲩⲁⲃ ⲛ̀ⲧⲁϥ: Ⲫⲛⲟⲩϯ ⲙ̀Ⲡⲓⲥ̀ⲣⲁⲏⲗ.', 'God is wonderful in His saints, the God of Israel.', 'عجيب هو الله في قديسيه، إله إسرائيل.'),
 'hina': T('Ϩⲓⲛⲁ ⲛ̀ⲧⲉⲛϩⲱⲥ ⲉ̀ⲣⲟⲕ: ⲛⲉⲙ ⲛⲓⲭⲉⲣⲟⲩⲃⲓⲙ ⲛⲉⲙ ⲛⲓⲥⲉⲣⲁⲫⲓⲙ: ⲉⲛⲱϣ ⲉ̀ⲃⲟⲗ ⲉⲛϫⲱ ⲙ̀ⲙⲟⲥ.', 'That we may praise You with the Cherubim and the Seraphim, proclaiming and saying:', 'لكي نسبحك مع الشاروبيم والسارافيم صارخين قائلين:'),
 'chouab': T('Ϫⲉ ⲭ̀ⲟⲩⲁⲃ ⲭ̀ⲟⲩⲁⲃ ⲭ̀ⲟⲩⲁⲃ: Ⲡϭⲟⲓⲥ ⲡⲓⲡⲁⲛⲧⲟⲕⲣⲁⲧⲱⲣ: ⲧ̀ⲫⲉ ⲛⲉⲙ ⲡ̀ⲕⲁϩⲓ ⲙⲉϩ ⲉ̀ⲃⲟⲗ: ϧⲉⲛ ⲡⲉⲕⲱ̀ⲟⲩ ⲛⲉⲙ ⲡⲉⲕⲧⲁⲓⲟ̀.', 'Holy, holy, holy, O Lord the Pantocrator: heaven and earth are full of Your glory and Your honour.', 'قدوس قدوس قدوس، أيها الرب ضابط الكل، السماء والأرض مملوءتان من مجدك وكرامتك.'),
 'note': {'en': 'Composed for this saint in the Coptic pattern of the Church’s hymns for the saints (Coptic first, then translated). Not from a service book — review with your church before use.',
          'ar': 'مؤلف لهذا القديس بالقبطية على نمط ألحان القديسين في الكنيسة، ثم مترجم. ليس من كتاب طقسي — يرجى المراجعة مع كنيستك قبل الاستخدام.'},
}
json.dump(out, open(os.path.join(D, 'saint-hymns.json'), 'w'), ensure_ascii=False, indent=0)
print('ok')
