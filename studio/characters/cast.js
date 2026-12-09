// Cast: each character is plain data. To add a character, add an entry here — no new drawing code needed
// unless you want a brand-new hat/outfit style (add it in rig.js HATS / OUTFITS).
export const CAST = {
  engineer: {
    name: 'Kỹ sư', hat: { type: 'hardhat', color: '#f4a81c' }, hair: null, glasses: 'round', mustache: null,
    outfit: { type: 'workcoat', coat: '#27456e', accent: '#c0392b' },
    body: { width: 1.0, belly: 0 }, leg: '#1b1b1b',
  },
  passenger: {
    name: 'Hành khách', hat: { type: 'flatcap', color: '#6b4a2f' }, hair: '#5b3a29', glasses: null, mustache: null,
    outfit: { type: 'suspenders', coat: '#2f8a78', accent: '#c0392b' },
    body: { width: 1.0, belly: 0 }, leg: '#1b1b1b',
  },
  boss: {
    name: 'Ông chủ', hat: { type: 'bowler', color: '#2a2a30' }, hair: '#8a8a8a', glasses: null, mustache: '#3a2a20',
    outfit: { type: 'vest', coat: '#d6a521', accent: '#1b1b1b' },
    body: { width: 1.12, belly: 14 }, leg: '#1b1b1b',
  },
  captain: {
    name: 'Cơ trưởng', hat: { type: 'captain', color: '#1f3a6a' }, hair: '#6a6a6a', glasses: null, mustache: null,
    outfit: { type: 'uniform', coat: '#1f3a6a', accent: '#d9b44a' },
    body: { width: 1.0, belly: 0 }, leg: '#1b1b1b',
  },
  // --- Series SAU ĐỒNG TIỀN (banking): characters chosen to fit the story ---
  borrower: {
    name: 'Người vay mua nhà', hat: { type: 'none' }, hair: '#3b2a20', glasses: null, mustache: null,
    outfit: { type: 'suspenders', coat: '#e8833a', accent: '#2a4a7a' },
    body: { width: 1.0, belly: 0 }, leg: '#2a3a5a',
  },
  banker: {
    name: 'Nhân viên ngân hàng', hat: { type: 'none' }, hair: '#1d1d22', glasses: 'round', mustache: null,
    outfit: { type: 'vest', coat: '#15305c', accent: '#f6c453' },
    body: { width: 1.0, belly: 0 }, leg: '#101820',
  },
  // --- Tập 03 (bank run): người gửi tiết kiệm lớn tuổi, tích lũy nhiều năm ---
  depositor: {
    name: 'Người gửi tiết kiệm', hat: { type: 'none' }, hair: '#9a9a9a', glasses: 'round', mustache: '#6b6b6b',
    outfit: { type: 'suspenders', coat: '#3f9d86', accent: '#7a3b2a' },
    body: { width: 1.04, belly: 6 }, leg: '#33405a',
  },
  // --- Series "Các trận đánh lịch sử" · Bạch Đằng 1288: hai bên của trận đánh ---
  hungdao: {
    name: 'Trần Hưng Đạo', hat: { type: 'vhelm', color: '#d9a92b' }, hair: null, glasses: null, mustache: '#8a8a8a',
    outfit: { type: 'armor', coat: '#a9262c', accent: '#f2c14e' },
    body: { width: 1.04, belly: 0 }, leg: '#2a1a14',
  },
  omanhi: {
    name: 'Ô Mã Nhi', hat: { type: 'mongol', color: '#2c3f66' }, hair: null, glasses: null, mustache: '#26262a',
    outfit: { type: 'armor', coat: '#34506f', accent: '#c9d3e0' },
    body: { width: 1.14, belly: 8 }, leg: '#1c2433',
  },
  // --- Bạch Đằng 938: Ngô Quyền (Việt) và Hoằng Tháo (Nam Hán) ---
  ngoquyen: {
    name: 'Ngô Quyền', hat: { type: 'vhelm', color: '#8a6a3a' }, hair: null, glasses: null, mustache: '#3a2a20',
    outfit: { type: 'armor', coat: '#2f2a4a', accent: '#d9a92b' },
    body: { width: 1.06, belly: 0 }, leg: '#201a14',
  },
  hoangthao: {
    name: 'Hoằng Tháo', hat: { type: 'hanhelm', color: '#7a8590' }, hair: null, glasses: null, mustache: '#1c1c1c',
    outfit: { type: 'armor', coat: '#8e3326', accent: '#d8b45e' },
    body: { width: 1.12, belly: 6 }, leg: '#2a1a16',
  },
  // --- Như Nguyệt 1077: Lý Thường Kiệt (Đại Việt, râu bạc) và Quách Quỳ (chủ soái nhà Tống) ---
  lythuongkiet: {
    name: 'Lý Thường Kiệt', hat: { type: 'vhelm', color: '#c9a24a' }, hair: null, glasses: null, mustache: '#dcdcdc',
    outfit: { type: 'armor', coat: '#1f5a4c', accent: '#e8c25a' },
    body: { width: 1.04, belly: 0 }, leg: '#1c2a24',
  },
  quachquy: {
    name: 'Quách Quỳ', hat: { type: 'hanhelm', color: '#5b6b86' }, hair: null, glasses: null, mustache: '#26262a',
    outfit: { type: 'armor', coat: '#2f4a7a', accent: '#d8b45e' },
    body: { width: 1.16, belly: 9 }, leg: '#1a2236',
  },
  // --- Chi Lăng – Xương Giang 1427: Lê Lợi (Lam Sơn) và Liễu Thăng (tổng binh nhà Minh) ---
  leloi: {
    name: 'Lê Lợi', hat: { type: 'vhelm', color: '#d9a92b' }, hair: null, glasses: null, mustache: '#1c1c1c',
    outfit: { type: 'armor', coat: '#9a2a22', accent: '#e8c25a' },
    body: { width: 1.08, belly: 2 }, leg: '#2a1a16',
  },
  lieuthang: {
    name: 'Liễu Thăng', hat: { type: 'hanhelm', color: '#6b7280' }, hair: null, glasses: null, mustache: '#26262a',
    outfit: { type: 'armor', coat: '#3a3f55', accent: '#c9a24a' },
    body: { width: 1.18, belly: 10 }, leg: '#1a1c28',
  },
  // --- Chương Dương – Hàm Tử 1285: Trần Quang Khải (nhà Trần) và Toa Đô (tướng Nguyên) ---
  quangkhai: {
    name: 'Trần Quang Khải', hat: { type: 'vhelm', color: '#c9a24a' }, hair: null, glasses: null, mustache: '#1c1c1c',
    outfit: { type: 'armor', coat: '#8a3326', accent: '#e8c25a' },
    body: { width: 1.04, belly: 0 }, leg: '#2a1a16',
  },
  toado: {
    name: 'Toa Đô', hat: { type: 'mongol', color: '#3a4a6a' }, hair: null, glasses: null, mustache: '#26262a',
    outfit: { type: 'armor', coat: '#2e4766', accent: '#c9d3e0' },
    body: { width: 1.2, belly: 10 }, leg: '#1c2433',
  },
};
