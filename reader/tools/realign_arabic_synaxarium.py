"""Check each day's Arabic Synaxarium (from OCR) against the English titles of that day and its
neighbours, by matching saints' names on a rough consonant skeleton; if the text clearly belongs to
the day before or after, move it there. Days that match no day are dropped (the app then falls back
to translating the English)."""
import json, os, re
D = os.path.join(os.path.dirname(__file__), '..', 'data')
AR = {'ب': 'b', 'پ': 'b', 'ت': 't', 'ث': 't', 'ط': 't', 'د': 'd', 'ذ': 'd', 'ض': 'd', 'ج': 'g', 'غ': 'g', 'ك': 'k', 'ق': 'k', 'خ': 'k',
      'ح': 'h', 'ه': 'h', 'س': 's', 'ص': 's', 'ش': 's', 'ز': 's', 'ظ': 's', 'ف': 'f', 'ر': 'r', 'ل': 'l', 'م': 'm', 'ن': 'n',
      'و': '', 'ي': '', 'ى': '', 'ا': '', 'أ': '', 'إ': '', 'آ': '', 'ء': '', 'ئ': '', 'ؤ': '', 'ع': '', 'ة': ''}
EN = {'p': 'b', 'v': 'f', 'ph': 'f', 'th': 't', 'kh': 'k', 'ch': 'k', 'c': 'k', 'q': 'k', 'x': 'ks', 'z': 's', 'sh': 's', 'j': 'g', 'w': '', 'y': ''}
STOP = {'saint', 'martyrdom', 'departure', 'commemoration', 'church', 'bishop', 'pope', 'father', 'abba', 'great', 'holy', 'martyr',
        'martyrs', 'consecration', 'virgin', 'apostle', 'patriarch', 'alexandria', 'monk', 'hermit', 'prophet', 'anba', 'mother', 'the'}


def sk_ar(w): return ''.join(AR.get(c, '') for c in w)


def sk_en(w):
    w = w.lower()
    for a, b in (('ph', 'f'), ('th', 't'), ('kh', 'k'), ('ch', 'k'), ('sh', 's')): w = w.replace(a, b)
    w = ''.join(EN.get(c, c) for c in w)
    return re.sub(r'[aeiou]', '', w)


def names(titles):
    out = set()
    for t in titles:
        for w in re.findall(r'[A-Z][a-z]{3,}', t):
            if w.lower() not in STOP:
                s = sk_en(w)
                if len(s) >= 3: out.add(s)
    return out


def score(arabic, en_titles):
    words = {sk_ar(w) for w in re.findall(r'[ء-ي]{3,}', arabic)}
    words = {w for w in words if len(w) >= 3}
    hits = 0
    for n in names(en_titles):
        if any(w.startswith(n[:4]) or n.startswith(w[:4]) and len(w) >= 4 for w in words): hits += 1
    return hits


def main():
    p = os.path.join(D, 'synaxarium.json')
    S = json.load(open(p, encoding='utf-8'))
    days = S['days']
    L = [30] * 12 + [6]
    keys = [f'{m}-{d}' for m in range(1, 14) for d in range(1, L[m - 1] + 1)]
    ocr = {k: days[k]['ar'] for k in keys if k in days and (days[k].get('ar') or {}).get('src') == 'ocr2012'}
    moved = dropped = kept = 0
    new = {}
    for i, k in enumerate(keys):
        a = ocr.get(k)
        if not a: continue
        text = ' '.join(a['titles'] + a['paras'])[:2500]
        sc = {}
        for off in (-1, 0, 1):
            j = i + off
            if 0 <= j < len(keys) and keys[j] in days:
                sc[keys[j]] = score(text, days[keys[j]].get('titles', []))
        best = max(sc, key=lambda x: (sc[x], x == k))
        if sc.get(k, 0) > 0 and sc[k] >= sc[best]: new.setdefault(k, a); kept += 1
        elif sc[best] > 0 and best != k: new.setdefault(best, a); moved += 1
        elif not names(days[k].get('titles', [])): new.setdefault(k, a); kept += 1     # nothing to compare against
        else: dropped += 1
    for k in ocr: days[k].pop('ar', None)
    for k, a in new.items(): days[k]['ar'] = a
    json.dump(S, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('kept', kept, 'moved', moved, 'dropped', dropped, 'days with Arabic', sum(1 for k in keys if (days.get(k) or {}).get('ar')))


if __name__ == '__main__':
    main()
