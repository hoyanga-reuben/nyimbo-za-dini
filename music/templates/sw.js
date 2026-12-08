const CACHE_NAME = 'nyimbo-v4';
const OFFLINE_MEDIA_CACHE = 'nyimbo-offline-media-v1';

const APP_SHELL = [
  '/',
  '/manifest.json',
  '/static/icon.png'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(APP_SHELL))
  );
  self.skipWaiting();
});

// Futa cache zote za zamani (nyimbo-v1, nyimbo-v2) mara moja
self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys =>
      Promise.all(
        keys
          .filter(key => key !== CACHE_NAME && key !== OFFLINE_MEDIA_CACHE)
          .map(key => caches.delete(key))
      )
    ).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', event => {
  const url = new URL(event.request.url);

  // 1. Ukurasa mkuu (/) na API: Jaribu mtandao kwanza (Network-First) ili mabadiliko yaonekana mara moja
  if (
    event.request.method === 'GET' &&
    (url.pathname === '/' || url.pathname.startsWith('/api/'))
  ) {
    event.respondWith(
      fetch(event.request)
        .then(response => {
          const clone = response.clone();
          caches.open(CACHE_NAME).then(cache => cache.put(event.request, clone));
          return response;
        })
        .catch(() => caches.match(event.request))
    );
    return;
  }

  // 2. Picha, nyimbo zilizopakuliwa (Offline Media), na mafaili mengine: Cache-First
  event.respondWith(
    caches.match(event.request).then(cached => {
      return cached || fetch(event.request);
    })
  );
});