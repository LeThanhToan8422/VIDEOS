// run from repo root:
// usage: node studio/tools/render_ep.mjs ep06_hbt40 still 5,60,120
//        node studio/tools/render_ep.mjs ep06_hbt40 frames <workers> [fromSec] [toSec]   -> build/<ep>/frames/f%06d.jpg
import http from 'http'; import fs from 'fs'; import path from 'path';
import puppeteer from 'puppeteer-core';
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1')), '../..'); process.chdir(root); const FPS = 30;
const [,, EP, mode, a, b, c] = process.argv; const PORT = +(process.env.PORT || 8140);
const mime = { '.jpg': 'image/jpeg', '.png': 'image/png', '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/^\//, '')); fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': mime[path.extname(p)] || 'application/octet-stream' }); r.end(d); } }); }).listen(PORT);
const launch = () => puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new', args: ['--hide-scrollbars', '--force-device-scale-factor=1', '--disable-gpu-vsync', '--ignore-gpu-blocklist', '--enable-webgl'] });
async function open(browser) { const page = await browser.newPage(); await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 }); page.on('pageerror', e => console.log('[err]', e.message)); page.on('console', m => { const t = m.text(); if (/error/i.test(t)) console.log('[page]', t); }); await page.goto(`http://localhost:${PORT}/studio/engine/ep.html?ep=${EP}`); await page.waitForFunction('window.ready===true', { timeout: 60000 }); return page; }
const outDir = `build/${EP}`; fs.mkdirSync(outDir, { recursive: true });
if (mode === 'still') {
  const br = await launch(); const page = await open(br); fs.mkdirSync(`${outDir}/stills`, { recursive: true });
  for (const t of a.split(',').map(Number)) { await page.evaluate(t => window.renderAt(t), t); await page.screenshot({ path: `${outDir}/stills/t${t}.png` }); }
  await br.close();
} else {
  const W = +a || 3; const br0 = await launch(); const p0 = await open(br0); const total = await p0.evaluate('window.TL.total'); await br0.close();
  const f0 = Math.floor((+b || 0) * FPS), f1 = Math.ceil(Math.min(+c || total, total) * FPS); fs.mkdirSync(`${outDir}/frames`, { recursive: true });
  let done = 0; const t0 = Date.now(); let next = f0;
  await Promise.all(Array.from({ length: W }, async () => {
    const br = await launch(); const page = await open(br);
    while (true) {
      const f = next++; if (f >= f1) break;
      const fn = `${outDir}/frames/f${String(f).padStart(6, '0')}.jpg`; if (fs.existsSync(fn)) { done++; continue; }
      await page.evaluate(t => window.renderAt(t), f / FPS);
      fs.writeFileSync(fn, await page.screenshot({ type: 'jpeg', quality: 92 }));
      if (++done % 300 === 0) console.log(`frame ${done}/${f1 - f0}  ${(done / ((Date.now() - t0) / 1000)).toFixed(1)} fps`);
    }
    await br.close();
  }));
  console.log('frames done', done);
}
srv.close();
