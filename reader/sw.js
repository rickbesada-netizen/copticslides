/* Offline: every file the reader uses (listed in offline.json) is downloaded once and kept, so the whole
   library, Synaxarium, Katameros, Bible and images open with no connection. Code (html/js/css) is still
   fetched from the network first when online, so updates arrive; data files are refreshed whenever their
   hash in offline.json changes. */
const FILES = 'lr-files';               // the offline copy of the site, kept across versions
const META = 'lr-meta';                 // the offline.json the copy was made from
const SHELL = ['./', 'index.html', 'css/app.css', 'css/fathers.css', 'css/study.css', 'js/patristics.js', 'js/study.js', 'js/app.js', 'js/i18n.js', 'js/translit.js', 'js/ar-phon.js', 'js/calendar.js', 'js/rite.js', 'js/icons.js', 'js/art.js', 'manifest.webmanifest',
  'fonts/coptic.woff2', 'fonts/avva-shenouda.woff2', 'fonts/antinoou.woff2', 'fonts/amiri-400.woff2', 'fonts/amiri-700.woff2', 'fonts/garamond-400.woff2', 'fonts/garamond-600.woff2', 'fonts/garamond-400i.woff2',
  'fonts/kufam-latin.woff2', 'fonts/kufam-arabic.woff2', 'theme/mark.svg', 'theme/clavus.svg', 'theme/band.svg', 'theme/roundel.svg',
  'data/library.json', 'data/fathers.json', 'data/study-crossrefs/index.json', 'data/song-index.json', 'data/song-catalogue-v2.json', 'data/rite.json', 'icons/icon-192.png'];
const BASE = new URL('./', self.location).href;

self.addEventListener('install', e => {
  e.waitUntil(caches.open(FILES).then(c => Promise.all(SHELL.map(p => fetch(p, { cache: 'no-store' }).then(r => r.ok && c.put(p === './' ? BASE : new URL(p, BASE).href, r)).catch(() => {}))))
    .then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== FILES && k !== META && k.startsWith('lr-')).map(k => caches.delete(k))))
    .then(() => self.clients.claim()).then(() => { precache(); }));
});

// ---------------------------------------------------------------- full download for offline use
let running = null;
async function tell(msg) { for (const c of await self.clients.matchAll({ includeUncontrolled: true })) c.postMessage(Object.assign({ type: 'offline' }, msg)); }
function precache() {
  if (running) return running;
  running = (async () => {
    let man;
    try { const r = await fetch('offline.json', { cache: 'no-store' }); if (!r.ok) throw 0; man = await r.json(); }
    catch (e) { const old = await (await caches.open(META)).match('offline.json'); await tell({ state: old ? 'ready' : 'offline' }); return; }
    const meta = await caches.open(META), files = await caches.open(FILES);
    const prev = await meta.match('offline.json').then(r => r ? r.json() : { files: [] }).catch(() => ({ files: [] }));
    const had = new Map(prev.files.map(f => [f[0], f[2]]));
    const keys = new Set((await files.keys()).map(r => r.url));
    const todo = man.files.filter(f => had.get(f[0]) !== f[2] || !keys.has(new URL(f[0], BASE).href));
    const total = todo.reduce((a, f) => a + f[1], 0);
    let done = 0, failed = 0, i = 0;
    if (todo.length) await tell({ state: 'progress', done: 0, total });
    let last = 0;
    async function worker() {
      while (i < todo.length) {
        const f = todo[i++];
        try { const r = await fetch(f[0], { cache: 'no-store' }); if (!r.ok) throw 0; await files.put(new URL(f[0], BASE).href, r); }
        catch (e) { failed++; }
        done += f[1];
        if (Date.now() - last > 400) { last = Date.now(); tell({ state: 'progress', done, total }); }
      }
    }
    await Promise.all(Array.from({ length: 6 }, worker));
    if (failed) { await tell({ state: 'partial', failed }); return; }   // try again next time the app opens
    // forget files that are no longer part of the site
    const want = new Set(man.files.map(f => new URL(f[0], BASE).href).concat(BASE));
    for (const r of await files.keys()) if (!want.has(r.url)) await files.delete(r);
    await meta.put('offline.json', new Response(JSON.stringify(man), { headers: { 'content-type': 'application/json' } }));
    await tell({ state: 'ready', fresh: todo.length > 0 });
  })().finally(() => { running = null; });
  return running;
}
self.addEventListener('message', e => { if (e.data === 'precache') e.waitUntil(precache()); });

// ---------------------------------------------------------------- serving
const timeout = (p, ms) => new Promise((res, rej) => { const t = setTimeout(() => rej(new Error('timeout')), ms); p.then(v => { clearTimeout(t); res(v); }, err => { clearTimeout(t); rej(err); }); });
async function fromCache(req) {
  const c = await caches.open(FILES), u = new URL(req.url); u.search = ''; u.hash = '';
  return (await c.match(u.href)) || (u.pathname.endsWith('/') ? await c.match(u.href + 'index.html') : null) || (req.mode === 'navigate' ? await c.match(BASE) : null);
}
self.addEventListener('fetch', e => {
  const req = e.request, u = new URL(req.url);
  if (req.method !== 'GET' || u.origin !== location.origin || !u.href.startsWith(BASE)) return;
  if (u.pathname.endsWith('/offline.json')) return;
  const code = req.mode === 'navigate' || /\.(html|js|css|webmanifest)$/.test(u.pathname) || u.pathname.endsWith('/');
  if (code) {
    // network first (with a short wait) so updates arrive; the kept copy when offline or slow
    e.respondWith(timeout(fetch(req, { cache: 'no-store' }), 4000).then(r => {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      const cp = r.clone(), key = new URL(u.pathname, u.origin).href; caches.open(FILES).then(c => c.put(key, cp)); return r;
    }).catch(async () => (await fromCache(req)) || fetch(req)));
  } else {
    // data, images and fonts: the kept copy first, then the network (and keep what comes back)
    e.respondWith(fromCache(req).then(r => r || fetch(req, { cache: 'no-store' }).then(res => {
      if (res.ok) { const cp = res.clone(), key = new URL(u.pathname, u.origin).href; caches.open(FILES).then(c => c.put(key, cp)); }
      return res;
    })));
  }
});

