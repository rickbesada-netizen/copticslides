/* Arabic -> English letters, as it is pronounced (church reading, Egyptian style).
   Works from vocalized Arabic (with harakat): the app stores a vocalized copy of each Arabic line (ar_v);
   the Bible text is vocalized already. Words come out in pause form (no case endings), with the article
   assimilated (er-Rab, es-salam), doubled letters for shadda and long vowels as ee / oo / a.
   Unvocalized words fall back to Translit's letter-by-letter guess. */
(function (root) {
  'use strict';
  const FATHA = '\u064E', DAMMA = '\u064F', KASRA = '\u0650', SUKUN = '\u0652', SHADDA = '\u0651';
  const FATHATAN = '\u064B', DAMMATAN = '\u064C', KASRATAN = '\u064D', SUPALEF = '\u0670';
  const HARAKA = new Set([FATHA, DAMMA, KASRA, SUKUN, SHADDA, FATHATAN, DAMMATAN, KASRATAN, SUPALEF]);
  const SUN = new Set('تثدذرزسشصضطظلن');
  const C = { 'ب': 'b', 'ت': 't', 'ث': 'th', 'ج': 'g', 'ح': 'h', 'خ': 'kh', 'د': 'd', 'ذ': 'z', 'ر': 'r', 'ز': 'z', 'س': 's', 'ش': 'sh',
    'ص': 's', 'ض': 'd', 'ط': 't', 'ظ': 'z', 'ع': "'", 'غ': 'gh', 'ف': 'f', 'ق': 'q', 'ك': 'k', 'ل': 'l', 'م': 'm', 'ن': 'n', 'ه': 'h',
    'و': 'w', 'ي': 'y', 'ء': "'", 'أ': "'", 'إ': "'", 'ؤ': "'", 'ئ': "'", 'ة': 't', 'ى': 'y', 'ا': '' };
  const V = { [FATHA]: 'a', [DAMMA]: 'o', [KASRA]: 'e' };
  const WORDS = { 'الله': 'Allah', 'اللّه': 'Allah', 'اللهم': 'Allahomma', 'لله': 'lellah', 'بالله': 'bellah', 'والله': 'wallah',
    'يارب': 'ya Rabb', 'آمين': 'ameen', 'امين': 'ameen', 'هلليلويا': 'alleluia', 'الليلويا': 'alleluia', 'يسوع': 'Yasoo\'', 'المسيح': 'el-Maseeh',
    'هذا': 'haza', 'هذه': 'hazehi', 'ذلك': 'zalek', 'تلك': 'telk', 'الذي': 'allazi', 'الذى': 'allazi', 'التي': 'allati', 'التى': 'allati',
    'الذين': 'allazeen', 'مع': "ma'a", 'و': 'wa', 'السنكسار': 'es-Sinaksar', 'الشعب': 'esh-sha\'b', 'الكاهن': 'el-kahen', 'الشماس': 'esh-shammas', 'رب': 'Rabb', 'يا': 'ya', 'ثم': 'thomma', 'أيضا': 'aydan', 'أيضاً': 'aydan', 'ايضا': 'aydan', 'ايضاً': 'aydan', 'نحن': 'nahno', 'ونحن': 'wa nahno', 'أنت': 'anta', 'انت': 'anta', 'هو': 'howa', 'هي': 'heya', 'هى': 'heya', 'لكن': 'laken', 'هكذا': 'hakaza', 'أولئك': 'ola\'ek', 'اولئك': 'ola\'ek', 'هؤلاء': 'ha\'ola\'' };
  const base = w => w.replace(/[\u064B-\u0652\u0670\u0640]/g, '');

  function parse(w) {            // letters with their marks
    const L = [];
    for (const ch of w) {
      if (ch === '\u0640') continue;
      if (HARAKA.has(ch) && L.length) { const l = L[L.length - 1]; if (ch === SHADDA) l.sh = true; else l.v = ch; }
      else L.push({ c: ch, v: null, sh: false });
    }
    return L;
  }
  const vocalized = w => (w.match(/[\u064B-\u0652]/g) || []).length >= Math.max(1, Math.floor(base(w).length / 3));

  function word(w, fallback) {
    const b = base(w);
    if (WORDS[b]) return WORDS[b];
    if (!vocalized(w)) return fallback ? fallback(b) : b;
    let L = parse(w), out = '', i = 0;
    // the article, with a prefix before it (wa-, fa-, bi-, ka-) or li- (لل)
    let pre = '';
    if (L.length > 3 && 'وفبك'.includes(L[0].c) && L[1].c === 'ا' && L[2].c === 'ل' && (!L[2].v || L[2].v === SUKUN)) { pre = C[L[0].c] + 'e'; i = 1; }
    if (L.length > 3 && L[0].c === 'ل' && L[1].c === 'ل' && (!L[1].v || L[1].v === SUKUN) && L[2].c !== 'ه') { pre = 'le'; L = [L[0], { c: 'ا' }, ...L.slice(1)]; i = 1; }
    if (L[i] && L[i].c === 'ا' && L[i + 1] && L[i + 1].c === 'ل' && (!L[i + 1].v || L[i + 1].v === SUKUN) && L.length - i > 3) {
      const n = L[i + 2];
      const sun = SUN.has(n.c) && n.c !== 'ل';
      out = (pre || 'e') + (sun ? C[n.c] : 'l') + '-';
      if (sun) n.sh = false;
      i += 2;
    } else { pre = ''; i = 0; }
    const last = L.length - 1;
    for (; i < L.length; i++) {
      const l = L[i], prev = L[i - 1], next = L[i + 1];
      const c = l.c;
      // long vowels and diphthongs
      if (c === 'ى' && prev && prev.v === KASRA) { out = out.replace(/e$/, '') + 'ee'; continue; }
      if (c === 'ا' || c === 'ى' || c === 'آ') {
        if (c === 'آ') { out += (out ? "'a" : 'a'); continue; }
        if (i === 0 || (out === '' || out.endsWith('-'))) {        // hamzat al-wasl / initial alef
          out += l.v ? V[l.v] || 'a' : (next && next.v === SUKUN ? 'e' : 'a');
          continue;
        }
        if (l.v === FATHATAN || /an$/.test(out) && prev && prev.v === FATHATAN) { if (!/an$/.test(out)) out += 'an'; continue; }
        if (i === last && /oo$/.test(out)) continue;               // silent alef after -oo (they did)
        if (!/a$/.test(out)) out += 'a';                           // long a (fatha already written)
        continue;
      }
      if (c === 'و' && prev && (!l.v || (l.v === SUKUN && prev.v === DAMMA)) && !l.sh && (prev.v === DAMMA || (!prev.v && i > 0 && C[prev.c] !== undefined))) {
        out = out.replace(/o$/, '') + 'oo'; continue;
      }
      if (c === 'ي' && prev && (!l.v || (l.v === SUKUN && prev.v === KASRA)) && !l.sh && (prev.v === KASRA || (!prev.v && i > 0))) {
        out = out.replace(/e$/, '') + 'ee'; continue;
      }
      if (c === 'ة') { out += (i === last ? '' : 't'); if (i === last && !/a$/.test(out)) out += 'a'; continue; }
      let s = C[c] !== undefined ? C[c] : c;
      const startOfStem = out === '' || out.endsWith('-');
      // a word never starts with two consonants: an unmarked first letter takes a vowel
      if (startOfStem && !l.v && next && !'اويى'.includes(next.c)) l.v = c === 'إ' ? KASRA : c === 'أ' && next.v === SUKUN ? FATHA : FATHA;
      if ((c === 'أ' || c === 'إ') && !l.v) l.v = c === 'إ' ? KASRA : FATHA;
      if (c === 'ي' && prev && prev.v === FATHA && (!l.v || l.v === SUKUN) && !l.sh) s = 'y';
      if (c === 'و' && prev && prev.v === FATHA && (!l.v || l.v === SUKUN) && !l.sh) s = 'w';
      out += l.sh ? s + s.slice(-1) : s;
      // the vowel, dropped at the end of the word (pause form)
      if (l.v && l.v !== SUKUN) {
        if (i === last) { if (l.v === FATHATAN) out += 'an'; }
        else out += V[l.v] || (l.v === FATHATAN ? 'an' : l.v === DAMMATAN ? 'on' : l.v === KASRATAN ? 'en' : '');
      }
    }
    out = out.replace(/''+/g, "'").replace(/^'/, '').replace(/-'/, '-').replace(/aa+/g, 'a').replace(/([^aeo])'$/, "$1'");
    out = out.replace(/^(wa|fa)'(?=[aeo])/, '$1 ');          // wa + hamza: "wa elahena", not "wa'elahena"
    return out || b;
  }

  function arabicToPhonetic(t, fallbackWord) {
    let s = t.replace(/[\u0621-\u0652\u0670\u0640]+/g, w => word(w, fallbackWord));
    s = s.replace(/،/g, ',').replace(/؛/g, ';').replace(/؟/g, '?').replace(/[٠-٩]/g, d => '٠١٢٣٤٥٦٧٨٩'.indexOf(d));
    return s.replace(/(^|[.!?:\n]\s*)([a-z])/g, (m, a, b) => a + b.toUpperCase());
  }
  // Words spoken TO a woman (the Virgin, a woman saint) end in "-ki" (نمجدكِ, لكِ, عليكِ), but the vowel marks the
  // pronunciation is built from often leave that last vowel out, which makes them sound masculine ("nomaggedok").
  // femCue tells from the words of a line who it speaks to; feminize writes such endings as said: "nomaggedokee".
  const bare = t => t.replace(/[\u064B-\u0652\u0670\u0640]/g, '');
  const FEM = /(^|[\s:،,.!؟])(اسألي|اسالي|اشفعي|اطلبي|افرحي|تهللي|ابتهجي|اذكري|انظري|اسمعي|أميلي|اميلي|انسي|تشفعي|تقبلي|اقبلي|ارحمي|احفظي|ساعدي|أعيني|كوني|تفضلي|تنسي|ابسطي|أيتها|ايتها|يا (مريم|العذراء|عذراء|والدة|أم |ام |بتول|البتول|ابنة|ممتلئة|سيدتي|ملكة|الملكة|حمامة|يمامة|عروس|عروسة|تابوت|منارة|مجمرة|زهرة|وردة|ذات|دميانة|مارينا|بربارة|القديسة|الطاهرة|العفيفة|المملوءة|مملوءة))/;
  const MASC = /(^|[\s:،,.!؟])(أيها|ايها|اللهم|يا (رب|الرب|ربنا|ربي|الله|إلهنا|الهنا|إلهي|الهي|يسوع|المسيح|ابن|سيدي|سيدنا|مخلص|المخلص|ملك|إله|اله|أبانا|ابانا|أبي|ابي|ميخائيل|جبرائيل|غبريال|يوحنا|مار|القديس|الشهيد|الأنبا|أنبا|انبا|سابق|البشير|الرسول))/;
  function femCue(ar) { const b = bare(ar || ''); return MASC.test(b) ? 'm' : FEM.test(b) ? 'f' : null; }
  // words whose last ك is part of the word, not "you": checked with and without و ف ب ل ك ال in front
  const NOT_YOU = new Set(('ملك ملوك أملاك املاك يملك تملك نملك أملك املك ممالك مالك ملاك ذلك كذلك تلك هناك هنالك أولئك اولئك ' +
    'مبارك تبارك بارك يبارك نبارك شارك يشارك مشارك مشترك شك ترك يترك تترك نترك اترك سلك يسلك نسلك تسلك مسالك فلك مسك يمسك تمسك ' +
    'شوك أشواك اشواك هلك يهلك تهلك هلاك سفك سمك أدرك ادرك يدرك ندرك شريك حرك تحرك يحرك ضحك يضحك صك إفك افك هتك دك سبك ديك معارك ' +
    'سلوك نسك يتحرك تتحرك نتحرك بطريرك بطرك يا بك').split(' '));
  NOT_YOU.delete('بك');
  const stems = a => { const out = [a]; let x = a.replace(/^[وف]/, ''); out.push(x); x = x.replace(/^[بلك]/, ''); out.push(x); out.push(x.replace(/^ال/, '')); out.push(x.replace(/^ل/, '')); out.push(a.replace(/^ال/, '')); return out; };
  function feminize(ar, lat) {
    const aw = String(ar || '').split(/\s+/).filter(Boolean), lw = String(lat || '').split(/(\s+)/);
    const words = lw.filter((w, i) => i % 2 === 0 && w);
    if (aw.length !== words.length) return lat;
    let k = 0;
    return lw.map((w, i) => {
      if (i % 2 || !w) return w;
      const a = bare(aw[k++]).replace(/[^\u0621-\u064A]/g, '');
      if (a.length < 2 || !/ك$/.test(a) || stems(a).some(x => NOT_YOU.has(x))) return w;
      return w.replace(/k([^A-Za-z']*)$/, 'kee$1');
    }).join('');
  }
  root.ArPhon = { arabicToPhonetic, word, femCue, feminize };
  if (typeof module !== 'undefined') module.exports = root.ArPhon;
})(typeof window !== 'undefined' ? window : globalThis);
