// File: sw.js
const CACHE_NAME = 'tyr-static-v20270101b';
const ASSETS_TO_CACHE = [
  './',
  './index.html',
  './examples.html',
  './404.html',
  './manifest.webmanifest',
  './css/base.css?v=20270101b',
  './css/deck.css?v=20270101b',
  './css/responsive.css?v=20270101b',
  './js/stripe-checkout.js?v=20270101b',
  './js/forensics.js?v=20270101b',
  './js/growth-kit.js?v=20270101b',
  './js/deck.js?v=20270101b',
  './js/app.js?v=20270101b',
  './js/analytics.js?v=20270101b',
  './js/cloudflare-analytics.js?v=20270101b',
  './js/intake-notify.js?v=20270101b',
  './js/dialog-focus.js?v=20270101b',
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
