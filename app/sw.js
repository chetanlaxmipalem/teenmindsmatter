/* Offline support for the TMM app. Bump VERSION whenever app files change. */
var VERSION = "tmm-app-v5";
var SHELL = [
  "./", "./index.html", "./app.css", "./app.js", "./data.js", "./manifest.webmanifest",
  "../links.js", "../assets/styles.css", "../assets/fonts/bricolage.woff2", "../assets/fonts/atkinson-hyperlegible-latin-400-normal.woff2", "../assets/fonts/atkinson-hyperlegible-latin-700-normal.woff2", "../assets/logo-128.png", "../assets/favicon-32.png",
  "../assets/icon-192.png", "../assets/icon-512.png", "../resources.html"
];
self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(VERSION).then(function (c) { return c.addAll(SHELL); }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k !== VERSION; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});
/* Network first (so link updates show up), cache fallback when offline. Same-origin GET only. */
self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.method !== "GET" || new URL(req.url).origin !== location.origin) return;
  e.respondWith(fetch(req).then(function (res) {
    var copy = res.clone();
    caches.open(VERSION).then(function (c) { c.put(req, copy); });
    return res;
  }).catch(function () {
    return caches.match(req, { ignoreSearch: true }).then(function (m) { return m || caches.match("./index.html"); });
  }));
});
