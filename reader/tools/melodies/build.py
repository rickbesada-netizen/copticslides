"""Builds data/book-melodies.json and the Melodies > Melody Book menu from src/*.py.
Each src file defines CHAPTER = (id, en, ar) and MEL = [dict(id, en, ar, when, verses=[(ar, en)], refrain=(ar, en) or None,
every=n (refrain after every n verses; 0 = only at the start), rubric=(en, ar) or None, intro=[rows])]."""
import json, glob, os, importlib.util
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(os.path.dirname(here))
ORDER = ['standard', 'kiahk', 'feasts', 'lent', 'pascha', 'fifty', 'mary', 'saints']
chapters = []
for f in glob.glob(os.path.join(here, 'src', '*.py')):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    chapters.append(m)
chapters.sort(key=lambda m: ORDER.index(m.CHAPTER[0]))
secs = []
lib = json.load(open(os.path.join(root, 'data/library.json')))
for k in [k for k, v in lib['docs'].items() if v.get('file') in ('book-melodies.json', 'kiahk-melodies.json')]: del lib['docs'][k]
for k in [k for k in lib['nodes'] if k.startswith('bm-ch-') or k in ('kiahk-melodies', 'book-melodies')]: del lib['nodes'][k]
book = {'id': 'book-melodies', 'title': {'en': 'Melody Book', 'ar': 'كتاب المدائح'}, 'icon': 'melodies', 'view': 'list', 'items': []}
for m in chapters:
    cid, cen, car = m.CHAPTER
    node = {'id': 'bm-ch-' + cid, 'title': {'en': cen, 'ar': car}, 'icon': 'melodies', 'view': 'list', 'items': []}
    for x in m.MEL:
        if x.get('copy'):
            f, sid, start = x['copy']
            src = next(t for t in json.load(open(os.path.join(root, 'data', f)))['sections'] if t['id'] == sid)['rows']
            a = start; b = next((i for i in range(a + 1, len(src)) if src[i].get('kind') == 'heading'), len(src))
            secs.append({'id': x['id'], 'title': {'en': x['en'], 'ar': x['ar']}, 'when': x.get('when'), 'rows': [dict(r) for r in src[a:b]]})
            continue
        rows = [{'kind': 'heading', 'en': x['en'], 'ar': x['ar']}]
        if x.get('rubric'): rows.append({'kind': 'rubric', 'en': x['rubric'][0], 'ar': x['rubric'][1]})
        R = x.get('refrain')
        ref = lambda: {'cls': 'refrain', 'ar': R[0], 'en': R[1], **({'cop': R[2]} if len(R) > 2 else {})}
        if R: rows.append(ref())
        rows += x.get('intro', [])
        n = x.get('every', 0)
        for i, v in enumerate(x['verses'], 1):
            r = {'ar': v[0], 'en': v[1]}
            if len(v) > 2 and v[2]: r['cop'] = v[2]
            rows.append(r)
            if R and n and i % n == 0 and i < len(x['verses']): rows.append(ref())
        if R and n: rows.append(ref())
        secs.append({'id': x['id'], 'title': {'en': x['en'], 'ar': x['ar']}, 'when': x.get('when'), 'rows': rows})
        lib['docs'][x['id']] = {'file': 'book-melodies.json', 'title': {'en': x['en'], 'ar': x['ar']}, 'heads': []}
        node['items'].append({'doc': x['id']})
    lib['nodes'][node['id']] = node; book['items'].append({'node': node['id']})
lib['nodes']['book-melodies'] = book
it = lib['nodes']['melodies']['items']
it[:] = [x for x in it if x.get('node') not in ('kiahk-melodies', 'book-melodies')]
it.insert(1, {'node': 'book-melodies'})
json.dump({'sections': secs}, open(os.path.join(root, 'data/book-melodies.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(lib, open(os.path.join(root, 'data/library.json'), 'w'), ensure_ascii=False, indent=2)
print(len(secs), 'melodies')
