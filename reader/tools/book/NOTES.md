# Printed liturgy book -> app: where things stand

Photos: the folder "Liturgy pdf" on Patrick's PC (`20261213_*.jpg`; `_med*.tar` hold 1950x2600 copies, which are sharp enough).

## In the app
- St Basil: pp. 101-252 (pp. 156-157 not photographed).
- St Gregory: pp. 253-324, complete except pp. 322-323 (not photographed: the priest's prayer at the laying-on of hands).
- St Cyril: pp. 325-335 (prayers of the veil, both reconciliation prayers). The rest of the section is still the older deacon book, with most of the priest's Coptic missing.

## Next
1. St Cyril from p. 336, "The Anaphora": photo `20261213_070725.jpg`. Ends about p. 410.
2. The Fractions, about pp. 411-475. 3. Standard and Seasonal Chants, pp. 476-604. 4. Offering of Incense, pp. 1-100 (the first photos).

## How
- Photo order: left-hand (even) pages lose the start of each Arabic line in the spine; the next photo shows those words on its left edge. Read the two together, never guess.
- Page 318 was photographed twice and 322-323 skipped, so always go by the printed page number, not the photo count.
- Type pages in the compact format described in `txt2json.py`; it writes `tx/pNNN.json` and rejects anything that is not Coptic in the Coptic column.
- Splice like `../rite/gregory_end.py` / `cyril_begin.py`: replace the rows, then shift `library.json` slices and `scripture.json` rows. `q: 1` = said inaudibly (hidden unless "Silent prayers" is on); `w` = said only on certain days (see `reader/js/rite.js`).
- Do not rerun `build_rite.py`, `gregory_end.py` or `cyril_begin.py`: they are one-shot.
- Bump the cache version in `reader/sw.js`, then merge to `main`; Netlify publishes it.
