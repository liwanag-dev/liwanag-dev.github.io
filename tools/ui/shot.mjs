// Screenshot helper for UI review: drives headless Chrome over the DevTools protocol.
// Usage: node tools/ui/shot.mjs <shots.json> <outDir>
// shots.json: {"url": "http://127.0.0.1:8765/", "width": 390, "height": 844, "mobile": true,
//              "shots": [{"name": "home", "js": "openLesson(1)", "wait": 800, "full": false, "scrollY": 0}]}
// Each shot reloads the page with a fresh localStorage unless "keepState": true.
// "js" runs in the page before the capture (it may return a Promise). Prints each PNG path,
// plus any page errors.
import { spawn } from 'node:child_process';
import { mkdtempSync, writeFileSync, readFileSync, mkdirSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const [, , specPath, outDir = 'tools/ui/shots'] = process.argv;
const spec = JSON.parse(readFileSync(specPath, 'utf8'));
mkdirSync(outDir, { recursive: true });
const CHROME = process.env.CHROME || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const profile = mkdtempSync(join(tmpdir(), 'uishot-'));
const port = 9300 + Math.floor(Math.random() * 500);
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`,
  '--no-first-run', '--no-default-browser-check', '--hide-scrollbars', '--autoplay-policy=no-user-gesture-required', 'about:blank'],
  { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));

let wsUrl;
for (let i = 0; i < 50 && !wsUrl; i++) {
  await sleep(200);
  try { wsUrl = (await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()).find(t => t.type === 'page')?.webSocketDebuggerUrl; } catch {}
}
if (!wsUrl) { console.error('Chrome did not start'); chrome.kill(); process.exit(1); }
const ws = new WebSocket(wsUrl);
await new Promise(r => ws.addEventListener('open', r, { once: true }));
let id = 0; const pending = new Map(); const errors = [];
ws.addEventListener('message', ev => {
  const m = JSON.parse(ev.data);
  if (m.id && pending.has(m.id)) { const p = pending.get(m.id); pending.delete(m.id); m.error ? p.rej(new Error(m.error.message)) : p.res(m.result); }
  if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
  if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') errors.push(m.params.args.map(a => a.value ?? a.description).join(' '));
});
const send = (method, params = {}) => new Promise((res, rej) => { const i = ++id; pending.set(i, { res, rej }); ws.send(JSON.stringify({ id: i, method, params })); });

const W = spec.width || 390, H = spec.height || 844, mobile = spec.mobile !== false;
await send('Page.enable'); await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: spec.scale || 1, mobile });
if (mobile) await send('Emulation.setTouchEmulationEnabled', { enabled: true, maxTouchPoints: 5 });
const evaluate = async (expr) => {
  const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
  if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text);
  return r.result.value;
};
const load = async () => {
  await send('Page.navigate', { url: spec.url || 'http://127.0.0.1:8765/' });
  for (let i = 0; i < 60; i++) { await sleep(150); if (await evaluate('document.readyState').catch(() => '') === 'complete') break; }
  await sleep(400);
};

await load();
for (const s of spec.shots) {
  try {
    if (!s.keepState) { await evaluate('localStorage.clear(); sessionStorage.clear()'); await load(); }
    if (s.js) { const v = await evaluate(`(async()=>{${s.js}})()`); if (v !== undefined) console.log(`${s.name} js ->`, JSON.stringify(v)); }
    await sleep(s.wait ?? 600);
    if (s.scrollY != null) { await evaluate(`(document.querySelector('.main')||document.scrollingElement).scrollTop=${s.scrollY};window.scrollTo(0,${s.scrollY})`); await sleep(250); }
    let clip;
    if (s.full) {
      const h = await evaluate(`Math.max(document.documentElement.scrollHeight, ...[...document.querySelectorAll('.main,.main-body')].map(e=>e.scrollHeight))`);
      const hh = Math.min(h, 8000);
      await send('Emulation.setDeviceMetricsOverride', { width: W, height: hh, deviceScaleFactor: spec.scale || 1, mobile });
      await sleep(300);
    }
    const shot = await send('Page.captureScreenshot', { format: 'png', clip });
    if (s.full) await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: spec.scale || 1, mobile });
    const file = join(outDir, `${s.name}.png`);
    writeFileSync(file, Buffer.from(shot.data, 'base64'));
    console.log(file);
  } catch (e) { console.log(`${s.name} FAILED: ${e.message}`); }
}
if (errors.length) console.log('PAGE ERRORS:\n' + [...new Set(errors)].join('\n'));
ws.close(); chrome.kill(); await sleep(300);
try { rmSync(profile, { recursive: true, force: true }); } catch {}
