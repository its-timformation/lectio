/* Bible: works offline with the World English Bible.
   Change APP when index.html changes; change KEEP only if files in /text or /fonts change. */
const APP = 'bible-v2.0.0', KEEP = 'bible-text-1';
const SHELL = ['/', '/manifest.json', '/icon.svg', '/icon-192.png'];
const LASTING = [
  ...Array.from({ length: 9 }, (_, i) => `/text/web${i + 1}.json`),
  '/fonts/eb-garamond-latin-wght-normal.woff2', '/fonts/cormorant-garamond-latin-300-normal.woff2',
  '/fonts/cormorant-garamond-latin-400-italic.woff2', '/fonts/cormorant-sc-latin-600-normal.woff2',
];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(APP).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== APP && k !== KEEP).map(k => caches.delete(k)))).then(() => self.clients.claim()));
  /* the text comes down quietly afterwards, one file at a time */
  caches.open(KEEP).then(async c => { for (const u of LASTING) if (!(await c.match(u))) await c.add(u).catch(() => {}); });
});
const save = (name, req, r) => { if (r.ok) { const copy = r.clone(); caches.open(name).then(c => c.put(req, copy)).catch(() => {}); } return r; };
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return; /* other translations are never stored */
  if (e.request.mode === 'navigate') {
    e.respondWith(fetch(e.request).then(r => save(APP, '/', r)).catch(() => caches.match('/'))); return;
  }
  if (/^\/(text|fonts)\//.test(u.pathname)) {
    e.respondWith(caches.match(u.pathname).then(hit => hit || fetch(e.request).then(r => save(KEEP, u.pathname, r)))); return;
  }
  e.respondWith(fetch(e.request).then(r => save(APP, e.request, r)).catch(() => caches.match(e.request)));
});
