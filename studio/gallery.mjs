import http from 'http'; import fs from 'fs'; import path from 'path'; import puppeteer from 'puppeteer-core';
const root = process.cwd(); const mime = { '.html':'text/html', '.js':'text/javascript', '.json':'application/json' };
const srv = http.createServer((q, r) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/^\//, '')); fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': mime[path.extname(p)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8124);
const browser = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new' });
fs.mkdirSync('build/gallery', { recursive: true });
for (const sheet of process.argv.slice(2)) {
  const page = await browser.newPage(); await page.setViewport({ width: 2200, height: 1000 });
  page.on('pageerror', e => console.log('[err]', sheet, e.message)); page.on('console', m => m.type() === 'error' && console.log('[console]', m.text()));
  await page.goto(`http://localhost:8124/gallery.html?sheet=${sheet}`); await page.waitForFunction('window.ready===true', { timeout: 20000 });
  await page.screenshot({ path: `build/gallery/${sheet}.png`, fullPage: true }); await page.close();
}
await browser.close(); srv.close();
