/* Works out which hymns and prayers belong to a given day.
   The rules are the red notes of the service books (Euchologion, deacon's book); see tools/rite/build_rite.py for the row tags. */
(function (root) {
  'use strict';
  const Cal = root.CopticCal;
  const weekday = j => (j + 1) % 7;              // 0 = Sunday
  function day(j) {
    const c = Cal.jdnToCoptic(j), g = Cal.jdnToGreg(j), wd = weekday(j);
    const E = Cal.easterJDN(g.y), diff = j - E, md = c.m * 100 + c.d;
    const nextE = diff > 0 ? Cal.easterJDN(g.y + 1) : E, toE = j - nextE;   // days relative to the coming Easter (for Jonah and Lent)
    // the Nativity is 7 January (29 Kiahk, or 28 Kiahk in the year after a Coptic leap year, when 29 Kiahk on 8 January is kept too); the Paramoun is 6 January
    const natDay = (g.m === 1 && g.d === 7) || (c.m === 4 && c.d === 29);
    const D = { j, c, wd, diff, md, sunday: wd === 0, saturday: wd === 6 };
    D.fifty = diff >= 0 && diff <= 49;
    D.lentPeriod = toE >= -55 && toE <= -9;
    D.jonah = toE >= -69 && toE <= -67;
    D.pascha = toE >= -6 && toE <= -1;
    D.lazarus = toE === -8; D.palm = toE === -7;
    D.covenant = toE === -3;
    D.cross = (md >= 117 && md <= 119) || md === 710;
    const lord = { 506: 'circumcision', 511: 'theophany', 512: 'theophany', 513: 'cana', 608: 'temple', 729: 'annunciation', 924: 'egypt', 1213: 'transfiguration' };
    const keys = [];
    // the Annunciation is not celebrated from the last Friday of Lent to the second day of the Resurrection
    const annOK = !(diff >= -9 && diff <= 1);
    if (natDay || (c.m === 4 && c.d === 30) || (c.m === 5 && c.d <= 5)) keys.push('nativity');
    if (lord[md] && !(md === 729 && !annOK) && !(md === 608 && D.jonah)) keys.push(lord[md]);
    if (D.palm) keys.push('palm');
    const major = natDay || md === 430 || [511, 512].includes(md) || D.palm || diff === 0 || diff === 39 || diff === 49;
    D.feast = major || keys.some(k => k !== 'nativity') || D.cross || md === 101 || md === 1105;
    if (D.cross) keys.push('cross');
    if (g.m === 1 && g.d === 6 && !natDay) keys.push('natparamoun');
    if (md === 510) keys.push('theoparamoun');   // the Paramoun of Theophany, 10 Tobi (hazzat.com, tasbeha.org)
    if (D.lazarus) keys.push('lazarus');         // after the feast flag: Lazarus Saturday stays inside the Fast
    if (toE === -66) keys.push('jonahfeast');   // Jonah's Passover, the Thursday after the fast
    // a feast inside a season keeps the season's hymns underneath it (Entry into Egypt in the Fifty Days or the Apostles' Fast, Transfiguration in St Mary's Fast, the Cross or the Annunciation in Lent)
    if (!keys.length || keys.every(k => ['egypt', 'transfiguration', 'cross', 'annunciation', 'temple'].includes(k))) {
      if (D.fifty) keys.push(diff < 39 ? 'resurrection' : diff < 49 ? 'ascension' : 'pentecost');
      else if (D.lentPeriod) keys.push(D.sunday || D.saturday ? 'lentss' : 'lentwk');
      else if (D.jonah) keys.push('jonah');
      else if (c.m === 4 || (c.m === 3 && c.d >= 16)) keys.push('kiahk');   // Kiahk hymns from the start of the Nativity Fast (16 Hathor)
      else if (c.m === 1 && c.d <= 16) keys.push('nayrouz');
      else if (diff >= 50 && c.m >= 8 && (c.m < 11 || (c.m === 11 && c.d <= 5))) keys.push('apostlesfast');
      else if (c.m === 12 && c.d <= 15) keys.push('maryfast');
      else if (c.d === 29 && ![5, 6, 4, 7].includes(c.m)) keys.push('m29');
    }
    // St Mary: her feasts (Entrance into the Temple, Dormition, Nativity, her church, Assumption) come first; the 21st of the month after the day's season
    if ([403, 521, 901, 1021, 1216].includes(md)) keys.unshift('maryfeast');
    else if (c.d === 21 && !D.pascha && !keys.includes('maryfeast')) keys.push('maryfeast');
    const saintsDay = { 102: 'john', 630: 'john', 1002: 'john', 1020: 'john', 1303: 'raphael', 527: 'souriel' };
    if (saintsDay[md]) keys.push(saintsDay[md]);
    D.keys = keys;
    D.seven = natDay || md === 511 || diff === 0;   // the Hymn of the Seven Tunes: Matins of the Nativity, Theophany and Resurrection only
    const paramoun = (g.m === 1 && g.d === 6 && !natDay) || md === 510;
    const longFast = (md >= 316 && c.m <= 4 && !natDay && md < 430) || (diff >= 50 && md < 1105 && c.m >= 8) || (c.m === 12 && c.d <= 15) || paramoun;
    const wedFri = (wd === 3 || wd === 5) && !D.fifty;
    D.lentWeekday = (D.lentPeriod && !D.sunday && !D.saturday) || D.jonah;
    D.fasting = D.lentPeriod || D.jonah || D.pascha || longFast || wedFri;
    if (D.feast && !D.cross) D.fasting = false;
    if ([511, 429].includes(md) || natDay || D.fifty) D.fasting = false;
    const satsun = D.sunday || D.saturday;
    // Offertory: annual / fast / lent
    D.offertory = D.feast || D.fifty ? 'annual' : D.lentWeekday ? 'lent' : D.lentPeriod ? 'fast' : satsun || !D.fasting ? 'annual' : 'fast';
    // Censer: the two Feasts of the Cross take "The golden censer"
    D.censer = D.cross ? 'fast' : D.offertory;
    if (D.pascha) D.offertory = D.censer = 'any';
    D.creation = md >= 1012 || md <= 209 ? 'waters' : md <= 510 ? 'seeds' : 'air';
    // Kiahk hymn weeks start on 1 Kiahk (week 1, even mid-week) and move up each Sunday after it
    if (c.m === 3 && c.d >= 16) D.kiahkWeek = 1;   // Nativity Fast before Kiahk: first week's hymns
    if (c.m === 4) { let n = 1; const s = Cal.copticToJDN(c.y, 4, 1); for (let x = s + 1; x <= j; x++) if (weekday(x) === 0) n++; D.kiahkWeek = Math.min(4, n); }
    return D;
  }
  function why(D, ar) {
    const days = ar ? ['الأحد', 'الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت'] : ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
    const w = days[D.wd];
    let s;
    if (D.pascha) s = ar ? 'البصخة المقدسة' : 'Holy Pascha';
    else if (D.cross) s = ar ? 'عيد الصليب' : 'Feast of the Cross';
    else if (D.fifty) s = ar ? 'الخماسين المقدسة' : 'Holy Fifty Days';
    else if (D.feast) s = ar ? 'يوم عيد' : 'a feast day';
    else if (D.jonah) s = ar ? 'صوم يونان' : 'Jonah’s Fast';
    else if (D.lentPeriod) s = D.lentWeekday ? (ar ? 'يوم من أيام الصوم الكبير' : 'a weekday of Great Lent') : (ar ? 'سبت أو أحد في الصوم الكبير' : 'a weekend of Great Lent');
    else if (D.offertory === 'annual') s = ar ? 'ليس يوم صوم انقطاعي' : D.sunday || D.saturday ? 'annual rite' : 'a non-fasting day';
    else s = ar ? 'يوم صوم' : 'a fasting day';
    return w + (ar ? '، ' : ', ') + s;
  }
  // is a tagged row said on this day?  o: { prelate, saints, ctx, adam, adamFull, watos, slots }
  function said(w, D, o) {
    const alt = (v, want) => v === 'any' || v === want, sl = o.slots || {};
    if (w && w.includes('&')) return w.split('&').every(x => said(x, D, o));   // all of them
    if (w && w.startsWith('wd:')) return D.wd === +w.slice(3);                 // weekday, 0 = Sunday
    switch (w) {
      case undefined: case '': return true;
      case 'never': return false;
      case 'annual': return alt(D.offertory, 'annual');
      case 'fast': return alt(D.offertory, 'fast');
      case 'lent': return alt(D.offertory, 'lent');
      case 'cAnnual': return alt(D.censer, 'annual');
      case 'cFast': return alt(D.censer, 'fast');
      case 'cNotAnnual': return D.censer === 'any' || D.censer !== 'annual';   // the golden censer days (fasts and the Great Fast)
      case 'prelate': return !!o.prelate;
      case 'notPrelate': return !o.prelate;
      case 'saints': return !!o.saints;
      case 'waters': case 'seeds': case 'air': return D.creation === w;
      case 'covenant': return D.covenant;
      case 'notCovenant': return !D.covenant;
      case 'sunday': return D.sunday;
      case 'notSaturday': return !D.saturday;
      case 'notSunFeast': return !(D.sunday || D.feast);
      case 'offering': return true;
      case 'feastish': return D.feast || D.fifty || !!o.prelate;
      case 'feastfast': return D.feast || D.fasting || D.fifty;
      case 'adam': return D.wd <= 2;
      case 'watos': return D.wd >= 3;
      case 'nativity': return D.keys.includes('nativity');
      case 'morning': return o.ctx !== 'vespers';
      case 'evening': return o.ctx !== 'matins';
      case 'actsStd': return !sl.acts || sl.acts.keep;
      case 'gospStd': return !sl.gosp || sl.gosp.keep;
      case 'fracStd': return !sl.frac;
      case 'canonStd': return !sl.canon;
      case 'conclStd': return !sl.concl;          // the year's "bless the air / waters / seeds" line
      case 'conclSeason': return !!sl.concl;      // a season's own line takes its place
      case 'incGospStd': return !sl.incGosp;
      case 'trisStd': return !sl.tris;
      case 'adamStd': return !o.adam;
      case 'adamEnd': return !o.adamFull;
      case 'watosStd': return !o.watos;
    }
    if (w.startsWith('season:')) return w.slice(7).split('|').some(k => D.keys.includes(k));
    return true;
  }
  // the day's seasonal rows for every slot
  function slotsFor(D, book) {
    const out = {}, add = (s, rows, keep, name) => {
      if (!rows || !rows.length) return;
      if (out[s] && !keep) return;                                  // the first (greater) occasion wins a replaced response
      if (out[s]) { out[s].rows.push(...rows); return; }
      out[s] = { rows: rows.slice(), keep: !!keep, en: name.en, ar: name.ar };
    };
    for (const k of D.keys) {
      const S = book.seasons[k]; if (!S) continue;
      const keep = new Set(S.keep || []);
      for (const [s, rows] of Object.entries(S.slots)) add(s, rows, keep.has(s), S);
      if (k === 'kiahk') { const W = book.kiahkWeeks[D.kiahkWeek]; add('acts', W.slots.acts, D.kiahkWeek < 4, S); add('gosp', W.slots.gosp, false, S); }
    }
    return out;
  }
  const BLESS = {
    waters: ['bless the waters of the river', 'ⲥ̀ⲙⲟⲩ ⲉ̀ⲛⲓⲙⲱⲟⲩ ⲙ̀ⲫ̀ⲓⲁⲣⲟ', 'بارك مياه النهر'],
    seeds: ['bless the seeds and the herbs', 'ⲥ̀ⲙⲟⲩ ⲉ̀ⲛⲓⲥⲓϯ ⲛⲉⲙ ⲛⲓⲥⲓⲙ', 'بارك الزروع والعشب'],
    air: ['bless the air of heaven', 'ⲥ̀ⲙⲟⲩ ⲉ̀ⲛⲓⲁ̀ⲏⲣ ⲛ̀ⲧⲉ ⲧ̀ⲫⲉ', 'بارك أهوية السماء'] };
  function substitute(r, D) {
    if (r.sub !== 'bless') return r;
    const [en, cop, ar] = BLESS[D.creation], x = Object.assign({}, r);
    const cap = (m, s) => /^\(?[BⲤ]/.test(m) ? s.charAt(0).toUpperCase() + s.slice(1) : s;
    x.en = (r.en || '').replace(/\(Bless the herbs\)|bless the air of heaven \[[^\]]*\]|Bless waters of the rivers : the seeds and the herbs : and the air of Heaven/, m => cap(m, en));
    x.cop = (r.cop || '').replace(/\(ⲥ̀ⲙⲟⲩ ⲉ̀ⲛⲓⲥⲓⲙ\)|ⲥ̀ⲙⲟⲩ ⲉ̀ⲛⲓⲁ̀ⲏⲣ ⲛ̀ⲧⲉ ⲧ̀ⲫⲉ \(.*\)(?=:)|Ⲥⲙⲟⲩ ⲉ̀ⲛⲓⲙⲱⲟⲩ[^]*?ⲧ̀ⲫⲉ/, m => cap(m, cop));
    x.ar = (r.ar || '').replace(/\(بارك الزروع والعشب\)|بارك أهوية السماء \[[^\]]*\]/, ar);
    const lat = { waters: 'barek meyah en-nahr', seeds: "barek ez-zoroo' wel-oshb", air: "barek ahweyat es-sama'" }[D.creation];
    if (r.ar_lat) x.ar_lat = r.ar_lat.replace(/\(barek ez-zoroo' wel-oshb\)/i, '(' + lat + ')');
    return x;
  }
  /* rows -> rows for the day. 'slot' rows become the day's hymns; the Aspasmos slot is left for the caller (o.adamRows). */
  function apply(rows, D, book, o) {
    const slots = slotsFor(D, book); o = Object.assign({ slots }, o);
    const out = [], noted = new Set(); let hiddenSaints = 0, ps150 = null, ps150Index = 0;
    const SL = { 'i:mary': 'mary', 'i:angels': 'angels', 'i:apostles': 'apostles', 'i:mark': 'mark', 'i:martyrs': 'martyrs' };
    const LABEL = { fay: ['After the Hymn of the Censer', 'بعد لحن المجمرة'], catholic: ['Before the Catholic Epistle', 'قبل الكاثوليكون'], acts: ['Before the Praxis', 'قبل الإبركسيس'], actsResp: ['Praxis response', 'مرد الإبركسيس'], tris: ['Trisagion', 'الثلاثة تقديسات'],
      psalm: ['Psalm response', 'مرد المزمور'], gosp: ['Gospel response', 'مرد الإنجيل'], ps150: ['Response between the verses of Psalm 150', 'مرد المزمور ١٥٠'], concl: ['Concluding verse', 'ختام الصلوات'],
      cymb: ['Verses of the cymbals', 'أرباع الناقوس'], cymbEnd: ['The verses of the cymbals end', 'ختام أرباع الناقوس'], doxo: ['Doxologies', 'الذكصولوجيات'], incGosp: ['Gospel response', 'مرد الإنجيل'], dist: ['During the Distribution', 'أثناء التوزيع'], frac: ['The Prayer of the Fraction', 'القسمة'], canon: ['The concluding canon', 'الختام'], seven: ['After the morning litanies', 'بعد أواشي باكر'] };
    for (const r0 of rows) {
      if (r0.kind === 'slot') {
        if (r0.w && !said(r0.w, D, o)) continue;
        if (r0.slot === 'adam') { out.push(...(o.adamRows || [])); continue; }
        const s = SL[r0.slot] || r0.slot, v = slots[s]; if (!v) continue;
        if (s === 'seven' && (!D.seven || !said(r0.w, D, o))) continue;
        if (LABEL[s]) out.push({ kind: 'rubric', cls: 'pick', en: LABEL[s][0] + ' for ' + v.en + ':', ar: LABEL[s][1] + ' — ' + v.ar + ':' });
        // The Communion refrain is sung after each Psalm verse, not as a single block before it.
        // On the monthly 29th (Al-Asas p. 933) cycle Annunciation, Nativity, Resurrection.
        if (s === 'ps150') { ps150 = v.rows; ps150Index = 0; continue; }
        const times = s === 'tris' ? 3 : 1;
        for (let k = 0; k < times; k++) for (const x of v.rows) if (!x.w || said(x.w, D, o)) out.push(Object.assign({}, x, { en: (x.en || '').replace(/\s*\(x3\)\s*$/, ''), cls: x.kind === 'heading' ? 'forseason sub' : 'forseason' }));
        continue;
      }
      // the Paralex (Mohayar) of the season: after the Synaxarium, before the Trisagion
      if (o.paralex && slots.paralex && r0.kind === 'heading' && /^The Trisagion$/i.test(r0.en || '')) out.push(...slots.paralex.rows.map(x => Object.assign({}, x, { cls: 'forseason' })));
      if (!said(r0.w, D, o)) { if (r0.w === 'saints' && !r0.kind) hiddenSaints++; continue; }
      if (r0.g && (r0.g === 'offertory' || r0.g === 'censer') && !noted.has(r0.g)) {
        noted.add(r0.g);
        out.push({ kind: 'rubric', cls: 'pick', en: D.pascha ? 'See the order of the day in the Pascha book:' : 'For today (' + why(D) + '):', ar: D.pascha ? 'راجع ترتيب اليوم في كتاب البصخة:' : 'لهذا اليوم (' + why(D, true) + '):' });
      }
      out.push(substitute(r0, D));
      if (ps150) {
        if (!r0.kind && /^(?:[+\-]\s*)?(?:Alleluia\.\s*)?(?:Praise\b|Let everything\b|Glory to the Father\b|Now and (?:ever|forever)\b)/i.test(r0.en || '')) {
          const v = ps150[ps150Index++ % ps150.length];
          out.push(Object.assign({},v,{cls:'forseason'}));
        } else if (r0.kind === 'heading' || (!r0.kind && /hear us and have mercy/i.test(r0.en || ''))) ps150 = null;
      }
    }
    return { rows: out, hiddenSaints, slots };
  }
  root.Rite = { day, why, said, slotsFor, apply, substitute };
  if (typeof module !== 'undefined') module.exports = root.Rite;
})(typeof window !== 'undefined' ? window : globalThis);
