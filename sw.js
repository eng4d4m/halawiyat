// Offline: the app shell is cached; recipes are fetched fresh when online, cached copy otherwise.
var V = "halawiyat-v1";
var SHELL = ["./", "index.html", "css/app.css", "js/config.js", "js/strings.js", "js/app.js", "manifest.webmanifest", "img/icon-192.png",
  "fonts/cairo-arabic-400-normal.woff2", "fonts/cairo-arabic-600-normal.woff2", "fonts/cairo-arabic-700-normal.woff2", "fonts/cairo-arabic-800-normal.woff2",
  "fonts/cairo-latin-400-normal.woff2", "fonts/cairo-latin-700-normal.woff2", "fonts/el-messiri-arabic-700-normal.woff2", "fonts/el-messiri-latin-700-normal.woff2"];
self.addEventListener("install", function (e) { e.waitUntil(caches.open(V).then(function (c) { return c.addAll(SHELL); })); self.skipWaiting(); });
self.addEventListener("activate", function (e) { e.waitUntil(caches.keys().then(function (k) { return Promise.all(k.filter(function (x) { return x !== V; }).map(function (x) { return caches.delete(x); })); })); self.clients.claim(); });
self.addEventListener("fetch", function (e) {
  if (e.request.method !== "GET") return;
  var data = e.request.url.indexOf("/data/") >= 0;
  e.respondWith(data
    ? fetch(e.request).then(function (r) { var c = r.clone(); caches.open(V).then(function (x) { x.put(e.request, c); }); return r; }).catch(function () { return caches.match(e.request); })
    : caches.match(e.request).then(function (m) { return m || fetch(e.request).then(function (r) { var c = r.clone(); caches.open(V).then(function (x) { x.put(e.request, c); }); return r; }); }));
});
