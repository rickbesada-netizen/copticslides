"""Marks (q:1) what the priest says inaudibly, so the reader can leave it out. Safe to run again.
The places are the ones the books themselves mark "inaudibly" / «سراً», and the same prayers where a book repeats them unmarked."""
import json, glob
B, G = 'dc-liturgy-of-st-basil', 'dc-liturgy-of-st-gregory'
# section: [(first row, last row, how the first spoken row in the range begins)], counted from 0, both ends included
Q = {
 B: [(25, 50, 'O Lord, who knows the hearts'), (53, 61, 'grant, O Lord, that our sacrifice'), (70, 71, 'Remember, O Lord, all who have bidden'), (119, 121, 'Glory and honor'),
     (169, 192, 'O Master, Lord Jesus Christ'), (205, 218, 'O God, the Great, the Eternal'), (270, 276, 'O Lord of knowledge'), (278, 278, 'And unto You we send up'),
     (289, 317, 'O Lord our God, who through'), (333, 343, 'Glory and honor'), (391, 397, 'Bow down before the Gospel'), (440, 449, 'Remember, O Lord, our fathers'),
     (451, 458, 'O God, who in Your ineffable'), (554, 557, 'by the grace'), (574, 581, 'You shall sprinkle me'), (822, 822, None), (824, 828, 'And we ask You, O Lord our God'),
     (837, 839, 'Our Lord, God, and Savior'), (845, 847, 'Our Lord, God, and Savior'), (962, 962, None), (964, 968, 'Remember also, O Lord'),
     (1070, 1076, 'Yea, we ask You, O holy Father'), (1081, 1088, 'The graces of the beneficence'), (1095, 1111, 'O Master, Lord God the Pantocrator')],
 G: [(2, 24, 'O Lord God the Pantocrator'), (314, 318, 'O You, our Master, by Your voice'), (326, 327, 'Our Lord, God, and Savior'), (415, 419, 'Remember, O Lord, my own weakness')],
 'apo-3': [(76, 84, 'O God, who received'), (246, 257, 'O God the great'), (309, 311, 'Bow down before the Gospel'), (800, 816, 'Yes, O Lord')],
 'bap-1': [(51, 56, 'O God the great'), (247, 263, 'The priest takes the cross')], 'bap-2': [(51, 56, 'O God the great'), (230, 246, 'The priest takes the cross')],
 'bap-3': [(152, 157, 'Invite Your servants'), (161, 167, 'O Lord of knowledge'), (184, 192, 'O Lord our God, who through'), (215, 219, 'O God, who accepted'), (449, 453, 'O, Merciful')],
 'lqe-1': [(75, 83, 'O God, who received'), (211, 222, 'O God the great'), (284, 286, 'Bow down before the Gospel'), (293, 313, 'O You who are longsuffering')],
 'lqe-2': [(91, 107, 'Yes, O Lord')],
 'pro-2': [(404, 412, 'O God, who received'), (472, 485, 'O God the great')], 'pro-3': [(47, 54, 'Glory and honor')], 'pro-4': [(370, 373, 'Through the grace')],
 'friday-393': [(22, 28, 'First time:')], 'last-friday-22': [(32, 33, 'O Lord, the merciful')],
}
seen = set()
for f in glob.glob('reader/data/**/*.json', recursive=True):
    raw = open(f, encoding='utf-8').read(); d = json.loads(raw); n = 0
    for s in d.get('sections', []) if isinstance(d, dict) and isinstance(d.get('sections'), list) else []:
        for a, b, start in Q.get(s['id'], []):
            rows = s['rows'][a:b + 1]; seen.add((s['id'], a))
            first = next((r for r in rows if not r.get('kind')), None)
            assert (first is None) == (start is None) and (start is None or first['en'].startswith(start)), (s['id'], a, first)
            for r in rows:
                if r.get('kind') not in ('slot', 'wc'): r['q'] = 1; n += 1
    if n:
        compact = json.dumps(json.loads(raw), ensure_ascii=False, separators=(',', ':')) == raw.rstrip('\n')
        open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':') if compact else None)); print(f, n, 'compact' if compact else 'spaced')
assert seen == {(k, x[0]) for k, v in Q.items() for x in v}, 'section not found'
