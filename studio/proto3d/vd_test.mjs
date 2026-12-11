// usage (Node 22, repo root): node studio/proto3d/vd_test.mjs  '<json cfg list>'   -> build/proto3d/vd_<i>.png
import http from 'http'; import fs from 'fs'; import path from 'path'; import puppeteer from 'puppeteer-core';
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1')), '../..'); const PORT = +(process.env.PORT || 8193);
const mime = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/^\//, '')); fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': mime[path.extname(p)] || 'application/octet-stream' }); r.end(d); } }); }).listen(PORT);
const br = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new', args: ['--hide-scrollbars', '--no-sandbox', '--ignore-gpu-blocklist', '--enable-webgl'] });
const page = await br.newPage(); await page.setViewport({ width: 1080, height: 1000 });
page.on('pageerror', e => console.log('[err]', e.message)); page.on('console', m => { const t = m.text(); if (/error|warn/i.test(t)) console.log('[page]', t.slice(0, 300)); });
await page.goto(`http://127.0.0.1:${PORT}/studio/proto3d/vandon_test.html`); await page.waitForFunction('window.READY===true', { timeout: 120000 });
const cfgs = JSON.parse(process.argv[2]); const out = path.join(root, 'build', 'proto3d'); fs.mkdirSync(out, { recursive: true });
for (let i = 0; i < cfgs.length; i++) { const t0 = Date.now(); const d = await page.evaluate(c => window.R(c), cfgs[i]); fs.writeFileSync(path.join(out, `vd_${i}.jpg`), Buffer.from(d.split(',')[1], 'base64')); console.log(i, ((Date.now() - t0) / 1000).toFixed(2), 's'); }
await br.close(); srv.close();
