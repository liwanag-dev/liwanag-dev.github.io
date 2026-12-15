// Offline support for the installable app (service worker).
// - Pages and lesson data: network first, so updates arrive; the saved copy is used offline.
// - Recordings (audio/*.mp3?v=hash): saved once and reused. The ?v= hash changes when a clip is
//   re-recorded, so the new version is fetched. Range requests (Safari/iOS audio) get a 206 slice.
// - Fonts and icons: saved on first use.
// - Other apps on this site (OTHER_APPS) have their own service worker: their pages, files and caches are left alone.
const OTHER_APPS = ['richang/', 'trip/', 'RX100/', 'sigma/'].map(p => new URL(p, self.registration.scope).pathname);
const SHELL = 'shell-v2', AUDIO = 'audio-v1', STATIC = 'static-v1';
const SHELL_FILES = ['./', 'index.html', 'voice_manifest.js', 'narrations.js', 'narration_readings.js',
  'manifest.webmanifest', 'icons/apple-touch-icon.png', 'icons/icon-192.png', 'icons/icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(SHELL).then(c => c.addAll(SHELL_FILES.map(u => new Request(u, {cache: 'reload'})))));
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => /^(shell|audio|static)-v\d+$/.test(k) && ![SHELL, AUDIO, STATIC].includes(k)).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== location.origin) return;
  if (OTHER_APPS.some(p => url.pathname.startsWith(p) || url.pathname + '/' === p)) return;
  if (url.pathname.endsWith('.mp3')) { e.respondWith(audio(req)); return; }
  if (req.mode === 'navigate' || /\.(html|js|webmanifest)$/.test(url.pathname) || url.pathname.endsWith('/')) {
    e.respondWith(networkFirst(req)); return;
  }
  e.respondWith(cacheFirst(req, STATIC));
});

async function networkFirst(req) {
  const cache = await caches.open(SHELL);
  try {
    const res = await fetchWithTimeout(req, 4000);
    if (res.ok) cache.put(req.mode === 'navigate' ? './' : req, res.clone());
    return res;
  } catch (err) {
    return (await cache.match(req.mode === 'navigate' ? './' : req, {ignoreSearch: true}))
      || (await cache.match('index.html')) || Response.error();
  }
}

function fetchWithTimeout(req, ms) {
  return new Promise((resolve, reject) => {
    const t = setTimeout(() => reject(new Error('timeout')), ms);
    fetch(req).then(r => { clearTimeout(t); resolve(r); }, err => { clearTimeout(t); reject(err); });
  });
}

async function cacheFirst(req, name) {
  const cache = await caches.open(name), hit = await cache.match(req);
  if (hit) return hit;
  const res = await fetch(req);
  if (res.ok) cache.put(req, res.clone());
  return res;
}

async function audio(req) {
  const cache = await caches.open(AUDIO), key = req.url;
  let res = await cache.match(key);
  if (!res) {
    res = await fetch(key);  // whole file, without the Range header
    if (!res.ok) return res;
    await cache.put(key, res.clone());
  }
  const range = req.headers.get('range');
  if (!range) return res;
  const blob = await res.blob(), size = blob.size;
  const m = /bytes=(\d*)-(\d*)/.exec(range) || [];
  let start = m[1] ? Number(m[1]) : 0, end = m[2] ? Number(m[2]) : size - 1;
  if (!m[1] && m[2]) { start = size - Number(m[2]); end = size - 1; }  // suffix range: last N bytes
  end = Math.min(end, size - 1);
  if (start > end || start >= size) return new Response(null, {status: 416, headers: {'Content-Range': `bytes */${size}`}});
  return new Response(blob.slice(start, end + 1), {status: 206, headers: {
    'Content-Type': 'audio/mpeg', 'Content-Length': String(end - start + 1),
    'Content-Range': `bytes ${start}-${end}/${size}`, 'Accept-Ranges': 'bytes'}});
}
