// Przy każdej nowej wersji aplikacji zmień numer w nazwie pamięci.
const CACHE='slowka-v33';
const FILES=['./','index.html','manifest.webmanifest','icon2-192.png','icon2-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('slowka-v')&&x!==CACHE).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
// Najpierw z pamięci (działa offline), w tle pobiera świeższą wersję.
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||e.request.url.includes('/audio/'))return; // nagrania obsługuje aplikacja
e.respondWith(caches.open(CACHE).then(async c=>{const hit=await c.match(e.request,{ignoreSearch:true});
const own=e.request.url.startsWith(self.location.origin);
const net=fetch(own?e.request.url:e.request,own?{cache:'no-cache'}:{}).then(r=>{if(r.ok||r.type==='opaque')c.put(e.request,r.clone());return r});
if(hit){e.waitUntil(net.catch(()=>{}));return hit}return net}))});
