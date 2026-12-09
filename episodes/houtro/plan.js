// Kênh MỘT PHÚT SỬ VIỆT — houtro
export const BRAND = { name: 'MỘT PHÚT SỬ VIỆT', epLabel: '', series: '', theme: 'history', bare: true, assets: ['/studio/assets/brand/logo.jpg', '/studio/assets/brand/banner.jpg'] };
import { H } from '/studio/engine/war.js';

const relKey = k => k === 'at' || /At$/.test(k);
function rel(o, from) {
  if (Array.isArray(o)) return o.map(x => rel(x, from));
  if (o && typeof o === 'object') { const r = {}; for (const k in o) r[k] = (relKey(k) && typeof o[k] === 'number') ? o[k] - from : rel(o[k], from); return r; }
  return o;
}
const S = (from, to, scene, params = {}, o = {}) => ({ from, to, scene, params: rel(params, from), ...o });
const G_ = H.gold, R_ = '#ff8f86';
// bản đồ 938: Ái Châu (Thanh Hóa) ở phía nam, Đại La ở đồng bằng, Nam Hán từ phía đông bắc
const POINTS = { AC: { x: 190, y: 900, t: 'ÁI CHÂU' }, DL: { x: 300, y: 640, t: 'ĐẠI LA' }, NH: { x: 960, y: 110, t: 'NAM HÁN' } };

export const PLAN = [
  S(1, 1, 'histoutro', { clickAt: 2.3, byeAt: 5.3 }, { hosts: false }),
];
