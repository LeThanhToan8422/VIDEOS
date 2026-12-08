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
};
