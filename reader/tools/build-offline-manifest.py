#!/usr/bin/env python3
"""Write reader/offline.json: every file the reader needs to run with no connection.

The service worker (reader/sw.js) downloads each listed file once, keeps it, and fetches it again
only when its hash here changes. Run after changing any data, image, font or code file:

    python3 reader/tools/build-offline-manifest.py
"""
import hashlib
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
INCLUDE_DIRS = ['css', 'js', 'fonts', 'theme', 'icons', 'data', 'img']
INCLUDE_FILES = ['index.html', 'manifest.webmanifest']
SKIP_EXT = {'.md', '.txt', '.py', '.sh'}
SKIP_NAMES = {'pdfjs-LICENSE', 'supabase-LICENSE', 'synaxarium.json'}   # old name, kept only for old app versions


def stamp():
    # version stamps: data files in app.js (DATA_V), code files in index.html (?v=), so a phone
    # holding old copies is made to fetch the new ones
    import re
    h = hashlib.sha1()
    for base, _, names in sorted(os.walk(os.path.join(ROOT, 'data'))):
        for n in sorted(names):
            with open(os.path.join(base, n), 'rb') as f:
                h.update(n.encode()); h.update(f.read())
    app = os.path.join(ROOT, 'js', 'app.js')
    s = open(app, encoding='utf-8').read()
    s = re.sub(r"const DATA_V = '[^']*';", "const DATA_V = '%s';" % h.hexdigest()[:10], s)
    open(app, 'w', encoding='utf-8').write(s)
    c = hashlib.sha1()
    for d in ('css', 'js'):
        for n in sorted(os.listdir(os.path.join(ROOT, d))):
            p = os.path.join(ROOT, d, n)
            if os.path.isfile(p):
                c.update(open(p, 'rb').read())
    idx = os.path.join(ROOT, 'index.html')
    t = open(idx, encoding='utf-8').read()
    t = re.sub(r'((?:href="css|src="js)/[a-z0-9]+\.(?:css|js))(\?v=[a-z0-9]+)?"', lambda m: m.group(1) + '?v=' + c.hexdigest()[:10] + '"', t)
    open(idx, 'w', encoding='utf-8').write(t)


def main():
    stamp()
    files = []
    paths = list(INCLUDE_FILES)
    for d in INCLUDE_DIRS:
        for base, _, names in os.walk(os.path.join(ROOT, d)):
            for n in names:
                if n in SKIP_NAMES or os.path.splitext(n)[1] in SKIP_EXT or n.startswith('.'):
                    continue
                paths.append(os.path.relpath(os.path.join(base, n), ROOT).replace(os.sep, '/'))
    total = 0
    for p in sorted(set(paths)):
        with open(os.path.join(ROOT, p), 'rb') as f:
            b = f.read()
        files.append([p, len(b), hashlib.sha1(b).hexdigest()[:12]])
        total += len(b)
    version = hashlib.sha1(json.dumps(files).encode()).hexdigest()[:12]
    with open(os.path.join(ROOT, 'offline.json'), 'w') as f:
        json.dump({'version': version, 'bytes': total, 'files': files}, f, separators=(',', ':'))
    print(f'{len(files)} files, {total / 1e6:.1f} MB, version {version}')


if __name__ == '__main__':
    main()
