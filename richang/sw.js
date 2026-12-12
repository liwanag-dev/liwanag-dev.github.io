// Offline support of the web version.
// - files.json (written by the build) lists the game's files: "core" is saved when the service worker installs,
//   "media" (pictures, stroke data, voices) the first time each file is used, or all at once from the settings.
// - File names carry a hash of their content, so a saved file is never out of date. Pages: network first.
// Cache names start with "richang-": other apps on the same origin keep their own caches.
const VERSION = '9d3260399c47'; // replaced by the build
const CORE = `richang-core-${VERSION}`, MEDIA = 'richang-media-v1';
const full = (u) => new URL(u, self.registration.scope).href;

self.addEventListener('install', (e) => {
  e.waitUntil((async () => {
    const { core } = await (await fetch('./files.json', { cache: 'no-store' })).json();
    const cache = await caches.open(CORE);
    await cache.addAll(core.map((u) => new Request(u, { cache: 'reload' })));
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (e) => {
  e.waitUntil((async () => {
    for (const k of await caches.keys()) if (k.startsWith('richang-') && k !== CORE && k !== MEDIA) await caches.delete(k);
    // Media files replaced by a newer version of the game.
    const list = await (await caches.open(CORE)).match(full('files.json'));
    if (list) {
      const keep = new Set((await list.json()).media.map((f) => full(f.url)));
      const media = await caches.open(MEDIA);
      for (const r of await media.keys()) if (!keep.has(r.url)) await media.delete(r);
    }
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', (e) => {
  const { request } = e;
  const url = new URL(request.url);
  if (request.method !== 'GET' || url.origin !== location.origin) return;
  if (request.mode === 'navigate') e.respondWith(page(request));
  else e.respondWith(asset(request, url));
});

async function page(request) {
  const core = await caches.open(CORE);
  const saved = () => core.match(full('./'));
  let timer;
  const late = new Promise((r) => { timer = setTimeout(async () => r(await saved()), 4000); });
  try {
    const net = fetch(request);
    const res = (await Promise.race([net, late])) || (await net);
    return res.ok ? res : (await saved()) || res;
  } catch {
    return (await saved()) || Response.error();
  } finally { clearTimeout(timer); }
}

async function asset(request, url) {
  // ignoreVary: a file saved by the service worker also answers the page's module requests, which carry an Origin header.
  const saved = async (name) => (await caches.open(name)).match(request, { ignoreVary: true });
  const hit = (await saved(CORE)) || (await saved(MEDIA));
  if (hit) return hit;
  const res = await fetch(request);
  // Hashed names only (assets/..., voices/...?v=...): anything else could go out of date.
  if (res.status === 200 && (/\/assets\//.test(url.pathname) || url.searchParams.has('v'))) {
    const copy = res.clone();
    caches.open(MEDIA).then((c) => c.put(request, copy)).catch(() => {}); // storage full: play on without saving
  }
  return res;
}
