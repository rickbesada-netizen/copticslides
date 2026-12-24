/* Read a printed Bible PDF (two columns, verse numbers, drop-cap chapter numbers, footnote letters)
   into { book: [[verse, …] per chapter] }. The column geometry is specific to the supplied NKJV printing. */
(function (root) {
  const BOOKS = ['Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy', 'Joshua', 'Judges', 'Ruth', '1 Samuel', '2 Samuel', '1 Kings', '2 Kings', '1 Chronicles', '2 Chronicles', 'Ezra', 'Nehemiah', 'Esther', 'Job', 'Psalms', 'Proverbs', 'Ecclesiastes', 'Song of Solomon', 'Isaiah', 'Jeremiah', 'Lamentations', 'Ezekiel', 'Daniel', 'Hosea', 'Joel', 'Amos', 'Obadiah', 'Jonah', 'Micah', 'Nahum', 'Habakkuk', 'Zephaniah', 'Haggai', 'Zechariah', 'Malachi',
    'Matthew', 'Mark', 'Luke', 'John', 'Acts', 'Romans', '1 Corinthians', '2 Corinthians', 'Galatians', 'Ephesians', 'Philippians', 'Colossians', '1 Thessalonians', '2 Thessalonians', '1 Timothy', '2 Timothy', 'Titus', 'Philemon', 'Hebrews', 'James', '1 Peter', '2 Peter', '1 John', '2 John', '3 John', 'Jude', 'Revelation'];
  const KEEP_CAPS = new Set(['LORD', 'GOD', 'O', 'I', 'LORD’S', 'LORD\'S']);

  async function parse(doc, progress) {
    const out = {};
    let bi = -1, ch = 0, vs = 0, cur = null, body = 2;   // body text size, learnt from the first pages
    const sizes = {};
    const put = t => {
      if (!cur || !t) return;
      const k = vs - 1; if (k < 0) return;
      const prev = cur[k] || '';
      if (!prev) { cur[k] = t; return; }
      if (/[A-Za-z]-$/.test(prev) && /^[a-z]/.test(t)) cur[k] = prev.slice(0, -1) + t;
      else cur[k] = prev + (/^[,.;:!?’”)]/.test(t) || /[“‘(]$/.test(prev) ? '' : ' ') + t;
    };
    const chapterStart = n => {
      if (bi < 0) return;
      ch = n; vs = 1;
      const chs = out[BOOKS[bi]] || (out[BOOKS[bi]] = []);
      cur = chs[ch - 1] = chs[ch - 1] || [];
    };
    let pending = '';                                          // text after a section heading (a psalm's title) until we know where it goes
    for (let p = 1; p <= doc.numPages; p++) {
      const page = await doc.getPage(p);
      const [tc] = await Promise.all([page.getTextContent(), page.getOperatorList()]);
      const fontOf = fn => { try { return page.commonObjs.get(fn).name || ''; } catch (e) { return ''; } };
      const W = page.view[2] - page.view[0], mid = page.view[0] + W / 2;
      const items = [];
      for (const it of tc.items) {
        if (!it.str || !it.str.trim()) { if (it.str === ' ' && items.length) items[items.length - 1].sp = true; continue; }
        const size = Math.round(Math.hypot(it.transform[2], it.transform[3]) * 10) / 10, font = fontOf(it.fontName);
        items.push({ s: it.str, size, font, x: it.transform[4], y: it.transform[5], w: it.width });
      }
      if (p <= 40) for (const it of items) if (it.size > 6.5 && it.size < 8) sizes[it.size] = (sizes[it.size] || 0) + it.s.length;
      body = +Object.entries(sizes).sort((a, b) => b[1] - a[1])[0][0];
      // book titles: a new book can start part way down a page, so the page is read in bands above and below each title
      const isTitle = it => it.size > body * 1.7 && it.size < body * 2 && /bold/i.test(it.font) && /^[A-Z][A-Z ]{2,}$/.test(it.s.trim());
      const titleYs = items.filter(isTitle).map(it => it.y).sort((a, b) => b - a);
      const bandOf = y => titleYs.filter(t => y < t).length;
      const isBody = it => Math.abs(it.size - body) < 0.25 && !/Times/i.test(it.font);
      const isHead = it => Math.abs(it.size - body) < 0.25 && /Obl/i.test(it.font);
      const isCaps = it => Math.abs(it.size - body * 0.8) < 0.11 && /^[A-Z’']+[,.;:!?’”]*$/.test(it.s.trim());
      const isDrop = it => it.size > body * 2 && it.size < body * 2.6;
      // reading order: left column top to bottom, then right column
      // Ignore the running header and the cross-reference column in this printing.
      const left = p % 2 ? 69.52 : 53.52;
      const inColumn = it => it.y < page.view[3] - 68 && (
        (it.x >= left - 8 && it.x < left + 131) ||
        (it.x >= left + 176 && it.x < left + 315));
      const toks = items.filter(it => isTitle(it) || (inColumn(it) && (isBody(it) || isHead(it) || isCaps(it) || isDrop(it)))).map(it => Object.assign(it, { col: isTitle(it) ? -1 : it.x < mid ? 0 : 1, ky: isDrop(it) ? it.y + it.size * 0.45 : it.y }));
      toks.forEach(t => { t.band = isTitle(t) ? bandOf(t.y) * 2 + 1 : bandOf(t.ky) * 2; });
      toks.sort((a, b) => a.band - b.band || a.col - b.col || b.ky - a.ky || a.x - b.x);
      const lines = [];
      for (const t of toks) { const L = lines[lines.length - 1]; if (L && L.band === t.band && L.col === t.col && Math.abs(L.ky - t.ky) < body * 0.4) L.its.push(t); else lines.push({ band: t.band, col: t.col, ky: t.ky, its: [t] }); }
      lines.forEach(L => L.its.sort((a, b) => a.x - b.x));
      // section headings and Old Testament quotations share one slanted font: a heading is followed by a
      // bold verse number or a chapter's drop capital (in the Psalms, every slanted line is a heading)
      const allHead = L => L.its.every(t => isHead(t) || isTitle(t)) && !L.its.some(isTitle);
      lines.forEach((L, i) => {
        if (!allHead(L)) return;
        let j = i + 1; while (j < lines.length && allHead(lines[j])) j++;
        const n = lines[j], f = n && n.its[0];
        L.heading = BOOKS[bi] === 'Psalms' || BOOKS[bi + 1] === 'Psalms' || !n || isTitle(f) || isDrop(f) || (/^\d+(?:\s|$)/.test(f.s.trim()) && isBody(f));
      });
      for (const L of lines) {
        if (L.its.some(isTitle)) { if (pending.trim() && cur) put(pending.trim()); bi++; ch = 0; vs = 0; cur = null; pending = ''; continue; }
        if (BOOKS[bi] === 'Psalms' && /^PSALM\s+\d+$/.test(L.its.map(x => x.s).join('').trim())) { pending = ' '; continue; }
        if (L.heading) continue;
        let first = true, text = '', last = null;
        const flush = () => { const t = text.replace(/\s+/g, ' ').trim(); text = ''; if (!t) return; if (pending) { pending = (pending + ' ' + t).trim() + ' '; return; } put(t); };
        for (const it of L.its) {
          let s = it.s;
          if (isHead(it) && L.heading) { last = it; continue; }
          if (isDrop(it)) {
            flush();
            const title = pending.trim(); pending = '';
            if (/^\d+$/.test(s.trim())) chapterStart(+s.trim());
            else { chapterStart(ch + 1); text = s.trim(); }
            if (title && BOOKS[bi] !== 'Psalms') put(title);
            last = it; first = false; continue;
          }
          if (isCaps(it) && last && it.x - (last.x + last.w) < 1.5) { text += s.trim(); last = it; continue; }
          const m = /^(\d+)(\s+.*)?$/.exec(s.trimStart());
          if (m && isBody(it) && cur && +m[1] > vs && +m[1] <= vs + 2 && (first || /bold/i.test(it.font) || !m[2])) {
            flush();
            if (pending.trim()) { put(pending.trim()); } pending = '';
            vs = +m[1]; s = m[2] || ''; first = false; last = it; if (!s.trim()) continue;
          }
          if (pending && !text && !/^\s/.test(s) && /^[a-z]/.test(s) === false) { /* keep */ }
          const gap = last ? it.x - (last.x + last.w) : 0;
          text += (text && (gap > 0.6 || last.sp) && !/^\s/.test(s) ? ' ' : '') + s;
          last = it; first = false;
        }
        flush();
        if (pending && bi >= 0 && BOOKS[bi] !== 'Psalms') { put(pending.trim()); pending = ''; }
      }
      if (progress && p % 20 === 0) progress(p, doc.numPages, BOOKS[bi] || '');
    }
    // tidy: "IN the beginning" → "In the beginning"
    const HL = 'ALEPH|BETH|GIMEL|DALETH|HE|WAW|ZAYIN|HETH|TETH|YOD|KAPH|LAMED|MEM|NUN|SAMEK|AYIN|PE|TSADDE|QOPH|RESH|SHIN|TAU';
    const HEB = new RegExp('^(' + HL + ')\\s+(?=[A-Z])'), HEB_END = new RegExp('\\s+(' + HL + ')$');   // Psalm 119's Hebrew letters
    for (const b of Object.keys(out)) out[b] = out[b].map(c => (c || []).map((v, k) => {
      v = (v || '').replace(/\s+/g, ' ').replace(/\s+([,.;:!?])/g, '$1').trim();
      if (b === 'Psalms') v = v.replace(HEB, '').replace(HEB_END, '');
      // the drop capital prints the first word in capitals: "IN the beginning", "THE LORD is my shepherd"
      if (k === 0) { let done = false; v = v.replace(/(^|[.:]\s|^[“‘])([“‘]?)([A-Z])([A-Z’']+)\b/g, (all, pre, q, a, rest) => { if (done || KEEP_CAPS.has(a + rest)) return all; done = true; return pre + q + a + rest.toLowerCase(); }); }
      return v;
    }));
    return out;
  }
  root.BiblePdf = { parse, BOOKS };
})(window);

