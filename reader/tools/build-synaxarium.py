#!/usr/bin/env python3
"""Rebuild reader/data/synaxarium.json with every commemoration of every day.

Source: the Synaxarium table of the Katameros API database (MIT, github.com/pierresaid/katameros-api,
Core/KatamerosDatabase.db), which follows the current Coptic Orthodox Synaxarium (Holy Synod revision)
in English and Arabic, one row per commemoration, aligned between the languages by StoryId.

Usage: python3 build-synaxarium.py KatamerosDatabase.db reader/data/synaxarium-2026.json
(the app reads synaxarium-2026.json; a new name forces phones holding an old copy to load it)

Output, per day "M-D":
  stories: [{en: {title, paras}, ar: {title, paras}}]   every commemoration, in church order
  titles, paras, ar: {titles, paras}                     flat copies kept for older code paths
"""
import html
import json
import re
import sqlite3
import sys

EN, AR = 2, 3


def paras(text):
    out = []
    for p in re.findall(r'<p[^>]*>(.*?)</p>', text, re.S) or [text]:
        p = html.unescape(re.sub(r'<[^>]+>', '', p))
        p = re.sub(r'\s+', ' ', p).strip()
        if p:
            out.append(p)
    return out


def main(db, dest):
    c = sqlite3.connect('file:' + db + '?mode=ro', uri=True)
    rows = c.execute('select Month, Day, "Order", Title, Text, LanguageId, StoryId from Synaxarium '
                     'where LanguageId in (?, ?) order by Month, Day, "Order"', (EN, AR)).fetchall()
    days = {}
    for m, d, order, title, text, lang, story in rows:
        day = days.setdefault(f'{m}-{d}', {})
        key = story or ('o', order)
        s = day.setdefault(key, {'order': order})
        s['en' if lang == EN else 'ar'] = {'title': html.unescape(title).strip(), 'paras': paras(text)}
        if lang == EN:
            s['order'] = order
    out = {}
    for k in sorted(days, key=lambda k: tuple(map(int, k.split('-')))):
        stories = sorted(days[k].values(), key=lambda s: s['order'])
        stories = [{x: s[x] for x in ('en', 'ar') if x in s} for s in stories]
        en = [s['en'] for s in stories if 'en' in s]
        ar = [s['ar'] for s in stories if 'ar' in s]
        out[k] = {
            'stories': stories,
            'titles': [s['title'] for s in en],
            'paras': [p for s in en for p in s['paras']],
            'ar': {'titles': [s['title'] for s in ar], 'paras': [p for s in ar for p in s['paras']]},
        }
    doc = {
        'source': 'Coptic Orthodox Synaxarium (Holy Synod edition), English and Arabic, '
                  'from the Katameros API database (github.com/pierresaid/katameros-api, MIT)',
        'days': out,
    }
    with open(dest, 'w', encoding='utf-8') as f:
        json.dump(doc, f, ensure_ascii=False, separators=(',', ':'))
    n = sum(len(v['stories']) for v in out.values())
    print(f'{len(out)} days, {n} commemorations -> {dest}')


if __name__ == '__main__':
    main(*sys.argv[1:3])
