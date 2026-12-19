Arabic in English letters, as pronounced.

1. collect.py: every Arabic line in reader/data (not the Bible, which is already vocalized).
2. vocalize2.py: adds the vowel marks with the CATT diacritizer (pip install catt-tashkeel).
3. fill.js: turns the vocalized text into pronunciation with js/ar-phon.js and stores it as ar_lat
   (synaxarium-2026.json: ar.tlat / ar.lat). Lines the book already gives phonetics for are kept.
Then run tools/build-offline-manifest.py.
