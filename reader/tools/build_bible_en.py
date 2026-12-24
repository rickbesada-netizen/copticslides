"""English Bible text for the day's readings: the World English Bible (public domain), from the npm package 'world-english-bible'.
The whole Bible (Old and New Testaments), in the same shape as bible-ar. The divine name is written "the Lord", as it is prayed in church.
usage: build_bible_en.py PACKAGE_JSON_DIR"""
import glob, json, os, re, sys
src, out = sys.argv[1], 'reader/data/bible-en'; os.makedirs(out, exist_ok=True)
NT = 'Matthew Mark Luke John Acts Romans 1_Corinthians 2_Corinthians Galatians Ephesians Philippians Colossians 1_Thessalonians 2_Thessalonians 1_Timothy 2_Timothy Titus Philemon Hebrews James 1_Peter 2_Peter 1_John 2_John 3_John Jude Revelation'.split()
total = 0
OT = 'Genesis Exodus Leviticus Numbers Deuteronomy Joshua Judges Ruth 1_Samuel 2_Samuel 1_Kings 2_Kings 1_Chronicles 2_Chronicles Ezra Nehemiah Esther Job Proverbs Ecclesiastes Song_of_Solomon Isaiah Jeremiah Lamentations Ezekiel Daniel Hosea Joel Amos Obadiah Jonah Micah Nahum Habakkuk Zephaniah Haggai Zechariah Malachi'.split()
ALL = sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(src, '*.json')))
NAME = {f: f for f in ALL}
for b in [x for x in json.load(open('reader/data/bible-ar/index.json', encoding='utf-8'))] if False else ['Psalms'] + NT + OT:
    ch = {}
    for x in json.load(open(os.path.join(src, b.replace('_', '').lower().replace('songofsolomon','songofsolomon') + '.json'), encoding='utf-8')):
        if x['type'] in ('paragraph text', 'line text'): ch.setdefault(x['chapterNumber'], {}).setdefault(x['verseNumber'], []).append(x['value'].strip())
    res = []
    for c in range(1, max(ch) + 1):
        vs = []
        for v in range(1, max(ch[c]) + 1):
            t = re.sub(r'\s+', ' ', ' '.join(ch[c].get(v, []))).strip()
            t = re.sub(r'(^|[.!?;:][”’]?\s+|[“‘])Yahweh(?= (my|our) God,|, )', r'\1O Lord', t)
            t = re.sub(r'(^|[.!?][”’]?\s+|[“‘])Yahweh', r'\1The Lord', t)
            t = re.sub(r'\b(O|Oh) Yahweh', r'\1 Lord', t)
            t = re.sub(r'(?<=, )Yahweh(?=[,.!?;:])', 'Lord', t)
            t = t.replace('O Lord, our God, will cut', 'The Lord, our God, will cut')
            t = t.replace('Yahweh', 'the Lord').replace('the the Lord', 'the Lord')
            t = re.sub(r'\bYah\b', 'the Lord', t); vs.append(t); total += bool(t)
        res.append(vs)
    if b == 'Romans': res[15][24:] = res[13][23:]; del res[13][23:]           # it prints the closing doxology after 14:23
    json.dump({'book': b.replace('_', ' '), 'chapters': res}, open(f'{out}/{b}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(total, 'verses')
