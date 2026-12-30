// Carnet de salle : fonctionne hors ligne.
// Change VERSION à chaque mise à jour de l'appli pour que les téléphones la récupèrent.
const VERSION = 'carnet-v1.3';
const PREFIX = 'carnet-v';
const FILES = [
  './', 'index.html', 'manifest.webmanifest',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/icon-maskable-512.png', 'icons/icon-180.png',
  'fonts/geist-latin-400-normal.woff2', 'fonts/geist-latin-500-normal.woff2', 'fonts/geist-latin-600-normal.woff2',
  'fonts/geist-mono-latin-400-normal.woff2', 'fonts/geist-mono-latin-500-normal.woff2'
];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith(PREFIX) && k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  const url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== location.origin) return;
  if (url.pathname.includes('/papa/')) return; // la version de papa a son propre service worker
  if (req.mode === 'navigate') {
    // La page : on essaie le réseau (pour avoir la dernière version), sinon la copie gardée.
    e.respondWith(fetch(req).then(r => { const copy = r.clone(); caches.open(VERSION).then(c => c.put('index.html', copy)); return r; })
      .catch(() => caches.match('index.html')));
    return;
  }
  e.respondWith(caches.match(req).then(hit => hit || fetch(req)));
});
