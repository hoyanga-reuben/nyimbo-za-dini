const CACHE_NAME = 'nyimbo-dini-v2';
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

self.addEventListener('activate', event => {
  event.waitUntil(clients.claim());
});

self.addEventListener('fetch', event => {
  const url = new URL(event.request.url);

  // 1. Kama ni ombi la API (/api/songs/ au /api/denominations/), jaribu mtandao kwanza, ukikosa tumia cache (Offline)
  if (url.pathname.startsWith('/api/') && event.request.method === 'GET') {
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

  // 2. Kama ni wimbo uliopakuliwa (Offline Media Cache) au mafaili ya app
  event.respondWith(
    caches.match(event.request).then(cached => {
      return cached || fetch(event.request);
    })
  );
});