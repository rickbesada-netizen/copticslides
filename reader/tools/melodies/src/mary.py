CHAPTER = ('mary', 'The Holy Mother of God Saint Mary', 'والدة الإله القديسة مريم')
MEL = []
_MARY = {'keys': ['maryfast'], 'md': [[901, 901], [403, 403], [521, 521], [1216, 1216], [1021, 1021], [724, 724]] + [[m * 100 + 21, m * 100 + 21] for m in range(1, 13)]}
MEL.append(dict(id='bm-mary-hail1', en='Hail to You, O Mary (1): Melody for the Feasts of Saint Mary', ar='السلام لك يا مريم: تمجيد لأعياد العذراء مريم', when=_MARY, copy=('glorifications.json', 'glor-mary', 386)))
MEL.append(dict(id='bm-mary-hail2', en='Hail to You, O Mary (2): Another Melody for the Feasts of Saint Mary', ar='السلام لك يا مريم: تمجيد آخر لأعياد العذراء مريم', when=_MARY, copy=('glorifications.json', 'glor-mary', 389)))
_MARY['keys'] = ['maryfast', 'maryfeast']
MEL.append(dict(id='bm-mary-light', en='O Mother of Light: Hymn for the Feasts of Saint Mary', ar='يا أم النور: لحن لأعياد العذراء مريم', when=_MARY, copy=('deacon.json', 'book-chants', 769)))
MEL.append(dict(id='bm-mary-tenstrings', en='Today the Virgin (Ⲁ ⲧⲁⲓⲡⲁⲣⲑⲉⲛⲟⲥ): Hymn of the Ten Strings', ar='لحن العشرة أوتار: آ تي بارثينوس', when=_MARY, copy=('deacon.json', 'book-chants', 778)))
MEL.append(dict(id='bm-mary-anoknim', en='Who Am I (Ⲁⲛⲟⲕ ⲛⲓⲙ): Hymn for the Feasts of Saint Mary', ar='أنوك نيم: لحن لأعياد العذراء', when=_MARY, copy=('deacon.json', 'book-chants', 757)))
MEL.append(dict(id='bm-mary-intercede', en='Intercede for Us, O Mary: Distribution Melody for the Feasts of Saint Mary', ar='اشفعي فينا يا مريم: مديح لتوزيع سائر أعياد العذراء', when=_MARY,
  rubric=('Sung during the Distribution, in the annual tune.', 'يقال أثناء التوزيع باللحن السنوي'),
  refrain=('اشفعي فينا يا مريم', 'Intercede for us, O Mary.'), every=1,
  verses=[
   ("أول ما أبدي أسبح الإله\nتعالى لا ربَّ سواه\nوأمدح مريم البكر الفتاة", "First I begin by praising God,\nthe Most High; there is no Lord but Him;\nand I praise Mary, the virgin maiden."),
   ("السلام لكِ يا بدء السرور\nيا من اشتملتِ ببهي النور\nوحملتِ الحي غير المنظور", "Peace to you, O beginning of joy,\nyou who were clothed in radiant light\nand carried the Living One, the Unseen."),
   ("بتول نقية شريفة النسب\nمن سبط نقي طاهر منتخب\nشفاعتكِ قوية تزيل الغضب", "A pure virgin of noble descent,\nfrom a pure and chosen tribe;\nyour strong intercession takes away wrath."),
   ("تهللتِ بفرح جزيل\nوحملتِ في أحشاكِ سر جليل\nيا مرهم شافي لكل عليل", "You rejoiced with great joy\nand carried in your womb a great mystery,\nO healing balm for everyone who is sick."),
   ("جميع الألسن بالتفريح\nيطوبونكِ يا أم المسيح\nوأنا الخاطئ أصرخ وأصيح", "All tongues, with gladness,\ncall you blessed, O Mother of Christ,\nand I, the sinner, cry out aloud."),
   ("جئتكِ حباً وأنتِ تعلمي بي\nأكثر من ناسي وأهلي وأحبابي\nوإن ضربوا القرعة أنتِ منابي", "I come to you in love, and you know me\nbetter than my people, my family and my loved ones;\nif lots are cast, you are my portion."),
   ("خاطري طول عمري وحياتي\nأكون مادحكِ كل أوقاتي\nلتكوني عوني عند مماتي", "My heart's wish, all my life long,\nis to praise you at all times,\nthat you may help me when I die."),
   ("درة ثمينة واسمكِ غالي\nيا خدراً طاهراً يتلالى\nأنتِ ربحي ورأس مالي", "A precious pearl, and your name is dear,\nO pure bridal chamber shining bright;\nyou are my gain and all my wealth."),
   ("روايحكِ زكية تفوق الأطياب\nوعصيركِ أحلى من كل شراب\nيروي ويزيل جميع الأتعاب", "Your fragrance is sweet above all perfumes,\nyour wine is sweeter than any drink;\nit refreshes and takes away all weariness."),
   ("زدتي وصفاً وشرفاً جليل\nعن كل نساء آل إسرائيل\nيا ويل من جحدكِ يصير ذليل", "You surpassed in praise and great honour\nall the women of the house of Israel;\nwoe to the one who denies you: he is brought low."),
   ("سماء ثانية جسدانية\nسميتي يا بكر نقية\nلأنكِ حملتِ رب البرية", "A second heaven in the flesh\nyou were named, O pure virgin,\nfor you carried the Lord of creation."),
   ("شرح فيكِ داود البار\nومدح فيكِ بصوت المزمار\nوالرب اشتهى حسنكِ واختار", "David the righteous spoke of you\nand praised you with the sound of the psaltery:\nthe Lord desired your beauty and chose you."),
   ("سبباً صرتِ لخلاص آدم\nبعد أن كان مأسور نادم\nصار وارث ملكوت دايم", "You became the cause of Adam's salvation:\nafter he had been a captive, full of regret,\nhe became heir of the everlasting kingdom."),
   ("اصطفاكِ إله عظيم معبود\nله التمجيد مع السجود\nوأوفانا الوعد الموعود", "The great God, who is worshipped, chose you;\nto Him be glory and worship;\nHe kept for us the promise He had made."),
   ("طوباكِ في كل الأجيال\nيا والدة الملك المتعال\nقد تشرف قدركِ بالكمال", "Blessed are you in all generations,\nO Mother of the King most high;\nyour worth was honoured to the full."),
   ("ظفرتِ بنعمة من عند الله\nكقول غبريال في بشراه\nوجدتِ دالة دون أصفياه", "You won grace from God,\nas Gabriel said in his good news;\nyou found favour above the chosen ones."),
   ("عليكِ شهدت جميع الآباء\nكل منهم قدم بإجابة\nوقد دعوكِ قبة وسحابة", "All the fathers bore witness to you,\neach of them giving his answer,\nand they called you a dome and a cloud."),
   ("غابت فيكِ كل الأفهام\nولا أمكنهم أن يصفوكِ بكلام\nحملتِ الإله كشبه غلام", "All understanding is lost in you;\nno one could describe you in words;\nyou carried God as a little child."),
   ("فقتِ مراتب كل الأبرار\nوتفضلتِ فوق المقدار\nطوباكِ يا أطهر الأطهار", "You surpassed the ranks of all the righteous\nand were raised beyond measure;\nblessed are you, purest of the pure."),
   ("قد صرتِ القصر البهي\nوحملتِ الإله غير المحوي\nومنكِ ظهر السر الخفي", "You became the radiant palace\nand carried God, whom nothing can contain;\nfrom you the hidden mystery appeared."),
   ("كملت أقوال الأنبياء\nوكل شهادات نبوية\nعن حبلكِ يا بكر نقية", "The words of the prophets were fulfilled,\nand every prophetic witness,\nabout your conceiving, O pure virgin."),
   ("لكِ يليق كل التعظيم\nيا مريم يا ابنة يواقيم\nتشبهتِ بخيمة إبراهيم", "All honour is fitting for you,\nO Mary, daughter of Joachim;\nyou were likened to Abraham's tent."),
   ("ماذا أدعوكِ يا مريم\nمنبر طاهر وعرش معظم\nوإن قلت الكرسي أنتِ أعظم", "What shall I call you, O Mary?\nA pure pulpit and an honoured throne;\nand if I say the seat, you are greater."),
   ("نعظمكِ مدى الأعمار\nنطوبكِ بفرح ووقار\nوبكِ صرنا أحرار", "We magnify you through all ages;\nwe call you blessed with joy and reverence;\nthrough you we were set free."),
   ("هدوءاً بطول الدوام\nيُعطى شعب البيعة بتمام\nليكونوا محفوظين بسلام", "May calm all life long\nbe given fully to the people of the Church,\nthat they may be kept in peace."),
   ("ويقرأ سلامه إليكِ يا بكر بتول\nمادحكِ المادح هذا القول\nجيريه لكي يكون مقبول", "Your servant who sings these words\nsends you his greeting, O virgin maiden;\nhelp him, that he may be accepted."),
   ("لاحظيني بشفاعتكِ يا عذراء\nيوم القيامة في الحشرة\nحتى أكون فايز بالنصرة", "Watch over me with your intercession, O Virgin,\non the day of resurrection, at the gathering,\nthat I may win the victory."),
   ("يا من قد أسموكِ الألباب\nسماء ثانية لرب الأرباب\nجيريني من نار وعذاب", "O you whom the wise have named\na second heaven of the Lord of lords,\nsave me from fire and torment."),
   ("والسلام لكِ يا أم الرحمة\nيا والدة الابن الكلمة\nطوباكِ يا مملوءة نعمة", "And peace to you, O Mother of mercy,\nO Mother of the Son, the Word;\nblessed are you, O full of grace."),
  ]))
