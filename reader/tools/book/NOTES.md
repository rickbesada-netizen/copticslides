# Printed liturgy book -> app: where things stand

Photos: the folder "Liturgy pdf" on Patrick's PC (`20261213_*.jpg`; `_med*.tar` hold 1950x2600 copies, which are sharp enough).

## In the app
- St Basil: pp. 101-252 (pp. 156-157 not photographed).
- St Gregory: pp. 253-324, complete except pp. 322-323 (not photographed: the priest's prayer at the laying-on of hands).
- St Cyril: pp. 325-412, complete.
- The Fractions: pp. 413-474, complete. Six that the book does not have are kept from the deacon's book in English only.
- Standard and Seasonal Chants: pp. 475-604, complete (every season, the Veneration, and in the presence of the Pope or a bishop), one page per season under Melodies > Seasonal Chants. `../rite/chants.py` builds them and also copies their Arabic to the same verses in the services (`rite.json`) and the deacon's book.

## Next
1. Offering of Incense, pp. 1-99. In the sorted photo list counted from 0: p. 1 is photo 11 and page = photo - 10 up to p. 36 (photos 46 and 47 are both p. 36); then page = photo - 11 up to p. 41 (photo 52); page = photo - 2 from p. 51 (photo 53) to p. 99 (photo 101). NOT PHOTOGRAPHED: pp. 42-50 (the doxologies for John the Baptist (second), the Apostles, St Mark, St George, St Philopater Mercurius, St Mina, St Anthony and St Moses), and p. 100 if it is not blank. The app's `dc-offering-of-incense-vespers-matins` already has most of the text (404 rows; 14 spoken rows lack Coptic, 55 lack Arabic), and `library.json` slices and `rite.js` depend on its row order, so fill and correct it row by row rather than replacing it.

## How
- Photo order: left-hand (even) pages lose the start of each Arabic line in the spine; the next photo shows those words on its left edge. Read the two together, never guess.
- Pages 318, 355 and 372 were photographed twice and 322-323 skipped, so always go by the printed page number, not the photo count.
- Type pages in the compact format described in `txt2json.py`; it writes `tx/pNNN.json` and rejects anything that is not Coptic in the Coptic column.
- Splice like `../rite/gregory_end.py` / `cyril_begin.py`: replace the rows, then shift `library.json` slices and `scripture.json` rows. `q: 1` = said inaudibly (hidden unless "Silent prayers" is on); `w` = said only on certain days (see `reader/js/rite.js`).
- Do not rerun `build_rite.py`, `gregory_end.py`, `cyril_begin.py`, `cyril_end.py` or `fractions.py`: they are one-shot.
- Bump the cache version in `reader/sw.js`, then merge to `main`; Netlify publishes it.
