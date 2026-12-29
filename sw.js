// File: sw.js
const CACHE_NAME = 'tyr-static-v20261229c';
const ASSETS_TO_CACHE = [
  './',
  './index.html',
  './examples.html',
  './404.html',
  './manifest.webmanifest',
  './css/base.css?v=20261229c',
  './css/deck.css?v=20261229c',
  './css/responsive.css?v=20261229c',
  './js/stripe-checkout.js?v=20261229c',
  './js/forensics.js?v=20261229c',
  './js/growth-kit.js?v=20261229c',
  './js/deck.js?v=20261229c',
  './js/app.js?v=20261229c',
  './js/analytics.js?v=20261229c',
  './js/cloudflare-analytics.js?v=20261229c',
  './js/intake-notify.js?v=20261229c',
  './js/dialog-focus.js?v=20261229c',
  './data/catalog.json',
  './assets/3d_card.html',
  './assets/apple-touch-icon.png',
  './assets/logo-512.jpg',
  './assets/favicon.ico'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches
      .open(CACHE_NAME)
      .then((cache) => Promise.all(ASSETS_TO_CACHE.map(u=>cache.add(new Request(u,{cache:"reload"})))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key)))
      )
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
event.respondWith(
  fetch(event.request,{cache:"no-cache"})
  .then((networkResponse) => {
    if (networkResponse && networkResponse.status === 200 && networkResponse.type === 'basic') {
      const responseToCache = networkResponse.clone();
      caches.open(CACHE_NAME).then((cache) => cache.put(event.request, responseToCache));
    }
      return networkResponse;
    })
  .catch(() => caches.match(event.request).then((cachedResponse) => {
    if (cachedResponse) return cachedResponse;
      if (event.request.mode === 'navigate') return caches.match('./index.html');
        }))
  );
});
