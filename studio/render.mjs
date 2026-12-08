import http from 'http'; import fs from 'fs'; import path from 'path'; import { spawn } from 'child_process';
import puppeteer from 'puppeteer-core';
const root = process.cwd(); const FPS = 30;
const [,, a1, a2, a3] = process.argv; // mode: video | still <t,t,..> 
const mime = { '.html':'text/html', '.js':'text/javascript', '.json':'application/json' };
const srv = http.createServer((q, r) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/^\//, '') || 'scene.html'); fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': mime[path.extname(p)] || 'application/octet-stream' }); r.end(d); } }); }).listen(+(process.env.PORT||8123));
const browser = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new',
  args: ['--enable-webgl','--ignore-gpu-blocklist','--use-angle=d3d11','--enable-unsafe-swiftshader','--hide-scrollbars','--force-device-scale-factor=1'] });
const page = await browser.newPage(); await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });
page.on('console', m => console.log('[page]', m.text())); page.on('pageerror', e => console.log('[err]', e.message));
await page.goto('http://localhost:'+(process.env.PORT||8123)+'/scene.html'); await page.waitForFunction('window.ready===true', { timeout: 60000 });
const total = await page.evaluate('window.TL.total');
if (a1 === 'still') {
  fs.mkdirSync('build/stills', { recursive: true });
  for (const t of a2.split(',').map(Number)) { await page.evaluate(t => window.renderAt(t), t); await page.screenshot({ path: `build/stills/t${t}.png` }); }
} else {
  const FF = 'C:/Users/as/AppData/Local/Programs/Python/Python313/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe';
  const out = a1 || 'build/silent.mp4';
  const ff = spawn(FF, ['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',out], { stdio: ['pipe','inherit','inherit'] });
  const n = Math.ceil(total * FPS);
  for (let f = 0; f < n; f++) {
    await page.evaluate(t => window.renderAt(t), f / FPS);
    const buf = await page.screenshot({ type: 'jpeg', quality: 93 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 60 === 0) console.log('frame', f, '/', n);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
}
await browser.close(); srv.close();
