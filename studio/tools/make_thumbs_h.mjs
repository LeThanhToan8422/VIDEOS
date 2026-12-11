// kênh Một Phút Sử Việt: ảnh bìa dọc 9:16 cho từng trận. Chạy từ repo master với worktree nhánh histories ở ../VIDEOS_hist
// usage (Node 22): node studio/tools/make_thumbs_h.mjs bd1288 bd938 nn1077 clxg1427 cdht1285  -> output/<ep>/thumbnail_v.jpg
import http from 'http'; import fs from 'fs'; import path from 'path';
import puppeteer from 'puppeteer-core';
const mine = path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1')), '../..');
const root = path.resolve(mine, '../VIDEOS_hist'); const PORT = +(process.env.PORT || 8186); const mime = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/^\//, '')); fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': mime[path.extname(p)] || 'application/octet-stream' }); r.end(d); }); }).listen(PORT);
const br = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new', args: ['--hide-scrollbars', '--no-sandbox'] });
for (const ep of process.argv.slice(2)) {
  const page = await br.newPage(); await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.log('pageerror', ep, e.message));
  await page.goto(`http://127.0.0.1:${PORT}/studio/engine/thumb_h.html?ep=${ep}`); await page.waitForFunction('window.READY === true', { timeout: 20000 });
  fs.mkdirSync(path.join(mine, 'output', ep), { recursive: true });
  fs.writeFileSync(path.join(mine, 'output', ep, 'thumbnail_v.jpg'), await page.screenshot({ type: 'jpeg', quality: 92 })); await page.close(); console.log('OK', ep);
}
await br.close(); srv.close();
