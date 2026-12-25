/* Coptic Slides home site: the home page, calendar, Synaxarium list, Praise & Worship and Bible pages
   are kept for offline use. The reader (/reader/) has its own service worker, which keeps the whole
   library; it is registered from the home page too, so the reader is ready offline even if it was never opened. */
const CACHE = 'coptic-slides-shell-v6';
const CORE = ['/', '/index.html', '/manifest.webmanifest', '/icons/app-icon.svg',
  '/praise/', '/praise/native/', '/bible/', '/bible/native/', '/readings/',
  '/assets/calendar.js', '/assets/coptic-synaxarium.json', '/assets/sections.json', '/assets/priest-index.json',
  '/reader/theme/coptic.css', '/reader/theme/tapestry.svg', '/reader/theme/mark.svg', '/reader/theme/clavus.svg', '/reader/theme/band.svg', '/reader/theme/roundel.svg',
  '/reader/data/library.json', '/reader/data/fathers.json', '/reader/js/patristics.js', '/reader/css/fathers.css'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => Promise.all(CORE.map(u => fetch(u, { cache: 'no-store' }).then(r => r.ok && c.put(u, r)).catch(() => {})))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('coptic-slides-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
const timeout = (p, ms) => new Promise((res, rej) => { const t = setTimeout(() => rej(new Error('timeout')), ms); p.then(v => { clearTimeout(t); res(v); }, err => { clearTimeout(t); rej(err); }); });
self.addEventListener('fetch', e => {
  const req = e.request, u = new URL(req.url);
  if (req.method !== 'GET' || u.origin !== location.origin) return;
  // network first so updates arrive; the kept copy when offline or the connection is too slow
  e.respondWith(timeout(fetch(req), 4000).then(r => {
    if (r.ok && r.type === 'basic') { const cp = r.clone(); caches.open(CACHE).then(c => c.put(req, cp)).catch(() => {}); }
    return r;
  }).catch(async () => (await caches.match(req, { ignoreSearch: true })) || (req.mode === 'navigate' ? (await caches.match(u.pathname.replace(/\/?$/, '/'))) || caches.match('/') : Response.error())));
});
