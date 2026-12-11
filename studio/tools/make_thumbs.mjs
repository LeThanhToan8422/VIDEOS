// usage (repo root, Node 22): node studio/tools/make_thumbs.mjs [--v | --short] ep04 ep05 ...  -> output/<ep>/thumbnail.jpg (16:9) or thumbnail_v.jpg (--v, 9:16 1080x1920, dùng cho video dọc)
import http from 'http'; import fs from 'fs'; import path from 'path';
import puppeteer from 'puppeteer-core';
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1')), '../..'); process.chdir(root);
const PORT = +(process.env.PORT || 8185); const mime = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/^\//, '')); fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': mime[path.extname(p)] || 'application/octet-stream' }); r.end(d); }); }).listen(PORT);
const br = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new', args: ['--hide-scrollbars', '--no-sandbox'] });
const V = process.argv.includes('--v') || process.argv.includes('--short'); const SH = process.argv.includes('--short'); const eps = process.argv.slice(2).filter(x => !x.startsWith('--'));
for (const ep of eps) {
  const page = await br.newPage(); await page.setViewport({ width: V ? 1080 : 1280, height: V ? 1920 : 720, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.log('pageerror', ep, e.message));
  const N = SH ? JSON.parse(fs.readFileSync(`episodes/${ep}/shorts.json`, 'utf8')).titles.length : 0;
  for (let k = SH ? 1 : 0; k <= (SH ? N : 0); k++) {
    await page.goto(`http://127.0.0.1:${PORT}/studio/engine/${V ? 'thumb_v' : 'thumb'}.html?ep=${ep}${SH ? '&k=' + k : ''}`); await page.waitForFunction('window.READY === true', { timeout: 20000 });
    const out = SH ? `output/${ep}/shorts_thumbs/short${String(k).padStart(2, '0')}.jpg` : `output/${ep}/thumbnail${V ? '_v' : ''}.jpg`;
    fs.mkdirSync(path.dirname(out), { recursive: true }); fs.writeFileSync(out, await page.screenshot({ type: 'jpeg', quality: 92 }));
  }
  await page.close(); console.log('OK', ep);
}
await br.close(); srv.close();
