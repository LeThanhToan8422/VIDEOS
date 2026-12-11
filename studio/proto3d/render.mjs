// Thử nghiệm cảnh 3D. usage (Node 22, từ gốc repo):
//   node studio/proto3d/render.mjs still 0,3,6,9     -> build/proto3d/still_<t>.png
//   node studio/proto3d/render.mjs clip 0 8          -> build/proto3d/frames/f%04d.jpg (30fps) + in tốc độ
import http from 'http'; import fs from 'fs'; import path from 'path';
import puppeteer from 'puppeteer-core';
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1')), '../..');
const [,, mode = 'still', a = '0', b = '8'] = process.argv; const PORT = +(process.env.PORT || 8191);
const mime = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/^\//, '')); fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': mime[path.extname(p)] || 'application/octet-stream' }); r.end(d); } }); }).listen(PORT);
const args = ['--hide-scrollbars', '--no-sandbox', '--ignore-gpu-blocklist', '--enable-webgl', ...(process.env.SOFT ? ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] : [])];
const br = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new', args });
const page = await br.newPage(); await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });
page.on('pageerror', e => console.log('[err]', e.message)); page.on('console', m => { const t = m.text(); if (/error|warn/i.test(t)) console.log('[page]', t.slice(0, 200)); });
const t0 = Date.now();
await page.goto(`http://127.0.0.1:${PORT}/studio/proto3d/bachdang.html`); await page.waitForFunction('window.READY===true', { timeout: 120000 });
console.log('khởi tạo cảnh', ((Date.now() - t0) / 1000).toFixed(1), 's');
const out = path.join(root, 'build', 'proto3d'); fs.mkdirSync(out, { recursive: true });
if (mode === 'still') {
  for (const t of a.split(',')) { await page.evaluate(t => window.renderAt(t), +t); const t1 = Date.now(); await page.screenshot({ path: path.join(out, `still_${t}.png`) }); console.log('still', t, ((Date.now() - t1) / 1000).toFixed(2), 's'); }
} else {
  const fr = path.join(out, 'frames'); fs.mkdirSync(fr, { recursive: true }); const from = +a, to = +b, n = Math.round((to - from) * 30); const t1 = Date.now();
  for (let i = 0; i < n; i++) { await page.evaluate(t => window.renderAt(t), from + i / 30); await page.screenshot({ path: path.join(fr, `f${String(i + 1).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 90 }); if (i % 30 === 29) console.log('khung', i + 1, '/', n, ((i + 1) / ((Date.now() - t1) / 1000)).toFixed(2), 'fps'); }
}
await br.close(); srv.close();
