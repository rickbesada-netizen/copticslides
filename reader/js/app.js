/* Liturgy Reader – main application */
(function () {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const el = (tag, attrs = {}, ...kids) => {
    const e = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (v === undefined || v === null || v === false) continue;
      if (k === 'class') e.className = v; else if (k === 'html') e.innerHTML = v;
      else if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v === true ? '' : v);
    }
    for (const k of kids.flat()) if (k !== null && k !== undefined && k !== false) e.append(k.nodeType ? k : document.createTextNode(k));
    return e;
  };

  // Australian English is the reader's English display dialect.
  // Deliberately use whole-word forms, not blanket suffix substitution: keep
  // people's names, Coptic/Arabic phonetics and published Bible editions intact.
  const AU_SPELLING = Object.fromEntries([
    'savior saviour','saviors saviours',
    'honor honour','honors honours','honored honoured','honoring honouring','honorable honourable','honorably honourably',
    'dishonor dishonour','dishonors dishonours','dishonored dishonoured','dishonoring dishonouring','dishonorable dishonourable','dishonorably dishonourably',
    'favor favour','favors favours','favored favoured','favoring favouring','favorable favourable','favorably favourably','favorite favourite','favorites favourites','unfavorable unfavourable','unfavored unfavoured',
    'neighbor neighbour','neighbors neighbours','neighboring neighbouring','neighborhood neighbourhood','neighborhoods neighbourhoods','neighborly neighbourly',
    'labor labour','labors labours','labored laboured','laboring labouring','laborer labourer','laborers labourers',
    'color colour','colors colours','colored coloured','coloring colouring','colorful colourful','colorless colourless','discolored discoloured','discolor discolour',
    'behavior behaviour','behaviors behaviours','behavioral behavioural',
    'splendor splendour','splendors splendours','fervor fervour','ardor ardour','vigor vigour','valor valour','humor humour','humors humours','humored humoured','humoring humouring','odor odour','odors odours','rumor rumour','rumors rumours','rumored rumoured','clamor clamour','clamored clamoured','clamoring clamouring',
    'harbor harbour','harbors harbours','harbored harboured','harboring harbouring','armor armour','armors armours','armored armoured','armory armoury',
    'endeavor endeavour','endeavors endeavours','endeavored endeavoured','endeavoring endeavouring','parlor parlour','parlors parlours',
    'center centre','centers centres','centered centred','centering centring','theater theatre','theaters theatres','theatergoer theatregoer',
    'fiber fibre','fibers fibres','liter litre','liters litres','kilometer kilometre','kilometers kilometres',
    'defense defence','defenses defences','defenseless defenceless','offense offence','offenses offences','pretense pretence','pretenses pretences',
    'judgment judgement','judgments judgements','acknowledgment acknowledgement','acknowledgments acknowledgements',
    'fulfill fulfil','fulfills fulfils','fulfillment fulfilment','fulfillments fulfilments',
    'enroll enrol','enrolls enrols','enrollment enrolment','enrollments enrolments',
    'traveled travelled','traveling travelling','traveler traveller','travelers travellers','canceled cancelled','canceling cancelling','counselor counsellor','counselors counsellors','counseling counselling','counseled counselled',
    'labeled labelled','labeling labelling','modeled modelled','modeling modelling','marveled marvelled','marveling marvelling','equaled equalled','equaling equalling','signaled signalled','signaling signalling','quarreled quarrelled','quarreling quarrelling','tunneled tunnelled','tunneling tunnelling',
    'worshiped worshipped','worshiping worshipping','worshiper worshipper','worshipers worshippers',
    'gray grey','grayer greyer','grayest greyest','grayish greyish','mold mould','molds moulds','molded moulded','molding moulding','plow plough','plows ploughs','plowed ploughed','plowing ploughing','smolder smoulder','smolders smoulders','smoldered smouldered','smoldering smouldering',
    'aging ageing','jewelry jewellery','jeweler jeweller','jewelers jewellers','leukemia leukaemia','estrogen oestrogen','pediatric paediatric','pediatrics paediatrics','encyclopedia encyclopaedia','checkup check-up','airplane aeroplane','airplanes aeroplanes','programed programmed','programing programming','aluminum aluminium','skeptic sceptic','skeptics sceptics','skeptical sceptical','skepticism scepticism','maneuver manoeuvre','maneuvers manoeuvres','maneuvered manoeuvred','maneuvering manoeuvring',
    'analyze analyse','analyzes analyses','analyzed analysed','analyzing analysing','analyzer analyser','paralyze paralyse','paralyzes paralyses','paralyzed paralysed','paralyzing paralysing',
    'catalog catalogue','catalogs catalogues','cataloged catalogued','cataloging cataloguing','dialog dialogue','dialogs dialogues',
    ...['apolog','author','bapt','capital','character','civil','critic','custom','emphas','equal','global','harmon','ideal','idol','legal','local','memor','modern','neutral','normal','organ','personal','priorit','public','real','recogn','special','standard','summar','symbol','synchron','util','visual'].flatMap(root =>
      ['ize','izes','ized','izing','ization','izations','izer','izers'].map((suffix,i)=>root+suffix+' '+root+['ise','ises','ised','ising','isation','isations','iser','isers'][i]))
  ].map(pair => pair.split(' ')));
  function auEnglish(value) {
    if (typeof value !== 'string') return value;
    return value.replace(/\b[A-Za-z]+\b/g, word => {
      const key = word.toLowerCase();
      const replacement = Object.prototype.hasOwnProperty.call(AU_SPELLING, key) ? AU_SPELLING[key] : null;
      if (!replacement || /^[a-z]/.test(word) && /[A-Z]/.test(word.slice(1))) return word;
      if (word === word.toUpperCase()) return replacement.toUpperCase();
      if (word[0] === word[0].toUpperCase()) return replacement[0].toUpperCase() + replacement.slice(1);
      return replacement;
    });
  }
  // Canonical Scripture is intentionally exempt: preserve the publisher's text.
  const displayEnglish = r => /^(NKJV|WEB)$/i.test(r.source || '') ? (r.en || '') : auEnglish(r.en || '');

  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  // ------------------------------------------------------------------ settings
  const ALL_COLS = ['en', 'cop', 'ar', 'cop_lat', 'cop_ar', 'ar_lat', 'en_ar'];
  const LANGUAGE_SLOTS = [
    { key:'english', options:['en','en_ar','off'], label:'Left — English', ar:'العمود الأيسر — الإنجليزية' },
    { key:'coptic', options:['cop','cop_lat','cop_ar','off'], label:'Middle — Coptic', ar:'العمود الأوسط — القبطية' },
    { key:'arabic', options:['ar','ar_lat','off'], label:'Right — Arabic', ar:'العمود الأيمن — العربية' }
  ];
  const RTL_COLS = new Set(['ar', 'cop_ar', 'en_ar']);
  const ROLES = ['PRIEST', 'DEACON', 'PEOPLE', 'READER', 'ALL', 'BISHOP'];
  const DEFAULTS = {
    ui: (navigator.language || 'en').slice(0, 2) === 'ar' ? 'ar' : 'en', theme: 'book', mode: 'scroll', fs: 20, layout: 'auto',
    languageSlots: { english:['en'], coptic:['cop'], arabic:['ar'] }, extra: 'auto', roles: { PRIEST: true, DEACON: true, PEOPLE: true, READER: true, ALL: true, BISHOP: true },
    comments: true, smart: true, saintVerses: false, saintAsp: true, prelate: false, silent: false, bookPhon: true, copScan: true, slides: true, tv: false, dayStart: 0, fixedJdn: null
  };
  let S;
  function loadSettings() {
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem('lr.settings') || '{}'); } catch (e) { /* storage unavailable */ }
    S = Object.assign(JSON.parse(JSON.stringify(DEFAULTS)), saved);
    S.languageSlots = { ...DEFAULTS.languageSlots, ...(saved.languageSlots || {}) };
    if (!saved.languageSlots && saved.on) {
      for (const slot of LANGUAGE_SLOTS) {
        const variants = slot.options.slice(0,-1);
        // A previously enabled transliteration replaces its native script.
        const selected = variants.slice(1).find(c=>saved.on[c]) || (saved.on[variants[0]] ? variants[0] : null);
        S.languageSlots[slot.key] = selected || 'off';
      }
    }
    // each column holds an ordered list of formats: the first is the main line, the rest are smaller lines under it
    for (const slot of LANGUAGE_SLOTS) {
      let v = S.languageSlots[slot.key];
      v = Array.isArray(v) ? v : (v === 'off' || v == null ? [] : [v]);
      S.languageSlots[slot.key] = [...new Set(v.filter(c => slot.options.includes(c) && c !== 'off'))];
    }
    if (LANGUAGE_SLOTS.every(slot => !S.languageSlots[slot.key].length)) S.languageSlots.english = ['en'];
    if (!['auto', 'under', 'cols'].includes(S.extra)) S.extra = 'auto';
    save();
    S.roles = Object.assign({}, DEFAULTS.roles, S.roles);
    if (!['book', 'night', 'light', 'sepia'].includes(S.theme)) S.theme = 'book';
  }
  function save() { try { localStorage.setItem('lr.settings', JSON.stringify(S)); } catch (e) { /* ignore */ } }
  const t = k => { const L = I18N[S.ui] || I18N.en; return auEnglish((k in L) ? L[k] : (k in I18N.en ? I18N.en[k] : k)); };
  const tt = o => !o ? '' : (S.ui === 'ar' ? (o.ar || auEnglish(o.en)) : (auEnglish(o.en) || o.ar));
  const locale = () => S.ui === 'ar' ? 'ar-EG' : S.ui === 'en' ? 'en-AU' : S.ui;

  function applyTheme() {
    const r = document.documentElement;
    r.dataset.theme = S.theme;
    r.style.setProperty('--fs', S.fs + 'px');
    r.lang = S.ui === 'en' ? 'en-AU' : S.ui; r.dir = S.ui === 'ar' ? 'rtl' : 'ltr';
    document.body.classList.toggle('hide-comments', !S.comments);
    document.title = t('app');
    // the phone's status bar takes the top bar's colour (in the Android app and as the browser's theme colour)
    requestAnimationFrame(() => {
      const bar = document.querySelector('.bar'), m = /(\d+),\s*(\d+),\s*(\d+)/.exec(getComputedStyle(bar || document.body).backgroundColor) || [];
      if (!m[1]) return;
      const hex = '#' + [m[1], m[2], m[3]].map(v => (+v).toString(16).padStart(2, '0')).join('');
      const meta = document.querySelector('meta[name="theme-color"]'); if (meta) meta.content = hex;
      try { window.CopticApp && window.CopticApp.setBarColor(hex); } catch (e) { }
    });
  }

  document.addEventListener('click', e => { const t = e.target.closest && e.target.closest('.row.otherday-tog'); if (t) document.body.classList.toggle('show-otherdays'); });
  // ------------------------------------------------------------------ dates
  function nowJDN() {
    if (S.fixedJdn) return S.fixedJdn;
    const d = new Date();
    let j = CopticCal.todayJDN(d);
    const st = dayStartMin();
    if (st && d.getHours() * 60 + d.getMinutes() >= st) j += 1;
    return j;
  }
  // when the liturgical day turns over: minutes after midnight (0 = midnight). Old settings kept whole hours.
  function dayStartMin() {
    const v = S.dayStart;
    if (typeof v === 'number') return v > 0 && v < 24 ? v * 60 : 0;
    const m = /^(\d{1,2}):(\d{2})$/.exec(v || ''); return m ? (+m[1] * 60 + +m[2]) % 1440 : 0;
  }
  const hhmm = n => String(Math.floor(n / 60)).padStart(2, '0') + ':' + String(n % 60).padStart(2, '0');
  // move to the next day by itself while the app stays open
  let lastDay = null;
  setInterval(() => { if (S.fixedJdn) return; const j = nowJDN(); if (lastDay !== null && j !== lastDay) { try { route(); } catch (e) {} } lastDay = j; }, 30000);
  const gregText = j => { const g = CopticCal.jdnToGreg(j); return new Date(g.y, g.m - 1, g.d).toLocaleDateString(locale(), { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' }); };
  const copText = j => CopticCal.formatCoptic(j, S.ui === 'ar' ? 'ar' : 'en');

  // ------------------------------------------------------------------ data
  let LIB = null;
  const cache = new Map();
  const DATA_V = '197d4fc395';   // stamped by tools/build-offline-manifest.py so phones never reuse old data
  const getJSON = url => { if (!cache.has(url)) cache.set(url, fetch(/^data\//.test(url) ? url + (url.includes('?') ? '&' : '?') + 'v=' + DATA_V : url, { cache: 'no-cache' }).then(r => { if (!r.ok) throw new Error(url + ' ' + r.status); return r.json(); })); return cache.get(url); };
  // The supplied Al-Asas book is a separate, attributed source. A failed or
  // unavailable source download must not remove any existing prayer text.
  let deaconBookPromise;
  function deaconBook() {
    if (!deaconBookPromise) deaconBookPromise = getJSON('data/deacon-book.json')
      .then(b => b && Array.isArray(b.sections) ? b : null)
      .catch(() => null);
    return deaconBookPromise;
  }
  // The printed book is a supplemental source, not a separate navigation section.
  // Only complete melodies enter the existing Saints' Glorifications catalogue.
  // Responses remain internal and are resolved into the actual service by date/rite.
  async function integrateDeaconSource(lib) {
    const b = await deaconBook(), host = lib.nodes.saints;
    if (!b || !host) return;
    for (const s of b.sections.filter(s => s.category === 'melody')) {
      lib.docs[s.id] = { file: 'deacon-book.json', title: s.title, heads: s.rows
        .map((r, i) => r.kind === 'heading' ? [i, r.en] : null).filter(Boolean) };
      if (!host.items.some(x => x.doc === s.id)) host.items.push({ doc: s.id });
    }
    const tamgeed = lib.nodes.tamgeed;
    if (tamgeed && !tamgeed.items.some(x => x.node === 'saints')) tamgeed.items.push({ node: 'saints' });
  }
  function sourceSaintKey(book, x) {
    return book?.sections.find(s => s.saintIds?.includes(x.id))?.key;
  }
  async function library() {
    if (!LIB) {
      const lib = await getJSON('data/library.json');
      addReadingNodes(lib); applyKiahk(lib); addSaintYearNodes(lib);
      await integrateDeaconSource(lib);
      LIB = lib;
    }
    return LIB;
  }
  // Strict identity and rite matching: no name substring, no approximate saint
  // substitution and no replacement of a different rite by a madeeh.
  async function bookSaintRows(x, kind) {
    const b = await deaconBook();
    if (!b) return [];
    const s = b.sections.find(s => Array.isArray(s.saintIds) && s.saintIds.includes(x.id) &&
      (kind === 'melody' ? s.category === 'melody' : s.category === 'rite' && s.rite === kind));
    return s ? s.rows.map(r => ({ ...r })) : [];
  }
  async function sourcedSaintRows(x, H, kind) {
    const rows = await bookSaintRows(x, kind);
    return rows.length ? rows : H ? sxRows(x, H, kind) : [];
  }
  // Saints of the year: one document per Coptic month with every Synaxarium saint's composed hymns.
  function addSaintYearNodes(lib) {
    if (lib.nodes['saints-year']) return;
    const M = CopticCal.MONTHS, AR = M.ar || [];
    const ids = M.en.map((m, i) => { const id = 'sxm-' + (i + 1); lib.docs[id] = { virtual: true, title: { en: m + ' — saints’ hymns', ar: (AR[i] || m) + ' — ألحان القديسين' }, heads: [] }; return id; });
    lib.nodes['saints-year'] = { id: 'saints-year', title: { en: 'Saints of the Year — hymns', ar: 'قديسو السنة — ألحان' }, icon: 'psalmody', view: 'list', items: ids.map(doc => ({ doc })) };
    const host = lib.nodes['saint-doxologies'] || lib.nodes.psalmody;
    if (host && !host.items.some(x => x.node === 'saints-year')) host.items.push({ node: 'saints-year' });
  }
  async function buildSaintMonth(id) {
    const n = +id.slice(4), H = await saintHymns(), L = (await getJSON('data/saints-year.json')).saints.filter(x => +x.day.split('-')[0] === n);
    const rows = [];
    // Include feasts attested by the source, even when the imported Synaxarium omits one.
    const b = await deaconBook(), curated = (await getJSON('data/saints.json')).saints;
    for (const x of curated.filter(x => sourceSaintKey(b, x))) for (const day of x.days.filter(day => +day.split('-')[0] === n)) {
      if (!L.some(y => y.day === day && sourceSaintKey(b, y) === sourceSaintKey(b, x))) L.push({ ...x, day, title: 'Feast of ' + x.en });
    }
    L.sort((x,y) => +x.day.split('-')[1] - +y.day.split('-')[1]);
    const seen = new Set();
    for (const x of L) {
      const key = sourceSaintKey(b,x), kday = x.day + ':' + key;
      if (key && seen.has(kday)) continue;
      if (key) seen.add(kday);
      const d = x.day.split('-')[1];
      rows.push({ kind: 'heading', en: d + ' ' + CopticCal.MONTHS.en[n - 1] + ' — ' + x.en.replace(/^the /, ''), ar: d + ' ' + ((CopticCal.MONTHS.ar || [])[n - 1] || '') + ' — ' + x.ar }, { kind: 'rubric', en: x.title, ar: '' });
      for (const k of ['hiten', 'adam', 'watos', 'praxis', 'gospel', 'melody']) {
        const hymn = k === 'hiten' ? await bookSaintRows(x, k) : await sourcedSaintRows(x, H, k);
        rows.push(...hymn.map(r => r.kind === 'heading' ? Object.assign({}, r, { kind: 'rubric', cls: 'sxsub' }) : r).filter(r => !H || r.en !== H.note.en));
      }
    }
    rows.splice(0, 0, { kind: 'rubric', en: 'Verified printed texts are used where available. Other entries retain the existing composed or general responses. ' + (H?.note?.en || ''), ar: 'تُستخدم النصوص المطبوعة الموثقة حيث تتوفر، وتبقى المردات العامة أو المؤلفة السابقة في بقية المواضع. ' + (H?.note?.ar || '') });
    return { id, title: LIB.docs[id].title, rows };
  }
  // Month of Kiahk (Koiak, 4th Coptic month): the Midnight Praises open the Annual & Kiahk Psalmody automatically.
  // The ordinary Sunday order stays reachable as "mp-1-annual"; outside Kiahk that entry is hidden.
  const isKiahk = () => { try { return CopticCal.jdnToCoptic(nowJDN()).m === 4; } catch (e) { return false; } };
  function applyKiahk(lib) {
    const k = lib.docs['mp-kiahk'], a = lib.docs['mp-1-annual'];
    if (!k || !a) return;
    // One Midnight Praises entry for the whole year: the Kiahk text during Kiahk, the annual one otherwise.
    // The day's Psali and Theotokia are put in automatically by withDayTheotokia.
    for (const n of Object.values(lib.nodes)) if (n.items) n.items = n.items.filter(x => x.doc !== 'mp-kiahk' && x.doc !== 'mp-1-annual');
    if (isKiahk()) lib.docs['mp-1'] = Object.assign({}, k, { parent: 'mp-kiahk', kiahk: true, title: { en: 'Midnight Praises (Tasbeha) — Month of Kiahk', ar: 'تسبحة نصف الليل — شهر كيهك' } });
    else lib.docs['mp-1'] = Object.assign({}, lib.docs['mp-1'], { title: { en: 'Midnight Praises (Tasbeha)', ar: 'تسبحة نصف الليل', ar_lat: 'Tasbeha nesf el-llayl' } });
  }
  async function loadDoc(id) {
    const lib = await library();
    const m = lib.docs[id];
    if (/^(?:catalog-)?song-\d+$/.test(id)) return songDoc(id);
    if (/^bible:/.test(id)) return bibleChapterDoc(id);
    if (!m) return null;
    if (m.virtual && /^sxm-\d+$/.test(id)) return { meta: m, sec: await buildSaintMonth(id) };
    if (id === 'saint-melodies-today') { const rows = await saintMelodiesToday(); return { meta: m, sec: { id, title: m.title, rows: rows.length ? rows : [{ kind: 'rubric', en: 'No saint’s melody for today.', ar: 'لا يوجد مديح لقديس اليوم.' }] } }; }
    if (m.virtual) return { meta: m, sec: await buildReadingDoc(id) };
    const d = await getJSON('data/' + m.file);
    const sec = d.sections.find(s => s.id === (m.parent || id));
    if (!sec) return null;
    if (!m.parent) return { meta: m, sec };
    return { meta: m, sec: { id, title: m.title, rows: sec.rows.slice(m.start, m.end == null ? undefined : m.end) } };
  }
  const nodeDocs = n => (n ? n.items.filter(x => x.doc).map(x => x.doc) : []);
  function nodeOfDoc(id) {
    let last = null;
    try { last = sessionStorage.getItem('lr.node'); } catch (e) { /* ignore */ }
    if (last && LIB.nodes[last] && nodeDocs(LIB.nodes[last]).includes(id)) return LIB.nodes[last];
    return Object.values(LIB.nodes).find(n => nodeDocs(n).includes(id)) || null;
  }
  function parentOfNode(nid) {
    let preferred;
    try { preferred = JSON.parse(sessionStorage.getItem('lr.parents') || '{}')[nid]; } catch(e) {}
    const valid = n => n && n.items.some(x => x.node === nid);
    return valid(LIB.nodes[preferred]) ? LIB.nodes[preferred] : Object.values(LIB.nodes).find(valid) || null;
  }
  const iconOf = key => (window.TILE_ART[key] || window.TILE_ART.default);




  // ------------------------------------------------------------------ Director notes and documents (shared, Supabase)
  // Everyone sees the director's notes ("this hymn is in the tune of ...") and attached documents;
  // only directors who sign in can add, change or remove them.
  const SB_URL = 'https://jeovbbtpjpgdaruzauee.supabase.co', SB_KEY = 'sb_publishable_nxOCxuA75XAi4x2IdQkRUg_xu0Njzml';
  const DIR = { client: null, user: null, director: false, notes: new Map(), loading: null };
  function loadScript(src) { return new Promise((res, rej) => { const s = document.createElement('script'); s.src = src; s.onload = res; s.onerror = () => rej(new Error('offline')); document.head.append(s); }); }
  async function sb() {
    if (DIR.client) return DIR.client;
    if (!window.supabase) await loadScript('js/vendor/supabase.js');
    DIR.client = window.supabase.createClient(SB_URL, SB_KEY, { auth: { persistSession: true, storageKey: 'lr.director' } });
    const { data } = await DIR.client.auth.getSession();
    await setDirector(data.session && data.session.user);
    DIR.client.auth.onAuthStateChange((_e, sess) => setDirector(sess && sess.user));
    return DIR.client;
  }
  async function setDirector(user) {
    DIR.user = user || null; DIR.director = false;
    if (user) { try { const { data } = await DIR.client.rpc('coptic_is_director'); DIR.director = !!data; } catch (e) { } }
    document.body.classList.toggle('director', DIR.director);
  }
  const rowKey = r => { const s = (r.en || r.cop || r.ar || r.kind || '').slice(0, 80); let h = 5381; for (let i = 0; i < s.length; i++) h = ((h * 33) ^ s.charCodeAt(i)) >>> 0; return h.toString(36); };
  async function loadNotes(prefix) {
    try {
      const c = await sb();
      const { data, error } = await c.from('coptic_notes').select('*').or(`target.eq.${prefix},target.like.${prefix}#%`).order('created_at');
      if (error) throw error;
      const m = new Map(); for (const n of data) { if (!m.has(n.target)) m.set(n.target, []); m.get(n.target).push(n); }
      return m;
    } catch (e) { return new Map(); }
  }
  function noteBox(n) {
    const url = n.file_path ? `${SB_URL}/storage/v1/object/public/coptic-director/${n.file_path.split('/').map(encodeURIComponent).join('/')}` : null;
    const box = el('div', { class: 'dnote' }, el('span', { class: 'dn-l' }, S.ui === 'ar' ? 'ملاحظة المرتل' : 'Director’s note'),
      n.body ? el('div', { class: 'dn-b' }, n.body) : null,
      url ? (/^image\//.test(n.file_type || '') ? el('a', { href: url, target: '_blank', rel: 'noopener' }, el('img', { src: url, alt: n.file_name || '', loading: 'lazy' }))
        : /^audio\//.test(n.file_type || '') ? el('audio', { controls: true, preload: 'none', src: url })
        : el('a', { class: 'dn-f', href: url, target: '_blank', rel: 'noopener' }, '📎 ' + (n.file_name || 'Document'))) : null);
    if (DIR.director) box.append(el('button', { class: 'dn-e', onclick: e => { e.stopPropagation(); editNote(n.target, n); } }, S.ui === 'ar' ? 'تعديل' : 'Edit'));
    return box;
  }
  async function decorateNotes(docId, list, rows, head) {
    const notes = await loadNotes(docId);
    if (current.id !== docId) return;
    const top = el('div', { class: 'dnotes-top' }, (notes.get(docId) || []).map(noteBox));
    if (DIR.director) top.append(el('button', { class: 'dn-add', onclick: () => editNote(docId) }, S.ui === 'ar' ? '+ ملاحظة أو ملف لهذه الصلاة' : '+ Note or document for this service'));
    head.after(top);
    for (const rowEl of list.querySelectorAll('.row')) {
      const r = rows.find(x => String(x._i) === rowEl.dataset.i);
      if (!r || r.kind === 'role') continue;
      if (r.kind === 'heading' && devOn() && current.blocks && current.blocks.includes(rowKey(r))) {
        const c = devControls('doc:' + docId, current.blocks, rowKey(r), r._hiddenSec, true);
        if (c) { c.classList.add('dv-sec'); rowEl.append(c); }
        if (r._hiddenSec) rowEl.classList.add('dv-hidden');
      }
      const target = docId + '#' + rowKey(r);
      const ns = notes.get(target) || [];
      let after = rowEl;
      for (const n of ns) { const b = noteBox(n); after.after(b); after = b; }
      if (DIR.director) rowEl.append(el('button', { class: 'dn-pen', title: 'Add a note or document here', onclick: e => { e.stopPropagation(); editNote(target); } }, '✎'));
    }
  }
  function editNote(target, note) {
    const card = $('#modalCard');
    const ta = el('textarea', { rows: 4, placeholder: 'e.g. Sung in the tune of …' }); ta.value = note ? note.body : '';
    const file = el('input', { type: 'file' });
    const msg = el('p', { class: 'note' });
    const close = () => { $('#modal').classList.remove('open'); $('#modal').setAttribute('aria-hidden', 'true'); };
    const save = async () => {
      msg.textContent = 'Saving…';
      try {
        const c = await sb(); let file_path = note ? note.file_path : null, file_name = note ? note.file_name : null, file_type = note ? note.file_type : null;
        const f = file.files[0];
        if (f) {
          file_path = target.replace(/[^A-Za-z0-9_.-]+/g, '_') + '/' + Date.now() + '-' + f.name.replace(/[^A-Za-z0-9_.-]+/g, '_');
          const up = await c.storage.from('coptic-director').upload(file_path, f, { contentType: f.type || undefined });
          if (up.error) throw up.error; file_name = f.name; file_type = f.type;
        }
        const rec = { target, body: ta.value.trim(), file_path, file_name, file_type, updated_at: new Date().toISOString() };
        const q = note ? c.from('coptic_notes').update(rec).eq('id', note.id) : c.from('coptic_notes').insert(rec);
        const { error } = await q; if (error) throw error;
        close(); rerender();
      } catch (e) { msg.textContent = 'Could not save: ' + (e.message || e); }
    };
    const del = async () => {
      try { const c = await sb(); if (note.file_path) await c.storage.from('coptic-director').remove([note.file_path]); await c.from('coptic_notes').delete().eq('id', note.id); close(); rerender(); }
      catch (e) { msg.textContent = 'Could not delete: ' + (e.message || e); }
    };
    card.replaceChildren(el('h3', {}, note ? 'Edit note' : 'Add a note'), ta,
      el('div', { class: 'sr' }, el('div', { class: 'lb' }, 'Attach a document, picture or recording (optional)'), file),
      note && note.file_name ? el('p', { class: 'note' }, 'Attached: ' + note.file_name) : null, msg,
      el('div', { class: 'sr' }, el('button', { class: 'btn', onclick: save }, 'Save'), ' ', note ? el('button', { class: 'btn', onclick: del }, 'Delete') : null, ' ', el('button', { class: 'btn', onclick: close }, 'Cancel')));
    $('#modal').classList.add('open'); $('#modal').setAttribute('aria-hidden', 'false');
  }
  function saintSettings(body, row) {
    const box = el('div');
    body.append(el('div', { class: 'sh' }, S.ui === 'ar' ? 'ألحان القديسين' : "Saints' hymns"), box);
    getJSON('data/saints.json').then(d => {
      const opt = [['auto', S.ui === 'ar' ? 'في تذكاره' : 'On their day'], ['on', S.ui === 'ar' ? 'دائماً' : 'Always'], ['off', S.ui === 'ar' ? 'إيقاف' : 'Off']];
      box.append(row(S.ui === 'ar' ? 'المديحة ومرد الإبركسيس والإنجيل' : 'Melody, Praxis and Gospel responses',
        S.ui === 'ar' ? 'تظهر تلقائياً في يوم تذكار القديس.' : 'Shown automatically on the saint’s commemoration, or always / never.'));
      for (const x of d.saints) box.append(row(S.ui === 'ar' ? x.ar : x.en.replace(/^the /, ''), null,
        el('select', { onchange: e => { S.saints = Object.assign({}, S.saints || {}, { [x.id]: e.target.value }); save(); rerender(); } },
          opt.map(([v, l]) => el('option', { value: v, selected: ((S.saints || {})[x.id] || 'auto') === v ? true : null }, l)))));
    }).catch(() => {});
  }
  function directorSettings(body, row) {
    const box = el('div');
    body.append(el('div', { class: 'sh' }, S.ui === 'ar' ? 'المرتل / المسؤول' : 'Director'), box);
    const draw = () => {
      if (DIR.user) {
        box.replaceChildren(row(DIR.user.email, DIR.director ? 'Signed in as director: tap ✎ beside any prayer to add a note or document. Everyone using the app sees them.' : 'Signed in, but this account is not a director.',
          el('button', { class: 'btn', onclick: async () => { await (await sb()).auth.signOut(); draw(); rerender(); } }, 'Sign out')),
          DIR.director ? row('Developer mode', 'Rearrange: move tiles, list items and sections of a service earlier or later, or hide them (◀ ▶ ▲ ▼ ✕). Everyone sees your arrangement.',
            el('label', { class: 'sw' }, el('input', { type: 'checkbox', checked: S.devMode ? true : null, onchange: e => { S.devMode = e.target.checked; save(); document.body.classList.toggle('dev', devOn()); route(); } }), el('span'))) : null);
        return;
      }
      const em = el('input', { type: 'email', placeholder: 'Email', autocomplete: 'username' });
      const pw = el('input', { type: 'password', placeholder: 'Password', autocomplete: 'current-password' });
      const msg = el('div', { class: 'hn' });
      const go = async up => {
        msg.textContent = '…';
        try {
          const c = await sb();
          const r = up ? await c.auth.signUp({ email: em.value.trim(), password: pw.value }) : await c.auth.signInWithPassword({ email: em.value.trim(), password: pw.value });
          if (r.error) throw r.error;
          if (up && !r.data.session) { msg.textContent = 'Account created. Check your email to confirm it, then sign in here.'; return; }
          await setDirector(r.data.user); draw(); rerender();
        } catch (e) { msg.textContent = e.message || String(e); }
      };
      box.replaceChildren(row('Director sign-in', 'Directors can add notes ("this hymn is in the tune of …") and documents that everyone sees.', em, pw,
        el('div', {}, el('button', { class: 'btn', onclick: () => go(false) }, 'Sign in'), ' ', el('button', { class: 'btn', onclick: () => go(true) }, 'Create account')), msg));
    };
    draw();
  }

  try { if (localStorage.getItem('lr.director')) sb().then(() => rerender()).catch(() => {}); } catch (e) { }
  loadLayout().then(() => { document.body.classList.toggle('dev', devOn()); route(); }).catch(() => {});

  // ------------------------------------------------------------------ developer mode: rearrange (directors)
  // The order and visibility of the home tiles, every list or tile page and the sections inside a service.
  // Stored in Supabase (coptic_layout) so everyone sees the director's arrangement; cached on the device.
  let LAYOUT = (() => { try { return JSON.parse(localStorage.getItem('lr.layout') || '{}'); } catch (e) { return {}; } })();
  const devOn = () => DIR.director && S.devMode;
  async function loadLayout() {
    try {
      const c = await sb(); const { data, error } = await c.from('coptic_layout').select('key,value');
      if (error) throw error;
      LAYOUT = {}; for (const r of data) LAYOUT[r.key] = r.value;
      try { localStorage.setItem('lr.layout', JSON.stringify(LAYOUT)); } catch (e) { }
    } catch (e) { }
  }
  async function saveLayout(key) {
    try { localStorage.setItem('lr.layout', JSON.stringify(LAYOUT)); } catch (e) { }
    try { const c = await sb(); const { error } = await c.from('coptic_layout').upsert({ key, value: LAYOUT[key], updated_at: new Date().toISOString() }); if (error) throw error; }
    catch (e) { alertMsg('Could not save the arrangement: ' + (e.message || e)); }
  }
  function alertMsg(m) { const b = el('div', { class: 'dn-toast' }, m); document.body.append(b); setTimeout(() => b.remove(), 3500); }
  const itemKey = it => it.doc ? 'doc:' + it.doc : it.node ? 'node:' + it.node : 'sp:' + it.special;
  // order + hide a list of items by the saved arrangement (hidden ones kept, flagged, in developer mode)
  function arrange(key, items, keyOf) {
    const L = LAYOUT[key]; if (!L) return items;
    const pos = new Map((L.order || []).map((k, i) => [k, i]));
    const out = items.map((it, i) => ({ it, i, k: keyOf(it) }))
      .sort((a, b) => (pos.has(a.k) ? pos.get(a.k) : 1e3 + a.i) - (pos.has(b.k) ? pos.get(b.k) : 1e3 + b.i));
    const hidden = new Set(L.hidden || []);
    return out.filter(x => devOn() || !hidden.has(x.k)).map(x => (hidden.has(x.k) ? Object.assign({}, x.it, { _hidden: true }) : x.it));
  }
  function devMove(key, keys, k, dir) {
    const L = LAYOUT[key] = Object.assign({ order: [], hidden: [] }, LAYOUT[key]);
    const order = keys.slice(); const i = order.indexOf(k), j = i + dir;
    if (i < 0 || j < 0 || j >= order.length) return;
    [order[i], order[j]] = [order[j], order[i]]; L.order = order;
    saveLayout(key).then(() => route());
  }
  function devHide(key, k) {
    const L = LAYOUT[key] = Object.assign({ order: [], hidden: [] }, LAYOUT[key]);
    L.hidden = L.hidden.includes(k) ? L.hidden.filter(x => x !== k) : [...L.hidden, k];
    saveLayout(key).then(() => route());
  }
  function devControls(key, keys, k, hidden, vertical) {
    if (!devOn()) return null;
    const b = (txt, title, f) => el('button', { class: 'dv-b', title, onclick: e => { e.preventDefault(); e.stopPropagation(); f(); } }, txt);
    return el('span', { class: 'dv' }, b(vertical ? '▲' : '◀', 'Move earlier', () => devMove(key, keys, k, -1)),
      b(vertical ? '▼' : '▶', 'Move later', () => devMove(key, keys, k, 1)), b(hidden ? '↺' : '✕', hidden ? 'Show again' : 'Hide', () => devHide(key, k)));
  }
  // sections of a service: a section is a heading and the rows up to the next heading
  function arrangeSections(docId, rows) {
    const key = 'doc:' + docId; const L = LAYOUT[key];
    const blocks = []; let cur = { k: '_top', rows: [] };
    for (const r of rows) { if (r.kind === 'heading') { blocks.push(cur); cur = { k: rowKey(r), rows: [r] }; } else cur.rows.push(r); }
    blocks.push(cur);
    if (!L) return { rows, blocks };
    const pos = new Map((L.order || []).map((k, i) => [k, i])), hidden = new Set(L.hidden || []);
    const sorted = [blocks[0], ...blocks.slice(1).map((b, i) => ({ b, i })).sort((x, y) => (pos.has(x.b.k) ? pos.get(x.b.k) : 1e3 + x.i) - (pos.has(y.b.k) ? pos.get(y.b.k) : 1e3 + y.i)).map(x => x.b)];
    const out = [];
    for (const b of sorted) {
      if (hidden.has(b.k)) { if (devOn()) out.push(Object.assign({}, b.rows[0], { _hiddenSec: true })); continue; }
      out.push(...b.rows);
    }
    return { rows: out, blocks: sorted };
  }

  // ------------------------------------------------------------------ translation of English-only texts (Synaxarium etc.)
  const TR_FN = SB_URL + '/functions/v1/coptic-translate';
  const trHash = s => { let h = 5381; for (let i = 0; i < s.length; i++) h = ((h * 33) ^ s.charCodeAt(i)) >>> 0; return h.toString(36) + s.length; };
  async function translateRows(rows) {
    // Arabic: fills the Arabic column whenever it is shown; French, Spanish, German, Italian: replace
    // the English text when the app is in that language
    const langs = [];
    if (Object.values(S.languageSlots || {}).flat().some(c => c === 'ar' || c === 'ar_lat')) langs.push('ar');
    if (['fr', 'es', 'de', 'it'].includes(S.ui)) langs.push(S.ui);
    const get = k => { try { return localStorage.getItem(k); } catch (e) { return null; } };
    const put = (k, v) => { try { localStorage.setItem(k, v); } catch (e) { } };
    for (const lang of langs) {
      const todo = rows.filter(r => r.tr && (r.en_src || r.en) && !(lang === 'ar' && r.ar));
      const need = todo.filter(r => get('lr.tr.' + lang + '.' + trHash(r.en_src || r.en)) == null);
      for (let i = 0; i < need.length; i += 15) {
        const batch = need.slice(i, i + 15);
        try {
          const res = await fetch(TR_FN, { method: 'POST', headers: { 'content-type': 'application/json', apikey: SB_KEY }, body: JSON.stringify({ texts: batch.map(r => r.en_src || r.en), lang }) });
          const j = await res.json(); if (!res.ok || !j.texts) throw new Error(j.error || res.status);
          batch.forEach((r, k) => { if (j.texts[k] && j.texts[k] !== (r.en_src || r.en)) put('lr.tr.' + lang + '.' + trHash(r.en_src || r.en), j.texts[k]); });
        } catch (e) { console.warn('translation unavailable', e); break; }
      }
      for (const r of todo) {
        const v = get('lr.tr.' + lang + '.' + trHash(r.en_src || r.en)); if (v == null) continue;
        if (lang === 'ar') r.ar = v; else { r.en_src = r.en_src || r.en; r.en = v; }
      }
    }
    return rows;
  }

  // ------------------------------------------------------------------ Songs (built-in catalogue)
  I18N.en.cat_songs = 'Songs'; if (I18N.ar) I18N.ar.cat_songs = 'الترانيم';
  const SongDB = {
    open() { return new Promise((res, rej) => { const r = indexedDB.open('lr-songs', 1); r.onupgradeneeded = () => r.result.createObjectStore('kv'); r.onsuccess = () => res(r.result); r.onerror = () => rej(r.error); }); },
    async get(k) { const db = await this.open(); return new Promise(res => { const q = db.transaction('kv').objectStore('kv').get(k); q.onsuccess = () => { db.close(); res(q.result); }; q.onerror = () => { db.close(); res(undefined); }; }); }
  };
  let SONGS = null;
  const norm = s => String(s || '').normalize('NFKC').toLowerCase().replace(/[\u064b-\u065f\u0670\u06d6-\u06ed]/g,'').replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
  // Keep older device-only song links and selections intact; catalogue IDs are independent.
  const legacySongs = () => SongDB.get('deck').then(d => d && Array.isArray(d.songs) ? d.songs : []).catch(() => []);
  async function songs() {
    if (!SONGS) SONGS = Promise.all([Promise.all(['data/song-catalogue-v3-1.json','data/song-catalogue-v3-2.json'].map(getJSON)).then(parts=>({songs:parts.flatMap(x=>x.songs)})).catch(()=>getJSON('data/song-catalogue-v2.json')), legacySongs()]).then(([d, legacy]) => {
      const list = d.songs.slice(), titles = new Set(list.map(s => norm(s.title)));
      legacy.forEach((s, i) => {
        if (s.title && Array.isArray(s.slides) && !titles.has(norm(s.title))) list.push({ ...s, id: 'song-' + i, label: s.title, category: 'Personal songs' });
      });
      return { songs: list };
    }).catch(e => { SONGS = null; cache.delete('data/song-catalogue-v3-1.json'); cache.delete('data/song-catalogue-v3-2.json'); cache.delete('data/song-catalogue-v2.json'); throw e; });
    return SONGS;
  }
  const getFavorites = deck => { try { const old=JSON.parse(localStorage.getItem('praise-favorites') || '[]'); return new Set(deck.songs.filter(s=>old.includes(s.id) || old.some(x=>norm(x)===norm(s.title))).map(s=>s.id)); } catch (e) { return new Set(); } };
  const saveFavorites = f => { try { localStorage.setItem('praise-favorites', JSON.stringify([...f])); } catch(e) {} };
  async function viewSongs() {
    current = { id: null, rows: [], cols: [] };
    setBar(t('cat_songs'), { back: true, keep: true });
    view.replaceChildren(el('p', { class: 'note' }, t('loading')));
    const deck = await songs();
    if (location.hash !== '#/songs') return;
    const ar = S.ui === 'ar', favorites = getFavorites(deck);
    const box = el('div', { class: 'list' }), count = el('p', { class: 'note', 'aria-live': 'polite' });
    const q = el('input', { type: 'search', placeholder: ar ? 'ابحث بالعنوان أو الكلمات' : 'Search songs by title or lyrics', 'aria-label': ar ? 'ابحث عن ترنيمة' : 'Search songs' });
    const cat = el('select', { 'aria-label': ar ? 'الفئة' : 'Song category' }, el('option', { value: '' }, ar ? 'جميع الفئات' : 'All categories'), ...[...new Set(deck.songs.map(s=>s.category))].sort().map(x=>el('option',{value:x},x)));
    const fav = el('button', { class: 'btn', 'aria-pressed': 'false' }, ar ? 'المفضلة' : 'Favourites');
    let onlyFav = false, letter = '';
    const az = el('div', { class: 'song-letters', 'aria-label': ar ? 'فهرس أبجدي' : 'Alphabetical index' });
    const sorted = deck.songs.slice().sort((a,b)=>a.title.localeCompare(b.title,'en',{numeric:true}) || a.id.localeCompare(b.id));
    const initial = x => /^[A-Za-z]/.test(x.title) ? x.title[0].toUpperCase() : '#';
    const letters = ['', ...new Set(sorted.map(initial))];
    function draw() {
      const f = norm(auEnglish(q.value)), matched = sorted.filter(s => (!f || norm(auEnglish(s.label + ' ' + s.slides.join(' ') + ' ' + (s.arabicSlides || []).join(' ') + ' ' + (s.verses || []).flatMap(v => ['en','ar','ar_lat','src'].flatMap(c => v[c] || [])).join(' '))).includes(f)) &&
        (!cat.value || s.category === cat.value) && (!onlyFav || favorites.has(s.id)) && (!letter || initial(s) === letter));
      count.textContent = ar ? matched.length + ' من ' + sorted.length + ' ترنيمة' : matched.length + ' of ' + sorted.length + ' songs & prayers';
      fav.setAttribute('aria-pressed', String(onlyFav)); fav.classList.toggle('on',onlyFav);
      az.replaceChildren(...letters.map(l=>el('button',{class:'chip'+(l===letter?' on':''),'aria-pressed':String(l===letter),onclick:()=>{letter=l;draw();}},l || (ar?'الكل':'All'))));
      box.replaceChildren(); let section = null;
      for (const song of matched) {
        const L = initial(song);
        if (L !== section) { box.append(el('div', { class: 'sh' }, L)); section = L; }
        const starred = favorites.has(song.id);
        box.append(el('div', {class:'song-index-row'},
          el('a',{class:'li',href:'#/doc/'+song.id},el('span',{class:'t'},auEnglish(song.label || song.title)),el('span',{class:'a',style:'direction:ltr;font-family:var(--ui);font-size:13px'},(song.verses || song.slides).length+' slides')),
          el('button',{class:'song-star','aria-label':(starred?'Remove favourite: ':'Favourite: ')+auEnglish(song.title),'aria-pressed':String(starred),onclick:()=>{const k=song.id;if(favorites.has(k))favorites.delete(k);else favorites.add(k);saveFavorites(favorites);draw();}},starred?'★':'☆')));
      }
      if (!matched.length) box.append(el('p',{class:'note'},ar?'لا توجد نتائج':'No songs match your search.'));
    }
    q.oninput = () => { letter=''; draw(); }; cat.onchange=()=>{letter='';draw();}; fav.onclick=()=>{onlyFav=!onlyFav;letter='';draw();};
    draw();
    view.replaceChildren(el('h2',{class:'ctitle'},ar?'فهرس الترانيم':'Praise & Worship'),el('div',{class:'sbox'},q),el('div',{class:'song-filters'},cat,fav),az,count,box);
  }
  const isSongDoc = id => /^(?:catalog-)?song-\d+$/.test(id || '');
  const SONG_COLS = ['en','src','ar_lat','ar'];
  const songLabel = (c, translation = false) => {
    const name = c === 'ar_lat' ? (S.ui === 'ar' ? 'اللفظ بالحروف اللاتينية' : 'Transliteration') :
      c === 'src' ? (S.ui === 'ar' ? 'النص الأصلي' : 'Original lyrics') : t('col_' + c);
    return translation ? name + (S.ui === 'ar' ? ' (ترجمة)' : ' (translation)') : name;
  };
  const songColumns = rows => SONG_COLS.filter(c => rows.some(r => r.kind !== 'heading' && r[c]));
  function songRows(s) {
    const rows = [{kind:'heading',en:s.label || s.title}];
    const hasArabic = x => /[\u0600-\u06ff]/.test(x);
    const verses = s.verses || s.slides.map((slide,i) => {
      const arText=s.arabicSlides && s.arabicSlides[i], lines=slide.split('\n');
      return arText ? {en:lines,ar:arText.split('\n'),aligned:lines.length===arText.split('\n').length}
        : {en:lines.filter(x=>!hasArabic(x)),ar:lines.filter(hasArabic)};
    });
    for (const verse of verses) {
      const row={cls:'song',songVerse:true,songAligned:!!verse.aligned,songTranslated:verse.translated || []};
      for (const c of SONG_COLS) if (verse[c] && verse[c].length) row[c]=verse[c].join('\n');
      rows.push(row);
    }
    return rows;
  }
  // Unlike prayers, a song has only its supplied languages. Keep the same columns
  // throughout the document, and align individual lines only where the source does.
  function songStanza(r, cols, stack = false) {
    const selected = stack ? cols.filter(c=>r[c]) : cols;
    const lyrics = el('div',{class:'song-stanza'+(stack?' song-stanza-stack':r.songAligned&&selected.length>1?' song-stanza-aligned':''),style:'--song-cols:'+selected.length+';'});
    const add = (c, value, label) => {
      const d=el('div',{class:'song-lyric song-lyric-'+c,dir:c==='ar'?'rtl':'ltr',lang:c==='ar'?'ar':c==='ar_lat'?'ar-Latn':c==='src'?null:'en-AU','data-label':label?songLabel(c,(r.songTranslated||[]).includes(c)):null},value);
      lyrics.append(d);
    };
    if (r.songAligned && !stack && selected.length>1) {
      const lines=selected.map(c=>r[c]?r[c].split('\n'):[]);
      for(let i=0;i<Math.max(...lines.map(a=>a.length));i++) selected.forEach((c,k)=>add(c,lines[k][i]||'',false));
    } else {
      for(const c of selected) add(c,r[c]||'',stack && selected.length>1);
    }
    return lyrics;
  }
  async function songDoc(id) {
    let s;
    if (/^song-\d+$/.test(id)) s=(await legacySongs())[+id.slice(5)];
    else s=(await songs()).songs.find(x=>x.id===id);
    if (!s) return null;
    const title={en:s.label || s.title,ar:''};
    const meta={title}, rows=songRows(s);
    LIB.docs[id]=meta;
    return {meta, sec:{id,title,rows}};
  }


  // ------------------------------------------------------------------ saints of the day: responses and melodies
  // A saint's hymns show automatically on their commemoration (from the Synaxarium, plus the monthly
  // 12th for Archangel Michael and 21st for St Mary), or always / never as set in Settings > Saints.
  const MELODY_KEY = { mary: /Mary/, michael: /Michael/, george: /George/, mark: /Mark/, demiana: /Demiana/, mina: /Mina/, moses: /Moses/,
    philopateer: /Philopateer|Mercurius/, bishoy: /Bishoy/, karas: /Karas/, 'paul-tammoh': /Paul/, antony: /Ant(h)?ony/, stephen: /Stephanos|Stephen/ };
  // Curated saints (data/saints.json) plus every other saint of the Synaxarium for the day (data/saints-year.json),
  // whose hymns the app composes from Coptic templates (data/saint-hymns.json).
  const CUR_CAT = { mary: 'saint', michael: 'angel', george: 'martyr', mark: 'apostle', demiana: 'martyr', mina: 'martyr', moses: 'monk',
    philopateer: 'martyr', bishoy: 'monk', karas: 'monk', 'paul-tammoh': 'monk', antony: 'monk', stephen: 'martyr' };
  async function saintHymns() {
    try { const H = await getJSON('data/saint-hymns.json'); if (!H.melody) { try { H.melody = await getJSON('data/saint-melody.json'); } catch (e) { } } return H; } catch (e) { return null; }
  }
  // Long melody (madeeh) for a saint: four-line stanzas, alternate stanzas marked +, 25 verses.
  function sxMelody(x, H) {
    const M = H.melody; if (!M) return null;
    const gi = x.pl ? 2 : (x.fem ? 1 : 0), E = x.en.replace(/^the /, ''), A = x.arv || x.ar, C = x.cop;
    const f = v => v && v.replace(/\{([^{}|]*)\|([^{}|]*)\|([^{}|]*)\}/g, (m, a, b, c) => [a, b, c][gi]).replace(/\{CN\}/g, C).replace(/\{EN\}/g, E).replace(/\{AN\}/g, A);
    const kind = M.kinds[x.cat] || 'monastic';
    const st = [...M.open, ...M.cat[kind], ...M.mid, ...M.close];
    return st.map((t, i) => { const p = i % 2 === 1 ? '+ ' : ''; return { cop: p + f(t.cop), en: p + f(t.en), ar: p + f(t.ar), cls: 'stanza' }; });
  }
  async function saintsFor(j) {
    let list; try { list = (await getJSON('data/saints.json')).saints; } catch (e) { return []; }
    const c = CopticCal.jdnToCoptic(j), key = c.m + '-' + c.d, set = S.saints || {};
    const scheduled = x => x.days.includes(key) || x.monthly === c.d;
    const cur = list.filter(x => { const m = set[x.id] || 'auto'; return m === 'on' || (m === 'auto' && scheduled(x)); })
      .map(x => Object.assign({ cat: CUR_CAT[x.id] || 'saint' }, x));
    if (S.synaxSaints === false) return cur;
    const b = await deaconBook();
    const sourceCur = list.filter(x => sourceSaintKey(b, x));
    const blocked = new Set(sourceCur.filter(x => set[x.id] === 'off' || cur.some(c => c.id === x.id)).map(x => sourceSaintKey(b, x)));
    let year = []; try { year = (await getJSON('data/saints-year.json')).saints.filter(x => x.day === key); } catch (e) { }
    // Retain the legacy filter only for unsourced saints; verified identities use exact aliases.
    const curNames = list.filter(x => !sourceSaintKey(b, x) && scheduled(x)).map(x => (x.en.match(/([A-Z][a-z]+)(?!.*[A-Z][a-z])/) || [])[1]).filter(Boolean);
    year = year.filter(y => !blocked.has(sourceSaintKey(b, y)) && (sourceSaintKey(b, y) || !curNames.some(n => y.en.includes(n))));
    const seen = new Set();
    return [...cur, ...year.map(y => Object.assign({ composed: true }, y))].filter(x => {
      const k = sourceSaintKey(b, x);
      if (!k) return true;
      if (seen.has(k)) return false;
      seen.add(k); return true;
    });
  }
  const sxG = x => x.pl ? 'p' : (x.fem ? 'f' : 'm');
  const sxFill = (t, x) => { const E = x.en.replace(/^the /, ''), A = x.arv || x.ar, C = x.cop; const f = v => v && v.replace(/\{C\}/g, C).replace(/\{E\}/g, E).replace(/\{A\}/g, A); return { cop: f(t.cop), en: f(t.en), ar: f(t.ar) }; };
  // Praxis response for a saint, in the Church's pattern: "Hail to you, O <saint>. Hail to <title>." then the intercession
  const PX2 = {
    angel: { m: ['Hail to the head of the heavenly powers.', 'ⲭⲉⲣⲉ ⲡⲓⲁⲣⲭⲱⲛ ⲛ̀ⲧⲉ ⲧ̀ϫⲟⲙ ⲛ̀ⲛⲁ̀ⲛⲓⲫⲏⲟⲩⲓ̀.', 'السلام لرئيس القوات السمائية.'] },
    martyr: { m: ['Hail to the courageous hero, the struggle-bearer.', 'ⲭⲉⲣⲉ ⲡⲓϫⲱⲣⲓ ⲛ̀ⲅⲉⲛⲛⲉⲟⲥ ⲡⲓⲁⲑⲗⲟⲫⲟⲣⲟⲥ.', 'السلام للشجاع المجاهد.'],
      f: ['Hail to the holy struggle-bearer.', 'ⲭⲉⲣⲉ ϯⲁⲑⲗⲟⲫⲟⲣⲟⲥ ⲉⲑⲟⲩⲁⲃ.', 'السلام للمجاهدة القديسة.'],
      p: ['Hail to the courageous struggle-bearers.', 'ⲭⲉⲣⲉ ⲛⲓⲁⲑⲗⲟⲫⲟⲣⲟⲥ ⲛ̀ϫⲱⲣⲓ.', 'السلام للمجاهدين الشجعان.'] },
    apostle: { m: ['Hail to the apostle of Christ.', 'ⲭⲉⲣⲉ ⲡⲓⲁ̀ⲡⲟⲥⲧⲟⲗⲟⲥ ⲛ̀ⲧⲉ Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ.', 'السلام لرسول المسيح.'],
      p: ['Hail to the apostles of Christ.', 'ⲭⲉⲣⲉ ⲛⲓⲁ̀ⲡⲟⲥⲧⲟⲗⲟⲥ ⲛ̀ⲧⲉ Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ.', 'السلام لرسل المسيح.'] },
    pope: { m: ['Hail to the good shepherd.', 'ⲭⲉⲣⲉ ⲡⲓⲙⲁⲛⲉ̀ⲥⲱⲟⲩ ⲉ̀ⲛⲁⲛⲉϥ.', 'السلام للراعي الصالح.'],
      p: ['Hail to the good shepherds.', 'ⲭⲉⲣⲉ ⲛⲓⲙⲁⲛⲉ̀ⲥⲱⲟⲩ ⲉ̀ⲛⲁⲛⲉⲩ.', 'السلام للرعاة الصالحين.'] },
    monk: { m: ['Hail to the cross-bearer.', 'ⲭⲉⲣⲉ ⲡⲓⲥ̀ⲧⲁⲩⲣⲟⲫⲟⲣⲟⲥ.', 'السلام للابس الصليب.'],
      f: ['Hail to the cross-bearer.', 'ⲭⲉⲣⲉ ϯⲥ̀ⲧⲁⲩⲣⲟⲫⲟⲣⲟⲥ.', 'السلام للابسة الصليب.'],
      p: ['Hail to the cross-bearers.', 'ⲭⲉⲣⲉ ⲛⲓⲥ̀ⲧⲁⲩⲣⲟⲫⲟⲣⲟⲥ.', 'السلام للابسي الصليب.'] },
    prophet: { m: ['Hail to the prophet of God.', 'ⲭⲉⲣⲉ ⲡⲓⲡ̀ⲣⲟⲫⲏⲧⲏⲥ ⲛ̀ⲧⲉ Ⲫ̀ⲛⲟⲩϯ.', 'السلام لنبي الله.'],
      p: ['Hail to the prophets of God.', 'ⲭⲉⲣⲉ ⲛⲓⲡ̀ⲣⲟⲫⲏⲧⲏⲥ ⲛ̀ⲧⲉ Ⲫ̀ⲛⲟⲩϯ.', 'السلام لأنبياء الله.'] },
    saint: { m: ['Hail to the saint of Christ.', 'ⲭⲉⲣⲉ ⲡⲓⲁ̀ⲅⲓⲟⲥ ⲛ̀ⲧⲉ Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ.', 'السلام لقديس المسيح.'],
      f: ['Hail to the saint of Christ.', 'ⲭⲉⲣⲉ ϯⲁ̀ⲅⲓⲁ ⲛ̀ⲧⲉ Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ.', 'السلام لقديسة المسيح.'],
      p: ['Hail to the saints of Christ.', 'ⲭⲉⲣⲉ ⲛⲏⲉⲑⲟⲩⲁⲃ ⲛ̀ⲧⲉ Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ.', 'السلام لقديسي المسيح.'] } };
  PX2.bishop = PX2.pope;
  function praxisHail(x) {
    if (x.id === 'mary') return { en: 'Hail to you who found grace. Hail to her who gave birth to Christ.', cop: 'Ⲭⲉⲣⲉ ⲛⲉ ⲑⲏⲉ̀ⲧⲁⲥϫⲓⲙⲓ ⲛ̀ⲟⲩϩ̀ⲙⲟⲧ: ⲭⲉⲣⲉ ⲑⲏⲉ̀ⲧⲁⲥⲙⲓⲥⲓ ⲙ̀Ⲡⲓⲭ̀ⲣⲓⲥⲧⲟⲥ.', ar: 'السلام لكِ يا من وجدتِ نعمة، السلام للتي ولدت المسيح.' };
    const AN = [['Michael', 'Ⲙⲓⲭⲁⲏⲗ', 'ميخائيل'], ['Gabriel', 'Ⲅⲁⲃⲣⲓⲏⲗ', 'غبريال'], ['Raphael', 'Ⲣⲁⲫⲁⲏⲗ', 'رافائيل']].find(a => x.cat === 'angel' && x.en.includes(a[0]));
    if (AN) return { en: 'Hail to ' + AN[0] + ', the great archangel. ' + PX2.angel.m[0], cop: 'Ⲭⲉⲣⲉ ' + AN[1] + ' ⲡⲓⲛⲓϣϯ ⲛ̀ⲁⲣⲭⲏⲁ̀ⲅⲅⲉⲗⲟⲥ: ' + PX2.angel.m[1], ar: 'السلام ل' + AN[2] + ' رئيس الملائكة العظيم، ' + PX2.angel.m[2] };
    const g = sxG(x), c = PX2[x.cat] || PX2.saint, t = c[g] || (g === 'f' ? PX2.saint.f : g === 'p' ? PX2.saint.p : c.m);
    const hc = { m: 'Ⲭⲉⲣⲉ ⲛⲁⲕ ⲱ̀ ', f: 'Ⲭⲉⲣⲉ ⲛⲉ ⲱ̀ ', p: 'Ⲭⲉⲣⲉ ⲛⲱⲧⲉⲛ ⲱ̀ ' }[g], ha = { m: 'السلام لك يا ', f: 'السلامُ لكِ يا ', p: 'السلام لكم يا ' }[g];
    return { en: 'Hail to you, O ' + x.en.replace(/^the /, '') + '. ' + t[0], cop: hc + x.cop + ': ' + t[1], ar: ha + (x.arv || x.ar) + '، ' + t[2] };
  }
  function sxRows(x, H, kind) {
    const g = sxG(x), F = t => sxFill(t, x), name = x.en.replace(/^the /, ''), note = { kind: 'rubric', en: H.note.en, ar: H.note.ar };
    const cat = (H.cat[x.cat] || H.cat.saint)[g];
    if (kind === 'adam') return [{ kind: 'heading', en: 'Aspasmos Adam — ' + name, ar: 'الأسبسمس الآدام — ' + x.ar, cls: 'asp' }, note, F(cat), F(H.tobh[g]), Object.assign({}, H.hina), Object.assign({}, H.chouab)];
    if (kind === 'watos') return [{ kind: 'heading', en: 'Aspasmos Watos — ' + name, ar: 'الأسبسمس الواطس — ' + x.ar, cls: 'asp' }, note, F(H.ari[g])];
    if (kind === 'melody') { const mel = sxMelody(x, H); return [{ kind: 'heading', en: 'Melody for ' + name, ar: 'مديح ' + x.ar }, note, ...(mel || [F(H.feast), F(cat), F(H.wonder), F(H.tobh[g]), F(H.hiten)])]; }
    if (kind === 'praxis') return [{ kind: 'heading', en: 'Praxis response — ' + name, ar: 'مرد الإبركسيس — ' + x.ar }, note, praxisHail(x), F(H.tobh[g])];
    return [{ kind: 'heading', en: 'Gospel response — ' + name, ar: 'مرد الإنجيل — ' + x.ar }, note, F(H.hiten)];
  }
  const saintResponseFallback = (x, kind) => x.composed && x.H ? sxRows(x, x.H, kind === 'praxis' ? 'praxis' : 'gospel') : kind === 'praxis'
    ? [{ kind: 'heading', en: 'Praxis response — ' + x.en, ar: 'مرد الإبركسيس — ' + x.ar },
       { kind: 'rubric', en: 'The Church’s general response for the saints, with the saint’s name.', ar: 'المرد العام للقديسين باسم القديس.' },
       praxisHail(x),
       { cop: 'Ⲧⲱⲃϩ ⲉ̀ⲡ̀ϭⲟⲓⲥ ⲉ̀ϩ̀ⲣⲏⲓ ⲉ̀ϫⲱⲛ ⲱ̀ ' + x.cop + ': ⲛ̀ⲧⲉϥⲭⲁ ⲛⲉⲛⲛⲟⲃⲓ ⲛⲁⲛ ⲉ̀ⲃⲟⲗ.', en: 'Pray to the Lord on our behalf, O ' + x.en.replace(/^the /, '') + ', that He may forgive us our sins.', ar: (x.fem ? 'اطلبي' : 'اطلب') + ' من الرب عنا يا ' + (x.arv || x.ar) + '، ليغفر لنا خطايانا.' }]
    : [{ kind: 'heading', en: 'Gospel response — ' + x.en, ar: 'مرد الإنجيل — ' + x.ar },
       { kind: 'rubric', en: 'The Church’s general response for the saints, with the saint’s name.', ar: 'المرد العام للقديسين باسم القديس.' },
       { cop: 'Ϩⲓⲧⲉⲛ ⲛⲓⲡ̀ⲣⲉⲥⲃⲓⲁ ⲛ̀ⲧⲉ ' + x.cop + ': Ⲡ̀ϭⲟⲓⲥ ⲁ̀ⲣⲓϩ̀ⲙⲟⲧ ⲛⲁⲛ ⲙ̀ⲡⲓⲭⲱ ⲉ̀ⲃⲟⲗ ⲛ̀ⲧⲉ ⲛⲉⲛⲛⲟⲃⲓ.', en: 'Through the intercessions of ' + x.en + ', O Lord, grant us the forgiveness of our sins.', ar: 'بشفاعات ' + x.ar + '، يا رب أنعم لنا بمغفرة خطايانا.' }];
  async function saintResponse(x, kind) {
    const rows = await bookSaintRows(x, kind);
    return rows.length ? rows : saintResponseFallback(x, kind);
  }
  async function saintMelody(x) {
    try {
      const G = await getJSON('data/glorifications.json');
      const sec = G.sections.find(s => s.id === x.doc); if (!sec) return [];
      const rows = sec.rows, k = MELODY_KEY[x.id] || /./;
      let a = rows.findIndex(r => r.kind === 'heading' && /^(Another )?Melody/.test(r.en || '') && k.test(r.en || ''));
      if (a < 0) a = rows.findIndex(r => r.kind === 'heading' && /^Melody/.test(r.en || ''));
      if (a < 0) return [];
      let b = rows.findIndex((r, i) => i > a && r.kind === 'heading');
      return rows.slice(a, b < 0 ? undefined : b).map(r => Object.assign({}, r));
    } catch (e) { return []; }
  }

  // ------------------------------------------------------------------ seasonal and saints' Aspasmos in the liturgies
  // Shown automatically before the Anaphora (Heavenly Hymn): the season's Aspasmos (Kiahk by Sunday, Nativity,
  // Lent, the Fifty Days, the Apostles) and, for each saint of the day, an Aspasmos Watos. Saints with no
  // book Aspasmos get one composed in the pattern of the Apostles' Watos ("Hail to ...") — marked as such.
  // Returns { adam, watos }: the Adam rows go after the Reconciliation (before the Anaphora), the Watos rows just before
  // the people's "The Cherubim worship You" (Holy, holy, holy). The saints of the day are always included, in any season.
  async function aspasmosFor(j) {
    let A; try { A = await getJSON('data/aspasmos.json'); } catch (e) { return { adam: [], watos: [] }; }
    const c = CopticCal.jdnToCoptic(j), se = CopticCal.seasonInfo(j), d = CopticCal.season(j).diff;
    const adam = [], watos = [], cp = rows => rows.map(r => Object.assign({}, r));
    // split a block of rows at its first "Watos" heading
    // a season whose book gives no Adam of its own (only a note pointing to the annual "Rejoice O Mary") keeps the annual one
    const split = (rows, en, ar, lat) => {
      const k = rows.findIndex(r => r.kind === 'heading' && /Watos/i.test(r.en || ''));
      const a = k < 0 ? rows : rows.slice(0, k), w = k < 0 ? [] : rows.slice(k);
      if (a.some(r => !r.kind)) adam.push({ kind: 'heading', en: 'Aspasmos Adam for today — ' + en, ar: 'الأسبسمس الآدام لليوم — ' + ar, ar_lat: 'El-asbasmos el-adam lel-yom — ' + lat, cls: 'asp' }, ...a.filter(r => !(r.kind === 'heading' && /Aspasmos Adam/i.test(r.en || ''))));
      if (w.some(r => !r.kind)) watos.push({ kind: 'heading', en: 'Aspasmos Watos for today — ' + en, ar: 'الأسبسمس الواطس لليوم — ' + ar, ar_lat: 'El-asbasmos el-watos lel-yom — ' + lat, cls: 'asp' }, ...w.filter(r => !(r.kind === 'heading' && /Watos/i.test(r.en || ''))));
    };
    let seasonKey = null;
    const gg = CopticCal.jdnToGreg(j), natEve = gg.m === 1 && gg.d >= 6 && c.m === 4;   // from the Paramoun (6 January) the Nativity Aspasmos
    if ((c.m === 4 && !natEve) || (c.m === 3 && c.d >= 16)) {
      const n = Rite.day(j).kiahkWeek || 1;   // same week count as the Kiahk hymns (week 1 from 1 Kiahk, next week each Sunday)
      const ord = ['First', 'Second', 'Third', 'Fourth'][n - 1], aord = ['الأول', 'الثاني', 'الثالث', 'الرابع'][n - 1];
      split(cp(A.kiahk[n]), `Kiahk, ${ord} Week`, `كيهك، الأسبوع ${aord}`, 'Keyahk, el-esbooa\' ' + ['el-awwal', 'eth-thani', 'eth-thaleth', 'er-rabe\''][n - 1]);
    } else {
      if (c.m === 1 && c.d <= 16) seasonKey = 'nayrouz';
      else if ((c.m === 1 && c.d >= 17 && c.d <= 19) || (c.m === 7 && c.d === 10 && se.key !== 'lent')) seasonKey = 'cross';
      else if (c.m === 5 && c.d >= 11 && c.d <= 12) seasonKey = 'theophany';
      else if (c.m === 5 && c.d === 13) seasonKey = 'cana';
      else if (c.m === 12 && c.d <= 16) seasonKey = 'mary';
      else if (natEve || (c.m === 5 && c.d <= 6)) seasonKey = 'nativity';
      else if (se.key === 'lent' || (d >= -55 && d < -9)) seasonKey = 'lent';
      else if (d === -8) seasonKey = 'lazarus';
      else if (d === -7) seasonKey = 'palm';
      else if (d >= 0 && d < 39) seasonKey = 'resurrection';
      else if (d >= 39 && d < 49) seasonKey = 'ascension';
      else if (d === 49) seasonKey = 'pentecost';
      else if (se.key === 'apostles-fast') seasonKey = 'apostles-fast';
      else if (c.m === 11 && c.d === 5) seasonKey = 'apostles';
      const names = { nayrouz: ['the Nayrouz', 'النيروز'], cross: ['the Feast of the Cross', 'عيد الصليب'], theophany: ['Theophany', 'الغطاس'], cana: ['the Wedding of Cana', 'عرس قانا الجليل'], lazarus: ['Lazarus Saturday', 'سبت لعازر'], palm: ['Palm Sunday', 'أحد الشعانين'], mary: ['Saint Mary', 'السيدة العذراء'], nativity: ['Nativity', 'الميلاد'], lent: ['Great Lent', 'الصوم الكبير'], resurrection: ['the Holy Fifty Days', 'الخماسين المقدسة'], ascension: ['the Ascension', 'الصعود'], pentecost: ['Pentecost', 'العنصرة'], 'apostles-fast': ['the Apostles’ Fast', 'صوم الرسل'], apostles: ['the Feast of the Apostles', 'عيد الرسل'] };
      const lats = { nayrouz: 'en-nayrooz', cross: 'eed es-saleeb', theophany: 'el-ghetas', cana: "'ors qana el-galeel", lazarus: "sabt la'azar", palm: 'ahad esh-sha\'aneen', mary: 'es-sayyeda el-azra\'', nativity: 'el-meelad', lent: 'es-som el-kebeer', resurrection: 'el-khamaseen el-moqaddasa', ascension: 'es-so\'ood', pentecost: 'el-ansara', 'apostles-fast': 'som er-rosol', apostles: 'eed er-rosol' };
      if (seasonKey && A.seasons[seasonKey]) split(cp(A.seasons[seasonKey]), ...names[seasonKey], lats[seasonKey]);
    }
    const md = c.m * 100 + c.d;
    const bless = A.common.bless[(md >= 1012 || md <= 209) ? 'waters' : (md <= 510 ? 'seeds' : 'air')];
    const H = await saintHymns();
    if (H && S.saintAsp) for (const x of await saintsFor(j)) {
      adam.push(...(await sourcedSaintRows(x, H, 'adam')));
      watos.push(...(await sourcedSaintRows(x, H, 'watos')), Object.assign({}, bless), Object.assign({}, A.common.mercy), Object.assign({}, A.common.agios));
    }
    return { adam, watos };
  }
  async function withAspasmos(id, rows, given) {
    if (!/^dc-liturgy-of-st-/.test(id)) return rows;
    if (!/^dc-liturgy-of-st-basil/.test(id)) {                     // St Gregory, St Cyril: where the book's own note calls for each Aspasmos
      const isA = r => r.kind === 'rubric' && /may (chant|sing) the Aspasmos Adam/i.test(r.en || ''), isW = r => r.kind === 'rubric' && /may chant .*Aspasmos (Watos|Batos)/i.test(r.en || '');
      const a = rows.findIndex(isA), w = rows.findIndex(isW);
      if (a < 0 && w < 0) return rows;
      const A = await aspasmosFor(nowJDN());
      return rows.flatMap((r, i) => i === a && A.adam.length ? [r, ...A.adam, { kind: 'heading', en: 'Greet One Another', ar: 'قبلوا بعضكم بعضاً' }] : i === w ? [r, ...A.watos] : [r]);
    }
    let at = rows.findIndex(r => r.kind === 'heading' && /^Greet One Another$/i.test(r.en || ''));   // book layout: right after the book's own Aspasmos Adam
    if (at < 0) at = rows.findIndex(r => r.kind === 'heading' && /HEAVENLY HYMN|^The Anaphora$/i.test(r.en || ''));
    if (at < 0) return rows;
    const { adam: adam0, watos } = given || await aspasmosFor(nowJDN());
    const adam = given ? [] : adam0;
    let out = [...rows.slice(0, at), ...adam, ...rows.slice(at)];
    if (watos.length) {
      const from = at + adam.length;
      let w = out.findIndex((r, i) => i > from && !r.kind && /^\s*(The Cherubim worship You|Holy, holy, holy, is the Lord of hosts)/i.test(r.en || ''));
      if (w < 0) w = from;
      else if (out[w - 1] && out[w - 1].kind === 'role') w -= 1;   // before the PEOPLE label
      out = [...out.slice(0, w), ...watos, ...out.slice(w)];
    }
    return out;
  }

  // "We worship You, O Christ … for You (have come / have risen / were crucified / were born / were baptized) and saved us"
  // Annual: Sundays risen, weekdays come. From 1 Kiahk until the Resurrection: come every day. Holy Fifty Days: risen.
  // Feasts of the Cross and the Pascha: crucified. Nativity: born. Theophany: baptized.
  function worshipVerb(j) {
    const c = CopticCal.jdnToCoptic(j), se = CopticCal.season(j), d = se.diff, g = CopticCal.jdnToGreg(j);
    const sunday = new Date(g.y, g.m - 1, g.d).getDay() === 0;
    const V = { come: ['have come', 'ⲁⲕⲓ̀', 'أتيت'], risen: ['have risen', 'ⲁⲕⲧⲱⲛⲕ', 'قمت'], crucified: ['were crucified', 'ⲁⲩⲁϣⲕ', 'صلبت'],
      born: ['were born', 'ⲁⲩⲙⲁⲥⲕ', 'ولدت'], baptized: ['were baptized', 'ⲁⲕϭⲓⲱⲙⲥ', 'اعتمدت'] };
    let k;
    if (d >= 0 && d <= 49) k = 'risen';
    else if (d >= -6 && d < 0) k = 'crucified';
    else if (se.feast === 'nativity') k = 'born';
    else if (c.m === 5 && c.d === 11) k = 'baptized';
    else if ((c.m === 1 && c.d >= 17 && c.d <= 19) || (c.m === 7 && c.d === 10)) k = 'crucified';
    else if (c.m >= 4 && c.m <= 9 && (() => { let E = CopticCal.easterJDN(g.y); if (E < j) E = CopticCal.easterJDN(g.y + 1); return j < E; })()) k = 'come'; // 1 Kiahk → Easter, Sundays included
    else k = sunday ? 'risen' : 'come';
    return V[k];
  }
  function withWorshipVerb(rows) {
    const [en, cop, ar] = worshipVerb(nowJDN());
    return rows.map(r => {
      if (r.kind === 'wc') return { en: r.en.replace('{V}', en), cop: r.cop.replace('{C}', cop), ar: r.ar.replace('{A}', ar), cls: 'wc' };
      if (!r.kind && r.cop && /(?:for )?You have come\*? and saved us/i.test(r.en || '') && /ⲁ̀?ⲕⲓ̀?\*?\s+(?=ⲁⲕⲥⲱϯ)/.test(r.cop)) return Object.assign({}, r, { en: r.en.replace(/have come\*?/i, en), cop: r.cop.replace(/ⲁ̀?ⲕⲓ̀?\*?\s+(?=ⲁⲕⲥⲱϯ)/, cop + ' '), ar: (r.ar || '').replace(/(لأنك\S*\s+)(?:أتيت|اتيت)/, '$1' + ar) });
      if (r.en && /for You have \((?:come|risen|rose)[^)]*\)/i.test(r.en)) return Object.assign({}, r, { en: r.en.replace(/have \((?:come|risen|rose)[^)]*\)/i, en) });
      return r;
    });
  }
  // Today's saints' melodies (real glorification melodies where we have them, composed otherwise)
  // ------------------------------------------------------------------ melodies from the melody book (data/book-melodies.json)
  // Each melody carries a "when" rule; the ones that fit the day are shown at the Distribution (saints' melodies
  // with the saints of the day). Rule fields (any one that matches is enough):
  //   keys: Rite.day keys · md: [[from,to]] as month*100+day · kiahkWeek · lentWeek (1..6: that Sunday and its week)
  //   pentWeek (1..6) · toE: [from,to] days before Easter · diff: [from,to] days after Easter · lentWeekday · saint: ids/regex
  //   standard: shown when no other melody of the season fits
  let BM = null;
  const bookMelodies = async () => BM || (BM = await getJSON('data/book-melodies.json').catch(() => ({ sections: [] })));
  function kiahkWeekNow(j) {
    const c = CopticCal.jdnToCoptic(j); if (c.m !== 4) return 0;
    let n = 0; for (let x = j - c.d + 1; x <= j; x++) if ((x + 1) % 7 === 0) n++;
    return Math.min(4, Math.max(1, n));
  }
  function melodyFits(w, D, j, saints) {
    if (!w) return false;
    if (w.weekday && !w.weekday.includes(D.wd)) return false;
    if (w.month && !w.month.includes(D.c.m)) return false;
    if (w.month && !w.keys && !w.md && !w.kiahkWeek && !w.saint) return true;
    const inR = (v, r) => r && v >= r[0] && v <= r[1];
    const g = CopticCal.jdnToGreg(j), nextE = D.diff > 0 ? CopticCal.easterJDN(g.y + 1) : CopticCal.easterJDN(g.y), toE = j - nextE;
    if (w.keys && w.keys.some(k => D.keys.includes(k))) return true;
    if (w.dayOf && D.keys.includes(w.dayOf) && !Rite.day(j - 1).keys.includes(w.dayOf)) return true;
    if (w.eveOf && !D.keys.includes(w.eveOf) && Rite.day(j + 1).keys.includes(w.eveOf)) return true;
    if (w.md && w.md.some(r => inR(D.md, r))) return true;
    if (w.kiahkWeek && kiahkWeekNow(j) === w.kiahkWeek) return true;
    if (w.lentWeek && inR(toE, [-56 + 7 * w.lentWeek, -50 + 7 * w.lentWeek])) return true;
    if (w.pentWeek && inR(D.diff, [7 * w.pentWeek, 7 * w.pentWeek + 6]) && D.diff !== 39 && D.diff !== 49) return true;
    if (w.toE && inR(toE, w.toE)) return true;
    if (w.diff && inR(D.diff, w.diff)) return true;
    if (w.lentWeekday && D.lentWeekday && !D.jonah) return true;
    if (w.lentSunday && D.lentPeriod && D.sunday) return true;
    if (w.saint && saints.some(x => w.saint.includes(x.id) || (w.saintRe && new RegExp(w.saintRe).test(x.en || '')))) return true;
    return false;
  }
  async function bookMelodiesToday(kind) {
    try {
      const j = nowJDN(), D = Rite.day(j), all = (await bookMelodies()).sections;
      const saints = kind === 'saint' ? await saintsFor(j) : [];
      const pick = all.filter(s => s.when && (kind === 'saint' ? !!s.when.saint : !s.when.saint && !s.when.standard) && melodyFits(s.when, D, j, saints));
      const list = pick.length || kind === 'saint' ? pick : all.filter(s => s.when && s.when.standard);
      return list.flatMap(s => [{ kind: 'heading', en: s.title.en, ar: s.title.ar }, ...s.rows.filter((r, i) => !(i === 0 && r.kind === 'heading'))]);
    } catch (e) { return []; }
  }
  async function saintMelodiesToday() {
    const H = await saintHymns(), out = await bookMelodiesToday('saint');
    for (const x of await saintsFor(nowJDN())) {
      const book = await bookSaintRows(x, 'melody');
      if (book.length) { out.push(...book); continue; }
      const existing = x.composed ? [] : await saintMelody(x);
      out.push(...(existing.length || !H ? existing : sxRows(x, H, 'melody')));
    }
    return out;
  }
  // My Songs that the user chose to add to this document (kept on this device)
  const docSongs = id => { try { return JSON.parse(localStorage.getItem('lr.docsongs.' + id) || '[]'); } catch (e) { return []; } };
  const setDocSongs = (id, v) => { try { localStorage.setItem('lr.docsongs.' + id, JSON.stringify(v)); } catch (e) { } };
  const SONG_DOCS = id => /^ag-/.test(id) || /@dist$/.test(id) || id === 'saint-melodies-today' || /^dc-holy-communion|^res-385$|^dc-glorification/.test(id) || /^dc-third-hour|^dc-sixth-hour/.test(id);
  // Kiahk: Psalm 150 at the Distribution gets the refrain "He who was begotten of the Father…" after each verse
  const KIAHK_PS150 = { cls: 'refrain', en: 'The begotten of the Father before all ages was incarnate of the Virgin.', cop: 'Ⲡⲓⲙⲓⲥⲓ ⲉ̀ⲃⲟⲗϧⲉⲛ Ⲫ̀ⲓⲱⲧ ϧⲁϫⲱⲟⲩ ⲛ̀ⲛⲓⲉ̀ⲱⲛ ⲧⲏⲣⲟⲩ: ⲁϥϭⲓⲥⲁⲣⲝ ⲉ̀ⲃⲟⲗϧⲉⲛ ϯⲡⲁⲣⲑⲉⲛⲟⲥ.', ar: 'المولود من الآب قبل كل الدهور، تجسد من العذراء.' };
  function withKiahkPs150(rows) {
    // Nativity and other overriding feasts in Kiahk have their own response.
    if (!Rite.day(nowJDN()).keys.includes('kiahk')) return rows;
    const out = []; let inPs = false;
    for (const r of rows) {
      if (r.kind === 'heading') inPs = /^\s*-?\s*Psalm 150\b/i.test(r.en || '');
      out.push(r);
      if (!inPs) continue;
      if (r.kind === 'heading') out.push({ kind:'rubric',en:'In the month of Kiahk, this refrain is sung after each verse:',ar:'في شهر كيهك يقال هذا القرار بعد كل ربع:' });
      else if (!r.kind && /^(?:[+\-]\s*)?(?:Alleluia\.\s*)?(?:Praise\b|Let everything\b|Glory to the Father\b|Now and (?:ever|forever)\b)/i.test(r.en || '')) out.push(KIAHK_PS150);
      else if (!r.kind && /hear us and have mercy/i.test(r.en || '')) inPs = false;
    }
    return out;
  }
  // Gregory and Cyril explicitly refer to the Basil Communion chants. Resolve that
  // cross-reference in place, with the same date-specific options as Basil.
  async function withExtras(id, rows) {
    let out = [...rows];
    const liturgy = /^dc-liturgy-of-st-(basil|gregory|cyril)(?:@dist)?$/.test(id) || id === 'dc-basil-deacon';
    const psalm = r => r.kind === 'heading' && /^\s*-?\s*Psalm 150\b/i.test(r.en || '');
    if (liturgy && !out.some(psalm)) {
      const ref = out.findIndex(r => r.kind === 'rubric' && /During the distribution of the Holy Mysteries.*Psalm 150.*Liturgy of Saint Basil/i.test(r.en || ''));
      if (ref >= 0) {
        const d = await getJSON('data/deacon.json'), basil = d.sections.find(s=>s.id==='dc-liturgy-of-st-basil').rows;
        const start = basil.findIndex(psalm), end = basil.findIndex((r,i)=>i>start && r.kind==='heading' && /^A Prayer of Thanksgiving/i.test(r.en || ''));
        if (start >= 0 && end > start) {
          let common = basil.slice(start,end);
          if (S.smart) common = Rite.apply(common,Rite.day(nowJDN()),await getJSON('data/rite.json'),{prelate:S.prelate,saints:S.saintVerses}).rows;
          else common = common.filter(r=>r.kind!=='slot');
          out.splice(ref+1,0,...common);
        }
      }
    }
    out = withKiahkPs150(out);
    const extra = [];
    if (liturgy && out.some(psalm) && !Rite.day(nowJDN()).pascha) {
      const mel = await saintMelodiesToday(), km = await bookMelodiesToday('season');
      if (km.length || mel.length) extra.push({ kind:'rubric', en:'If Communion continues, the appropriate melodies may be chanted:', ar:'إن استمر التناول تقال المدائح المناسبة:' });
      if (km.length) extra.push({ kind:'heading', en:'Melodies of the day', ar:'مدائح اليوم', cls:'part' },...km);
      if (mel.length) extra.push({ kind:'heading', en:'Melodies of today’s saints', ar:'مدائح قديسي اليوم' },...mel);
      extra.push({ kind:'link',href:'#/n/melodies',en:'Open all Melodies',ar:'افتح كل الألحان' });
    }
    if (SONG_DOCS(id)) {
      const deck = await songs().catch(()=>null);
      for (const i of docSongs(id)) {
        const d = await songDoc(typeof i === 'number' ? 'song-' + i : i).catch(()=>null);
        if (d) extra.push(Object.assign({},d.sec.rows[0],{songIdx:i}),...d.sec.rows.slice(1));
      }
      extra.push({kind:'songpick',en:'Songs',has:!!deck});
    }
    if (extra.length) {
      const p = out.findIndex(psalm);
      const end = liturgy && p >= 0 ? out.findIndex((r,i)=>i>p && r.kind==='heading' && /^A Prayer of Thanksgiving/i.test(r.en || '')) : -1;
      out.splice(end < 0 ? out.length : end,0,...extra);
    }
    return out;
  }

  // ------------------------------------------------------------------ daily readings (Katameros)
  // Readings > Vespers / Matins / Liturgy, built for the selected date from the Katameros references
  // (data/katameros.json), the Synaxarium (data/synaxarium.json) and the deacon's responses.
  const RD = {
    'rd-v-pg': { node: 'rd-vespers', svc: 'vespers', part: 'pg', title: { en: 'Psalm and Gospel', ar: 'المزمور والإنجيل' } },
    'rd-m-pg': { node: 'rd-matins', svc: 'matins', part: 'pg', title: { en: 'Psalm and Gospel', ar: 'المزمور والإنجيل' } },
    'rd-l-pauline': { node: 'rd-liturgy', svc: 'liturgy', part: 'pauline', title: { en: 'Pauline Epistle', ar: 'البولس' } },
    'rd-l-catholic': { node: 'rd-liturgy', svc: 'liturgy', part: 'catholic', title: { en: 'Catholic Epistle', ar: 'الكاثوليكون' } },
    'rd-l-acts': { node: 'rd-liturgy', svc: 'liturgy', part: 'acts', title: { en: 'Praxis', ar: 'الإبركسيس' } },
    'rd-l-synax': { node: 'rd-liturgy', svc: 'liturgy', part: 'synax', title: { en: 'Synaxarion', ar: 'السنكسار' } },
    'rd-l-pg': { node: 'rd-liturgy', svc: 'liturgy', part: 'pg', title: { en: 'Psalm and Gospel', ar: 'المزمور والإنجيل' } },
  };
  function addReadingNodes(lib) {
    if (!lib.home.some(x => x.special === 'songs')) lib.home.push({ special: 'songs', title: { en: 'Songs', ar: 'الترانيم' }, icon: 'songs', cat: true });
    if (lib.nodes['rd-liturgy']) return;
    for (const [id, d] of Object.entries(RD)) lib.docs[id] = { virtual: true, title: d.title, heads: [] };
    const node = (id, en, ar, icon, docs) => (lib.nodes[id] = { id, title: { en, ar }, icon, view: 'list', items: docs.map(doc => ({ doc })) });
    node('rd-vespers', 'Vespers', 'عشية', 'vespers', ['rd-v-pg']);
    node('rd-matins', 'Matins', 'باكر', 'matins', ['rd-m-pg']);
    node('rd-liturgy', 'Liturgy', 'القداس', 'liturgy', ['rd-l-pauline', 'rd-l-catholic', 'rd-l-acts', 'rd-l-synax', 'rd-l-pg']);
    const r = lib.nodes.readings;
    if (r) r.items = [{ node: 'rd-vespers' }, { node: 'rd-matins' }, { node: 'rd-liturgy' }, ...r.items.filter(x => x.special !== 'occasion-readings'), { special: 'occasion-readings', title: { en: "Today's Readings", ar: 'قراءات اليوم' }, icon: 'today' }];
  }

  const AR_BOOK = { Psalm: 'المزامير', Matthew: 'متى', Mark: 'مرقس', Luke: 'لوقا', John: 'يوحنا', Acts: 'أعمال الرسل', Romans: 'رومية',
    '1 Corinthians': 'كورنثوس الأولى', '2 Corinthians': 'كورنثوس الثانية', Galatians: 'غلاطية', Ephesians: 'أفسس', Philippians: 'فيلبي',
    Colossians: 'كولوسي', '1 Thessalonians': 'تسالونيكي الأولى', '2 Thessalonians': 'تسالونيكي الثانية', '1 Timothy': 'تيموثاوس الأولى',
    '2 Timothy': 'تيموثاوس الثانية', Titus: 'تيطس', Philemon: 'فليمون', Hebrews: 'العبرانيين', James: 'يعقوب', '1 Peter': 'بطرس الأولى',
    '2 Peter': 'بطرس الثانية', '1 John': 'يوحنا الأولى', '2 John': 'يوحنا الثانية', '3 John': 'يوحنا الثالثة', Jude: 'يهوذا', Revelation: 'رؤيا يوحنا' };
  const arNum = s => String(s).replace(/\d/g, d => '٠١٢٣٤٥٦٧٨٩'[d]).replace(/&/g, 'و');
  // "13:24-43" or "1:1-14 & 2:1-4" or "104:4,3" -> tappable parts, each a plain reference
  const refParts = r => r.ref.split(/\s*[&;]\s*/).reduce((acc, part) => {
    const c = /^(\d+):/.exec(part);
    if (c) acc.push(r.book + ' ' + part); else if (acc.length) acc.push(acc[acc.length - 1].replace(/:.*$/, ':') + part); return acc;
  }, []);
  const FEAST_DAYS = new Set(['1-1', '1-17', '4-28', '4-29', '5-6', '5-10', '5-11', '5-12', '5-13', '6-8', '7-29', '9-24', '12-13']);

  // which Katameros entry applies on day j
  async function readingsFor(j) {
    const K = await getJSON('data/katameros.json');
    const c = CopticCal.jdnToCoptic(j), key = c.m + '-' + c.d;
    const E = CopticCal.easterJDN(CopticCal.jdnToGreg(j).y), diff = j - E;
    const sunday = (j + 1) % 7 === 0;
    const day = Object.assign({ src: 'Katameros, Days of the Year, p. ' + K.days[key]?.page }, K.days[key]);
    if (diff >= -6 && diff <= -1) return { pascha: true, day };                        // Holy Week: Pascha book
    if (diff === 0) return Object.assign({ src: 'Katameros of the Sundays, Easter' }, K.sundays.easter);
    // Al-Asas p. 933: when the ordinary monthly 29th is a fifth Sunday,
    // prefer 29 Baramhat's readings rather than the repeated fifth-Sunday set.
    if (sunday && Rite.day(j).keys.includes('m29') && K.days['7-29']) return Object.assign({}, K.days['7-29'], { src: 'Katameros, 29 Baramhat; monthly 29th rule (Al-Asas, p. 933)' });
    if (sunday && !FEAST_DAYS.has(key)) {
      let k = null;
      if (diff >= -56 && diff <= -14 && diff % 7 === 0) k = 'lent-' + (8 + diff / 7);   // E-56 pre-Lent ... E-14 sixth Sunday
      else if (diff >= 7 && diff <= 35) k = 'pent-' + diff / 7;
      else if (diff === 42) k = 'pent-6';
      else if (diff === 49) k = 'pentecost';
      else if (c.m === 13) k = '13-1';
      else { const n = Math.ceil(c.d / 7); k = n >= 5 ? 'fifth' : c.m + '-' + n; }
      const e = K.sundays[k];
      if (e) return Object.assign({ src: 'Katameros of the Sundays, ' + e.occasion + ', p. ' + e.page }, e);
    }
    if (diff === 39) return Object.assign({ src: 'Katameros of the Sundays, Ascension' }, K.sundays.ascension);
    if ((diff > -56 && diff < -7) || (diff > 0 && diff < 49)) return { missing: diff < 0 ? 'lent' : 'fifty', day };
    return day;
  }

  // the deacon's responses around each reading, cut from the Deacon book by heading
  async function deaconSlice(secId, fromHead, toHead) {
    const d = await getJSON('data/deacon.json');
    const rows = d.sections.find(s => s.id === secId).rows;
    const find = (h, from = 0) => rows.findIndex((r, i) => i >= from && r.kind === 'heading' && (r.en || '').trim().toUpperCase().startsWith(h.toUpperCase()));
    const a = find(fromHead), b = toHead ? find(toHead, a + 1) : rows.length;
    return rows.slice(a, b < 0 ? undefined : b).map(r => Object.assign({}, r));
  }
  // the day's passage, with its full text in English and Arabic, verse beside verse
  function readingRows(label, r, title) {
    if (!r) return [{ kind: 'rubric', cls: 'spoken', en: label + ': not listed in the Katameros for this day.', ar: 'لا توجد قراءة لهذا اليوم في القطمارس.' }];
    return [
      { kind: 'heading', en: (title && title.en !== r.book ? title.en + ': ' : '') + r.book + ' ' + r.ref, ar: (title && title.ar !== 'المزمور' ? title.ar + ': ' : '') + (r.book === 'Psalm' ? 'المزمور' : AR_BOOK[r.book] || r.book) + ' ' + arNum(r.ref) },
      { _ar: r },
      ...refParts(r).map(ref => ({ kind: 'link', cls: 'nkjv', href: 'https://www.biblegateway.com/passage/?search=' + encodeURIComponent(ref) + '&version=NKJV', en: 'Open ' + ref + ' in the NKJV', ar: 'افتح النص بترجمة NKJV' })),
    ];
  }
  // ------------------------------------------------------------------ Arabic reading (Smith-Van Dyck, public domain)
  const AR_BIBLE = {};
  const arBibleBook = b => {
    const name = b === 'Psalm' ? 'Psalms' : b;
    if (!AR_BIBLE[name]) AR_BIBLE[name] = getJSON('data/bible-ar/' + name.replace(/ /g, '_') + '.json').catch(() => null);
    return AR_BIBLE[name];
  };
  // English reading: the supplied New King James Version, parsed from the authorised PDF.
  // Existing World English Bible data remains a fallback if an NKJV book is unavailable.
  const EN_BIBLE = {};
  const NKJV_CREDIT = 'Scripture taken from the New King James Version®. Copyright © 1982 by Thomas Nelson. Used by permission. All rights reserved.';
  const enBibleBook = b => {
    const name = b === 'Psalm' ? 'Psalms' : b === 'Song of Songs' ? 'Song of Solomon' : b;
    const file = name.replace(/ /g, '_') + '.json';
    if (!EN_BIBLE[name]) EN_BIBLE[name] = getJSON('data/bible-nkjv/' + file)
      .then(x => x && Array.isArray(x.chapters) ? { ...x, source: 'NKJV' } : Promise.reject(new Error('Bible text missing')))
      .catch(() => getJSON('data/bible-en/' + file).then(x => ({ ...x, source: 'WEB' })).catch(() => null));
    return EN_BIBLE[name];
  };
  const stripHarakat = s => s.replace(/[\u064B-\u0652\u0670]/g, '');
  // "13:24-43", "104:4,3", "1:1-14", "8:34-9:1" -> [[chapter, verse], ...] in the order read
  function verseList(spec) {
    const out = []; let ch = null;
    for (const part of spec.split(/\s*,\s*/)) {
      const m = /^(?:(\d+):)?(\d+)(?:\s*-\s*(?:(\d+):)?(\d+))?$/.exec(part.trim());
      if (!m) continue;
      if (m[1]) ch = +m[1];
      if (ch == null) continue;
      const v1 = +m[2], c2 = m[3] ? +m[3] : ch, v2 = m[4] ? +m[4] : v1;
      if (c2 === ch) for (let v = v1; v <= v2; v++) out.push([ch, v]);
      else { for (let v = v1; v <= 200; v++) out.push([ch, v, true]); for (let v = 1; v <= v2; v++) out.push([c2, v]); ch = c2; }
    }
    return out;
  }
  async function passageRows(r) {
    const [A, E] = await Promise.all([arBibleBook(r.book), enBibleBook(r.book)]);
    const at = (B, c, v) => (B && B.chapters[c - 1] && B.chapters[c - 1][v - 1]) || '';
    const rows = [];
    for (const spec of r.ref.split(/\s*[&;]\s*/)) {
      for (const [c, v] of verseList(spec)) {
        const ar = at(A, c, v), en = at(E, c, v);
        if (!ar && !en) continue;
        const row = { cls: 'verse', source: E && E.source, bibleRef: { book: r.book, chapter: c, verse: v } };
        if (en) row.en = v + ' ' + en;
        if (ar) { row.ar = arNum(String(v)) + ' ' + stripHarakat(ar); row.ar_lat = v + ' ' + (window.ArPhon ? ArPhon.arabicToPhonetic(ar, Translit.arabicToLatin) : Translit.arabicToLatin(ar)); }
        rows.push(row);
      }
    }
    return rows;
  }
  // Announcements are placed around the daily passage; the original
  // deacon-book responses remain in their existing order.
  function readingAnnouncement(part, passage) {
    if (!passage) return [];
    const book = passage.book || '';
    const announcements = {
      pauline: 'A reading from the Epistle of our teacher Saint Paul the Apostle to the ' + (book === 'Hebrews' ? 'Hebrews' : book.replace(/^([12]) /, '$1 ')) + '. May his blessings be with us all. Amen.',
      catholic: 'A reading from the Catholic Epistle of ' + book + '. May his blessings be with us all. Amen.',
      acts: 'A reading from the Acts of our fathers the pure Apostles. May their holy blessings be with us all. Amen.',
      gospel: 'Stand up in the fear of God and listen to the Holy Gospel according to Saint ' + book + '. May his blessings be with us all. Amen.'
    };
    const conclusions = {
      pauline: 'The grace of God the Father be with you all. Amen.',
      catholic: 'Do not love the world or the things in the world. The world is passing away, and its desire; but he who does the will of God abides forever. Amen.',
      acts: 'The word of the Lord shall grow, multiply, be mighty, and be confirmed in the holy Church of God. Amen.',
      gospel: 'Glory be to God forever. Amen.'
    };
    return [
      { kind: 'heading', en: 'Announcement before the reading' },
      { kind: 'rubric', en: announcements[part] || ('A reading from ' + book + '.') },
    ];
  }
  function readingConclusion(part) {
    const texts = {
      pauline: 'The grace of God the Father be with you all. Amen.',
      catholic: 'Do not love the world or the things in the world. The world is passing away, and its desire; but he who does the will of God abides forever. Amen.',
      acts: 'The word of the Lord shall grow, multiply, be mighty, and be confirmed in the holy Church of God. Amen.',
      gospel: 'Glory be to God forever. Amen.'
    };
    return texts[part] ? [{ kind: 'heading', en: 'Conclusion of the reading' }, { kind: 'rubric', en: texts[part] }] : [];
  }
  async function buildReadingDoc(id) {
    const def = RD[id], j = nowJDN();
    const c = CopticCal.jdnToCoptic(j);
    const R = await readingsFor(j);
    const dateLine = copText(j) + ' · ' + gregText(j);
    const head = [{ kind: 'heading', en: tt(def.title) + ' — ' + dateLine, ar: def.title.ar },
      { kind: 'rubric', en: (R.occasion || R.day?.occasion || '') + (R.src ? ' (' + R.src + ')' : '') }];
    let rows = [];
    if (R.pascha) rows = [{ kind: 'rubric', en: 'During Holy Week the readings of each hour are in the Holy Pascha book (Readings › Holy Pascha).' }];
    else if (R.missing && def.part !== 'synax') rows = [{ kind: 'rubric', en: (R.missing === 'lent' ? 'Great Lent weekday' : 'Holy Fifty Days weekday') + ' readings come from the ' + (R.missing === 'lent' ? 'Katameros of Great Lent' : 'Katameros of the Holy Fifty Days') + ', which is not in the library yet.' }];
    else if (def.part === 'synax') {
      const S2 = await getJSON('data/synaxarium-2026.json');
      const e = S2.days[c.m + '-' + c.d] || null, A = e && e.ar;
      rows = await deaconSlice('dc-basil-deacon', 'APEKRAN', 'THE TRISAGION');
      // English and Arabic Synaxarium layered side by side; whichever exists is shown. Machine translation
      // fills the Arabic only when the Arabic book has no entry for the day.
      const zip = (a, b, f) => Array.from({ length: Math.max(a.length, b.length) }, (_, i) => f(a[i], b[i], i));
      const fifty = (() => { const E = CopticCal.easterJDN(CopticCal.jdnToGreg(j).y); return j > E && j <= E + 49; })();
      const body = fifty ? [{ kind: 'heading', en: 'Synaxarium — ' + copText(j), ar: 'السنكسار' },
          { kind: 'rubric', en: 'The Synaxarium is not read during the Holy Fifty Days.', ar: 'لا يقرأ السنكسار في أيام الخماسين المقدسة.' }]
        : (e && e.stories && e.stories.length) ? [{ kind: 'heading', en: 'Synaxarium — ' + copText(j), ar: 'السنكسار' },
          // every commemoration of the day, each title followed by its story, English and Arabic side by side
          ...e.stories.flatMap(s => { const E = s.en || { title: '', paras: [] }, Ar = s.ar; return [
            { kind: 'heading', en: E.title, ar: Ar ? Ar.title : undefined, ar_lat: Ar && Ar.tlat, tr: !Ar },   // its own entry in the Contents list
            ...zip(E.paras, (Ar && Ar.paras) || [], (en, ar, k) => ({ en, ar, ar_lat: Ar && Ar.lat ? Ar.lat[k] : undefined, tr: !Ar }))]; })]
        : (e && (e.paras.length || (A && A.paras.length))) ? [{ kind: 'heading', en: 'Synaxarium — ' + copText(j), ar: 'السنكسار' },
          ...zip(e.titles || [], (A && A.titles) || [], (en, ar) => ({ kind: 'rubric', en, ar, tr: !A })),
          ...zip(e.paras || [], (A && A.paras) || [], (en, ar) => ({ en, ar, tr: !A }))]
        : [{ kind: 'rubric', en: 'This day is not in the Synaxarium book.' }];
      rows = [...body, ...rows];
    } else if (def.svc !== 'liturgy') {
      const svc = R[def.svc] || {};
      rows = await deaconSlice('dc-offering-of-incense-vespers-matins', 'LITANY OF THE GOSPEL', '(Concluding Prayer');
      rows = rows.flatMap(r => /^\(The Psalm\)/.test(r.en || '') ? readingRows('Psalm', svc.psalm) : /^\(The Gospel\)/.test(r.en || '') ? readingRows('Gospel', svc.gospel) : [r]);
      if (!R[def.svc] || (!svc.psalm && !svc.gospel)) rows = [{ kind: 'rubric', en: 'The Katameros has no ' + def.svc + ' reading for this day.' }];
    } else {
      const L = R.liturgy || {};
      const cut = { pauline: ['THE PAULINE EPISTLE', 'THE CATHOLIC EPISTLE', 'Response'], catholic: ['THE CATHOLIC EPISTLE', 'THE ACTS', 'Catholic Epistle Response'],
        acts: ['THE ACTS', 'APEKRAN', 'Response'], pg: ['THE TRISAGION', '- THE THREE MAJOR LITANIES', null] }[def.part];
      rows = (await deaconSlice('dc-basil-deacon', cut[0], cut[1])).filter(r => !/^\+\s*The Acts & Sinaxarium/i.test(r.en || ''));
      if (def.part === 'pg') rows = rows.flatMap(r => /^\(The Psalm\)/.test(r.en || '') ? readingRows('Psalm', L.psalm) : /^\(The Gospel\)/.test(r.en || '') ? readingRows('Gospel', L.gospel) : [r]);
      else {
        const label = def.title.en, passage = L[def.part];
        if (def.part === 'pauline') {
          // The deacon book contains a conditional hierarchal introduction
          // and an APETJEEK hymn block. Keep both before the actual reading.
          const bishopStart = rows.findIndex(r => r.kind === 'heading' && /^Introduction in the presence of the Pope/i.test(r.en || ''));
          const hymnStart = rows.findIndex(r => r.kind === 'heading' && /^APETJEEK/i.test(r.en || ''));
          const responseStart = rows.findIndex(r => r.kind === 'heading' && /^Response\s*:/i.test(r.en || ''));
          const intro = rows.slice(0, responseStart < 0 ? rows.length : responseStart);
          const response = responseStart < 0 ? [] : rows.slice(responseStart, bishopStart < 0 ? rows.length : bishopStart);
          const bishop = bishopStart < 0 ? [] : rows.slice(bishopStart, hymnStart < 0 ? rows.length : hymnStart);
          const hymns = hymnStart < 0 ? [] : rows.slice(hymnStart);
          const showBishop = new URLSearchParams(location.search).get('bishop') === '1';
          rows = [...intro,
            ...(showBishop ? bishop : []),
            ...hymns,
            ...readingAnnouncement(def.part, passage),
            ...readingRows(label, passage),
            ...(passage ? readingConclusion(def.part) : []),
            ...response];
        } else if (def.part === 'catholic') {
          // The source explicitly marks where the Catholic Epistle is read.
          const at = rows.findIndex(r => /The Catholic Epistle is now read/i.test(r.en || ''));
          const ins = [...readingAnnouncement(def.part, passage), ...readingRows(label, passage), ...(passage ? readingConclusion(def.part) : [])];
          rows.splice(at < 0 ? rows.length : at, at < 0 ? 0 : 1, ...ins);
        } else {
          const at = rows.findIndex(r => r.kind === 'heading' && /^Response\s*:/i.test(r.en || ''));
          const ins = [...readingAnnouncement(def.part, passage), ...readingRows(label, passage), ...(passage ? readingConclusion(def.part) : [])];
          rows.splice(at < 0 ? rows.length : at, 0, ...ins);
        }
      }
    }
    rows = await fillPassages(rows);
    if (!R.pascha && S.saintVerses && def.part === 'pg' && def.svc !== 'liturgy')      // (the saints' Praxis responses go in after the Catholic Epistle, at its response)
      { const H = await saintHymns(); for (const x of await saintsFor(j)) rows.push(...(await saintResponse(Object.assign({ H }, x), 'gospel'))); }
    return { id, title: { en: tt(def.title), ar: def.title.ar }, rows: [...head, ...rows] };
  }

  const fillPassages = async rows => (await Promise.all(rows.map(x => x._ar ? passageRows(x._ar) : [x]))).flat();
  // The books leave the readings out of the service ("The Pauline Epistle is read"). This puts the selected day's
  // readings in their places, and the name of the book into the deacon's announcement.
  const READ_AT = [
    [/^A reading from the \(first\/second\) Epistle of our teacher Paul/, 'pauline'],
    [/^A reading from the \(first\/second\/third\) Epistle/, 'catholic'],
    [/^\+ The Catholic Epistle is now read/, 'catholic'],
    [/^A reading from the Acts of our fathers/, 'acts'], [/^\+\s*The Acts & Sinaxarium are now read/, 'acts'],
    [/^Today is the \(\.\.\.\) day of the blessed month/, 'synax'],
    [/^A psalm of David\. Alleluia/, 'psalm'], [/^\(The Psalm\)/, 'psalm'],
    [/^The Gospel is read, concluded/, 'gospel'], [/^\(The Gospel\)/, 'gospel'],
  ];
  const READ_TITLE = { pauline: { en: 'Pauline Epistle', ar: 'البولس' }, catholic: { en: 'Catholic Epistle', ar: 'الكاثوليكون' }, acts: { en: 'Praxis', ar: 'الإبركسيس' }, psalm: { en: 'Psalm', ar: 'المزمور' }, gospel: { en: 'Gospel', ar: 'الإنجيل' } };
  function nameReading(r, part, p) {
    const m = /^([123]) (.*)$/.exec(p.book), base = m ? m[2] : p.book, n = m ? +m[1] : 0;
    const arBase = (AR_BOOK[p.book] || p.book).replace(/ (الأولى|الثانية|الثالثة)$/, ''), arN = ['', 'الأولى', 'الثانية', 'الثالثة'][n], nth = ['', 'first', 'second', 'third'][n];
    let en = r.en || '', ar = r.ar || '';
    if (part === 'pauline' || part === 'catholic') {
      const person = /^(Timothy|Titus|Philemon)$/.test(base);
      en = en.replace(/\(first\/second(\/third)?\) /, nth ? nth + ' ' : '').replace(part === 'pauline' ? 'to the (...)' : '(...)', part === 'pauline' ? 'to ' + (person ? '' : 'the ') + base : base);
      ar = ar.replace(/\s*\(الأولى\/الثانية(\/الثالثة)?\)/, arN ? ' ' + arN : '').replace('(...)', (part === 'pauline' && !person && base !== 'Hebrews' ? 'أهل ' : '') + arBase);
    } else if (part === 'gospel') {
      en = en.replace(/(St\.|Saint) \(\.\.\.\)/, '$1 ' + base);
      ar = ar.replace(/لـ \(\.\.\.\)/, 'لـ' + arBase).replace(/\(متى أو مرقس أو لوقا أو يوحنا\)|متى \(أو مرقس أو لوقا أو يوحنا\)/, arBase);
      const lat = { Matthew: 'Mata', Mark: 'Merqas', Luke: 'Looqa', John: 'Yoohanna' }[base];
      if (r.ar_lat && lat) return Object.assign({}, r, { en, ar, ar_lat: r.ar_lat.replace(/\(mata aw merqas aw looqan? aw yoohanna\)/i, lat) });
    }
    return Object.assign({}, r, { en, ar });
  }
  async function withReadings(id, rows) {
    const partOf = r => r.kind && r.kind !== 'rubric' ? null : (READ_AT.find(([re]) => re.test((r.en || '').trim())) || [])[1];
    if (/^rd-/.test(id) || !rows.some(partOf)) return rows;
    const j = nowJDN(), R = await readingsFor(j), c = CopticCal.jdnToCoptic(j);
    const incense = /^dc-offering-of-incense/.test(id), nid = (nodeOfDoc(id) || {}).id;
    const sets = !incense ? [['liturgy', null]] : [['vespers', { en: 'Vespers', ar: 'عشية' }], ['matins', { en: 'Matins', ar: 'باكر' }]].filter(([k]) => !/^(vespers|matins)$/.test(nid || '') || k === nid);
    const none = R.pascha ? { en: 'In Holy Week the readings of each hour are in the Holy Pascha book.', ar: 'قراءات أسبوع الآلام في كتاب البصخة المقدسة.' }
      : R.missing === 'lent' ? { en: 'The weekday readings of Great Lent are not in the app yet.', ar: 'قراءات أيام الصوم الكبير غير متوفرة بعد.' }
      : R.missing ? { en: 'The weekday readings of the Holy Fifty Days are not in the app yet.', ar: 'قراءات أيام الخماسين المقدسة غير متوفرة بعد.' } : null;
    const reading = part => none ? [Object.assign({ kind: 'rubric', cls: 'spoken' }, none)] : sets.flatMap(([k, t]) => {
      const p = (R[k] || {})[part], T = READ_TITLE[part];
      return readingRows(T.en, p, t ? (part === 'psalm' ? t : { en: t.en + ' ' + T.en, ar: T.ar + ' (' + t.ar + ')' }) : T);
    });
    const L = none ? {} : R.liturgy || {};
    const out = [];
    for (const r0 of rows) {
      const part = partOf(r0), en = (r0.en || '').trim(); let r = r0;
      if (!incense && L.gospel && /^(Blessed is He who comes.*according to St\. \(\.\.\.\)|.*teacher Saint \(\.\.\.\) the Evangelist)/.test(en)) r = nameReading(r, 'gospel', L.gospel);
      if (!part) { out.push(r); continue; }
      if (part === 'synax') {
        const easter = CopticCal.easterJDN(CopticCal.jdnToGreg(j).y);
        const e = (await getJSON('data/synaxarium-2026.json')).days[c.m + '-' + c.d], at = (e && e.ar && e.ar.titles) || [], et = (e && e.titles) || [];
        const dn = l => CopticCal.formatCoptic(j, l).replace(/[,،]/g, '').split(/\s+/).slice(0, 2), de = dn('en'), da = dn('ar');
        const day = de.find(x => /\d/.test(x)) || String(c.d), mon = en => (en ? de : da).find(x => !/[\d٠-٩]/.test(x)) || '';
        const nth = n => n + (n % 100 > 10 && n % 100 < 14 ? 'th' : ['th', 'st', 'nd', 'rd'][n % 10] || 'th');
        out.push(Object.assign({}, r, { en: r.en.replace('the (...) day', 'the ' + nth(+day) + ' day').replace('of (...)', 'of ' + mon(true)), ar: (r.ar || '').replace('اليوم (...)', 'اليوم ' + arNum(day)).replace('شهر (...)', 'شهر ' + mon(false)) }));
        if (j > easter && j <= easter + 49) out.push({ kind: 'rubric', cls: 'spoken', en: 'The Synaxarium is not read during the Holy Fifty Days.', ar: 'لا يقرأ السنكسار في أيام الخماسين المقدسة.' });
        else if (e) {
          out.push({ kind: 'heading', en: 'Synaxarium: ' + copText(j), ar: 'السنكسار' });
          (e.stories ? e.stories.map(s => ({ en: s.en && s.en.title, ar: s.ar && s.ar.title, ar_lat: s.ar && s.ar.tlat }))   // aligned by commemoration
            : et.length ? et.map(x => ({ en: x })) : at.map(x => ({ ar: x }))).forEach(x => out.push(x));
          out.push({ kind: 'link', href: '#/doc/rd-l-synax', en: 'Read the full Synaxarium', ar: 'اقرأ السنكسار كاملاً' });
        }
        continue;
      }
      const marker = /^(\(|\+)/.test(en);             // a note that stands for the reading itself
      if (part === 'gospel' && !/^\(/.test(en)) { out.push(...reading(part), r); continue; }
      if (!marker) out.push(L[part] ? nameReading(r, part, L[part]) : r);
      out.push(...reading(part));
    }
    return fillPassages(out);
  }

  // ------------------------------------------------------------------ the day's order of service (js/rite.js)
  // Chooses, for the selected date, which of the book's alternatives is said, and puts in the season's responses.
  const SMART_DOC = id => /^(dc-liturgy-of-st-|dc-basil-deacon|dc-offering-of-incense|dc-seasonal-doxologies|basil-|incense-|cymbal-|hierarch-|pauline-|creation-|gregory-|cyril-|rd-)/.test(id);
  // Today's saints' Praxis responses are sung after the Catholic Epistle, with the Church's response there (slot 'acts')
  async function withSaintPraxis(rows) {
    const at = rows.findIndex(r => r.kind === 'slot' && r.slot === 'acts');
    if (at < 0) return rows;
    const j = nowJDN(); try { if ((await readingsFor(j)).pascha) return rows; } catch (e) { }
    const H = await saintHymns(), add = [];
    const D = Rite.day(j), slots = S.smart ? Rite.slotsFor(D, await getJSON('data/rite.json')) : {};
    const seasonal = [...(slots.acts?.rows || []), ...(slots.actsResp?.rows || [])];
    for (const x of await saintsFor(j)) {
      const book = await bookSaintRows(x, 'praxis');
      // The Kiahk Praxis already salutes Gabriel; don't repeat the verified verse.
      if (book.length && x.cat === 'angel' && /Gabriel/.test(x.en) && seasonal.some(r=>/Gabriel/i.test(r.en || ''))) continue;
      add.push(...(book.length ? book : saintResponseFallback(Object.assign({ H }, x), 'praxis')));
    }
    return add.length ? [...rows.slice(0, at + 1), ...add, ...rows.slice(at + 1)] : rows;
  }
  // Place verified saint verses at the corresponding service anchors, not at the end
  // of the document. Leave major feast/Pascha precedence and the user's saint switch intact.
  async function withSaintServiceResponses(id, rows) {
    if (!S.saintVerses || !rows.some(r => r.kind === 'slot' && ['gosp','i:angels','i:martyrs'].includes(r.slot))) return rows;
    const D = Rite.day(nowJDN());
    if (D.pascha || D.palm || D.fifty) return rows;
    const saints = await saintsFor(nowJDN()), H = id === 'rd-l-pg' ? await saintHymns() : null;
    const angels = [], others = [], gospel = [];
    const slots = S.smart ? Rite.slotsFor(D, await getJSON('data/rite.json')) : {};
    const hitenStart = rows.findIndex(r => r.kind === 'slot' && r.slot === 'i:angels');
    const hitenEnd = rows.findIndex((r,i) => i > hitenStart && /saints of this day/i.test(r.en || ''));
    const hymnRows = hitenStart < 0 ? [] : [...rows.slice(Math.max(0,hitenStart-3), hitenEnd < 0 ? hitenStart+16 : hitenEnd), ...['mary','angels','apostles','mark','martyrs'].flatMap(k=>slots[k]?.rows || [])];
    const nameKey = {gabriel: /Gabriel/i, 'theodore-shotep': /Theodore the General|Theodore.*Shotep|Theodore.*Stratel/i, antony: /Abba Anton(?:y|ios|ius)|Saint Anthony/i, bishoy: /Abba (?:Bishoy|Pishoy)/i};
    for (const x of saints) {
      const h = await bookSaintRows(x,'hiten');
      const key = nameKey[x.id] || (x.cat === 'angel' && /Gabriel/.test(x.en) ? nameKey.gabriel : null);
      if (h.length && !(key && hymnRows.some(r=>key.test(r.en || '')))) (x.cat === 'angel' ? angels : others).push(...h.filter(r=>r.kind !== 'heading'));
      // A greater feast's own Gospel response is not replaced by a saint's verse.
      if (!D.feast || !slots.gosp || slots.gosp.keep) {
        const g = await bookSaintRows(x,'gospel');
        if (g.length) {
          if (!(key && slots.gosp?.rows.some(r=>key.test(r.en || '')))) gospel.push(...g);
        } else if (id === 'rd-l-pg') gospel.push(...saintResponseFallback(Object.assign({ H },x),'gospel'));
      }
    }
    const out = [];
    for (let i=0;i<rows.length;i++) {
      const r = rows[i];
      if (rows[i+1]?.kind === 'slot' && rows[i+1].slot === 'i:angels') out.push(...angels);
      // After all fixed intercessions, before the generic verse for today's saints.
      if (hitenStart >= 0 && i === hitenEnd) out.push(...others);
      out.push(r);
      if (r.kind === 'slot' && r.slot === 'i:martyrs' && hitenEnd < 0) out.push(...others);
      if (r.kind === 'slot' && r.slot === 'gosp') out.push(...gospel);
    }
    return out;
  }
  // The Psali and Theotokia of the day of the week (Sunday … Saturday), in the Adam tune Sunday–Tuesday and Watos Wednesday–Saturday.
  const DAYS = [['Sunday', 'الأحد'], ['Monday', 'الاثنين'], ['Tuesday', 'الثلاثاء'], ['Wednesday', 'الأربعاء'], ['Thursday', 'الخميس'], ['Friday', 'الجمعة'], ['Saturday', 'السبت']];
  async function withDayTheotokia(id, rows) {
    if (!/^mp-(1|1-annual|kiahk)$/.test(id)) return rows;
    const wd = (nowJDN() + 1) % 7, [den, dar] = DAYS[wd];
    const H = (re) => rows.findIndex(r => r.kind === 'heading' && re.test(r.en || ''));
    const kiahk = H(/^The Sunday Psali$/) >= 0;
    // Kiahk: the hymns sung before each weekday Theotokia — keep today's only (all of them on Sunday, the Saturday-night vigil)
    if (kiahk && wd !== 0) {
      const out = []; let skip = false;
      for (const r of rows) {
        if (r.kind === 'heading') { const m = /^Hymn before the (\w+) Theotokia/.exec(r.en || ''); skip = !!m && m[1] !== den; }
        if (!skip) out.push(r);
      }
      rows = out;
    }
    const note = { kind: 'rubric', cls: 'pick spoken', en: `Today is ${den}: the ${den} Psali and Theotokia (${wd >= 3 ? 'Watos' : 'Adam'} tune) are said.`, ar: `اليوم ${dar}: تقال إبصالية وثيؤطوكية يوم ${dar} (${wd >= 3 ? 'واطس' : 'آدام'}).` };
    if (wd === 0) { const at = H(kiahk ? /^The Sunday Psali$/ : /^The Annual Sunday Adam Psalie/); if (at >= 0) rows.splice(at, 0, note); return rows; }
    const a = kiahk ? H(/^The Sunday Psali$/) : H(/^The Annual Sunday Adam Psalie/);
    const b = kiahk ? H(/^Your Mercies, O My God$/) : H(/^The Introduction to the Creed$/);
    if (a < 0 || b <= a) return rows;
    const T = await getJSON('data/theotokia.json'), day = T.days[wd];
    const order = day.order.slice(day.order.indexOf('fourth-hoos') + 1).filter(k => k !== 'concluding-litany' && k !== 'morning-doxology');
    const block = [note];
    for (const k of order) { const sec = (day.sections[k] || {}).rows || T.common[k]; if (sec) block.push(...sec.map(r => Object.assign({}, r))); }
    let out = [...rows.slice(0, a), ...block, ...rows.slice(b)];
    if (kiahk) {
      // Kiahk weekdays: after the First Hoos, the Gospel of St Luke and the Sunday Theotokia from Part 7 to Part 9
      // (with their hymns) are sung, then on to the Psali before the Second Hoos.
      const g = rows.findIndex(r => r.kind === 'heading' && /^The Gospel according to St\. Luke$/.test(r.en || ''));
      const e = rows.findIndex(r => r.kind === 'heading' && /^The Sunday Theotokia — Part 10/.test(r.en || ''));
      const at = out.findIndex(r => r.kind === 'heading' && /^Psali Adam on the Second Hoos/.test(r.en || ''));
      if (g >= 0 && e > g && at >= 0) {
        const kb = rows.slice(g, e).map(r => Object.assign({}, r));
        kb.unshift({ kind: 'rubric', cls: 'pick spoken', en: 'Kiahk weekdays: the Gospel of St Luke and the Sunday Theotokia, Parts 7 to 9, are said here, then the Psali of the Second Hoos.', ar: 'أيام كيهك: يقال هنا إنجيل معلمنا لوقا وثيؤطوكية الأحد من القطعة السابعة إلى التاسعة، ثم إبصالية الهوس الثاني.' });
        out = [...out.slice(0, at), ...kb, ...out.slice(at)];
      }
    }
    return out;
  }
  // Hymns are known by their first Coptic words ("Tenen", "Ti-galilea"…): a heading with no Coptic of its own
  // gets the opening words of the hymn under it, shown in Coptic and spelt out in English and Arabic letters.
  function withHymnNames(rows) {
    const Tr = window.Translit;
    const named = (r, cop) => Object.assign({}, r, { nick: { en: Tr.copticToLatin(cop.replace(/…$/, '')), ar: Tr.copticToArabic(cop.replace(/…$/, '')) } });
    return rows.map((r, i) => {
      if (r.kind !== 'heading' || !(r.en || '').trim()) return r;
      if ((r.cop || '').trim()) return named(r, r.cop);
      for (let k = i + 1; k < rows.length && k < i + 8; k++) {
        const x = rows[k];
        if (x.kind === 'heading') break;
        if (x.kind || /otherday/.test(x.cls || '')) continue;   // a folded version for other days does not name the hymn
        if (!(x.cop || '').trim()) {
          // an Arabic hymn (madeeh): its first line, in English letters
          const l = (x.ar_lat || '').split('\n')[0].replace(/[,.:;]+$/, '').trim();
          return l && l.length < 60 ? Object.assign({}, r, { nick: { en: l + '…' } }) : r;
        }
        let w = x.cop.replace(/\s+/g, ' ').split(/[:.;،؛]/)[0].trim().split(' ');
        if (w.length > 5) w = w.slice(0, 4);
        const inc = w.join(' ').replace(/[,·]+$/, '');
        if (inc.length < 3 || !/[\u2C80-\u2CFF\u03E2-\u03EF]/.test(inc)) break;
        return named(Object.assign({}, r, { cop: inc + '…' }), inc);
      }
      return r;
    });
  }
  // Midnight Praises: number the verses of each hymn (1/53, 2/53 …) so it's clear where each one starts
  function withVerseNumbers(rows) {
    let start = -1;
    const out = rows.map(r => Object.assign({}, r)), mark = (a, b) => {
      const vs = out.slice(a, b).filter(r => !r.kind && !r.img && ((r.en || '').trim() || (r.ar || '').trim()));
      if (vs.length >= 3) vs.forEach((r, k) => { r.vno = [k + 1, vs.length]; });
    };
    out.forEach((r, i) => { if (r.kind === 'heading') { if (start >= 0) mark(start, i); start = i + 1; } });
    if (start >= 0) mark(start, out.length);
    return out;
  }
  // A hymn verse printed as "line / line / line / line" (English) with ":" (Coptic) or "،" (Arabic) between its
  // lines is shown one line per line in every language, so the verse's lines line up across the columns.
  function withVerseLines(rows) {
    const splitBy = (t, re, n) => { if (!t || t.includes('\n')) return null; const p = t.split(re).map(x => x.trim()).filter(Boolean); return p.length === n ? p : null; };
    return rows.map(r => {
      if (r.kind || !r.en || !/ \/ /.test(r.en) || r.en.includes('\n')) return r;
      const en = r.en.split(/\s+\/\s+/).map(x => x.trim()).filter(Boolean), n = en.length;
      if (n < 2 || n > 8) return r;
      const o = Object.assign({}, r, { en: en.join('\n') });
      const cop = splitBy(r.cop, /(?<=:)\s+/, n); if (cop) o.cop = cop.join('\n');
      const ar = splitBy(r.ar, /(?<=[،:؛])\s+/, n); if (ar) { o.ar = ar.join('\n'); const al = splitBy(r.ar_lat, /(?<=[,:;])\s+/, n); if (al) o.ar_lat = al.join('\n'); else delete o.ar_lat; }
      return o;
    });
  }
  async function forToday(id, rows, full) {
    const res = await forToday0(id, rows, full);
    res.rows = withHymnNames(withVerseLines(res.rows));
    if (/^mp-/.test(id)) res.rows = withVerseNumbers(res.rows);
    return res;
  }
  async function forToday0(id, rows, full) {
    // remember each row's place in the book before anything is added or moved, so search results land on it
    rows = rows.map((r, i) => r._r != null ? r : Object.assign({ _r: i }, r));
    if (full) return { rows: rows.filter(r => r.kind !== 'slot'), info: { on: false, full: true } };   // opened from search: the whole text, nothing left out for the day
    rows = await withDayTheotokia(id, rows);
    rows = await withSaintPraxis(rows);
    rows = await withSaintServiceResponses(id, rows);
    const has = SMART_DOC(id) && rows.some(r => r.w || r.kind === 'slot' || r.sub) || (/^rd-l-(acts|pg|synax)$/.test(id));
    const info = { on: has, hiddenSaints: 0 };
    if (!has) { rows = await withAspasmos(id, rows.filter(r => r.kind !== 'slot')); return { rows, info }; }
    if (!S.smart) {   // every option shown: keep the whole book text, and still put in today's seasonal hymns (marked) where they go
      const D0 = Rite.day(nowJDN()), sl = Rite.slotsFor(D0, await getJSON('data/rite.json')), out = [];
      // a version that belongs to other days (another censer hymn, another offertory, Adam/Watos...) is folded away: today's shows as usual
      const DAYW = new Set(['annual', 'fast', 'lent', 'cAnnual', 'cFast', 'cNotAnnual', 'covenant', 'notCovenant', 'sunday', 'notSaturday', 'notSunFeast', 'adam', 'watos', 'waters', 'seeds', 'air', 'feastish', 'feastfast']);
      const other = r => r.w && r.w.split('&').some(x => DAYW.has(x)) && !Rite.said(r.w, D0, { slots: sl });
      for (const r of rows) {
        if (r.kind !== 'slot') {
          if (other(r)) {
            // the rubric (and role line) just above that only introduces this version folds with it
            let k = out.length; while (k > 0 && (out[k - 1].kind === 'role' || (out[k - 1].kind === 'rubric' && out[k - 1].w === 'never')) && !/otherday/.test(out[k - 1].cls || '')) k--;
            if (k > 0 && /otherday-tog/.test(out[k - 1].cls || '')) k = out.length;
            const tail = out.splice(k).map(x => x.kind === 'rubric' && x.w === 'never' ? Object.assign({}, x, { cls: ((x.cls || '') + ' otherday').trim() }) : x);
            if (!(out.length && /otherday/.test(out[out.length - 1].cls || ''))) out.push({ kind: 'rubric', cls: 'otherday-tog', en: '▸ A version for other days (tap to show or hide)', ar: '▸ نص لأيام أخرى (اضغط للإظهار أو الإخفاء)' });
            out.push(...tail, Object.assign({}, r, { cls: ((r.cls || '') + ' otherday').trim() }));
          } else out.push(r);
          continue;
        }
        const v = r.slot === 'adam' || (r.slot === 'seven' && !D0.seven) ? null : sl[r.slot]; if (!v) continue;
        out.push({ kind: 'rubric', cls: 'pick', en: 'For today (' + v.en + '):', ar: 'لهذا اليوم (' + v.ar + '):' });
        for (const x of v.rows) out.push(Object.assign({}, x, { cls: x.kind === 'heading' ? 'forseason sub' : 'forseason' }));
      }
      rows = await withAspasmos(id, out); return { rows, info };
    }
    const D = Rite.day(nowJDN()), book = await getJSON('data/rite.json');
    const ctx = (nodeOfDoc(id) || {}).id;
    let asp = { adam: [], watos: [] };
    if (rows.some(r => r.slot === 'adam')) asp = await aspasmosFor(nowJDN());
    const adamRows = asp.adam.filter(r => !/^Then: “That we may praise/.test(r.en || ''));
    const seasonal = asp.adam.some(r => /for today —/.test(r.en || ''));
    if (id === 'rd-l-synax') rows = [...rows, { kind: 'heading', en: 'The Trisagion', _end: true }];       // the hymn that follows the Synaxarium, on its own page too
    const res = Rite.apply(rows, D, book, { paralex: /^(dc-liturgy-of-st-|rd-l-synax)/.test(id), prelate: S.prelate, saints: S.saintVerses, ctx, adamRows, adam: seasonal, adamFull: asp.adam.some(r => /^That we may praise You/i.test(r.en || '')), watos: asp.watos.some(r => /for today —/.test(r.en || '')) });
    rows = res.rows.filter(r => !r._end);
    if (/^dc-liturgy-of-st-/.test(id)) rows = await withAspasmos(id, rows, /^dc-liturgy-of-st-basil/.test(id) ? asp : null);
    const real = rows.filter(r => r.kind !== 'slot');
    if (!real.some(r => !r.kind)) real.push({ kind: 'rubric', cls: 'pick spoken', en: 'Nothing here is said on the selected day. Use “Show every option” to read the whole text.', ar: 'لا يقال شيء من هذا النص في اليوم المختار. اختر «إظهار كل الخيارات» لقراءة النص كاملاً.' });
    Object.assign(info, { D, hiddenSaints: res.hiddenSaints });
    return { rows: real, info };
  }
  // Lines the books print as notes although they are spoken in the service; "Instructions" never hides these.
  const SPOKEN = /^\W*(glory be to|the grace of god the father|do not love the world|the word of the lord shall|a reading from|also, a reading|blessed is he who comes)/i;
  const isNote = r => r.kind === 'rubric' && !/\bspoken\b/.test(r.cls || '');
  // What the priest says inaudibly (q) is left out unless asked for. A page that holds nothing else is shown whole.
  function leaveQuiet(rows, info, all) {
    info.quiet = rows.some(r => r.q);
    if (!info.quiet || S.silent || all) return rows;
    const out = []; let role = null;
    for (const r of rows) {
      if (r.q) { if (r.kind === 'role') role = r; continue; }
      if (r.kind === 'role' || r.kind === 'heading' || r.cls === 'forseason') role = null;
      else if (!r.kind && role) { out.push(Object.assign({}, role, { q: 0, ar: (role.ar || '').replace(/\s*\(سر[^)]*\)/, '') })); role = null; }   // the priest goes on aloud
      out.push(r);
    }
    if (out.some(r => !r.kind)) return out;
    info.quietOnly = true;
    return rows;
  }
  function dayBar(info) {
    if (!info || !(info.on || info.quiet)) return null;
    const ar = S.ui === 'ar', j = nowJDN();
    const sw = (on, label, f) => el('button', { class: on ? 'on' : '', 'aria-pressed': String(on), onclick: () => { f(); save(); viewDoc(current.id); } }, label);
    const season = CopticCal.seasonInfo(j);
    return el('div', { class: 'daybar' },
      !info.on ? null : el('a', { href: '#/date', class: 'dayname' }, el('strong', {}, copText(j) + (ar ? '، ' : ', ') + (ar ? season.ar : season.en)), el('span', {}, S.smart ? (ar ? 'الألحان مختارة لهذا اليوم' : 'Hymns chosen for this day') : (ar ? 'كل الخيارات ظاهرة' : 'Every option is shown'))),
      el('div', { class: 'seg' },
        !info.on ? null : sw(!S.smart, ar ? 'إظهار كل الخيارات' : 'Show every option', () => { S.smart = !S.smart; }),
        !info.on ? null : sw(S.saintVerses, ar ? 'أرباع القديسين' : 'Saints’ verses', () => { S.saintVerses = !S.saintVerses; }),
        /^dc-liturgy-of-st-/.test(current.id || '') ? sw(S.saintAsp, ar ? 'أسبسمس قديس اليوم' : 'Today’s saint in the Aspasmos', () => { S.saintAsp = !S.saintAsp; }) : null,
        info.on && S.smart ? sw(S.prelate, ar ? 'بحضور الأسقف' : 'Bishop present', () => { S.prelate = !S.prelate; }) : null,
        info.quiet && !info.quietOnly ? sw(S.silent, ar ? 'صلوات الكاهن السرية' : 'Silent prayers', () => { S.silent = !S.silent; }) : null,
        sw(S.comments, ar ? 'الإرشادات' : 'Instructions', () => { S.comments = !S.comments; applyTheme(); })));
  }

  // ------------------------------------------------------------------ columns
  function colText(row, c) {
    const T = window.Translit;
    switch (c) {
      case 'en': return row.en || '';
      case 'ar': return row.ar || '';
      case 'cop': return row.cop || '';
      case 'cop_lat':
        if (S.bookPhon && row.cop_lat) return row.cop_lat;
        if (S.bookPhon && row.en_ph && (row.cop || row.cop_img)) return row.en_ph;
        return row.cop ? T.copticToLatin(row.cop) : (row.cop_lat || '');
      case 'cop_ar':
        if (S.bookPhon && row.ar_ph) return row.ar_ph;
        return row.cop ? T.copticToArabic(row.cop) : '';
      case 'ar_lat':
        if (row.ar_lat) return row.ar_lat;
        if (S.bookPhon && row.en_ph && !row.cop && !row.cop_img) return row.en_ph;
        if (!row.ar) return '';
        if (!window.ArPhon) return T.arabicToLatin(row.ar);
        { const lat = ArPhon.arabicToPhonetic(row.ar, T.arabicToLatin);                  // said to a woman: "-kee" endings
          return row.fem || ArPhon.femCue(row.ar) === 'f' ? ArPhon.feminize(row.ar, lat) : lat; }
      case 'en_ar': return row.en ? T.latinToArabic(row.en) : '';
    }
    return '';
  }
  const parts = g => String(g).split('+'), mainOf = g => parts(g)[0];
  const hasCol = (r, g) => parts(g).some(c => (c === 'cop' && r.cop_img && r.cop_img.length) || !!colText(r, c));
  const colLabel = g => parts(g).map(c => t('col_' + c)).join(' · ');
  // Up to three columns (English, Coptic, Arabic). Extra formats chosen for a column either sit under its main line,
  // smaller, so the page never needs more than three columns, or ("Each in its own column") get columns of their own.
  function activeCols(rows) {
    const L = LANGUAGE_SLOTS.map(slot => S.languageSlots[slot.key]).filter(v => v.length);
    // Automatic: when there are three formats or fewer in all, each gets its own column (e.g. English | Coptic | Coptic-English)
    return S.extra === 'cols' || (S.extra === 'auto' && L.flat().length <= 3) ? L.flat() : L.map(v => v.join('+'));
  }
  function roleLabel(role, c) {
    if (c === 'cop') return I18N.cop_roles[role] || '';
    if (RTL_COLS.has(c)) return (I18N.ar['role_' + role] || '') + ':';
    return (I18N.en['role_' + role] || role) + ':';
  }
  function cellFor(row, g) {
    if (parts(g).length > 1) {
      const P = parts(g).filter(c => hasCol(row, c)), m = P[0] || mainOf(g);
      const d = el('div', { class: 'cell grp g-' + m, 'data-label': colLabel(g), dir: RTL_COLS.has(m) ? 'rtl' : 'ltr' });
      if (row.kind === 'role') { d.append(cellFor(row, m)); d.firstChild.removeAttribute('data-label'); return d; }
      P.forEach((c, k) => { const x = cellFor(row, c); x.removeAttribute('data-label'); x.classList.add(k ? 'sub' : 'main'); if (k) x.querySelectorAll('.vno').forEach(v => v.remove()); d.append(x); });
      return d;
    }
    const c = g;
    const d = el('div', { class: 'cell ' + c, 'data-label': t('col_' + c), lang: c === 'cop' ? 'cop' : RTL_COLS.has(c) ? 'ar' : c === 'en' ? 'en-AU' : 'en', dir: RTL_COLS.has(c) ? 'rtl' : null });
    if (row.kind === 'role') { d.textContent = roleLabel(row.role, c); return d; }
    if (c === 'cop' && row.cop_img && row.cop_img.length && (S.copScan || !row.cop)) {
      for (const src of row.cop_img) d.append(el('img', { class: 'copimg', src, alt: 'Coptic text', loading: 'lazy' }));
      return d;
    }
    d.textContent = colText(row, c);
    if (row.vno && (c === 'en' || c === 'ar' || (c === 'cop' && !(row.en || '').trim())) && !d.classList.contains('sub'))
      d.prepend(el('span', { class: 'vno', dir: 'ltr' }, c === 'ar' ? `(${arNum(row.vno[0])}/${arNum(row.vno[1])})` : `(${row.vno[0]}/${row.vno[1]})`), ' ');
    if (row.nick && row.nick[c] && !Object.values(S.languageSlots).flat().includes(c === 'en' ? 'cop_lat' : 'cop_ar'))
      d.append(el('span', { class: 'nick', dir: c === 'ar' ? 'rtl' : 'ltr' }, row.nick[c].endsWith('…') ? row.nick[c] : row.nick[c]));
    return d;
  }

  // Hymn translations must share a line track, including when one language wraps.
  // Keep single-language, unpaired and stacked text in the original reading flow.
  function alignHymnLines(row, r, own, stack) {
    if (stack || r.kind === 'heading' || r.kind === 'rubric' || r.kind === 'role' || own.length < 2 ||
        row.children.length !== own.length || row.querySelector('img,.nick') ||
        !CSS.supports('grid-template-rows', 'subgrid')) return;
    const lists = own.map(g => parts(g).filter(c => hasCol(r, c)).map(c =>
      String(colText(r, c)).split(/\r?\n/).map(s => s.trim())));
    const n = lists[0]?.[0]?.length;
    if (!(n >= 2 && n <= 12) || lists.some(g => !g.length || g.some(lines => lines.length !== n || lines.some(s => !s)))) return;
    const cells = Array.from(row.children);
    if (cells.some((c,j) => c.classList.contains('grp') ? c.children.length !== lists[j].length : lists[j].length !== 1)) return;
    row.classList.add('aligned-lines');
    row.style.gridTemplateRows = 'repeat(' + n + ',auto)';
    cells.forEach((cell, j) => {
      const grouped = cell.classList.contains('grp');
      const sources = grouped ? Array.from(cell.children) : [cell];
      const lines = Array.from({length:n}, (_, k) => {
        const line = el('div', {class:'aligned-line'});
        sources.forEach((src, i) => {
          const dest = grouped ? src.cloneNode(false) : line;
          dest.textContent = lists[j][i][k];
          const vno = src.querySelector(':scope > .vno');
          if (k === 0 && vno) dest.prepend(vno.cloneNode(true), ' ');
          if (grouped) line.append(dest);
        });
        return line;
      });
      cell.replaceChildren(...lines);
      cell.style.gridRow = '1 / span ' + n;
      if (!cell.style.gridColumn) cell.style.gridColumn = String(j+1);
    });
  }
  const gridTemplate = cols => cols.map(c => mainOf(c) === 'cop' ? 'minmax(0,1.05fr)' : 'minmax(0,1fr)').join(' ');
  // Languages stand side by side on every screen (English, Coptic, Arabic), portrait phones included,
  // unless "One below the other" is chosen in Settings or there are too many columns to read.
  function useStack(cols) {
    if (S.layout === 'stack') return true;
    return window.innerWidth < 600 && cols.length > 3;
  }
  // text size that keeps the columns readable: S.fs is the size on a wide screen
  function colFont(n) {
    const w = window.innerWidth, phone = w <= 760, usable = w - (phone ? 10 + 16 : 56 + 72) - (n - 1) * (phone ? 9 : 40);
    return Math.round(S.fs / 20 * Math.min(20, Math.max(12.5, usable / n / 7.7)) * 10) / 10;
  }
  // attach the current role to every row, and decide visibility
  function prepareRows(rows) {
    let role = null;
    return rows.map((r, i) => {
      if (r.kind === 'role') role = r.role;
      else if (r.kind === 'heading') role = null;
      return Object.assign({ _i: i, _role: r.kind === 'role' ? r.role : role }, r, typeof r.en === 'string' ? {en: displayEnglish(r)} : {});
    });
  }
  const roleVisible = r => !r._role || S.roles[r._role] !== false;

  // ------------------------------------------------------------------ chrome
  const view = $('#view');
  let current = { id: null, rows: [], cols: [] };
  function setBar(text, o = {}) {
    document.body.classList.toggle('nav', !o.doc && !o.keep);
    $('#barText').textContent = text;
    $('#btnBack').hidden = !o.back;
    $('#btnToc').hidden = !o.doc;
    $('#btnBookmark').hidden = !o.doc;
    $('#btnPresent').hidden = !o.doc;
  }
  function tileIcon(id) { const s = el('span', { class: 'sq t-' + id, html: (window.TILE_ICONS[id] || '') }); return s; }

  // ------------------------------------------------------------------ browsing pages (Coptic Reader style)
  function masthead(small) {
    return el('section', { class: 'masthead' + (small ? ' small' : '') }, el('div', { class: 'emb', html: TILE_ICONS.emblem }),
      el('h1', {}, t('app')), el('p', {}, t('subtitle')),
      el('button', { class: 'ib gear', 'aria-label': t('settings'), onclick: () => { renderSettings(); openDrawer('settings'); }, html: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/></svg>' }));
  }
  // red Commemorations button (today's saints from the Synaxarium) at the foot of every list page
  function commemorationsButton() {
    const btn = el('a', { class: 'commem', href: '#/doc/rd-l-synax' }, el('span', { class: 'l' }, S.ui === 'ar' ? 'التذكارات' : 'Commemorations'), el('span', { class: 'n' }, '…'));
    (async () => {
      try {
        const j = nowJDN(), c = CopticCal.jdnToCoptic(j);
        // only the names of the day's saints and feasts, never the story
        // every commemoration of the day from the Synaxarium (not only the saints that have composed hymns)
        const e = (await getJSON('data/synaxarium-2026.json')).days[c.m + '-' + c.d] || {};
        const short = x => (x || '').replace(/\s+On this day[\s\S]*$/, '').replace(/^[\d.\s]+/, '').replace(/^The (?:Commemoration|Martyrdom|Departure) of (?:the )?/i, '').replace(/\.$/, '').slice(0, 70);
        let list = (e.stories || []).map(st => S.ui === 'ar' && st.ar ? st.ar.title : short(st.en && st.en.title)).filter(Boolean);
        if (!list.length) list = (e.titles || []).map(short);
        if (!list.length) list = (await saintsFor(j)).map(x => S.ui === 'ar' ? x.ar : x.en.replace(/^the /, '').replace(/^./, ch => ch.toUpperCase()));
        btn.lastChild.textContent = list.length ? [...new Set(list)].join(' · ') : (S.ui === 'ar' ? 'السنكسار' : 'Synaxarium');
      } catch (err) { btn.lastChild.textContent = 'Synaxarium'; }
    })();
    return btn;
  }
  function navPanel(title, back, ...content) {
    return el('section', { class: 'navpanel' },
      el('div', { class: 'navhead' },
        back ? el('button', { class: 'ib', 'aria-label': t('back'), onclick: () => go(back), html: '<svg viewBox="0 0 24 24"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>' }) : null,
        el('h2', {}, title),
        el('button', { class: 'ib', 'aria-label': t('bookmarks'), onclick: openBookmarks, html: '<svg viewBox="0 0 24 24"><path d="M6 3h12v18l-6-4-6 4z"/></svg>' }),
        el('button', { class: 'ib', 'aria-label': t('search'), onclick: () => go('#/search/'), html: '<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/></svg>' })),
      ...content);
  }
  // Coptic numerals for the numbered lists, written out for browsers (Safari) that can't count in Coptic themselves
  const copNumeral = n => (n >= 100 ? 'ⲣⲥⲧⲩⲫⲭⲯⲱϣ'[Math.floor(n / 100) - 1] || '' : '') + (n % 100 >= 10 ? 'ⲓⲕⲗⲙⲛⲝⲟⲡϥ'[Math.floor(n % 100 / 10) - 1] : '') + (n % 10 ? 'ⲁⲃⲅⲇⲉⲋⲍⲏⲑ'[n % 10 - 1] : '');
  function numberLists(root) {
    root.querySelectorAll('.tiles').forEach(c => { let k = 0; c.querySelectorAll(':scope > .tile').forEach(t => t.dataset.n = copNumeral(++k)); });
    root.querySelectorAll('.plist .links').forEach(c => { let k = 0; c.querySelectorAll(':scope > a').forEach(t => t.dataset.n = copNumeral(++k)); });
  }
  function navPage(...kids) { document.body.classList.add('nav'); view.replaceChildren(...kids); numberLists(view); window.scrollTo(0, 0); }
  function itemInfo(it) {
    if (it.node) { const n = LIB.nodes[it.node]; return { href: '#/n/' + n.id, title: n.title, icon: n.icon, holy: n.holy }; }
    if (it.special) return { href: '#/' + it.special, title: it.title, icon: it.icon };
    const m = LIB.docs[it.doc]; return { href: '#/doc/' + it.doc, title: m.title, icon: null };
  }
  function tileFor(info, fallbackIcon) {
    return el('a', { class: 'tile', href: info.href, style: 'text-decoration:none' },
      el('span', { class: 'nm' }, tt(info.title)), S.ui !== 'ar' && info.title && info.title.ar ? el('span', { class: 'na', lang: 'ar', dir: 'rtl' }, info.title.ar) : null);
  }

  // day of the Coptic month in Coptic numerals
  const copNum = d => (d > 9 ? 'ⲓⲕⲗ'[Math.floor(d / 10) - 1] : '') + (d % 10 ? 'ⲁⲃⲅⲇⲉⲋⲍⲏⲑ'[d % 10 - 1] : '');
  // Change the day from the home card: arrows, a Today button, or swipe the card left (next day) / right (previous day)
  const liveJDN = () => { const f = S.fixedJdn; S.fixedJdn = null; const x = nowJDN(); S.fixedJdn = f; return x; };
  function shiftDay(j, n) { const to = j + n; S.fixedJdn = to === liveJDN() ? null : to; save(); route(); }
  function dayNav(j) {
    const ar = S.ui === 'ar', b = (txt, lbl, f) => el('button', { class: 'dnav', 'aria-label': lbl, onclick: e => { e.stopPropagation(); f(); } }, txt);
    return el('div', { class: 'daynav', dir: 'ltr' },
      b('‹', ar ? 'اليوم السابق' : 'Previous day', () => shiftDay(j, -1)),
      S.fixedJdn ? b(ar ? 'اليوم' : 'Today', ar ? 'العودة إلى اليوم' : 'Back to today', () => { S.fixedJdn = null; save(); route(); }) : null,
      b('›', ar ? 'اليوم التالي' : 'Next day', () => shiftDay(j, 1)));
  }
  function swipeDays(card, j) {
    let s = null, moved = false;
    card.addEventListener('touchstart', e => { s = e.touches.length === 1 ? { x: e.touches[0].clientX, y: e.touches[0].clientY } : null; moved = false; }, { passive: true });
    card.addEventListener('touchmove', e => { if (!s) return; const dx = e.touches[0].clientX - s.x, dy = e.touches[0].clientY - s.y;
      if (Math.abs(dx) > 12 && Math.abs(dx) > Math.abs(dy) * 1.3) { moved = true; card.style.transform = `translateX(${dx * 0.35}px)`; if (e.cancelable) e.preventDefault(); } }, { passive: false });
    const end = e => { if (!s) return; const p = (e.changedTouches || [])[0], dx = p ? p.clientX - s.x : 0, dy = p ? p.clientY - s.y : 0; s = null; card.style.transform = '';
      if (moved && Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.3) { card.dataset.swiped = '1'; setTimeout(() => delete card.dataset.swiped, 400); shiftDay(j, (dx < 0 ? 1 : -1) * (S.ui === 'ar' ? -1 : 1)); } };
    card.addEventListener('touchend', end); card.addEventListener('touchcancel', end);
    card.addEventListener('click', e => { if (card.dataset.swiped) { e.stopImmediatePropagation(); e.preventDefault(); } }, true);
  }
  async function viewHome() {
    setBar('', {});
    const lib = await library();
    const j = nowJDN();
    const se = CopticCal.seasonInfo(j);
    const holy = CopticCal.season(j).holy;
    const card = el('div', { class: 'season', onclick: () => go('#/date'), role: 'button', tabindex: 0 },
      el('div', { class: 'ico', 'aria-hidden': 'true' }, copNum(CopticCal.jdnToCoptic(j).d)),
      el('div', { class: 'txt' },
        el('div', { class: 'lbl' }, t('churchSeason')),
        el('div', { class: 'nm' }, S.ui === 'ar' ? se.ar : se.en),
        S.ui !== 'ar' ? el('div', { class: 'ar', dir: 'rtl' }, se.ar) : null,
        el('div', { class: 'cd' }, '(' + copText(j) + ')'),
        el('div', { class: 'gd' }, gregText(j)),
        S.fixedJdn ? el('div', { class: 'gd', style: 'font-size:13px;opacity:.85' }, '⟲ ' + t('selectDate')) : null,
        dayNav(j),
        todayButtons(holy)));
    swipeDays(card, j);
    const homeKeys = lib.home.map(itemKey);
    const tiles = el('div', { class: 'tiles' }, arrange('home', lib.home, itemKey).map(it => {
      const tl = it.special ? tileFor({ href: '#/' + it.special, title: { en: t('cat_' + it.special), ar: (it.title || {}).ar }, icon: it.icon })
        : tileFor({ href: '#/n/' + lib.nodes[it.node].id, title: { en: t('cat_' + it.node), ar: lib.nodes[it.node].title.ar }, icon: lib.nodes[it.node].icon });
      if (it._hidden) tl.classList.add('dv-hidden');
      const ctl = devControls('home', arrange('home', lib.home, itemKey).map(itemKey), itemKey(it), it._hidden, false); if (ctl) tl.append(ctl);
      return tl;
    }));
    tiles.append(tileFor({href:'#/fathers',title:{en:'Sayings of the Fathers',ar:'أقوال الآباء'},icon:'bible'}));
    const guide = el('details',{class:'infopanel guide'},el('summary',{style:'cursor:pointer;font-weight:bold'},'Liturgical service index'),el('p',{},'Browse traditional service categories. Available texts open in the existing reader; categories without texts are marked unavailable.'));
    const categories = [['Agpeya','agpeya'],['Midnight Praise and Psalmody','praises|psalmody'],['Raising of Incense','incense|vespers|matins'],['Divine Liturgies','liturgy|liturgies'],['Daily Readings','readings'],['Holy Pascha','pascha'],['Melodies','melodies'],['Antiphonary','antiphonary'],['Baptism','baptism'],['Crowning','crowning'],['Funeral services','funeral'],['Consecrations','consecration'],['Clergy prayers','clergy'],['Lakkan','lakkan'],['Unction of the sick','unction'],['Prostration','prostration'],['Veneration','veneration'],['Bible','bible']];
    for(const [label,pattern] of categories){
      const rx=new RegExp(pattern,'i');
      const candidates = [...lib.home.map(h=>h.node?lib.nodes[h.node]:h), ...Object.values(lib.nodes)];
      const seen = new Set();
      const matches = candidates.filter(n=>{
        if (!n || !rx.test((n.id||n.special||'')+' '+(n.title?.en||''))) return false;
        const key=n.id||n.special;
        if(seen.has(key))return false;
        seen.add(key);return true;
      });
      const line=el('div',{style:'padding:8px 0;border-bottom:1px solid #8884'},el('strong',{},label));
      if(matches.length) for(const n of matches) line.append(el('div',{},el('a',{href:n.special?'#/'+n.special:'#/n/'+n.id},tt(n.title)||label)));
      else line.append(el('div',{style:'font-size:13px;opacity:.75'},'No verified text available in this category yet.'));
      guide.append(line);
    }
    const panel = el('section', { class: 'libpanel' },
      el('div', { class: 'libhead' }, el('h2', {}, t('library')),
        el('button', { class: 'ib', 'aria-label': t('bookmarks'), onclick: openBookmarks, html: '<svg viewBox="0 0 24 24"><path d="M6 3h12v18l-6-4-6 4z"/></svg>' }),
        el('button', { class: 'ib', 'aria-label': t('search'), onclick: () => go('#/search/'), html: '<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/></svg>' })),
      tiles);
    navPage(masthead(false), el('div', { class: 'home-grid' }, card, panel, guide));
  }
  function todayButtons(holy) {
    const wrap = el('div');
    const add = (key, label) => {
      const n = Object.values(LIB.nodes).find(x => x.holy === key && x.id.startsWith(key === 'easter' ? 'resurrection' : 'pascha-'));
      if (n) { wrap.append(el('a', { class: 'tbtn', href: '#/n/' + n.id, onclick: e => e.stopPropagation() }, label + ': ' + tt(n.title))); wrap.append(' '); }
    };
    if (holy) add(holy, t('todaysService'));
    const NEXT_EVE = { palm: 'monday-eve', monday: 'tuesday-eve', tuesday: 'wednesday-eve', wednesday: 'thursday-eve', thursday: 'friday-eve', saturday: 'easter-eve' };
    if (holy && NEXT_EVE[holy]) add(NEXT_EVE[holy], t('tonight'));
    return wrap;
  }

  async function viewNode(nid) {
    const lib = await library();
    const n = lib.nodes[nid];
    if (!n) return go('#/');
    try {
      const previous = sessionStorage.getItem('lr.node');
      const parents = JSON.parse(sessionStorage.getItem('lr.parents') || '{}');
      if (previous !== nid && lib.nodes[previous]?.items.some(x => x.node === nid)) {
        parents[nid] = previous;
        sessionStorage.setItem('lr.parents', JSON.stringify(parents));
      }
      sessionStorage.setItem('lr.node', nid);
    } catch (e) { /* ignore */ }
    setBar('', {});
    const parent = parentOfNode(nid);
    const back = parent ? '#/n/' + parent.id : '#/';
    const title = lib.home.some(h => h.node === nid) ? t('cat_' + nid) : tt(n.title);
    const holy = CopticCal.season(nowJDN()).holy;
    let body;
    if (n.view === 'tiles') {
      const items = arrange('node:' + nid, n.items, itemKey), keys = items.map(itemKey);
      body = el('div', { class: 'tiles' }, items.map(it => { const tl = tileFor(itemInfo(it), n.icon); if (it._hidden) tl.classList.add('dv-hidden'); const c = devControls('node:' + nid, keys, itemKey(it), it._hidden, false); if (c) tl.append(c); return tl; }));
    } else {
      const items = arrange('node:' + nid, n.items, itemKey), keys = items.map(itemKey);
      const links = el('div', { class: 'links' }, items.map(it => {
        const info = itemInfo(it);
        const g = CopticCal.jdnToGreg(nowJDN());
        const weekday = new Date(g.y, g.m - 1, g.d).getDay();
        const adam = weekday <= 2;
        const recommended = nid === 'cymbal-variants' && it.doc === (adam ? 'cymbal-variants-35' : 'cymbal-variants-32');
        const isToday = recommended || (info.holy && holy && info.holy === holy);
        return el('a', { href: info.href, class: it._hidden ? 'dv-hidden' : null }, tt(info.title), isToday ? el('span', { class: 'tagt' }, t('today')) : null,
          devControls('node:' + nid, keys, itemKey(it), it._hidden, true));
      }));
      body = el('div', { class: 'plist' }, el('div', { class: 'side' }, el('div', { class: 'art', html: iconOf(n.icon) })), links);
    }
    if (nid === 'saint-doxologies') {
      const map = {'Archangel Michael':97,'Archangel Gabriel':99,'Archangel Raphael':101,'St. John the Baptist':113,'St. Peter and St. Paul':116,'St. John the Evangelist':31,'St. Stephen':121,'St. Mark the Apostle':45,'St. George':52,'St. Demiana':65,'St. Marina':129,'St. Paul the Hermit':135,'St. Athanasius':74,'St. Shenute':138};
      const selected = Array.isArray(S.commemorations) ? S.commemorations : [];
      const available = selected.filter(n=>map[n] && lib.docs['saint-doxologies-'+map[n]]);
      const missing = selected.filter(n=>!available.includes(n));
      const panel = el('section',{class:'infopanel'},el('h3',{},S.ui==='ar'?'تذكارات كنيستك':'Your church commemorations'),
        available.length?el('div',{class:'links'},available.map(n=>el('a',{href:'#/doc/saint-doxologies-'+map[n]},tt(lib.docs['saint-doxologies-'+map[n]].title)))):el('p',{},'Select church intercessors in Settings to see available prayers here.'),
        missing.length?el('p',{class:'note'},'No individual verified text linked for: '+missing.join(', ')):null);
      body=el('div',{},panel,body);
    }
    if (nid === 'seasonal-doxology-list') {
      const j = nowJDN(), g = CopticCal.jdnToGreg(j), se = CopticCal.seasonInfo(j), d = CopticCal.season(j).diff;
      const map = {'nayrouz':[2], 'cross':[12], 'kiahk':[32,46], 'nativity':[56], 'theophany':[68], 'lent':[new Date(g.y,g.m-1,g.d).getDay()===0?90:82], 'jonah':[163], 'circumcision':[160], 'transfiguration':[168]};
      const picks = d===-7?[110]:d===39?[141]:d===49?[151]:d>=0&&d<50?[121,131]:(map[se.key]||[]);
      const links = picks.map(n=>'seasonal-doxology-list-'+n).filter(id=>lib.docs[id]).map(id=>el('a',{href:'#/doc/'+id},tt(lib.docs[id].title)));
      body = el('div',{},el('section',{class:'infopanel'},el('strong',{},gregText(j)),el('p',{},S.ui==='ar'?se.ar:se.en),el('h3',{},S.ui==='ar'?'اقتراحات موسمية':'Seasonal suggestions'),links.length?el('div',{class:'links'},links):el('p',{},S.ui==='ar'?'اختر من القائمة أدناه.':'Choose from the full list below.')),body);
    }
    if (nid === 'book-chants') {
      const j = nowJDN(), se = CopticCal.seasonInfo(j), links = chantsToday(lib, j).map(id => el('a', { href: '#/doc/' + id }, tt(lib.docs[id].title)));
      if (links.length) body = el('div', {}, el('section', { class: 'infopanel' }, el('strong', {}, gregText(j)), el('p', {}, S.ui === 'ar' ? se.ar : se.en), el('h3', {}, S.ui === 'ar' ? 'ألحان اليوم' : 'For this day'), el('div', { class: 'links' }, links)), body);
    }
    if (nid === 'creation-litanies') {
      const j = nowJDN(), c = CopticCal.jdnToCoptic(j);
      const md = c.m * 100 + c.d;
      const seeds = md >= 210 && md < 510;
      const fruits = md >= 510 && md < 1012;
      const en = seeds ? 'Seeds and herbs' : fruits ? 'Fruits and air of heaven' : 'Waters of the rivers';
      const ar = seeds ? 'الزروع والعشب' : fruits ? 'الثمار وأهوية السماء' : 'مياه الأنهار';
      body = el('div',{},el('section',{class:'infopanel'},
        el('strong',{},gregText(j)),el('p',{},copText(j)),
        el('h3',{},S.ui === 'ar' ? ar : en),
        el('p',{class:'note'},S.ui === 'ar' ? 'إرشاد موسمي؛ النصوص أدناه تشمل الطلبات مجتمعة.' : 'Seasonal guidance; the available texts below contain the combined petitions. Confirm local liturgical practice.')),body);
    }
    if (nid === 'fractions') {
      const j = nowJDN(), c = CopticCal.jdnToCoptic(j), season = CopticCal.seasonInfo(j), d = CopticCal.season(j).diff;
      const choices = [];
      const add = n => { const id = 'fraction-choice-' + n; if (lib.docs[id] && !choices.includes(id)) choices.push(id); };
      const keys = Rite.day(j).keys, is = (...k) => k.some(x => keys.includes(x));
      if (d === -3) add(433);
      else if (d === -1) add(437);
      else if (is('palm')) add(94);
      else if (is('cross')) add(472);
      else if (d >= 0 && d <= 49) { add(99); add(440); }
      else if (season.key === 'lent') { add(427); add(89); }
      else if (is('theophany')) { add(82); add(86); }
      else if (is('transfiguration')) add(117);
      else if (is('apostlesfast') || season.key === 'apostles-fast' || season.key === 'apostles') { add(111); add(448); }
      else if (season.key === 'mary-fast' || season.key === 'assumption') { add(122); add(130); }
      else if (season.key === 'nayrouz') add(73);
      else if (is('nativity', 'natparamoun') || season.key === 'nativity-fast' || season.key === 'kiahk') add(79);
      if (d === 0 || d === 39 || d === 49 || is('nativity', 'theophany', 'circumcision', 'cana', 'temple', 'annunciation', 'egypt', 'transfiguration', 'palm')) add(7);
      if (c.d === 29 && c.m <= 12) add(66);
      if (!choices.length) { add('basil'); add(46); add(472); }
      const panel = el('section',{class:'infopanel'},
        el('strong', {}, gregText(j)), el('p', {}, S.ui === 'ar' ? season.ar : season.en),
        el('h3', {}, S.ui === 'ar' ? 'قسمات مناسبة للمناسبة' : 'Seasonal fraction suggestions'),
        el('p', {class:'note'}, S.ui === 'ar' ? 'اختيارات مقترحة وليست تحديداً إلزامياً للطقس.' : 'Suggestions only; confirm the applicable rite and feast with the service leader.'),
        choices.length ? el('div',{class:'links'},choices.map(id=>el('a',{href:'#/doc/'+id},tt(lib.docs[id].title)))) : el('p',{},S.ui === 'ar' ? 'اختر من القائمة الكاملة أدناه.' : 'Choose from the full list below.'));
      body = el('div', {}, panel, body);
    }
    if (nid === 'cymbal-variants') {
      const g = CopticCal.jdnToGreg(nowJDN());
      const adam = new Date(g.y, g.m - 1, g.d).getDay() <= 2;
      const intro = adam ? 'cymbal-variants-35' : 'cymbal-variants-32';
      body = el('div', {}, el('section',{class:'infopanel'},
        el('strong', {}, gregText(nowJDN())),
        el('p', {}, S.ui === 'ar' ? (adam ? 'اللحن الآدمي' : 'اللحن الواطس') : (adam ? 'Adam introduction for selected day' : 'Watos introduction for selected day')),
        el('a', {href:'#/doc/'+intro}, S.ui === 'ar' ? 'افتح المقدمة' : 'Open recommended introduction'),
        el('p', {}, el('a', {href:'#/doc/cymbal-variants-40'}, S.ui === 'ar' ? 'التكملة المشتركة' : 'Open common continuation'))), body);
    }
    if(nid==='praises'){
      const seasonal=el('section',{class:'infopanel'},el('h2',{},'Seasonal Psalis'));
      for(const name of ['Adam Nativity Paramoun Psali on the Sunday Theotokia','Adam Psali for Thomas Sunday']){
        seasonal.append(el('div',{style:'padding:12px 0;border-bottom:1px solid #8884'},el('strong',{},name),el('div',{class:'note'},'Prayer text awaiting verified transcription.')));
      }
      body=el('div',{},body,seasonal);
    }
    navPage(masthead(true), navPanel(title, back, body, commemorationsButton()));
  }

  const BIBLE_BOOKS = ['Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy', 'Joshua', 'Judges', 'Ruth', '1 Samuel', '2 Samuel', '1 Kings', '2 Kings', '1 Chronicles', '2 Chronicles',
    'Ezra', 'Nehemiah', 'Tobit', 'Judith', 'Esther', 'Job', 'Psalms', 'Proverbs', 'Ecclesiastes', 'Song of Songs', 'Wisdom', 'Sirach', 'Isaiah', 'Jeremiah', 'Lamentations', 'Baruch',
    'Ezekiel', 'Daniel', 'Hosea', 'Joel', 'Amos', 'Obadiah', 'Jonah', 'Micah', 'Nahum', 'Habakkuk', 'Zephaniah', 'Haggai', 'Zechariah', 'Malachi', 'Matthew', 'Mark', 'Luke', 'John', 'Acts',
    'Romans', '1 Corinthians', '2 Corinthians', 'Galatians', 'Ephesians', 'Philippians', 'Colossians', '1 Thessalonians', '2 Thessalonians', '1 Timothy', '2 Timothy', 'Titus', 'Philemon',
    'Hebrews', 'James', '1 Peter', '2 Peter', '1 John', '2 John', '3 John', 'Jude', 'Revelation'];
  const FULL_BOOK = { Psalms: 'psalms-449', Revelation: 'saturday-579' };
  const BIBLE_AR = { Genesis: 'التكوين', Exodus: 'الخروج', Leviticus: 'اللاويين', Numbers: 'العدد', Deuteronomy: 'التثنية', Joshua: 'يشوع', Judges: 'القضاة', Ruth: 'راعوث', '1 Samuel': 'صموئيل الأول', '2 Samuel': 'صموئيل الثاني', '1 Kings': 'الملوك الأول', '2 Kings': 'الملوك الثاني', '1 Chronicles': 'أخبار الأيام الأول', '2 Chronicles': 'أخبار الأيام الثاني',
    Ezra: 'عزرا', Nehemiah: 'نحميا', Tobit: 'طوبيا', Judith: 'يهوديت', Esther: 'أستير', Job: 'أيوب', Psalms: 'المزامير', Proverbs: 'الأمثال', Ecclesiastes: 'الجامعة', 'Song of Songs': 'نشيد الأنشاد', Wisdom: 'الحكمة', Sirach: 'يشوع بن سيراخ', Isaiah: 'إشعياء', Jeremiah: 'إرميا', Lamentations: 'مراثي إرميا', Baruch: 'باروخ',
    Ezekiel: 'حزقيال', Daniel: 'دانيال', Hosea: 'هوشع', Joel: 'يوئيل', Amos: 'عاموس', Obadiah: 'عوبديا', Jonah: 'يونان', Micah: 'ميخا', Nahum: 'ناحوم', Habakkuk: 'حبقوق', Zephaniah: 'صفنيا', Haggai: 'حجي', Zechariah: 'زكريا', Malachi: 'ملاخي', Matthew: 'متى', Mark: 'مرقس', Luke: 'لوقا', John: 'يوحنا', Acts: 'أعمال الرسل',
    Romans: 'رومية', '1 Corinthians': 'كورنثوس الأولى', '2 Corinthians': 'كورنثوس الثانية', Galatians: 'غلاطية', Ephesians: 'أفسس', Philippians: 'فيلبي', Colossians: 'كولوسي', '1 Thessalonians': 'تسالونيكي الأولى', '2 Thessalonians': 'تسالونيكي الثانية', '1 Timothy': 'تيموثاوس الأولى', '2 Timothy': 'تيموثاوس الثانية', Titus: 'تيطس', Philemon: 'فليمون',
    Hebrews: 'العبرانيين', James: 'يعقوب', '1 Peter': 'بطرس الأولى', '2 Peter': 'بطرس الثانية', '1 John': 'يوحنا الأولى', '2 John': 'يوحنا الثانية', '3 John': 'يوحنا الثالثة', Jude: 'يهوذا', Revelation: 'رؤيا يوحنا' };
  const bibleFile = b => b === 'Song of Songs' ? 'Song of Solomon' : b;
  // a whole chapter, English (World English Bible) beside Arabic (Van Dyck), verse by verse
  async function bibleChapterDoc(id) {
    const [, book, c] = /^bible:(.+):(\d+)$/.exec(decodeURIComponent(id)) || [];
    if (!book) return null;
    const [en, ar] = await Promise.all([enBibleBook(bibleFile(book)), arBibleBook(bibleFile(book))]);
    const n = Math.max((en || {}).chapters ? en.chapters.length : 0, (ar || {}).chapters ? ar.chapters.length : 0), ch = +c;
    if (!n || ch < 1 || ch > n) return null;
    const E = (en && en.chapters[ch - 1]) || [], A = (ar && ar.chapters[ch - 1]) || [];
    const title = { en: `${book} ${ch}`, ar: `${BIBLE_AR[book] || book} ${arNum(ch)}` };
    const rows = [{ kind: 'heading', en: title.en, ar: title.ar }];
    for (let v = 0; v < Math.max(E.length, A.length); v++)
      rows.push({ cls: 'verse', source: en && en.source, bibleRef: { book, chapter: ch, verse: v + 1 }, en: E[v] ? `${v + 1} ${E[v]}` : '', ar: A[v] ? `${arNum(v + 1)} ${A[v]}` : '' });
    const nav = (k, en_, ar_) => ({ kind: 'link', href: '#/doc/' + encodeURIComponent(`bible:${book}:${k}`), en: en_, ar: ar_ });
    if (ch > 1) rows.push(nav(ch - 1, `← ${book} ${ch - 1}`, `${BIBLE_AR[book] || book} ${arNum(ch - 1)} →`));
    if (ch < n) rows.push(nav(ch + 1, `${book} ${ch + 1} →`, `← ${BIBLE_AR[book] || book} ${arNum(ch + 1)}`));
    rows.push({ kind: 'link', href: '#/bible/' + encodeURIComponent(book), en: 'All chapters of ' + book, ar: 'كل أصحاحات ' + (BIBLE_AR[book] || book) });
    if (en) rows.splice(1, 0, { kind: 'rubric', en: `English: ${en.source === 'NKJV' ? 'New King James Version (NKJV)' : 'World English Bible (fallback)'} · Arabic: Van Dyck`, ar: `الإنجليزية: ${en.source} · العربية: فاندايك` });
    const meta = { title, virtual: true, bible: book };
    LIB.docs[id] = meta;
    return { meta, sec: { id, title, rows } };
  }
  // Integrated Scripture-study features; all data uses Coptic Slides' own texts
  // and calendar. Personal notes and collections never go to the director database.
  async function studyBible(book, language) {
    if (language === 'ar') return arBibleBook(bibleFile(book));
    if (language === 'web') {
      const file='data/bible-en/'+bibleFile(book).replace(/ /g,'_')+'.json';
      return getJSON(file).catch(()=>null);
    }
    return enBibleBook(bibleFile(book));
  }
  function studyOptions(fathers) {
    return { lang:S.ui, arBooks:BIBLE_AR, fathers,
      getJSON:path=>getJSON(path).catch(e=>{cache.delete(path);throw e;}),
      loadBible:studyBible,
      openReading:openStudyReading,
      async dailyVerse() {
        const R=await readingsFor(nowJDN()), gospel=R.liturgy?.gospel;
        if (!gospel||R.pascha||R.missing) return null;
        const v=verseList(gospel.ref.split(/[&;]/)[0])[0];
        return v?{book:gospel.book,chapter:v[0],verse:v[1]}:null;
      }
    };
  }
  // Reverse Katameros lookup: find a date in the selected Coptic year which really
  // selects that assignment. A fixed date can be overridden by a greater occasion.
  async function openStudyReading(item) {
    const cur=nowJDN(), y=CopticCal.jdnToCoptic(cur).y, start=CopticCal.copticToJDN(y,1,1), end=CopticCal.copticToJDN(y+1,1,1);
    const match=async j=>{const R=await readingsFor(j), p=R[item.service]?.[item.part];return !R.pascha&&!R.missing&&p&&BibleStudy.cleanBook(p.book)===item.book&&p.ref===item.spec;};
    let j=null;
    if(item.kind==='fixed'){
      const [m,d]=item.key.split('-').map(Number), candidate=CopticCal.copticToJDN(y,m,d), c=CopticCal.jdnToCoptic(candidate);
      if(c.m===m&&c.d===d&&await match(candidate))j=candidate;
    }else{
      // Scan the actual date calculation rather than deriving an incorrect Sunday
      // when the date coincides with a feast, Holy Week or the monthly 29th.
      const candidates=[];
      for(let n=start;n<end;n++) if((n+1)%7===0||item.key==='ascension'||item.key.startsWith('feast:'))candidates.push(n);
      for(const n of candidates) if(await match(n)){j=n;break;}
    }
    if(j==null)return false;
    S.fixedJdn=j;save();go('#/occasion-readings');return true;
  }
  async function viewStudyNotebook() {
    current={id:null,rows:[],cols:[]};setBar('',{});
    navPage(masthead(true),navPanel(S.ui==='ar'?'دفتر دراسة الكتاب المقدس':'Bible study notebook','#/bible',BibleStudy.notebook(studyOptions(null))));
  }

  async function viewBible(book) {
    await library();
    setBar('', {});
    const data = await getJSON('data/scripture.json');
    if (!book) {
      const have = new Set(data.map(e => e.book));
      const own = el('div', { class: 'bibleown' },
        el('p', { class: 'note', style: 'text-align:start' }, S.ui === 'ar' ? 'الإنجليزية: ترجمة الملك جيمس الجديدة (NKJV)، العربية: فاندايك.' : 'New King James Version (NKJV) is the default English Bible for all 66 books and Scripture-based daily readings. The existing Arabic Van Dyck text is unchanged.'),
        el('p',{class:'note',style:'text-align:start'},S.ui==='ar'?'للدراسة الشخصية، استخدم ملاحظات الكتاب المقدس.':'The additional Coptic Orthodox books remain listed; unavailable texts are not substituted.'),
        el('a',{class:'btn',href:'#/study'},S.ui==='ar'?'دفتر الدراسة':'My study notebook'),
        el('a',{class:'btn',href:'/bible/native/'},S.ui==='ar'?'ملاحظات الأصحاحات القديمة':'Legacy chapter notes'),
        el('a',{class:'btn',href:'#/fathers'},S.ui==='ar'?'أقوال الآباء وتفاسير الكتاب المقدس':'Fathers’ sayings and Bible commentary'),
        el('p',{class:'note',style:'text-align:start'},NKJV_CREDIT));
      const links = el('div', { class: 'links' }, BIBLE_BOOKS.map(b => el('a', { href: '#/bible/' + encodeURIComponent(b), class: BIBLE_AR[b] && !['Tobit', 'Judith', 'Wisdom', 'Sirach', 'Baruch'].includes(b) ? '' : 'dim' }, S.ui === 'ar' ? BIBLE_AR[b] || b : b)));
      navPage(masthead(true), navPanel(t('cat_bible'), '#/', el('div', {}, own, BibleStudy.home(studyOptions(null)), el('div', { class: 'plist' }, el('div', { class: 'side' }, el('div', { class: 'art', html: iconOf('bible') })), links))));
      return;
    }
    const items = [];
    const full = await enBibleBook(bibleFile(book)) || await arBibleBook(bibleFile(book));
    const head = full && full.chapters
      ? el('div', {}, el('div', { class: 'chapgrid' }, full.chapters.map((_, i) => el('a', { href: '#/doc/' + encodeURIComponent(`bible:${book}:${i + 1}`) }, String(i + 1)))),
          el('p', { class: 'note', style: 'text-align:start;margin-top:18px' }, S.ui === 'ar' ? 'القراءات التي تأتي من هذا السفر في الكتب:' : 'Readings from this book in the services:'))
      : el('p', { class: 'note', style: 'text-align:start' }, S.ui === 'ar' ? 'نص هذا السفر غير متوفر بعد.' : 'The full text of this book isn’t in the app yet.');
    if (FULL_BOOK[book]) items.push(el('a', { href: '#/doc/' + FULL_BOOK[book] }, '★ ' + tt(LIB.docs[FULL_BOOK[book]].title)));
    for (const e of data.filter(e => e.book === book)) items.push(el('a', { href: `#/doc/${e.doc}?r=${e.row}` }, e.ref, el('small', { style: 'direction:ltr;font-family:var(--ui);font-size:13px' }, tt(e.title))));

    navPage(masthead(true), navPanel(book, '#/bible', el('div', {}, head, items.length ? el('div', { class: 'plist' }, el('div', { class: 'side' }, el('div', { class: 'art', html: iconOf('bible') })), el('div', { class: 'links' }, items)) : '')));
  }

  // ------------------------------------------------------------------ document
  // Only fill missing text in documents found in the Melodies category; never
  // replace existing translations, Coptic text or Scripture.
  function isMelodyDoc(id,lib=LIB) {
    const seen=new Set(), visit=node=>{
      if (seen.has(node)) return false;
      seen.add(node);
      return (lib.nodes[node]?.items || []).some(item=>item.doc===id || (item.node && visit(item.node)));
    };
    return visit('melodies');
  }
  async function addMelodyTranslations(id,rows) {
    if (!isMelodyDoc(id)) return rows;
    let map;
    try { map=await getJSON('data/melody-translations-v1.json'); }
    catch(e) { cache.delete('data/melody-translations-v1.json'); return rows; }
    return rows.map(r=>{
      if (r.kind || r.source || r.img) return r;
      const own = (d,k)=>k && Object.prototype.hasOwnProperty.call(d,k) ? d[k] : '';
      const ar=!r.ar && own(map.byEnglish,r.en), en=!r.en && own(map.byArabic,r.ar);
      return ar ? {...r,ar,melodyTranslated:true} : en ? {...r,en,melodyTranslated:true} : r;
    });
  }
  let fathersPromise;
  function loadFathers() {
    if (!fathersPromise) fathersPromise = getJSON('data/fathers.json').then(d => Patristics.prepare(d)).catch(e => { fathersPromise = null; cache.delete('data/fathers.json'); throw e; });
    return fathersPromise;
  }
  async function viewFathers() {
    current = { id: null, rows: [], cols: [] };
    setBar('', {});
    view.replaceChildren(el('div',{class:'empty'},t('loading')));
    try {
      const index = await loadFathers();
      if (!location.hash.startsWith('#/fathers')) return;
      navPage(masthead(true),navPanel(S.ui==='ar'?'أقوال الآباء':'Sayings of the Fathers','#/',Patristics.renderLibrary(index,{lang:S.ui,onSave:(item,author)=>BibleStudy.saveSource(item,author)})));
    } catch (e) {
      console.warn('Fathers catalogue unavailable',e);
      if(location.hash.startsWith('#/fathers')) navPage(masthead(true),navPanel(S.ui==='ar'?'أقوال الآباء':'Sayings of the Fathers','#/',el('p',{class:'empty'},S.ui==='ar'?'تعذر تحميل الأقوال. حاول مرة أخرى عند الاتصال بالإنترنت.':'The catalogue could not be loaded. Please try again when connected.')));
    }
  }

  async function viewDoc(id, rowFocus, verseFocus) {
    await library();
    view.replaceChildren(el('div', { class: 'empty' }, t('loading')));
    const res = await loadDoc(id);
    if (!res) { view.replaceChildren(el('div', { class: 'empty' }, t('noResults'))); return; }
    const isStaticText = /^(?:catalog-)?song-\d+$/.test(id) || /^bible:|^deacon-/.test(id);
    let today = isStaticText ? { rows: res.sec.rows.map((r, i) => ({ _r: i, ...r })), info: { on: false } } : await forToday(id, res.sec.rows);
    // a search result that today's arrangement leaves out (another day's Theotokia, a Kiahk hymn…): show the whole text instead
    if (!isStaticText && rowFocus != null && !today.rows.some(r => r._r === rowFocus)) {
      today = await forToday(id, res.sec.rows, true);
      today.rows.unshift({ kind: 'rubric', cls: 'pick spoken', en: 'Opened from search: the whole text is shown, including parts not said today.', ar: 'فُتح من البحث: يظهر النص كاملاً، بما فيه ما لا يقال اليوم.' });
    }
    if (!isStaticText) today.rows = await withReadings(id, today.rows);
    const found = rowFocus != null && (res.sec.rows[rowFocus] || {}).q;      // a search result inside a silent prayer opens with it
    today.rows = leaveQuiet(today.rows, today.info, found).map(r => r.kind === 'rubric' && SPOKEN.test(r.en || '') ? Object.assign({}, r, { cls: ((r.cls || '') + ' spoken').trim() }) : r);
    res.sec = Object.assign({}, res.sec, { rows: isStaticText ? today.rows : withWorshipVerb(await addMelodyTranslations(id,await withExtras(id, today.rows))) });
    // the season's Paralex (Mohayar) belongs in the Liturgy, not on the Synaxarium page
    if (id === 'rd-l-synax') { let skip = false; res.sec.rows = res.sec.rows.filter(r => { if (r.kind === 'heading') skip = /^Paralex\b|Mohayar/i.test(r.en || ''); return !skip; }); }
    if (!isStaticText) await translateRows(res.sec.rows);
    const arr = arrangeSections(id, res.sec.rows);
    const showFathers = arr.rows.some(r=>r.bibleRef);
    const fathers = showFathers ? await loadFathers().catch(()=>null) : null;
    current = { id, title: res.sec.title, rows: prepareRows(arr.rows), cols: [], node: nodeOfDoc(id), today: today.info, blocks: arr.blocks.slice(1).map(b => b.k), fathers };
    setBar(tt(res.sec.title), { back: true, doc: true });
    updateBookmarkIcon();
    try { localStorage.setItem('lr.last', '#/doc/' + id); } catch (e) { /* ignore */ }
    if (/^bible:/.test(id)) BibleStudy.rememberChapter(current.rows.find(r=>r.bibleRef)?.bibleRef);
    renderDoc();
    buildToc();
    if (rowFocus != null) {
      const hit = current.rows.find(x => x._r === rowFocus) || current.rows.find(x => x._r != null && x._r >= rowFocus) || { _i: rowFocus };
      let r = view.querySelector(`.row[data-i="${hit._i}"]`);
      // open a folded-up hymn so the result can be seen
      if (r && !r.offsetParent) { view.querySelectorAll('.row.heading.closed').forEach(h => { if (+h.dataset.i < +hit._i) h.click(); }); r = view.querySelector(`.row[data-i="${hit._i}"]`); }
      // keep it in place while the page settles (fonts, pictures, the bar) — iPhones and iPads lay out late
      if (r) {
        r.classList.add('flash');
        const put = () => { const y = r.getBoundingClientRect().top + window.pageYOffset - Math.max(80, window.innerHeight / 2 - r.offsetHeight / 2); window.scrollTo(0, Math.max(0, y)); };
        let moved = false; const stop = () => { moved = true; };
        ['touchstart', 'wheel', 'keydown'].forEach(ev => window.addEventListener(ev, stop, { once: true, passive: true }));
        [0, 80, 250, 600, 1200, 2000].forEach(t => setTimeout(() => { if (!moved && document.contains(r)) put(); }, t));
      }
    }
    if (verseFocus != null) {
      const hit = current.rows.find(r=>r.bibleRef && r.bibleRef.verse === verseFocus);
      const row = hit && view.querySelector(`.row[data-i="${hit._i}"]`);
      if(row){row.scrollIntoView({block:'center'});row.classList.add('flash');}
    }
    if ((S.mode === 'slides' || $('#present').classList.contains('on')) && rowFocus == null && verseFocus == null) presentOpen(0, false);
  }

  function songPicker(docId, has) {
    const box = el('div', { class: 'cell', style: 'text-align:center;padding:12px 0' });
    const chosen = docSongs(docId);
    if (!has) { box.append(el('a', { class: 'btn', href: '#/songs' }, S.ui === 'ar' ? 'فهرس الترانيم' : 'Browse Songs')); return box; }
    songs().then(deck => {
      const sel = el('select', {}, el('option', { value: '' }, S.ui === 'ar' ? 'أضف ترنيمة هنا…' : 'Add a song here…'),
        ...deck.songs.slice().sort((a,b)=>a.title.localeCompare(b.title)).map(x=>el('option',{value:x.id},auEnglish(x.label || x.title))));
      sel.onchange = () => { if (!sel.value) return; const v = docSongs(docId); v.push(sel.value); setDocSongs(docId, v); viewDoc(docId); };
      box.append(sel);
      if (chosen.length) box.append(' ', el('button', { class: 'btn', onclick: () => { setDocSongs(docId, []); viewDoc(docId); } }, S.ui === 'ar' ? 'إزالة الترانيم من هنا' : 'Remove added songs'));
    }).catch(()=>box.append(el('a',{class:'btn',href:'#/songs'},'Browse Songs')));
    return box;
  }
  function renderDoc() {
    const { rows, title } = current;
    const vis = rows.filter(roleVisible);
    const song = isSongDoc(current.id);
    const cols = song ? songColumns(vis) : activeCols(vis);
    current.cols = cols;
    const stack = song ? (cols.length>1 && (S.layout==='stack' || window.innerWidth<700)) : useStack(cols);
    const tpl = gridTemplate(cols);
    const head = el('div', { class: 'dhead' }, el('div', { class: 't' }, auEnglish(title.en)), el('div', { class: 'a', dir: 'rtl' }, title.ar));
    const hdr = el('div', { class: 'colhdr', style: `grid-template-columns:${tpl}` }, cols.map(c => el('span', { class: RTL_COLS.has(mainOf(c)) ? 'rtl' : '', title: song ? songLabel(c,rows.some(r=>(r.songTranslated||[]).includes(c))) : colLabel(c) }, song ? songLabel(c,rows.some(r=>(r.songTranslated||[]).includes(c))) : t('col_' + mainOf(c)) + (parts(c).length > 1 ? ' +' + (parts(c).length - 1) : ''))));
    const list = el('div', { class: 'rows' });
    const frag = document.createDocumentFragment();
    for (const r of vis) {
      const row = el('div', { class: 'row' + (r.kind ? ' ' + r.kind : '') + (r.cls ? ' ' + r.cls : ''), style: `grid-template-columns:${tpl}`, 'data-i': r._i });
      if (r._role && r.kind !== 'heading' && r.kind !== 'rubric') row.dataset.role = r._role;
      if (r.img) { if (S.slides) row.append(el('div', { class: 'slideimg' }, el('img', { src: r.img, alt: '', loading: 'lazy' }))); else continue; }
      if (r.kind === 'role') { cols.forEach(c => row.append(cellFor(r, c))); frag.append(row); continue; }
      if (r.kind === 'link') { row.style.gridTemplateColumns = '1fr'; row.append(el('div', { class: 'cell', style: 'text-align:center' }, el('a', Object.assign({ class: 'btn', href: r.href }, /^https:/.test(r.href) ? { target: '_blank', rel: 'noopener' } : {}), S.ui === 'ar' ? r.ar : r.en))); frag.append(row); continue; }
      if (r.kind === 'songpick') { row.style.gridTemplateColumns = '1fr'; row.append(songPicker(current.id, r.has)); frag.append(row); continue; }
      if (r.kind === 'heading') {
        row.setAttribute('role', 'button');
        row.setAttribute('tabindex', '0');
        row.setAttribute('aria-expanded', 'true');
        row.title = S.ui === 'ar' ? 'اضغط للطي أو التوسيع' : 'Tap to collapse or expand this prayer';
        row.onclick = () => toggleSection(row);
        row.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggleSection(row); } };
      }
      if (song) {
        row.style.gridTemplateColumns='minmax(0,1fr)';
        if (r.kind==='heading') { row.append(cellFor(r,'en')); }
        else { row.append(songStanza(r,cols,stack)); }
        frag.append(row); continue;
      }
      // a language with no text in this row gives its space to the others
      // lay out only the formats this slide actually has: three or fewer get a column each (English-letter
      // lines in the middle, Arabic script on the right); more than three stack under each other
      const groups = LANGUAGE_SLOTS.map(sl => S.languageSlots[sl.key].filter(c => hasCol(r, c))).filter(v => v.length);
      const flat = groups.flat(), SIDE = { en: 0, cop: 1, cop_lat: 1, ar_lat: 2, cop_ar: 3, en_ar: 3, ar: 4 };
      const own = S.extra === 'cols' ? flat
        : S.extra === 'auto' && flat.length <= 3 ? flat.map((c, i) => [c, i]).sort((x, y) => (SIDE[x[0]] ?? 2) - (SIDE[y[0]] ?? 2) || x[1] - y[1]).map(x => x[0])
        : groups.map(v => v.join('+'));
      if (own.length) {
        // ... but Coptic always keeps its own column, so the three languages never change places
        const fixed = own.length < cols.length && own.some(c => mainOf(c) === 'cop') && !stack;
        if (own.length < cols.length && !fixed) { row.style.gridTemplateColumns = gridTemplate(own); row.classList.add('partial'); }
        own.forEach(c => {
          const d = cellFor(r, c);
          if (fixed) { const k = cols.indexOf(c); let e = k + 1; while (mainOf(c) === 'cop' && e < cols.length && !own.includes(cols[e])) e++; d.style.gridColumn = `${k + 1} / ${e + 1}`; }
          row.append(d);
        });
        alignHymnLines(row, r, own, stack);
      } else if (!r.img) continue;
      if (r.bibleRef) row.append(BibleStudy.verseTools(r,row,studyOptions(current.fathers)));
      frag.append(row);
    }
    list.append(frag);
    const container = el('div', { class: 'language-reader' + (song ? ' song-document'+(cols.length===1?' song-single':'')+(stack?' song-stack':'') : (stack ? ' stack' : cols.length > 1 ? ' side' : '')), dir: 'ltr', lang: 'en', style: song ? '' : stack ? '' : `--fs:${colFont(cols.length)}px` }, hdr, list);
    const order = nodeDocs(current.node);
    const k = order.indexOf(current.id);
    const prev = order[k - 1], next = order[k + 1];
    const pager = el('div', { class: 'pager' },
      prev ? el('a', { href: '#/doc/' + prev }, el('small', {}, '‹ ' + t('prev')), tt(LIB.docs[prev].title)) : el('span'),
      next ? el('a', { class: 'nx', href: '#/doc/' + next }, el('small', {}, t('next') + ' ›'), tt(LIB.docs[next].title)) : el('span'));
    const notes = [];
    for (const c of song ? [] : cols.flatMap(parts)) if (!rows.some(r=>r.kind!=='role'&&hasCol(r,c))) notes.push(t('col_'+c)+': text unavailable in this document.');
    if (!song && cols.flatMap(parts).some(c => ['cop_lat', 'cop_ar', 'ar_lat', 'en_ar'].includes(c))) notes.push(t('phonApprox'));
    if (cols.flatMap(parts).includes('cop') && rows.some(r => r.cop_img && r.cop_img.length)) notes.push(S.copScan ? t('copticImg') : t('copOcrNote'));
    if (rows.some(r => r.cls === 'verse' && r.en)) {
      const sources = new Set(rows.filter(r=>r.cls==='verse' && r.en).map(r=>r.source).filter(Boolean));
      if (sources.has('NKJV')) notes.push('English readings: NKJV. ' + NKJV_CREDIT);
      if (sources.has('WEB')) notes.push('World English Bible (fallback for unavailable English text).');
      notes.push('Arabic readings: Smith and Van Dyck.');
    }
    const addedTranslations = rows.some(r => r.melodyTranslated || (r.songTranslated||[]).length);
    if (addedTranslations) notes.unshift(S.ui==='ar' ? 'الترجمات المضافة تنقل المعنى وتشمل ترجمة آلية قد تحتاج إلى مراجعة؛ ليست نصوصاً معتمدة للترنيم.' : 'Added meaning translations include machine-translated text and may need review; they are not official singable versions.');
    const db = dayBar(current.today);
    const studySources = [];
    if(current.fathers) {
      const seen=new Set();
      for(const r of current.rows)if(r.bibleRef) {
        const {book,chapter}=r.bibleRef,k=book+':'+chapter;if(seen.has(k))continue;seen.add(k);
        const panel=Patristics.chapterPanel(current.fathers,book,chapter,{lang:S.ui});if(panel)studySources.push(panel);
      }
    }
    const studyBar = /^bible:/.test(current.id) ? BibleStudy.chapterToolbar(rows,studyOptions(current.fathers)) : null;
    view.replaceChildren(head, ...(db ? [db] : []), ...(studyBar?[studyBar]:[]), ...studySources, container, notes.length ? el('p', { class: 'note' }, notes.join(' ')) : '', pager);
    if (/^(?:catalog-)?song-\d+$/.test(current.id)) {
      try {
        const saved=JSON.parse(localStorage.getItem('praise-private-slides') || '{}');
        const key=Object.keys(saved).find(k=>norm(k)===norm(title.en));
        if(key && typeof saved[key]==='string' && saved[key].trim()) view.append(el('details',{class:'pad'},el('summary',{},'Personal notes'),el('p',{style:'white-space:pre-wrap'},saved[key])));
      } catch(e) {}
    }
    decorateNotes(current.id, list, vis, head);
    for (const h of list.querySelectorAll('.row.heading')) {
      const r = rows.find(x => String(x._i) === h.dataset.i);
      if (r && /^(?:\\*\\*\\s*)?(?:if a pope, metropolitan or bishop is present|introduction in the presence of the pope, metropolitan or bishop|\\[optional\\])/i.test((r.en || '').trim())) toggleSection(h);
    }
    window.scrollTo(0, 0);
  }
  function toggleSection(hrow) {
    const closed = hrow.classList.toggle('closed');
    hrow.setAttribute('aria-expanded', String(!closed));
    let n = hrow.nextElementSibling;
    while (n && !n.classList.contains('heading')) { n.classList.toggle('collapsed', closed); n = n.nextElementSibling; }
  }
  function buildToc() {
    $('#tocTitle').textContent = tt(current.title);
    const list = $('#tocList'); list.replaceChildren();
    const heads = current.rows.filter(r => r.kind === 'heading');
    heads.forEach((h, n) => list.append(el('a', { class: 'tocn', href: '#', onclick: e => { e.preventDefault(); closeAll(); const r = view.querySelector(`.row[data-i="${h._i}"]`); if (r) { r.scrollIntoView({ block: 'start' }); window.scrollBy(0, -90); r.classList.add('flash'); } } },
      el('span', { class: 'no' }, String(n + 1)), el('span', { class: 'tx' }, el('span', {}, auEnglish(h.en) || h.ar || ''), h.en && h.ar ? el('span', { class: 'sub', dir: 'rtl' }, h.ar) : h.cop && h.en ? el('span', { class: 'sub cop' }, h.cop) : null))));
    if (current.node) {
      list.append(el('div', { class: 'sh', style: 'margin-top:10px' }, tt(current.node.title)));
      for (const d of nodeDocs(current.node)) list.append(el('a', { href: '#/doc/' + d, class: d === current.id ? 'cur' : '', onclick: closeAll }, tt(LIB.docs[d].title)));
    }
  }

  // ------------------------------------------------------------------ bookmarks
  const getBM = () => { try { return JSON.parse(localStorage.getItem('lr.bookmarks') || '[]'); } catch (e) { return []; } };
  const setBM = b => { try { localStorage.setItem('lr.bookmarks', JSON.stringify(b)); } catch (e) { /* ignore */ } };
  function updateBookmarkIcon() { $('#btnBookmark').classList.toggle('on', getBM().some(b => b.id === current.id)); }
  function toggleBookmark() {
    let b = getBM();
    if (b.some(x => x.id === current.id)) b = b.filter(x => x.id !== current.id); else b.push({ id: current.id });
    setBM(b); updateBookmarkIcon();
  }
  function openBookmarks() {
    const card = $('#modalCard');
    const draw = () => {
      const b = getBM();
      card.replaceChildren(
        el('div', { class: 'mhead' }, el('span', {}, t('bookmarks')), el('button', { class: 'ib', onclick: closeAll, html: '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>' })),
        el('p', { class: 'mhint' }, t('bookmarksHint')),
        ...(b.length ? b.map((x, i) => el('div', { class: 'bm' },
          el('a', { href: '#/doc/' + x.id, onclick: closeAll }, LIB.docs[x.id] ? tt(LIB.docs[x.id].title) : x.id),
          el('button', { disabled: i === 0, onclick: () => { [b[i - 1], b[i]] = [b[i], b[i - 1]]; setBM(b); draw(); } }, '↑'),
          el('button', { disabled: i === b.length - 1, onclick: () => { [b[i + 1], b[i]] = [b[i], b[i + 1]]; setBM(b); draw(); } }, '↓'),
          el('button', { 'aria-label': t('removeBookmark'), onclick: () => { b.splice(i, 1); setBM(b); draw(); } }, '🗑'))) : [el('p', { class: 'empty' }, t('noBookmarks'))]));
    };
    draw();
    $('#modal').classList.add('on'); $('#scrim').classList.add('on');
  }

  // ------------------------------------------------------------------ date / occasion
  function viewDate() {
    setBar(t('selectDate'), { back: true, keep: true });
    const j = nowJDN();
    const pick = el('input', { type: 'date', value: (() => { const g = CopticCal.jdnToGreg(j); return `${g.y}-${String(g.m).padStart(2, '0')}-${String(g.d).padStart(2, '0')}`; })(),
      onchange: e => { const [y, m, d] = e.target.value.split('-').map(Number); if (y) { S.fixedJdn = CopticCal.gregToJDN(y, m, d); save(); go('#/'); } } });
    const live = el('a', { class: 'li', href: '#/', onclick: () => { S.fixedJdn = null; save(); } }, el('span', { class: 't' }, (S.fixedJdn ? '' : '✓ ') + t('live')), el('span', { class: 'a' }, gregText(liveJDN())));
    const occ = CopticCal.occasions(j).map(o => el('a', { class: 'li', href: '#/', onclick: () => { S.fixedJdn = o.jdn; save(); } },
      el('span', { class: 't' }, (S.fixedJdn === o.jdn ? '✓ ' : '') + (S.ui === 'ar' ? o.ar : o.en)), el('span', { class: 'a', style: 'direction:ltr;font-family:var(--ui);font-size:13px' }, gregText(o.jdn) + ' · ' + copText(o.jdn))));
    view.replaceChildren(el('h2', { class: 'ctitle' }, t('selectDate')), el('div', { class: 'list' }, live, el('div', { class: 'li' }, el('span', { class: 't' }, t('selectDate')), pick)),
      el('h2', { class: 'ctitle' }, t('selectOccasion')), el('div', { class: 'list' }, occ));
  }

  // readings for the selected day
  const SEASON_KEYWORDS = { kiahk: ['KIAHK'], 'nativity-fast': ['KIAHK'], nativity: ['NATIVITY'], 'nativity-paramoun': ['NATIVITY'], theophany: ['EPIPHANY'], 'theophany-paramoun': ['EPIPHANY'],
    lent: ['LENT'], jonah: ['JONAH'], palm: ['PALM'], holy: [], easter: ['RESURRECTION'], pentecost50: ['RESURRECTION'], ascension: ['ASCENSION'], pentecost: ['PENTECOST'],
    cross: ['CROSS'], nayrouz: ['NEW YEAR'], 'apostles-fast': ['APOSTLES'], apostles: ['APOSTLES'], 'mary-fast': ['SAINT MARY'], transfiguration: ['TRANSFIGURATION'], cana: ['CANA'],
    circumcision: ['CIRCUMCISION'], presentation: ['TEMPLE'] };
  // the printed book's chants for the season of day j
  function chantsToday(lib, j) {
    const keys = Rite.day(j).keys, map = { natparamoun: ['kiahk', 'nativity'], jonah: ['jonah', 'lent'], lentss: ['lent'], lentwk: ['lent'], maryfast: ['mary'] };
    return [...new Set(keys.flatMap(k => map[k] || [k]))].map(k => 'book-chants-' + k).filter(id => lib.docs[id]);
  }
  async function viewOccasion() {
    const lib = await library();
    setBar(t('occReadings'), { back: true, keep: true });
    const j = nowJDN();
    const se = CopticCal.seasonInfo(j), holy = CopticCal.season(j).holy;
    const out = [el('h2', { class: 'ctitle' }, (S.ui === 'ar' ? se.ar : se.en)), el('p', { class: 'note', style: 'text-align:start;padding:0 16px' }, copText(j) + ' · ' + gregText(j))];
    const items = [];
    if (holy) {
      const n = Object.values(lib.nodes).find(x => x.holy === holy && x.id.startsWith(holy === 'easter' ? 'resurrection' : 'pascha-'));
      const docsOf = nd => nd.items.flatMap(x => x.doc ? [x.doc] : x.node ? docsOf(lib.nodes[x.node]) : []);
      if (n) for (const d of docsOf(n)) items.push(el('a', { class: 'li', href: '#/doc/' + d }, el('span', { class: 't' }, tt(lib.docs[d].title))));
    }
    if (holy && holy !== 'easter') {
      out.push(el('p', { class: 'note', style: 'padding:12px 16px' }, 'Holy Pascha uses its own day-and-hour services, not the ordinary Katamaros weekday readings. Covenant Thursday and Bright Saturday retain their appointed special services.'));
      if (items.length) out.push(el('h2', { class: 'ctitle' }, 'Holy Pascha services'), el('div', { class: 'list' }, items));
      out.push(el('div', { class: 'pad' }, el('a', { class: 'btn', href: '#/n/pascha' }, 'Browse Holy Pascha'), ' ', el('a', { class: 'btn', href: '#/date' }, t('selectDate'))));
      view.replaceChildren(...out); return;
    }
    if (items.length) out.push(el('div', { class: 'list' }, items));
    // the day's Katameros readings and Synaxarium, linking to Readings > Vespers / Matins / Liturgy
    const R = await readingsFor(j);
    if (!R.pascha) {
      const fmt = r => r ? r.book + ' ' + r.ref : '—';
      const line = (label, doc, r) => el('a', { class: 'li', href: '#/doc/' + doc }, el('span', { class: 't' }, label), el('span', { class: 'a', style: 'direction:ltr;font-family:var(--ui);font-size:14px' }, fmt(r)));
      out.push(el('h2', { class: 'ctitle' }, (R.occasion || R.day?.occasion || t('occReadings'))));
      if (R.missing) out.push(el('p', { class: 'note', style: 'padding:0 16px' }, (R.missing === 'lent' ? 'Great Lent weekday readings need the Katameros of Great Lent.' : 'Holy Fifty Days weekday readings need the Katameros of the Holy Fifty Days.') + ' It is not in the library yet.'));
      else {
        const v = R.vespers || {}, m = R.matins || {}, l = R.liturgy || {};
        out.push(el('div', { class: 'list' },
          line('Vespers Psalm', 'rd-v-pg', v.psalm), line('Vespers Gospel', 'rd-v-pg', v.gospel),
          line('Matins Psalm', 'rd-m-pg', m.psalm), line('Matins Gospel', 'rd-m-pg', m.gospel),
          line('Pauline Epistle', 'rd-l-pauline', l.pauline), line('Catholic Epistle', 'rd-l-catholic', l.catholic),
          line('Praxis', 'rd-l-acts', l.acts), line('Liturgy Psalm', 'rd-l-pg', l.psalm), line('Liturgy Gospel', 'rd-l-pg', l.gospel)));
      }
      const c = CopticCal.jdnToCoptic(j);
      const syn = (await getJSON('data/synaxarium-2026.json')).days[c.m + '-' + c.d];
      if (syn) out.push(el('h2', { class: 'ctitle' }, 'Synaxarion'), el('div', { class: 'list' }, syn.titles.map(x => el('a', { class: 'li', href: '#/doc/rd-l-synax' }, el('span', { class: 't' }, x)))));
      if (R.src) out.push(el('p', { class: 'note', style: 'padding:0 16px' }, R.src));
    }
    // seasonal texts from the doxologies / responses / hymns
    const kws = SEASON_KEYWORDS[se.key] || [];
    const seasonal = [];
    for (const did of ['dc-seasonal-doxologies', 'dc-seasonal-responses', 'dc-holy-communion-seasonal-hymns']) {
      const m = lib.docs[did];
      for (const [i, h] of m.heads) if (kws.some(k => h.toUpperCase().includes(k))) seasonal.push(el('a', { class: 'li', href: `#/doc/${did}?r=${i}` }, el('span', { class: 't' }, h), el('span', { class: 'a', style: 'direction:ltr' }, tt(m.title))));
    }
    for (const id of chantsToday(lib, j).reverse()) seasonal.unshift(el('a', { class: 'li', href: '#/doc/' + id }, el('span', { class: 't' }, tt(lib.docs[id].title)), el('span', { class: 'a', style: 'direction:ltr' }, tt(lib.nodes['book-chants'].title))));
    if (isKiahk() && lib.docs['mp-kiahk']) seasonal.unshift(el('a', { class: 'li', href: '#/doc/mp-1' }, el('span', { class: 't' }, S.ui === 'ar' ? 'التسبحة الكيهكية' : 'Kiahk Midnight Praises'), el('span', { class: 'a' }, tt(lib.docs['mp-1'].title))));
    if (seasonal.length) out.push(el('h2', { class: 'ctitle' }, t('seasonalTexts')), el('div', { class: 'list' }, seasonal));
    out.push(el('div', { class: 'pad' }, el('a', { class: 'btn', href: '#/scripture-index' }, t('scriptureIndex')), ' ', el('a', { class: 'btn', href: '#/date' }, t('selectDate'))));
    view.replaceChildren(...out);
  }

  async function viewScripture() {
    setBar(t('scriptureIndex'), { back: true, keep: true });
    const data = await getJSON('data/scripture.json');
    const lib = await library();
    const inp = el('input', { type: 'search', placeholder: t('filter') });
    const box = el('div', { class: 'list' });
    const draw = () => {
      const q = inp.value.trim().toLowerCase();
      box.replaceChildren();
      let lastBook = null;
      for (const e of data) {
        if (q && !e.ref.toLowerCase().includes(q) && !tt(e.title).toLowerCase().includes(q)) continue;
        if (e.book !== lastBook) { box.append(el('div', { class: 'sh' }, e.book)); lastBook = e.book; }
        box.append(el('a', { class: 'li', href: `#/doc/${e.doc}?r=${e.row}` }, el('span', { class: 't' }, e.ref), el('span', { class: 'a', style: 'direction:ltr;font-family:var(--ui);font-size:13px' }, tt(e.title))));
      }
    };
    inp.oninput = draw; draw();
    view.replaceChildren(el('div', { class: 'sbox' }, inp), box);
  }

  async function viewIndex() {
    const lib = await library();
    setBar(t('indexTitle'), { back: true, keep: true });
    const inp = el('input', { type: 'search', placeholder: t('filter') });
    const entries = [];
    for (const [id, m] of Object.entries(lib.docs)) {
      if (m.parent) { entries.push({ k: tt(m.title), href: '#/doc/' + id, sub: lib.docs[m.parent] ? tt(lib.docs[m.parent].title) : '' }); continue; }
      entries.push({ k: tt(m.title), href: '#/doc/' + id, sub: '' });
      for (const [i, h0] of m.heads || []) {
        const h = h0.replace(/^[^A-Za-z\u0600-\u06ff\u2c80-\u2cff]+/, '').replace(/[\s\-:]+$/, '').trim();
        if ((h.match(/[A-Za-z\u0600-\u06ff]/g) || []).length < 4) continue;
        if ((h.match(/[A-Za-z\u0600-\u06ff\s,'’()&.]/g) || []).length / h.length < 0.85) continue;
        const k = h === h.toUpperCase() ? h.charAt(0) + h.slice(1).toLowerCase().replace(/\b(god|lord|christ|jesus|mary|holy|spirit|saint|st|our|virgin|archangel|michael|john|mark|george|pope|bishop|cross|nativity|kiahk|lent|resurrection|pentecost|epiphany)\b/g, w => w.charAt(0).toUpperCase() + w.slice(1)) : h;
        entries.push({ k, href: `#/doc/${id}?r=${i}`, sub: tt(m.title) });
      }
    }
    entries.sort((a, b) => a.k.localeCompare(b.k));
    const box = el('div', { class: 'list' });
    const draw = () => {
      const q = inp.value.trim().toLowerCase();
      box.replaceChildren();
      let letter = null, n = 0;
      for (const e of entries) {
        if (q && !e.k.toLowerCase().includes(q) && !e.sub.toLowerCase().includes(q)) continue;
        const L = (e.k.match(/[A-Za-z؀-ۿ]/) || ['#'])[0].toUpperCase();
        if (L !== letter) { box.append(el('div', { class: 'sh' }, L)); letter = L; }
        box.append(el('a', { class: 'li', href: e.href }, el('span', { class: 't' }, e.k), el('span', { class: 'a', style: 'direction:ltr;font-family:var(--ui);font-size:13px' }, e.sub)));
        if (++n > 1500) break;
      }
    };
    inp.oninput = draw; draw();
    view.replaceChildren(el('div', { class: 'sbox' }, inp), box);
  }

  // ------------------------------------------------------------------ search
  let searchIdx = null;
  async function buildIndex() {
    if (searchIdx) return searchIdx;
    const lib = await library();
    const files = [...new Set(Object.values(lib.docs).filter(m => m.file).map(m => m.file))];
    const idx = [];
    for (const f of files) {
      const d = await getJSON('data/' + f);
      for (const s of d.sections) if (lib.docs[s.id]) s.rows.forEach((r, i) => { if (r.en || r.ar || r.cop) idx.push({ s: s.id, st: s.title, i, en: displayEnglish(r), source:r.source, ar: r.ar || '', cop: r.cop || '' }); });
    }
    return (searchIdx = idx);
  }
  const normAr = s => s.replace(/[ً-ْـ]/g, '').replace(/[أإآ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه');
  const normCop = s => s.normalize('NFD').replace(/[̀̅]/g, '').toLowerCase();
  async function viewSearch(q) {
    setBar(t('search'), { back: true, keep: true });
    const input = el('input', { type: 'search', placeholder: t('searchPh'), value: q || '' });
    const out = el('div');
    const form = el('form', { class: 'sbox', onsubmit: e => { e.preventDefault(); go('#/search/' + encodeURIComponent(input.value.trim())); } }, input, el('button', { class: 'btn' }, t('search')));
    view.replaceChildren(form, out);
    if (!q) { input.focus(); return; }
    out.append(el('div', { class: 'empty' }, t('loading')));
    const fatherIndex=await loadFathers().catch(()=>null);
    if(!view.contains(out))return;
    const studyResults=BibleStudy.searchPanel(q,studyOptions(fatherIndex));
    form.after(studyResults);
    const idx = await buildIndex();
    if(!view.contains(out))return;
    const isAr = /[؀-ۿ]/.test(q), isCop = /[Ⲁ-⳿Ϣ-ϯ]/.test(q);
    const nq = isAr ? normAr(q) : isCop ? normCop(q) : auEnglish(q).toLowerCase();
    const hits = [];
    for (const e of idx) {
      const hay = isAr ? normAr(e.ar) : isCop ? normCop(e.cop) : e.en.toLowerCase();
      const needle = !isAr && !isCop && /^(NKJV|WEB)$/i.test(e.source || '') ? q.toLowerCase() : nq;
      const k = hay.indexOf(needle);
      if (k >= 0) { hits.push([e, k, needle.length]); if (hits.length >= 300) break; }
    }
    out.replaceChildren();
    if (!hits.length) { out.append(el('div', { class: 'empty' }, S.ui==='ar'?'لا توجد نتائج في كتاب الخدمات.':'No matching liturgical texts.')); return; }
    out.append(el('p', { class: 'note', style: 'text-align:start' }, `${S.ui==='ar'?'نصوص الخدمات':'Liturgical texts'} · ${t('resultsFor')} “${q}”: ${hits.length}${hits.length >= 300 ? '+' : ''}`));
    for (const [e, k, len] of hits) {
      const src = isAr ? e.ar : isCop ? e.cop : e.en;
      const a = Math.max(0, k - 70), z = Math.min(src.length, k + len + 110);
      let snip = esc(src.slice(a, z));
      if (!isAr && !isCop) snip = esc(src.slice(a, k)) + '<mark>' + esc(src.slice(k, k + len)) + '</mark>' + esc(src.slice(k + len, z));
      out.append(el('a', { class: 'hit', href: `#/doc/${e.s}?r=${e.i}` }, el('small', {}, tt(e.st)), el('div', { class: 'x' + (isAr ? ' rtl' : '') + (isCop ? ' copt' : ''), html: (a > 0 ? '… ' : '') + snip + (z < src.length ? ' …' : '') })));
    }
  }

  // ------------------------------------------------------------------ settings (Coptic Reader-style list)
  function renderSettings() {
    $('#setTitle').textContent = t('settings');
    const body = $('#setBody'); body.replaceChildren();
    const refresh = () => { save(); applyTheme(); renderSettings(); rerender(); };
    const seg = (opts, val, set) => el('div', { class: 'seg' }, opts.map(([v, label]) => el('button', { class: v === val ? 'on' : '', onclick: () => { set(v); refresh(); } }, label)));
    const row = (label, hint, ...ctrl) => el('div', { class: 'sr' }, el('div', { class: 'lb' }, label), hint ? el('div', { class: 'hn' }, hint) : null, ...ctrl);
    const chk = (label, val, set) => el('label', { class: 'chk' }, el('input', { type: 'checkbox', checked: !!val, onchange: e => { set(e.target.checked); save(); applyTheme(); rerender(); } }), label);
    body.append(el('div', { class: 'sh' }, t('appLang')), row(t('appLang'), null, seg(UI_LANGS, S.ui, v => S.ui = v)));
    body.append(el('div', { class: 'sh' }, S.ui === 'ar' ? 'ألحان اليوم' : 'Hymns for the day'),
      row(S.ui === 'ar' ? 'اختيار الألحان حسب اليوم' : 'Choose hymns by the date', S.ui === 'ar' ? 'يختار التطبيق ما يقال في التاريخ والمناسبة، مثل لحن المجمرة ومردات الموسم.' : 'Shows only what is said on the selected date: the right Hymn of the Censer, the season’s responses, the litany of the waters, seeds or air.',
        ...[['smart', S.ui === 'ar' ? 'اختر ألحان اليوم' : 'Choose for me'], ['saintVerses', S.ui === 'ar' ? 'أظهر أرباع القديسين في مرد الإنجيل' : 'Add saints’ verses to the Gospel response'], ['saintAsp', S.ui === 'ar' ? 'أظهر قديس اليوم في الأسبسمس الآدام والواطس' : 'Show today’s saint in the Aspasmos Adam and Watos'], ['prelate', S.ui === 'ar' ? 'بحضور الأب الأسقف أو المطران أو البابا' : 'A bishop, metropolitan or the Pope is present'], ['silent', S.ui === 'ar' ? 'أظهر صلوات الكاهن السرية' : 'Show the prayers the priest says silently']]
          .map(([k, label]) => el('label', { class: 'chk' }, el('input', { type: 'checkbox', checked: !!S[k], onchange: e => { S[k] = e.target.checked; save(); if (current.id && location.hash.startsWith('#/doc/')) viewDoc(current.id); } }), label))));
    body.append(el('div', { class: 'sh' }, t('presentMode')), row(t('presentMode'), t('pmHint'), seg([['scroll', t('pm_scroll')], ['slides', t('pm_slides')]], S.mode, v => S.mode = v)),
      row(S.ui === 'ar' ? 'وضع التلفزيون' : 'TV mode', S.ui === 'ar' ? 'لعرض شاشة الآيباد على تلفزيون عريض: تبقى الشرائح في شريط عريض 16:9 وسط الشاشة. ثم اختر Zoom من إعدادات أبعاد الصورة في التلفزيون لتختفي الأشرطة السوداء الجانبية.' : 'For an iPad shown on a widescreen TV. Slides stay in a 16:9 strip across the middle of the iPad. Then set the TV’s Aspect Ratio to Zoom, and the black side bars go.',
        chk(S.ui === 'ar' ? 'شرائح عريضة للتلفزيون (16:9)' : 'Widescreen slides for the TV (16:9)', S.tv, v => S.tv = v)));
    body.append(el('div', { class: 'sh' }, t('scrollOpts')),
      row(t('docTheme'), null, seg([['book', t('th_book')], ['night', t('th_night')], ['light', t('th_light')], ['sepia', t('th_sepia')]], S.theme, v => S.theme = v)),
      row(t('textSize') + ' [' + S.fs + ']', null, el('input', { type: 'range', min: 12, max: 44, value: S.fs, oninput: e => { S.fs = +e.target.value; applyTheme(); save(); e.target.parentNode.firstChild.textContent = t('textSize') + ' [' + S.fs + ']'; } })),
      row(t('showComments'), t('commentsHint'), chk(t('showComments'), S.comments, v => S.comments = v)));
    const ar = S.ui === 'ar';
    const langs = row(t('showLangs'), ar ? 'اختر ما تشاء في كل عمود. الأول هو السطر الرئيسي، والباقي يظهر تحته بخط أصغر. اضغط مرة أخرى للإزالة.' : 'Pick as many as you like in each column. The first you pick is the main line; the others show under it in smaller text, numbered in order. Tap again to remove.');
    const PRESETS = [
      [ar ? 'الأساسي' : 'Standard', { english: ['en'], coptic: ['cop'], arabic: ['ar'] }],
      [ar ? 'قبطي + نطق إنجليزي' : 'Coptic + Coptic-English', { english: ['en'], coptic: ['cop', 'cop_lat'], arabic: ['ar'] }],
      [ar ? 'قبطي + نطق عربي' : 'Coptic + Coptic-Arabic', { english: ['en'], coptic: ['cop', 'cop_ar'], arabic: ['ar'] }],
      [ar ? 'الكل' : 'Everything', { english: ['en'], coptic: ['cop', 'cop_lat', 'cop_ar'], arabic: ['ar', 'ar_lat'] }],
      [ar ? 'للشعب (بدون حروف قبطية)' : 'Congregation (no Coptic letters)', { english: ['en'], coptic: ['cop_lat', 'cop_ar'], arabic: ['ar'] }]];
    langs.append(el('div', { class: 'presets' }, PRESETS.map(([label, v]) => el('button', { class: 'chip' + (JSON.stringify(v) === JSON.stringify(S.languageSlots) ? ' on' : ''),
      onclick: () => { S.languageSlots = JSON.parse(JSON.stringify(v)); refresh(); } }, label))));
    for (const slot of LANGUAGE_SLOTS) {
      const cur = S.languageSlots[slot.key];
      langs.append(el('div', { class: 'language-slot' },
        el('div', { class: 'lb' }, (ar ? slot.ar : slot.label).replace(/ — .*/, '')),
        el('div', { class: 'chips' }, slot.options.filter(c => c !== 'off').map(c => {
          const k = cur.indexOf(c);
          return el('button', { class: 'chip' + (k >= 0 ? ' on' : ''), onclick: () => {
            const v = S.languageSlots[slot.key];
            S.languageSlots[slot.key] = k >= 0 ? v.filter(x => x !== c) : [...v, c];
            if (LANGUAGE_SLOTS.every(x => !S.languageSlots[x.key].length)) S.languageSlots.english = ['en'];
            refresh();
          } }, k >= 0 ? el('b', {}, String(k + 1)) : null, t('col_' + c));
        }))));
    }
    langs.append(el('div', { class: 'language-slot' }, el('div', { class: 'lb' }, ar ? 'الأسطر الإضافية' : 'Extra lines'),
      seg([['auto', ar ? 'تلقائي' : 'Automatic'], ['under', ar ? 'تحت السطر الرئيسي' : 'Under the main line'], ['cols', ar ? 'كل واحد في عمود' : 'Each in its own column']], S.extra, v => S.extra = v)));
    body.append(langs);
    const commemorations = ['Holy Cross','Archangel Michael','Archangel Gabriel','Archangel Raphael','St. Joseph the Carpenter','St. John the Baptist','St. Peter and St. Paul','St. John the Evangelist','St. Stephen','St. Mark the Apostle','St. George','St. Mena','St. Demiana','St. Marina','St. Anthony the Great','St. Paul the Hermit','St. Macarius the Great','St. Moses the Strong','St. Bishoy','St. Shenute','St. Athanasius','St. Cyril of Alexandria','St. Mary of Egypt','St. Simon the Tanner','Pope Kyrillos VI','St. Habib Girgis','All Saints'];
    if (!Array.isArray(S.commemorations)) S.commemorations = [];
    const commList = el('div', {style:'max-height:280px;overflow:auto'});
    const filter = el('input',{type:'search',placeholder:'Search saints',style:'width:100%;padding:8px'});
    const showComms = () => { commList.replaceChildren(...commemorations.filter(n=>n.toLowerCase().includes(filter.value.toLowerCase())).map(n=>chk(n,S.commemorations.includes(n),v=>{S.commemorations=S.commemorations.filter(x=>x!==n);if(v)S.commemorations.push(n);}))); };
    filter.addEventListener('input',showComms);showComms();
    body.append(el('div',{class:'sh'},'Annual commemorations'),row('Church intercessors','Save your preferred commemorations on this device. Available prayers appear in Saint and angel doxologies; they are not automatically inserted into services.',filter,commList));

    body.append(row(t('showRoles'), t('rolesHint'), ROLES.map(r => chk(t('role_' + r), S.roles[r], v => S.roles[r] = v))));
    body.append(row(t('layout'), null, seg([['auto', t('lay_auto')], ['side', t('lay_side')], ['stack', t('lay_stack')]], S.layout, v => S.layout = v)));
    body.append(el('div', { class: 'sh' }, t('phonetics')),
      row(t('phonetics'), t('phonApprox'), chk(t('useBookPhon'), S.bookPhon, v => S.bookPhon = v), chk(t('copScan'), S.copScan, v => S.copScan = v)));
    const arD = S.ui === 'ar', cur = dayStartMin();
    const niceT = n => new Date(2000, 0, 1, Math.floor(n / 60), n % 60).toLocaleTimeString(locale(), { hour: 'numeric', minute: '2-digit' });
    const setStart = v => { S.dayStart = v; save(); rerender(); renderSettings(); openDrawer('settings'); };
    const tin = el('input', { type: 'time', value: hhmm(cur), step: 60, style: 'font-size:16px;padding:4px 6px', onchange: e => { if (e.target.value) setStart(e.target.value === '00:00' ? 0 : e.target.value); } });
    const presets = [[0, t('midnight')], ['16:00', '4:00 PM'], ['17:00', '5:00 PM'], ['18:00', '6:00 PM'], ['19:00', '7:00 PM']];
    const dayCtl = el('div', { style: 'display:flex;flex-wrap:wrap;gap:6px;align-items:center' }, tin,
      ...presets.map(([v, l]) => el('button', { class: 'btn', style: (v === 0 ? cur === 0 : hhmm(cur) === v) ? 'outline:3px solid #d4a017;outline-offset:1px' : null, 'aria-pressed': String(v === 0 ? cur === 0 : hhmm(cur) === v), onclick: () => setStart(v) }, l)),
      el('span', { style: 'font-size:13px;opacity:.8;width:100%' }, cur ? (arD ? 'من الساعة ' + niceT(cur) + ' يعرض التطبيق اليوم التالي' : 'From ' + niceT(cur) + ' the app shows the next day') : (arD ? 'يتغير اليوم عند منتصف الليل' : 'The day changes at midnight')));
    body.append(el('div', { class: 'sh' }, t('general')),
      row(t('dayStart'), t('dayStartHint'), dayCtl),
      row(t('scripture'), null, el('span', { class: 'badge' }, 'NKJV')),
      el('div', { class: 'sr' }, el('button', { class: 'btn', onclick: () => { S = JSON.parse(JSON.stringify(DEFAULTS)); refresh(); } }, t('reset'))));
    saintSettings(body, row);
    directorSettings(body, row);
    // the day the services are worked out for comes first
    body.prepend(row(t('selectDate'), (S.fixedJdn ? gregText(S.fixedJdn) : t('live')), el('a', { class: 'btn', href: '#/date', onclick: closeAll }, t('selectOccasion')),
      S.fixedJdn ? el('button', { class: 'btn', onclick: () => { S.fixedJdn = null; refresh(); } }, S.ui === 'ar' ? 'العودة إلى اليوم' : 'Back to today') : null));
  }
  function rerender() { if (current.id && location.hash.startsWith('#/doc/')) renderDoc(); else route(); }

  // ------------------------------------------------------------------ drawers
  function openDrawer(id) { closeAll(); $('#' + id).classList.add('open'); $('#' + id).setAttribute('aria-hidden', 'false'); $('#scrim').classList.add('on'); }
  function closeAll() {
    for (const d of document.querySelectorAll('.drawer')) { d.classList.remove('open'); d.setAttribute('aria-hidden', 'true'); }
    $('#modal').classList.remove('on'); $('#scrim').classList.remove('on');
    // back to the slides after changing a setting over them
    if (document.body.classList.contains('over-slides')) { document.body.classList.remove('over-slides'); document.body.append($('#scrim'), $('#toc'), $('#settings')); if ($('#present').classList.contains('on') && typeof presentShow === 'function') presentShow(); }
  }

  // The panel that comes down from the top: the day, its choices, and the buttons of the bar with their names.
  function renderTop() {
    const ar = S.ui === 'ar', doc = !$('#btnToc').hidden && current.id, j = nowJDN(), db = doc ? dayBar(current.today) : null;
    const icon = id => $('#' + id + ' svg').outerHTML, HOME = '<svg viewBox="0 0 24 24"><path d="M4 11l8-7 8 7M6 10v10h12V10"/></svg>';
    const CAL = '<svg viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="15" rx="1.5"/><path d="M4 10h16M8 3v4M16 3v4"/></svg>';
    const b = (svg, label, f) => el('button', { onclick: () => { closeAll(); f(); } }, el('span', { class: 'ic', html: svg }), el('span', {}, label));
    const saved = doc && getBM().some(x => x.id === current.id);
    const day = db && db.querySelector('.dayname') ? null : el('a', { href: '#/date', class: 'dayname' }, el('strong', {}, copText(j)), el('span', {}, gregText(j)));
    if (db) db.addEventListener('click', e => { if (e.target.closest('button')) closeAll(); });
    $('#topBody').replaceChildren(...[day ? el('div', { class: 'daybar' }, day) : null, db, el('div', { class: 'quick' + (doc ? '' : ' four') },
      b(HOME, ar ? 'الرئيسية' : 'Home', () => go('#/')),
      b(icon('btnSearch'), ar ? 'بحث' : 'Search', () => go('#/search/')),
      b(CAL, ar ? 'تغيير التاريخ' : 'Change date', () => go('#/date')),
      doc ? b(icon('btnPresent'), ar ? 'عرض الشرائح' : 'Slides', () => $('#btnPresent').click()) : null,
      doc ? b(icon('btnBookmark'), saved ? (ar ? 'إزالة الحفظ' : 'Remove bookmark') : (ar ? 'حفظ الصفحة' : 'Bookmark this'), toggleBookmark) : null,
      b(icon('btnBookmark'), t('bookmarks'), openBookmarks))].filter(Boolean));
    const d = $('#top'); d.scrollTop = 0; d.style.touchAction = d.scrollHeight - d.clientHeight > 2 ? 'pan-y' : 'none';   // only a panel too tall for the screen scrolls
  }
  // The menus follow the finger: contents from the left, settings from the right, the top panel down from the top.
  // Dragging an open menu back the way it came closes it.
  function swipeMenu() {
    const scrim = $('#scrim'), P = {
      toc: { axis: 'x', dir: 1, ok: () => !$('#btnToc').hidden }, settings: { axis: 'x', dir: -1, ok: () => true, draw: renderSettings }, top: { axis: 'y', dir: 1, ok: () => true, draw: renderTop } };
    let g = null;
    document.addEventListener('touchstart', e => {
      g = null;
      if (e.touches.length !== 1 || $('#present').classList.contains('on') || $('#modal').classList.contains('on') || e.target.closest('input, select, textarea, .season')) return;
      const p = e.touches[0], open = document.querySelector('.drawer.open'), W = window.innerWidth;
      let can;
      if (open) can = open.scrollHeight - open.scrollTop - open.clientHeight > 2 && open.id === 'top' ? [] : [open.id];   // a tall panel (phone on its side) scrolls first
      else {
        can = p.clientX < W * 0.45 ? ['toc'] : p.clientX > W * 0.55 ? ['settings'] : [];
        // down from the bar at any time, or from the upper part of a page that is already at its top
        if (e.target.closest('.bar') || (window.scrollY <= 0 && p.clientY < window.innerHeight * 0.3)) can.push('top');
      }
      g = { x: p.clientX, y: p.clientY, open: !!open, can, id: null };
    }, { passive: true });
    document.addEventListener('touchmove', e => {
      if (!g) return;
      const p = e.touches[0], dx = p.clientX - g.x, dy = p.clientY - g.y;
      if (!g.id) {
        if (e.touches.length > 1) { g = null; return; }
        const ax = Math.abs(dx), ay = Math.abs(dy);
        if (Math.max(ax, ay) < 12) return;
        const axis = ax > ay * 1.3 ? 'x' : ay > ax ? 'y' : null;
        if (!axis) return;
        const d = axis === 'x' ? dx : dy;
        g.id = g.can.find(k => P[k].axis === axis && P[k].ok() && (d * P[k].dir > 0) === !g.open);
        if (!g.id) { g = null; return; }                                                                      // just reading up and down the page
        const m = P[g.id]; if (!g.open && m.draw) m.draw();
        g.el = $('#' + g.id); g.size = axis === 'x' ? g.el.offsetWidth : g.el.offsetHeight; g.last = axis === 'x' ? p.clientX : p.clientY; g.t = e.timeStamp; g.v = 0;
        g.el.style.transition = 'none'; g.el.style.visibility = 'visible'; scrim.classList.add('on');
      }
      if (e.cancelable) e.preventDefault();
      const m = P[g.id], at = m.axis === 'x' ? p.clientX : p.clientY, d = (m.axis === 'x' ? dx : dy) * m.dir;
      g.v = (at - g.last) * m.dir / Math.max(1, e.timeStamp - g.t); g.last = at; g.t = e.timeStamp;
      g.out = Math.max(0, Math.min(g.size, g.open ? g.size + d : d * (m.axis === 'x' ? 1.6 : 1.3)));          // how much of the menu is showing
      g.el.style.transform = `translate${m.axis.toUpperCase()}(${(g.out - g.size) * m.dir}px)`;
    }, { passive: false });
    const end = e => {
      if (!g || !g.id) { g = null; return; }
      const { id, el: d } = g, way = g.open ? -1 : 1, done = (g.open ? g.size - g.out : g.out) / g.size;         // how far it was moved, open or shut
      const go2 = e.type !== 'touchcancel' && (g.v * way > 0.4 || (done > 0.2 && g.v * way > -0.1)), open = go2 ? !g.open : g.open;
      g = null; d.style.transition = ''; void d.offsetWidth; d.style.transform = d.style.visibility = '';
      if (open) openDrawer(id); else closeAll();
    };
    document.addEventListener('touchend', end); document.addEventListener('touchcancel', end);
  }

  // ------------------------------------------------------------------ slide show
  let pIdx = 0, pRows = [], slideHash = '';
  function presentOpen(startRow = 0, full = true) {
    const collapsed = new Set(Array.from(view.querySelectorAll('.row.collapsed, .row.heading.closed'), n => Number(n.dataset.i)));
    pRows = current.rows.filter(r => !collapsed.has(r._i) && roleVisible(r) && !(r.kind === 'rubric' && ((!S.comments && isNote(r)) || /scripture passage is displayed below its reference/i.test(r.en || ''))) && (r.img || r.kind === 'role' || r.kind === 'heading' || current.cols.some(c => isSongDoc(current.id) ? !!r[c] : hasCol(r, c))));
    // Role markers are already carried by prepareRows on each prayer.
    // Excluding standalone markers prevents duplicate slides and incorrect counts.
    pRows = pRows.filter(r => r.kind !== 'role' && r.kind !== 'link');
    // never give a slide to a stray word or two: join it onto the slide before
    if (!isSongDoc(current.id)) pRows = pRows.reduce((out, r) => {
      const p = out[out.length - 1], has = current.cols.filter(c => hasCol(r, c));
      const small = !r.kind && !r.img && has.length === 1 && colText(r, mainOf(has[0])).trim().split(/\s+/).length <= 3;
      const k = small && mainOf(has[0]);
      if (small && p && !p.kind && !p.img && ['en', 'cop', 'ar'].includes(k) && (p[k] || '').trim()) {
        const q = Object.assign({}, p, { [k]: p[k].trim() + ' ' + r[k].trim() });
        if (k === 'ar') delete q.ar_lat;
        out[out.length - 1] = q; return out;
      }
      out.push(r); return out;
    }, []);

    pIdx = Math.max(0, pRows.findIndex(r => r._i >= startRow));
    $('#present').classList.add('on');
    if (full) { const pe = $('#present'); if (pe.requestFullscreen) pe.requestFullscreen().catch(() => {}); }
    // nothing is drawn over the slide, so the phone's Back button closes the slides
    slideHash = location.hash;
    if (!(history.state && history.state.slides)) history.pushState({ slides: true }, '', location.href);
    presentShow(); presentHint();
  }
  // the very first time only: how to move and how to leave
  function presentHint() {
    try { if (localStorage.getItem('lr.slidehint')) return; localStorage.setItem('lr.slidehint', '1'); } catch (e) { return; }
    const h = el('div', { class: 'p-hint' }, S.ui === 'ar' ? 'اضغط للتالي، واضغط يسار الشاشة للرجوع. اسحب لأسفل للخروج.' : 'Tap for the next slide. Tap the left side to go back. Swipe down to close.');
    $('#present').append(h); setTimeout(() => h.remove(), 4500);
  }
  // TV mode: a mirrored iPad (4:3) leaves black bars at the sides of a 16:9 TV. Keep the slide in a 16:9
  // strip, so the TV's Zoom can enlarge it to the full width and cut off only the empty top and bottom.
  // The strip is centred on the whole screen, not the window: the iPad's status bar sits above the window.
  function tvFrame() {
    const p = $('#present'), W = window.innerWidth, H = window.innerHeight;
    const long = Math.max(screen.width, screen.height), short = Math.min(screen.width, screen.height);   // iPads always report upright
    const whole = Math.abs(W - long) < 2 && short >= H && short - H < 140;
    const screenH = whole ? short : H, above = screenH - H, spare = (screenH - W * 9 / 16) / 2;
    const on = !!S.tv && W > H && spare > 1;
    p.classList.toggle('tv', on);
    p.style.setProperty('--tv-top', (on ? Math.max(0, spare - above) : 0) + 'px');
    p.style.setProperty('--tv-bottom', (on ? spare : 0) + 'px');
    p.style.setProperty('--tv-h', W * 9 / 16 + 'px');
  }
  function presentShow() {
    tvFrame();
    const stage = $('#presentStage');
    stage.replaceChildren();
    let r = pRows[pIdx];
    if (!r) { stage.append(el('div', {class:'p-head'}, 'No visible prayer rows. Expand a section or change display settings.')); return; }
    const cols = current.cols.slice();
    const song = isSongDoc(current.id);
    stage.classList.toggle('song-stage',song);
    stage.classList.remove('song-fit-nowrap');
    if (song) {
      stage.style.gridTemplateColumns='minmax(0,1fr)';
      stage.dataset.columns=String(cols.length);
      if (r.kind==='heading') stage.append(el('div',{class:'song-slide-title'},r.en));
      else stage.append(songStanza(r,cols,window.innerWidth<700 && cols.length>1));
      fitSongStage(stage); stage.style.touchAction = stage.scrollHeight > stage.clientHeight + 6 ? 'pan-y' : 'none'; return;
    }
    stage.style.removeProperty('--song-font');
    stage.style.gridTemplateColumns = gridTemplate(cols);
    stage.dataset.columns = String(cols.length);
    let roleRow = null;
    if (r.kind === 'role' && pRows[pIdx + 1]) { roleRow = r; }
    { const who = roleRow ? roleRow.role : r._role, rr = roleRow ? pRows[pIdx + 1] : r; if (who && rr.kind !== 'heading' && rr.kind !== 'rubric') stage.dataset.role = who; else delete stage.dataset.role; }
    if (roleRow) { stage.append(el('div', { class: 'p-role' }, roleLabel(roleRow.role, 'en') + '  ' + roleLabel(roleRow.role, 'cop') + '  ' + roleLabel(roleRow.role, 'ar'))); r = pRows[pIdx + 1]; }
    else if (r._role && r.kind !== 'heading') stage.append(el('div', { class: 'p-role' }, roleLabel(r._role, 'en') + '  ' + roleLabel(r._role, 'cop') + '  ' + roleLabel(r._role, 'ar')));
    if (r.img) stage.append(el('div', { class: 'slideimg', style: 'grid-column:1/-1;text-align:center' }, el('img', { src: r.img, alt: '' })));
    else if (r.kind === 'heading') { const h = el('div', { class: 'p-head' }); cols.forEach(c => { const d = cellFor(r, c); if (d.textContent.trim()) h.append(d); }); stage.append(h); }
    else {
      const wrap = r.kind === 'rubric' ? el('div', { class: 'p-rubric', style: 'display:contents' }) : null;
      // lay out only the formats this slide actually has: three or fewer get a column each (English-letter
      // lines in the middle, Arabic script on the right); more than three stack under each other
      const groups = LANGUAGE_SLOTS.map(sl => S.languageSlots[sl.key].filter(c => hasCol(r, c))).filter(v => v.length);
      const flat = groups.flat(), SIDE = { en: 0, cop: 1, cop_lat: 1, ar_lat: 2, cop_ar: 3, en_ar: 3, ar: 4 };
      const own = S.extra === 'cols' ? flat
        : S.extra === 'auto' && flat.length <= 3 ? flat.map((c, i) => [c, i]).sort((x, y) => (SIDE[x[0]] ?? 2) - (SIDE[y[0]] ?? 2) || x[1] - y[1]).map(x => x[0])
        : groups.map(v => v.join('+'));
      // phone held upright: the languages go one above the other, each across the full width
      const portrait = own.length > 1 && window.innerHeight > window.innerWidth * 1.15;
      stage.style.gridTemplateColumns = portrait ? 'minmax(0,1fr)' : gridTemplate(own); stage.dataset.columns = String(portrait ? 1 : own.length);
      stage.classList.toggle('stacked', portrait);
      own.forEach(c => { const d = cellFor(r, c); (wrap || stage).append(d); });
      if (wrap) stage.append(wrap);
    }
    fitStage(stage);
  }
  // Make the words as large as the screen allows: the biggest size at which everything fits, then each
  // shorter column grows on its own (up to a third larger) to fill its share of the height.
  function fitSongStage(stage) {
    // One shared font size: never independently enlarge columns and lose line alignment.
    const set = n=>stage.style.setProperty('--song-font',n+'px');
    const cells=[...stage.querySelectorAll('.song-lyric')];
    const fits = ()=>stage.scrollHeight <= stage.clientHeight+2 && stage.scrollWidth <= stage.clientWidth+2 &&
      cells.every(c=>c.scrollWidth<=c.clientWidth+2);
    const aligned=!!stage.querySelector('.song-stanza-aligned');
    const multi=Number(stage.dataset.columns)>1;
    // Prefer one visual line per lyric on wide screens. If that would require
    // unreadably small text, allow wrapping but retain the matching row heights.
    stage.classList.toggle('song-fit-nowrap',aligned);
    set(22);
    if (!aligned || !fits()) stage.classList.remove('song-fit-nowrap');
    let lo=14,hi=Math.max(lo,Math.min(multi?48:76,stage.clientHeight/3.2));
    for(let i=0;i<13 && hi-lo>.5;i++) { const m=(lo+hi)/2;set(m);if(fits())lo=m;else hi=m; }
    set(lo);
  }
  function fitStage(stage) {
    // "el-", "er-" stay with the word after them on slides (a word joiner after the hyphen)
    stage.querySelectorAll('.cell.ar_lat, .cell.cop_lat').forEach(c => { const w = document.createTreeWalker(c, NodeFilter.SHOW_TEXT); for (let n; (n = w.nextNode());) if (/-(?=\S)/.test(n.nodeValue)) n.nodeValue = n.nodeValue.replace(/-(?=[^\s\u2060])/g, '-\u2060'); });
    fitStageInner(stage);
    stage.style.touchAction = stage.scrollHeight > stage.clientHeight + 6 ? 'pan-y' : 'none';
    stage.style.overflowY = stage.scrollHeight > stage.clientHeight + 6 ? 'auto' : 'hidden';
  }
  function fitStageInner(stage) {
    const tops = [...stage.children].flatMap(ch => ch.classList.contains('cell') ? [ch] : [...ch.querySelectorAll(':scope > .cell')]);
    const scaleOf = c => c.classList.contains('sub') ? .9 : c.classList.contains('ar') || c.classList.contains('cop_ar') || c.classList.contains('en_ar') ? 1.08 : 1;
    const setCell = (c, sz) => { if (c.classList.contains('grp')) c.querySelectorAll(':scope > .cell').forEach(x => { x.style.fontSize = sz * scaleOf(x) + 'px'; }); else c.style.fontSize = sz * scaleOf(c) + 'px'; };
    const all = sz => { stage.querySelectorAll('.cell').forEach(c => { if (!c.closest('.grp') || c.classList.contains('grp')) setCell(c, sz); }); };
    const fits = () => stage.scrollHeight <= stage.clientHeight + 2 && [...stage.querySelectorAll('.cell')].every(c => c.scrollWidth <= c.clientWidth + 2);
    // a verse of short lines (Amen Alleluia, madayeh, psalis…) keeps each line on its own line on the slide
    const leaves = [...stage.querySelectorAll('.cell')].filter(c => !c.classList.contains('grp'));
    leaves.forEach(c => { const ls = c.textContent.split('\n').map(x => x.trim()).filter(Boolean); c.classList.toggle('keeplines', ls.length >= 2 && ls.every(x => x.length <= 52)); });
    const min = window.innerWidth <= 600 ? 12.5 : 13, max = Math.max(min, stage.clientHeight / 3.2);
    // side-by-side columns: each column grows on its own until it fills the slide's height (a column whose
    // lines are kept whole may wrap them instead if that makes it much larger), and none ends up more than
    // 1.35 times the smallest, so the slide still looks even
    if (tops.length > 1 && !stage.classList.contains('stacked') && !stage.querySelector('.p-head') && tops.every(c => c.parentElement === stage || c.parentElement.classList.contains('p-rubric'))) {
      all(min);
      const grow = c => { let a = min, b = max; setCell(c, b); if (fits()) return b; for (let k = 0; k < 14 && b - a > 0.5; k++) { const m = (a + b) / 2; setCell(c, m); if (fits()) a = m; else b = m; } setCell(c, a); return a; };
      const sizes = tops.map(c => {
        const kept = [c, ...c.querySelectorAll('.cell')].filter(x => x.classList.contains('keeplines'));
        let s = grow(c);
        if (kept.length) { kept.forEach(x => x.classList.remove('keeplines')); const w = grow(c); if (w > s * 1.25) s = w; else { kept.forEach(x => x.classList.add('keeplines')); setCell(c, s); } }
        return s;
      });
      const cap = Math.min(...sizes) * 1.35;
      tops.forEach((c, i) => setCell(c, Math.min(sizes[i], cap)));
      return;
    }
    let lo = min, hi = max;
    all(hi); if (fits()) lo = hi;
    else for (let k = 0; k < 14 && hi - lo > 0.5; k++) { const m = (lo + hi) / 2; all(m); if (fits()) lo = m; else hi = m; }
    all(lo);
    if (!fits() && stage.querySelector('.keeplines')) { stage.querySelectorAll('.keeplines').forEach(c => c.classList.remove('keeplines')); lo = min; hi = max; for (let k = 0; k < 14 && hi - lo > 0.5; k++) { const m = (lo + hi) / 2; all(m); if (fits()) lo = m; else hi = m; } all(lo); }
    if (tops.length > 1 && lo < max) for (const c of tops) {
      let a = lo, b = Math.min(max, lo * 1.35);
      for (let k = 0; k < 8 && b - a > 0.5; k++) { const m = (a + b) / 2; setCell(c, m); if (fits()) a = m; else b = m; }
      setCell(c, a);
    }
  }
  function presentStep(d) {
    let n = pIdx + d;
    if (n >= pRows.length) { presentEnd(); return; }
    pIdx = Math.max(0, n); presentShow();
  }
  function presentEnd() {
    const order = nodeDocs(current.node);
    const next = order[order.indexOf(current.id) + 1];
    const stage = $('#presentStage');
    stage.replaceChildren(el('div', { class: 'p-head', style: 'font: 4vh var(--en)' }, t('endOfDoc'), next ? el('div', { style: 'margin-top:3vh' }, el('a', { href: '#/doc/' + next, style: 'color:#f6d860', onclick: e => { e.preventDefault(); location.replace('#/doc/' + next); /* viewDoc resumes the slides in the next document */ } }, t('nextDoc') + ': ' + tt(LIB.docs[next].title) + ' ›')) : null));
  }
  function presentClose() {
    if (!$('#present').classList.contains('on')) return;
    $('#present').classList.remove('on');
    if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
    if (history.state && history.state.slides) history.back();                  // take out the step that presentOpen added
  }

  // ------------------------------------------------------------------ routing
  function go(h) { if (location.hash === h) route(); else location.hash = h; }
  async function route() {
    BibleStudy.stopSpeech();
    closeAll();
    if ($('#present').classList.contains('on') && !location.hash.startsWith('#/doc/')) presentClose();
    const h = location.hash || '#/';
    const [path, query] = h.slice(1).split('?');
    const p = path.split('/').filter(Boolean);
    try {
      await library();
      if (p[0] === 'n') await viewNode(p[1]);
      else if (p[0] === 'cat') await viewNode(p[1]);
      else if (p[0] === 'bible') await viewBible(p[1] ? decodeURIComponent(p[1]) : null);
      else if (p[0] === 'fathers') await viewFathers();
      else if (p[0] === 'study') await viewStudyNotebook();
      else if (p[0] === 'doc') { const m = /(?:^|&)r=(\d+)/.exec(query || ''), v = /(?:^|&)v=(\d+)/.exec(query || ''); await viewDoc(decodeURIComponent(p[1]), m ? +m[1] : null, v ? +v[1] : null); }
      else if (p[0] === 'search') await viewSearch(decodeURIComponent(p[1] || ''));
      else if (p[0] === 'date') viewDate();
      else if (p[0] === 'occasion-readings') await viewOccasion();
      else if (p[0] === 'scripture-index') await viewScripture();
      else if (p[0] === 'index') await viewIndex();
      else if (p[0] === 'songs') await viewSongs();
      else { current = { id: null, rows: [], cols: [] }; await viewHome(); }
    } catch (e) {
      console.error(e);
      view.replaceChildren(el('div', { class: 'empty' }, 'Could not load: ' + e.message));
    }
  }

  function init() {
    loadSettings(); applyTheme();
    $('#btnBack').onclick = () => {
      if (location.hash.startsWith('#/doc/') && /^(?:catalog-)?song-\d+$/.test(current.id || '')) go('#/songs');
      else if (location.hash.startsWith('#/doc/') && /^bible:/.test(current.id || '')) go('#/bible/' + encodeURIComponent(current.id.split(':')[1]));
      else if (location.hash.startsWith('#/doc/') && current.node) go('#/n/' + current.node.id);
      else if (history.length > 1) history.back(); else go('#/');
    };
    $('#barTitle').onclick = () => go('#/');
    $('#btnToc').onclick = () => openDrawer('toc');
    $('#btnBookmark').onclick = toggleBookmark;
    $('#btnSettings').onclick = () => { renderSettings(); openDrawer('settings'); };
    $('#btnSearch').onclick = () => go('#/search/');
    $('#btnPresent').onclick = () => {
      const first = [...view.querySelectorAll('.row')].find(r => r.getBoundingClientRect().bottom > 90);
      presentOpen(first ? +first.dataset.i : 0, true);
    };
    $('#scrim').onclick = closeAll;
    document.querySelectorAll('[data-close]').forEach(b => b.onclick = closeAll);
    $('#modal').onclick = e => { if (e.target.id === 'modal') closeAll(); };
    $('#presentStage').onclick = e => { if (e.target.closest('a')) return; (e.clientX < window.innerWidth / 3) ? presentStep(-1) : presentStep(1); };
    let t0 = null;
    $('#present').addEventListener('touchstart', e => { t0 = e.touches.length === 1 ? { x: e.touches[0].clientX, y: e.touches[0].clientY, lx: e.touches[0].clientX, ly: e.touches[0].clientY, top: $('#presentStage').scrollTop <= 0 } : null; }, { passive: true });
    // keep the finger's last place: if the phone takes the gesture over (touchcancel), a sideways swipe still turns the slide
    $('#present').addEventListener('touchmove', e => { if (t0 && e.touches.length === 1) { t0.lx = e.touches[0].clientX; t0.ly = e.touches[0].clientY; } else t0 = null; }, { passive: true });
    const presentSwipe = e => {
      if (!t0) return;
      const ct = e.changedTouches && e.changedTouches[0], ex = ct ? ct.clientX : t0.lx, ey = ct ? ct.clientY : t0.ly;
      const dx = ex - t0.x, dy = ey - t0.y, W = window.innerWidth, edge = Math.max(30, W * 0.07);
      if (e.type === 'touchcancel' && !(Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.2)) { t0 = null; return; }
      // in from either edge: the settings (right) or the contents (left), drawn over the slides
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) && ((t0.x > W - edge && dx < 0) || (t0.x < edge && dx > 0 && !$('#btnToc').hidden))) {
        const id = dx < 0 ? 'settings' : 'toc';
        if (id === 'settings') renderSettings();
        // the slides may be full screen, where only what is inside them shows: bring the panel in there
        openDrawer(id); document.body.classList.add('over-slides'); $('#present').append($('#scrim'), $('#' + id)); t0 = null; return;
      }
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) presentStep(dx < 0 ? 1 : -1);
      else if (dy > 90 && t0.top) presentClose();
      t0 = null;
    };
    $('#present').addEventListener('touchend', presentSwipe); $('#present').addEventListener('touchcancel', presentSwipe);
    window.addEventListener('popstate', () => { if (location.hash === slideHash && !(history.state && history.state.slides)) presentClose(); });
    let wasFull = false;
    document.addEventListener('fullscreenchange', () => { const f = !!document.fullscreenElement; if (wasFull && !f && document.visibilityState === 'visible') presentClose(); wasFull = f; });
    swipeMenu();
    // the column names stay just under the bar, however tall the phone makes it
    const bar = $('.bar'), barH = () => document.documentElement.style.setProperty('--barh', bar.offsetHeight + 'px');
    barH(); if (window.ResizeObserver) new ResizeObserver(barH).observe(bar);
    document.addEventListener('keydown', e => {
      if ($('#present').classList.contains('on')) {
        if (['ArrowRight', 'ArrowDown', 'PageDown', ' '].includes(e.key)) { e.preventDefault(); presentStep(1); }
        else if (['ArrowLeft', 'ArrowUp', 'PageUp'].includes(e.key)) { e.preventDefault(); presentStep(-1); }
        else if (e.key === 'Escape') presentClose();
      } else if (e.key === 'Escape') closeAll();
    });
    window.addEventListener('resize', () => { if ($('#present').classList.contains('on')) presentShow(); });
    let lastW = window.innerWidth;
    window.addEventListener('resize', () => { if (Math.abs(window.innerWidth - lastW) > 120 && current.id) { lastW = window.innerWidth; renderDoc(); } });
    window.addEventListener('hashchange', route);
    route();
    if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost')) offlineSetup();
  }
  // Download the whole reader for offline use and show a small progress pill while it runs.
  function offlineSetup() {
    const pill = el('div', { class: 'offline-pill', role: 'status', 'aria-live': 'polite' }); document.body.append(pill);
    const ar = () => S.ui === 'ar', show = (t, ms) => { pill.textContent = t; pill.classList.add('on'); clearTimeout(pill._t); if (ms) pill._t = setTimeout(() => pill.classList.remove('on'), ms); };
    const done = () => { try { return localStorage.getItem('lr.offline') === '1'; } catch (e) { return false; } };
    navigator.serviceWorker.addEventListener('message', ev => {
      const m = ev.data; if (!m || m.type !== 'offline') return;
      if (m.state === 'progress' && m.total > 2e6) show((ar() ? 'جارٍ التنزيل للاستخدام بدون إنترنت ' : 'Downloading for offline use ') + Math.min(99, Math.floor(100 * m.done / m.total)) + '%');
      else if (m.state === 'ready') { if (!done() || m.fresh) show(ar() ? 'التطبيق جاهز للعمل بدون إنترنت' : 'Ready to use offline', 3500); try { localStorage.setItem('lr.offline', '1'); } catch (e) { } }
      else if (m.state === 'partial') pill.classList.remove('on');
    });
    // Updates: look for a new version when the app opens, every 10 minutes, and whenever it comes back to the
    // front; once the new files are in, reload by itself at a quiet moment (never in the middle of the slides).
    let reg = null, pendingReload = false; let wasDone = done();
    const check = () => { if (!reg || navigator.onLine === false) return; reg.update().catch(() => {}); if (reg.active) reg.active.postMessage('precache'); };
    const quiet = () => !$('#present').classList.contains('on') && !document.querySelector('input:focus, textarea:focus, dialog[open], .sheet.on');
    const applyUpdate = () => { if (!pendingReload) return; if (quiet() && document.visibilityState !== 'hidden') { pendingReload = false; show(ar() ? 'تم التحديث' : 'Updated', 1500); setTimeout(() => location.reload(), 600); } };
    navigator.serviceWorker.addEventListener('message', ev => { const m = ev.data; if (!m || m.type !== 'offline' || m.state !== 'ready') return; if (m.fresh && wasDone) { pendingReload = true; applyUpdate(); } wasDone = true; });
    let hadController = !!navigator.serviceWorker.controller;
    navigator.serviceWorker.addEventListener('controllerchange', () => { if (hadController) { pendingReload = true; applyUpdate(); } hadController = true; });
    navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' }).then(r => { reg = r; return navigator.serviceWorker.ready; }).then(r => { reg = reg || r; check(); }).catch(() => {});
    setInterval(check, 10 * 60 * 1000);
    document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') { check(); applyUpdate(); } });
    window.addEventListener('online', check);
    window.addEventListener('hashchange', applyUpdate);
    setInterval(applyUpdate, 20000);
  }
  init();
})();
