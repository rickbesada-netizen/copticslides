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
SKIP_NAMES = {'pdfjs-LICENSE', 'supabase-LICENSE'}


def main():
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
