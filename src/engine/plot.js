import { friendsOf, friendNear } from './friends';
import { DECOR } from './decor';
import { TOPS, SIN, COS, isSmall, isShelf, housed } from './tops';
import { CUSTOMERS } from '../constants/gameData';
import { dayKey, dayNum } from './clock';

// Your own plot: a house you build yourself, seen from the side. Everything sits on squares half a metre wide.
//   blocks  { 'c,r': id }   what is solid (and ladders)        walls  { 'c,r': id }   the paper behind
//   roofs   [{ id, x, w, r, c }]   the beam of a roof lies on row r    items  [{ id, key, x, y, r | on | hang }]   x, y in units of the picture
export const U = 25, COLS = 56, ROWS = 18, GROUND = 520, TOP = GROUND - ROWS * U, WORLD_W = COLS * U, WORLD_H = 570;
export const PM = U * 2, S = PM / 120;            // units to a metre; furniture is drawn at 120 to the metre
const art = {
  puff: require('../../assets/plot/puff.webp'), fence: require('../../assets/plot/fence.webp'), rail: require('../../assets/plot/rail.webp'), post: require('../../assets/plot/post.webp'), deck: require('../../assets/plot/deck.webp'), brace: require('../../assets/plot/brace.webp'), pillar: require('../../assets/plot/pillar.webp'), pillarTop: require('../../assets/plot/pillar_top.webp'), pillarFoot: require('../../assets/plot/pillar_foot.webp'),
  bg: require('../../assets/plot/bg.webp'), door: require('../../assets/plot/door.webp'), ladder: require('../../assets/plot/ladder.webp'), platform: require('../../assets/plot/platform.webp'), break: require('../../assets/plot/t_break.webp'), hand: require('../../assets/plot/t_hand.webp'),
  eh: require('../../assets/plot/e_h.webp'), ev: require('../../assets/plot/e_v.webp'), lip: require('../../assets/plot/lip.webp'), shade: require('../../assets/plot/shade.webp'), shadeV: require('../../assets/plot/shade_v.webp'),
};
export const PLOT_ART = art;
export const BLOCKS = [
  { id: 'wood', name: 'Timber', src: require('../../assets/plot/b_wood.webp') }, { id: 'brick', name: 'Brick', src: require('../../assets/plot/b_brick.webp') },
  { id: 'stone', name: 'Stone', src: require('../../assets/plot/b_stone.webp') }, { id: 'paint', name: 'Blue boards', src: require('../../assets/plot/b_paint.webp') },
];
export const WALLS = [
  { id: 'plaster', name: 'Plaster', free: true, src: require('../../assets/plot/w_plaster.webp') }, { id: 'boards', name: 'Boards', free: true, src: require('../../assets/plot/w_boards.webp') },
  { id: 'stone', name: 'Stone', free: true, src: require('../../assets/plot/w_stone.webp'), tall: 200 }, { id: 'mint', name: 'Mint', free: true, src: require('../../assets/plot/w_mint.webp') },
  { id: 'sprig', name: 'Ferns', src: require('../../assets/plot/w_sprig.webp') }, { id: 'stripe', name: 'Candy stripe', src: require('../../assets/plot/w_stripe.webp') },
  { id: 'peony', name: 'Peony', src: require('../../assets/plot/w_peony.webp') }, { id: 'damask', name: 'Damask', src: require('../../assets/plot/w_damask.webp') },
  { id: 'gingham', name: 'Gingham', src: require('../../assets/plot/w_gingham.webp') }, { id: 'swallow', name: 'Swallows', src: require('../../assets/plot/w_swallow.webp') },
  { id: 'lemon', name: 'Lemons', src: require('../../assets/plot/w_lemon.webp') }, { id: 'night', name: 'Night sky', src: require('../../assets/plot/w_night.webp') },
];
export const ROOFS = [
  { id: 'clay', name: 'Red tiles', src: { 4: require('../../assets/plot/r_clay_4.webp'), 6: require('../../assets/plot/r_clay_6.webp'), 8: require('../../assets/plot/r_clay_8.webp'), 10: require('../../assets/plot/r_clay_10.webp'), 12: require('../../assets/plot/r_clay_12.webp'), 14: require('../../assets/plot/r_clay_14.webp'), 16: require('../../assets/plot/r_clay_16.webp'), 18: require('../../assets/plot/r_clay_18.webp'), 20: require('../../assets/plot/r_clay_20.webp'), 22: require('../../assets/plot/r_clay_22.webp'), 24: require('../../assets/plot/r_clay_24.webp') } },
  { id: 'slate', name: 'Blue slate', src: { 4: require('../../assets/plot/r_slate_4.webp'), 6: require('../../assets/plot/r_slate_6.webp'), 8: require('../../assets/plot/r_slate_8.webp'), 10: require('../../assets/plot/r_slate_10.webp'), 12: require('../../assets/plot/r_slate_12.webp'), 14: require('../../assets/plot/r_slate_14.webp'), 16: require('../../assets/plot/r_slate_16.webp'), 18: require('../../assets/plot/r_slate_18.webp'), 20: require('../../assets/plot/r_slate_20.webp'), 22: require('../../assets/plot/r_slate_22.webp'), 24: require('../../assets/plot/r_slate_24.webp') } },
  { id: 'moss', name: 'Mossy tiles', src: { 4: require('../../assets/plot/r_moss_4.webp'), 6: require('../../assets/plot/r_moss_6.webp'), 8: require('../../assets/plot/r_moss_8.webp'), 10: require('../../assets/plot/r_moss_10.webp'), 12: require('../../assets/plot/r_moss_12.webp'), 14: require('../../assets/plot/r_moss_14.webp'), 16: require('../../assets/plot/r_moss_16.webp'), 18: require('../../assets/plot/r_moss_18.webp'), 20: require('../../assets/plot/r_moss_20.webp'), 22: require('../../assets/plot/r_moss_22.webp'), 24: require('../../assets/plot/r_moss_24.webp') } },
];
// where a roof's picture goes
export const roofBox = (f) => { const h = (f.w / 4) * U; return { left: f.x * U - 11, top: TOP + f.r * U - h - 33, width: f.w * U + 22, height: h + U + 33 }; };

// The house you find there: a hut somebody never finished.
const line = (id, c0, c1, r0, r1) => { const o = {}; for (let c = c0; c <= c1; c++) for (let r = r0; r <= r1; r++) o[`${c},${r}`] = id; return o; };
export const START = {
  blocks: { ...line('wood', 18, 37, 17, 17), ...line('wood', 18, 18, 11, 16), ...line('wood', 37, 37, 11, 16) }, walls: line('plaster', 19, 26, 12, 16), roofs: [], items: [], guests: [],
};
export const plotOf = (p) => p.plot ?? START;
// ── The flats: the same squares, inside a home whose outside walls belong to the building ──
export const FLATS = { 1: { c0: 14, c1: 41 }, 2: { c0: 12, c1: 43 }, 3: { c0: 10, c1: 45 } }, FLAT_TOP = 4;      // the columns of its two outside walls, and the row of its ceiling
export const mine = (plot, c, r) => { const f = FLATS[plot.flat]; return !plot.flat || (c > f.c0 && c < f.c1 && r > FLAT_TOP && r < ROWS - 1); };      // may you build here?
export const shellOf = (id) => { const { c0, c1 } = FLATS[id]; return { ...line('shell', c0, c1, ROWS - 1, ROWS - 1), ...line('shell', c0, c1, FLAT_TOP, FLAT_TOP), ...line('shell', c0, c0, FLAT_TOP, ROWS - 1), ...line('shell', c1, c1, FLAT_TOP, ROWS - 1) }; };
export const SHELL = { id: 'shell', src: require('../../assets/plot/b_shell.webp') };
const THEIRS = 'That wall belongs to the building';
// everything that has been built, as a box in the picture: the camera fits itself to this
export const boundsOf = (plot) => {
  if (plot.flat) return { x0: FLATS[plot.flat].c0 * U, x1: (FLATS[plot.flat].c1 + 1) * U, top: TOP + FLAT_TOP * U };
  let x0 = Infinity, x1 = -Infinity, top = GROUND - 150;
  Object.keys(plot.blocks).forEach((k) => { const [c, r] = k.split(',').map(Number); x0 = Math.min(x0, c * U); x1 = Math.max(x1, (c + 1) * U); top = Math.min(top, TOP + r * U); });
  plot.roofs.forEach((f) => { const b = roofBox(f); x0 = Math.min(x0, b.left); x1 = Math.max(x1, b.left + b.width); top = Math.min(top, b.top); });
  plot.items.forEach((it) => { if (it.on || it.roof || it.r == null) return; const b = boxOf(plot, it); x0 = Math.min(x0, b.cx - b.rw / 2 - 6); x1 = Math.max(x1, b.cx + b.rw / 2 + 6); });
  plot.items.forEach((it) => { if (it.roof) top = Math.min(top, (boxOf(plot, it)?.top ?? top) - 26); });      // and some sky for its smoke
  return x1 > x0 ? { x0, x1, top } : { x0: 18 * U, x1: 38 * U, top };
};

// ── What a thing is and how much room it takes ──
export const DOOR = { key: 'door', kind: 'floor', door: true, k: 0.86, views: [[art.door, 150, 262, 75, 258, 0, 0, 150, 262]] };
// a flat's own two doors: the one to the landing and the glass one to its garden. They stay where they are (item.fix says where they lead).
export const GARDEN_DOOR = { ...DOOR, key: 'gdoor', views: [[require('../../assets/plot/gdoor.webp'), 150, 262, 75, 258, 0, 0, 150, 262]] };
// ── Windows and pieces for the outside. They are free, like blocks. ──
const part = (id, name, kind, type, src, w, h, rect, more) => ({ key: `o_${id}`, id, name, kind, type, part: true, views: [[src, w, h, w / 2, h - 3, ...rect]], ...more });
export const PARTS = [
  part('win_square', 'Curtains', 'wall', 'window', require('../../assets/plot/win_square.webp'), 132, 160, [1, 5, 130, 151], { night: require('../../assets/plot/win_square_n.webp') }),
  part('win_flower', 'Shutters', 'wall', 'window', require('../../assets/plot/win_flower.webp'), 236, 176, [5, 4, 226, 165], { night: require('../../assets/plot/win_flower_n.webp') }),
  part('win_arch', 'Tall window', 'wall', 'window', require('../../assets/plot/win_arch.webp'), 126, 196, [2, 5, 122, 187], { night: require('../../assets/plot/win_arch_n.webp') }),
  part('win_round', 'Round window', 'wall', 'window', require('../../assets/plot/win_round.webp'), 104, 104, [4, 4, 96, 96], { night: require('../../assets/plot/win_round_n.webp') }),
  { id: 'balcony', name: 'Balcony', stroke: true, src: require('../../assets/plot/balcony.webp') }, { id: 'rail', name: 'Railing', stroke: true, src: art.rail }, { id: 'fence', name: 'Fence', stroke: true, src: art.fence }, { id: 'pillar', name: 'Pillar', stroke: true, src: art.pillar },
  part('chimney', 'Chimney', 'roof', 'chimney', require('../../assets/plot/chimney.webp'), 96, 190, [9, 3, 78, 185], { k: 0.86 }),
  part('flowerbox', 'Flower box', 'floor', 'flowerbox', require('../../assets/plot/flowerbox.webp'), 150, 92, [6, 24, 138, 67]),
];
// Rugs, seen from the side: they lie along the floor and run out a little in front of the furniture.
const rug = (src, w) => [[src, w, 36, w / 2, 24, 3, -26, w - 6, 50]];
const RUGS = {
  rug: { red: rug(require('../../assets/plot/rug_rug_red.webp'), 216), green: rug(require('../../assets/plot/rug_rug_green.webp'), 216), cream: rug(require('../../assets/plot/rug_rug_cream.webp'), 216), purple: rug(require('../../assets/plot/rug_rug_purple.webp'), 216) },
  rugoval: { red: rug(require('../../assets/plot/rug_rugoval_red.webp'), 204), green: rug(require('../../assets/plot/rug_rugoval_green.webp'), 204), cream: rug(require('../../assets/plot/rug_rugoval_cream.webp'), 204), purple: rug(require('../../assets/plot/rug_rugoval_purple.webp'), 204) },
  runner: { red: rug(require('../../assets/plot/rug_runner_red.webp'), 150), green: rug(require('../../assets/plot/rug_runner_green.webp'), 150), cream: rug(require('../../assets/plot/rug_runner_cream.webp'), 150), purple: rug(require('../../assets/plot/rug_runner_purple.webp'), 150) },
};
const LAID = Object.fromEntries(Object.entries(RUGS).flatMap(([t, by]) => Object.entries(by).map(([c, views]) => [`f_${c}_${t}`, { ...DECOR[`f_${c}_${t}`], side: true, views }])));
const PART = Object.fromEntries(PARTS.filter((q) => q.key).map((q) => [q.key, q]));
export const THIN = ['ladder', 'pillar', 'fence', 'rail'];                  // you can walk past these: they close nothing in
export const defOf = (key) => (key === 'door' ? DOOR : key === 'gdoor' ? GARDEN_DOOR : PART[key] ?? LAID[key] ?? DECOR[key]);
// a chimney stands behind the slope of its roof
const slopeAt = (f, x) => roofBox(f).top + 24 + Math.abs(x - (f.x + f.w / 2) * U) / 2;
export const fits = (d) => !!d;
export const PLANT_H = 36, HANG_H = 46, PIC = 32;
// its box (half width, height), and for furniture the picture's own numbers
export function sizeOf(def, small) {
  if (def.views) { const k = S * (def.k ?? 1), v = def.views[0]; return { w: v[7] * k, h: v[8] * k, k }; }
  if (def.plant) return { w: 26, h: small ? 34 : 62 };
  if (def.hang) return { w: 34, h: HANG_H };
  if (def.vase) { const h = def.size * (768 / 210) * PM * (small ? 0.6 : 1); return { w: h * def.aspect, h }; }
  return { w: PIC, h: PIC };
}
const FEET = 5;                                                            // things stand a little way in from the edge of the floor
// the picture box of an item: { left, top, w, h }, and base = where its middle stands
export function boxOf(plot, it) {
  const def = defOf(it.key), q = sizeOf(def, !!it.on); let base;
  if (it.on) { const p = plot.items.find((o) => o.id === it.on); if (!p) return null; const b = boxOf(plot, p), t = topOf(p, b); return finish(def, q, b.cx + it.dx, t); }
  if (def.kind === 'wall') { const v = def.views && def.views[0], k = q.k; return v ? { cx: it.x, cy: it.y, w: v[1] * k, h: v[2] * k, left: it.x - (v[5] + v[7] / 2) * k, top: it.y - (v[6] + v[8] / 2) * k, rw: q.w, rh: q.h, mid: it.y } : { cx: it.x, cy: it.y, w: PIC, h: PIC, left: it.x - PIC / 2, top: it.y - PIC / 2, rw: PIC, rh: PIC, mid: it.y }; }
  if (def.kind === 'roof') { const f = plot.roofs.find((o) => o.id === it.roof); if (!f) return null; const v = def.views[0], w = v[1] * q.k, h = v[2] * q.k, top = slopeAt(f, it.x) + 18 - h; return { cx: it.x, w, h, left: it.x - w / 2, top, rw: q.w, rh: q.h }; }
  if (def.kind === 'hang') return { cx: it.x, w: q.w, h: q.h, left: it.x - q.w / 2, top: it.y, rw: q.w, rh: q.h };
  const v = def.views && def.views[0]; base = TOP + it.r * U + (def.door ? 0 : FEET) - (v ? (v[6] + v[8] - v[4]) * q.k : 0);
  return finish(def, q, it.x, base);
}
function finish(def, q, cx, base) {
  const v = def.views && def.views[0], k = q.k;
  return v ? { cx, base, w: v[1] * k, h: v[2] * k, left: cx - (v[5] + v[7] / 2) * k, top: base - v[4] * k, rw: q.w, rh: q.h, foot: base + (v[6] + v[8] - v[4]) * k } : { cx, base, w: q.w, h: q.h, left: cx - q.w / 2, top: base - q.h, rw: q.w, rh: q.h, foot: base };
}
// the height a small thing stands at on top of this piece
const topOf = (p, b) => { const d = defOf(p.key), t = TOPS[d.type]; return t.shelf ? b.mid - (d.views[0][8] / 240 - 0.095) * PM : b.base - t.h * COS * PM; };
export { SIN };

// ── Squares ──
export const cellAt = (x, y) => [Math.floor(x / U), Math.floor((y - TOP) / U)];
const inside = (c, r) => c >= 0 && c < COLS && r >= 0 && r < ROWS;
export function gridOf(plot) {
  const beam = new Set(); plot.roofs.forEach((f) => { for (let c = f.x; c < f.x + f.w; c++) beam.add(`${c},${f.r}`); });
  const hard = (c, r) => r >= ROWS || beam.has(`${c},${r}`) || (!!plot.blocks[`${c},${r}`] && !THIN.includes(plot.blocks[`${c},${r}`]));
  const holds = (c, r) => hard(c, r) || plot.blocks[`${c},${r}`] === 'pillar';      // a roof may rest on a pillar
  // a ladder going up through a floor is a hatch: it still closes the room
  const solid = (c, r) => hard(c, r) || (plot.blocks[`${c},${r}`] === 'ladder' && [c - 1, c + 1].some((x) => hard(x, r) && !(hard(x, r - 1) && hard(x, r + 1))));      // a wall it runs along does not count, a floor it goes through does
  return { hard, holds, solid, beam };
}

// ── Where a thing may go ──
const rectOf = (b, slack = 3) => [b.cx - b.rw / 2 + slack, b.foot - b.rh + slack, b.cx + b.rw / 2 - slack, b.foot - FEET - 4];
const hit = (a, b) => Math.min(a[2], b[2]) - Math.max(a[0], b[0]) > 0 && Math.min(a[3], b[3]) - Math.max(a[1], b[1]) > 0;
const share = (a, b) => { const w = Math.min(a[2], b[2]) - Math.max(a[0], b[0]), h = Math.min(a[3], b[3]) - Math.max(a[1], b[1]); return w <= 0 || h <= 0 ? 0 : w / Math.min(a[2] - a[0], b[2] - b[0]); };
const free = (g, a) => { for (let c = Math.floor(a[0] / U); c <= Math.floor(a[2] / U); c++) for (let r = Math.floor((a[1] - TOP) / U); r <= Math.floor((a[3] - TOP) / U); r++) if (g.hard(c, r)) return false; return a[0] >= 0 && a[2] <= WORLD_W; };
// does this item stand (or hang) properly where it is?
export function stands(plot, it, g = gridOf(plot)) {
  const def = defOf(it.key); if (!fits(def)) return false;
  if (it.on) return plot.items.some((o) => o.id === it.on) && stands(plot, plot.items.find((o) => o.id === it.on), g);
  if (def.kind === 'roof') { const f = plot.roofs.find((o) => o.id === it.roof); return !!f && Math.abs(it.x - (f.x + f.w / 2) * U) <= f.w * U / 2 - 18 && boxOf(plot, it).top > -8; }
  const b = boxOf(plot, it);
  if (plot.flat && !mine(plot, Math.floor(b.cx / U), Math.floor(((b.mid ?? (b.foot != null ? b.foot - 9 : b.top + 8)) - TOP) / U))) return false;
  if (def.kind === 'wall') { const a = [b.cx - b.rw / 2 + 2, b.cy - b.rh / 2 + 2, b.cx + b.rw / 2 - 2, b.cy + b.rh / 2 - 2]; for (let c = Math.floor(a[0] / U); c <= Math.floor(a[2] / U); c++) for (let r = Math.floor((a[1] - TOP) / U); r <= Math.floor((a[3] - TOP) / U); r++) if (g.hard(c, r) || !plot.walls[`${c},${r}`]) return false; return true; }
  if (def.kind === 'hang') { const c = Math.floor(it.x / U), r = Math.round((it.y - TOP) / U); return g.hard(c, r - 1) && !g.hard(c, r); }
  const a = rectOf(b); for (let c = Math.floor(a[0] / U); c <= Math.floor(a[2] / U); c++) if (!g.hard(c, it.r) || (def.rug && ['platform', 'deck'].includes(plot.blocks[`${c},${it.r}`]))) return false;
  return free(g, [a[0], a[1] + 4, a[2], a[3]]);
}
const clash = (plot, it) => {
  const def = defOf(it.key), b = boxOf(plot, it);
  if (def.kind === 'floor') { const a = rectOf(b); return plot.items.some((o) => { const d = defOf(o.key); return o.id !== it.id && !o.on && d.kind === 'floor' && !!d.rug === !!def.rug && share(a, rectOf(boxOf(plot, o))) > 0.16; }); }
  if (def.kind === 'roof') return plot.items.some((o) => o.id !== it.id && o.roof === it.roof && Math.abs(o.x - it.x) < 34);
  const box = (q, i) => (defOf(i.key).kind === 'hang' ? [q.cx - 14, q.top, q.cx + 14, q.top + q.h] : [q.cx - q.rw / 2 + 1, q.cy - q.rh / 2 - (isShelf(defOf(i.key)) ? 16 : 0) + 1, q.cx + q.rw / 2 - 1, q.cy + q.rh / 2 - 1]);
  return plot.items.some((o) => o.id !== it.id && !o.on && !['floor', 'roof'].includes(defOf(o.key).kind) && hit(box(b, it), box(boxOf(plot, o), o)));
};
// would something standing in front cover most of this picture?
const hidden = (plot, it) => {
  const b = boxOf(plot, it), a = [b.cx - b.rw / 2, b.cy - b.rh / 2, b.cx + b.rw / 2, b.cy + b.rh / 2];
  return plot.items.some((o) => { if (o.on || defOf(o.key).kind !== 'floor') return false; const v = boxOf(plot, o), w = Math.min(a[2], v.cx + v.rw / 2) - Math.max(a[0], v.cx - v.rw / 2), h = Math.min(a[3], v.foot) - Math.max(a[1], v.foot - v.rh); return w > 0 && h > 0 && w * h > b.rw * b.rh * 0.4; });
};
const HALF = U / 2, snap = (v, s = HALF) => Math.round(v / s) * s;
// Bring a thing held at (x, y) to its place: it drops to the floor below, sits on the table under it, or hangs on the wall or beam. no = why it can't.
export function landing(plot, it, x, y) {
  const def = defOf(it.key), g = gridOf(plot), others = { ...plot, items: plot.items.filter((o) => o.id !== it.id) };
  const clean = { id: it.id, key: it.key, off: it.off, paid: it.paid, bought: it.bought, pot: it.pot };
  if (def.kind === 'floor' && isSmall(def)) {
    let best = null;
    others.items.forEach((p) => {
      const t = !p.on && TOPS[defOf(p.key).type]; if (!t) return; const b = boxOf(others, p), up = topOf(p, b) - y, half = t.w * PM;
      if (Math.abs(x - b.cx) > half + 8 || up < -34 || up > 52) return; const d = Math.abs(up); if (best && best.d < d) return;
      const w = sizeOf(def, true).w, taken = others.items.filter((o) => o.on === p.id).map((o) => [o.dx, sizeOf(defOf(o.key), true).w]); let q = null;
      for (let dx = -half + Math.min(half, w * 0.4); dx <= half - Math.min(half, w * 0.4) + 0.01; dx += 2) if (taken.every(([o, ow]) => Math.abs(o - dx) >= (ow + w) * 0.42) && (q == null || Math.abs(dx - (x - b.cx)) < Math.abs(q - (x - b.cx)))) q = dx;
      let nudge;      // no gap, but room enough: the others move up a little
      if (q == null) {
        const row = [...others.items.filter((o) => o.on === p.id).map((o) => ({ id: o.id, dx: o.dx, w: sizeOf(defOf(o.key), true).w })), { id: it.id, dx: x - b.cx, w }].sort((m, n) => m.dx - n.dx), sum = row.reduce((m, n) => m + n.w * 0.84, 0);
        if (sum <= half * 2 + 8) { nudge = {}; let l = -sum / 2; row.forEach((n) => { nudge[n.id] = l + n.w * 0.42; l += n.w * 0.84; }); q = nudge[it.id]; }
      }
      best = { d, on: p.id, dx: q ?? 0, nudge, x, y, no: q == null ? 'Nothing more fits on there' : null };
    });
    if (best) { const { d, no, ...at } = best; return { ...clean, ...at, no }; }
  }
  if (def.kind === 'roof') {
    const f = [...plot.roofs].filter((o) => x > o.x * U - 12 && x < (o.x + o.w) * U + 12).sort((m, n) => Math.abs(slopeAt(m, x) - y) - Math.abs(slopeAt(n, x) - y))[0];
    if (!f) return { ...clean, x, y, no: 'A chimney goes on a roof' };
    const mid = (f.x + f.w / 2) * U, most = f.w * U / 2 - 18, want = Math.max(mid - most, Math.min(mid + most, snap(x)));
    for (const d of [0, 1, -1, 2, -2, 3, -3, 4, -4]) { const q = { ...clean, roof: f.id, x: want + d * HALF }; if (stands(others, q, g) && !clash(others, q)) return q; }
    return { ...clean, roof: f.id, x: want, no: clash(others, { ...clean, roof: f.id, x: want }) ? 'There is a chimney there already' : 'That is as high as you can build' };
  }
  if (def.kind === 'wall') {
    const near = []; for (let i = -4; i <= 4; i++) for (let j = -4; j <= 4; j++) near.push([snap(x) + i * HALF, snap(y - TOP) + TOP + j * HALF]);
    near.sort((a, b) => Math.hypot(a[0] - x, a[1] - y) - Math.hypot(b[0] - x, b[1] - y));
    let ok = null; for (const [px, py] of near) { const q = { ...clean, x: px, y: py }; if (stands(others, q, g) && !clash(others, q) && !hidden(others, q)) { ok = q; break; } }
    return ok ?? { ...clean, x: snap(x), y: snap(y - TOP) + TOP, no: 'That needs a clear bit of papered wall' };
  }
  const [, r0] = cellAt(x, y);
  if (def.kind === 'hang') {
    for (const d of [0, 1, -1, 2, -2, 3, -3]) { const px = (Math.floor(x / U) + d + 0.5) * U, c = Math.floor(px / U); let r = Math.min(ROWS - 1, Math.max(0, r0)); if (g.hard(c, r)) r++; while (r > 0 && !g.hard(c, r - 1)) r--; const q = { ...clean, x: px, y: TOP + r * U }; if (r > 0 && stands(others, q, g) && !clash(others, q)) return q; }
    return { ...clean, x, y, no: 'That hangs from a beam or a ceiling' };
  }
  // down to the nearest floor below; if it doesn't fit just here, a little to either side
  let why = 'It does not fit there', level = null; const c9 = Math.floor(snap(x) / U), h0 = Math.max(0, Math.min(ROWS - 1, r0)), eye = g.hard(c9, h0) ? h0 - 1 : h0;
  const wallBetween = (c) => { for (let k = Math.min(c, c9); k <= Math.max(c, c9); k++) if (g.hard(k, eye)) return true; return false; };      // never through a wall into the next room
  for (const d of [0, 1, -1, 2, -2, 3, -3, 4, -4, 5, -5, 6, -6]) {
    const px = snap(x) + d * HALF, c = Math.floor(px / U); if (c < 0 || c >= COLS) continue;
    let r = Math.max(0, Math.min(ROWS - 1, r0)); if (g.hard(c, r)) { if (!g.hard(c, r - 1)) r -= 1; else continue; }
    while (r < ROWS && !g.hard(c, r)) r++;
    if (wallBetween(c)) continue; if (level == null) level = r; if (r !== level) continue;
    const q = { ...clean, x: px, r }; if (!stands(others, q, g)) continue; if (clash(others, q)) { why = 'Something is already there'; continue; } return q;
  }
  let r = Math.max(0, Math.min(ROWS, r0)); const c = Math.max(0, Math.min(COLS - 1, Math.floor(x / U))); while (r < ROWS && !g.hard(c, r)) r++;
  return { ...clean, x: snap(x), r, no: why };
}

// ── Building ──
const near4 = [[1, 0], [-1, 0], [0, 1], [0, -1]];
// Which squares a drag covers. Beams and walls run straight, so nobody has to draw a neat line with a finger; paper fills a box.
export function strokeCells(kind, a, b) {
  const [c0, r0] = a; let [c1, r1] = b; const out = [];
  if (kind === 'line') { if (Math.abs(c1 - c0) >= Math.abs(r1 - r0)) r1 = r0; else c1 = c0; }
  if (kind === 'up') c1 = c0;
  for (let c = Math.min(c0, c1); c <= Math.max(c0, c1); c++) for (let r = Math.min(r0, r1); r <= Math.max(r0, r1); r++) if (inside(c, r)) out.push([c, r]);
  return out;
}
const covered = (plot, c, r) => plot.items.some((it) => { const d = defOf(it.key); if (it.on || d.kind !== 'floor') return false; const a = rectOf(boxOf(plot, it)); return hit([c * U + 2, TOP + r * U + 2, (c + 1) * U - 2, TOP + (r + 1) * U - 2], a); });
// a square you cannot build on just now: something stands in it (or, for a ladder, on the floor it would cut through)
export function blocked(plot, id, c, r) {
  if (!mine(plot, c, r) || plot.blocks[`${c},${r}`] === id) return false;
  if (THIN.includes(id) && id !== 'ladder') return false;
  if (id !== 'ladder') return covered(plot, c, r);
  const floor = plot.blocks[`${c},${r}`] && !THIN.includes(plot.blocks[`${c},${r}`]);
  return plot.items.some((it) => { const d = defOf(it.key); if (it.on || d.kind !== 'floor') return false; const a = rectOf(boxOf(plot, it)); return (floor && it.r === r && Math.min(a[2], (c + 1) * U) > Math.max(a[0], c * U)) || (d.door && hit([c * U + 2, TOP + r * U + 2, (c + 1) * U - 2, TOP + (r + 1) * U - 2], a)); });
}
// Which squares a piece takes when you drag it out: a fence settles on whatever is below it, a balcony is a floor with its railing.
export function partCells(plot, id, a, b) {
  if (id === 'ladder') return strokeCells('up', a, b);
  if (id === 'pillar') {      // it reaches down to whatever is below it
    const g = gridOf(plot), out = strokeCells('up', a, b), c = a[0]; let r = Math.max(a[1], b[1]) + 1, q = Math.min(a[1], b[1]) - 1;
    if (g.hard(c, a[1])) return [];
    if (a[1] === b[1]) { while (q >= 0 && !g.hard(c, q)) q--; if (q >= 0) for (let k = a[1] - 1; k > q; k--) out.push([c, k]); }      // one tap: up to what is above it, too
    while (r < ROWS && !g.hard(c, r)) out.push([c, r++]);
    return out.filter(([m, n]) => !g.hard(m, n) && !['pillar', 'ladder'].includes(plot.blocks[`${m},${n}`]));
  }
  if (!['fence', 'rail', 'balcony'].includes(id)) return strokeCells('line', a, b);
  const g = gridOf(plot), line = strokeCells('line', a, [b[0], a[1]]);
  if (id === 'balcony') return line.flatMap(([c, r]) => (g.hard(c, r) || r >= ROWS - 1 ? [] : [[c, r, 'deck'], ...(r > 0 && !plot.blocks[`${c},${r - 1}`] && !g.hard(c, r - 1) ? [[c, r - 1, 'rail']] : [])]));
  return line.flatMap(([c, r]) => { while (r > 0 && g.hard(c, r)) r--; while (r < ROWS - 1 && !g.hard(c, r + 1)) r++; return plot.blocks[`${c},${r}`] ? [] : [[c, r]]; });
}
export function build(plot, id, cells) {
  if (id === 'balcony' && !cells.length) return { no: 'A balcony goes out from a wall, above the ground' };
  if (cells.some(([c, r, k]) => blocked(plot, k ?? id, c, r))) return { no: 'Something stands in the way. Move it first' };
  const g = gridOf(plot), ok = cells.filter(([c, r, k]) => mine(plot, c, r) && plot.blocks[`${c},${r}`] !== (k ?? id) && !g.beam.has(`${c},${r}`));
  if (!ok.length) return { no: !cells.length ? 'Build a bit lower' : cells.every(([c, r]) => !mine(plot, c, r)) ? THEIRS : null };
  if (!cells.some(([c, r]) => r === ROWS - 1 || near4.some(([x, y]) => g.hard(c + x, r + y) || plot.blocks[`${c + x},${r + y}`] || plot.walls[`${c + x},${r + y}`]))) return { no: 'Start from the ground, or from something you have built' };
  if (id === 'balcony') { const all = { ...plot.blocks, ...Object.fromEntries(ok.map(([c, r, k]) => [`${c},${r}`, k])) }, left = standing({ ...plot, blocks: all }).blocks; if (ok.some(([c, r, k]) => k === 'deck' && !left[`${c},${r}`])) return { no: 'A balcony goes out from a wall. Start at the wall' }; }
  return { plot: { ...plot, blocks: { ...plot.blocks, ...Object.fromEntries(ok.map(([c, r, k]) => [`${c},${r}`, k ?? id])) } }, cells: ok };
}
export function paper(plot, id, cells) {
  const g = gridOf(plot), ok = cells.filter(([c, r]) => mine(plot, c, r) && plot.walls[`${c},${r}`] !== id && !g.hard(c, r)); if (!ok.length) return {};
  if (!cells.some(([c, r]) => r === ROWS - 1 || near4.some(([x, y]) => g.hard(c + x, r + y) || plot.walls[`${c + x},${r + y}`]))) return { no: 'Paper goes on inside a house' };
  return { plot: { ...plot, walls: { ...plot.walls, ...Object.fromEntries(ok.map(([c, r]) => [`${c},${r}`, id])) } }, cells: ok };
}
// A roof is dragged from one wall to the other and rests on the highest thing between them.
export function roofOver(plot, colour, a, b) {
  let x = Math.max(0, Math.min(a[0], b[0])), end = Math.min(COLS - 1, Math.max(a[0], b[0])), w = end - x + 1; if (w % 2) { if (x + w < COLS) w++; else { x--; w++; } } w = Math.max(4, Math.min(24, w)); if (x + w > COLS) x = COLS - w;
  const g = gridOf(plot); let r = ROWS; for (let c = x; c < x + w; c++) { let q = 0; while (q < ROWS && !g.holds(c, q)) q++; r = Math.min(r, q); }
  r -= 1; const f = { id: Date.now().toString(36) + Math.floor(Math.random() * 1e4), x, w, r, c: colour }, high = TOP + r * U - (w / 4) * U < -6;
  // walls that are not quite the same height: the shorter one is built up to the roof in its own material
  const posts = {}, prop = (cols) => cols.some((c) => { if (r + 1 >= ROWS) return false; let q = r + 1; while (q < ROWS && !g.holds(c, q)) q++; const id = plot.blocks[`${c},${q}`]; if (q >= ROWS || q - r - 1 > 4 || (q > r + 1 && (!id || id === 'platform' || id === 'deck'))) return false; for (let k = r + 1; k < q; k++) if (!covered(plot, c, k)) posts[`${c},${k}`] = id; return true; });
  const propped = prop([x, x + 1]) && prop([x + w - 1, x + w - 2]);
  const under = plot.items.some((it) => !it.on && defOf(it.key).kind === 'floor' && (() => { const q = rectOf(boxOf(plot, it)); return hit([x * U, TOP + r * U - 8, (x + w) * U, TOP + (r + 1) * U - 2], q); })());
  return { f, posts, no: high ? 'That is as high as you can build' : !propped ? 'A roof needs a wall under both ends' : under ? 'Something is in the way' : plot.roofs.some((q) => q.r === r && q.x < x + w && x < q.x + q.w) ? 'There is a roof there already' : null };
}
export const roofUnder = (plot, x, y) => plot.roofs.find((f) => { const b = roofBox(f), cx = f.x * U + (f.w * U) / 2; return x >= b.left && x <= b.left + b.width && y <= b.top + b.height && y >= b.top + 8 + Math.abs(x - cx) / 2; });
// What still has something to stand on: a pillar needs the ground or a floor, a balcony a wall at one end (or a pillar under it), a railing its floor.
function standing(plot) {
  let now = plot;
  for (;;) {
    const g = gridOf(now), b = now.blocks, is = (c, r, id) => b[`${c},${r}`] === id;
    const firm = (c, r) => [-1, 1].some((s) => { let k = c; while (is(k, r, 'deck')) { if (is(k, r + 1, 'pillar')) return true; k += s; } return g.hard(k, r); });
    const gone = Object.keys(b).filter((k) => { const [c, r] = k.split(',').map(Number); return b[k] === 'deck' ? !firm(c, r) : b[k] === 'pillar' ? !g.hard(c, r + 1) && !is(c, r + 1, 'pillar') : ['fence', 'rail'].includes(b[k]) && !g.hard(c, r + 1); });
    if (!gone.length) return now; const blocks = { ...b }; gone.forEach((k) => delete blocks[k]); now = { ...now, blocks };
  }
}
export function knock(plot, start, cells) {
  if (plot.blocks[start.join()] === 'pillar') {      // a pillar comes down whole
    const [c, r] = start; let a = r, b = r; while (plot.blocks[`${c},${a - 1}`] === 'pillar') a--; while (plot.blocks[`${c},${b + 1}`] === 'pillar') b++;
    cells = [...cells, ...Array.from({ length: b - a + 1 }, (_, i) => [c, a + i])];
  }
  const key = ([c, r]) => `${c},${r}`, layer = plot.blocks[key(start)] ? 'blocks' : plot.walls[key(start)] ? 'walls' : null; if (!layer) return {};
  if (!mine(plot, ...start)) return { no: THEIRS };
  const ok = cells.filter((q) => mine(plot, ...q) && plot[layer][key(q)]); const next = { ...plot[layer] }; ok.forEach((q) => delete next[key(q)]);
  return { plot: { ...plot, [layer]: next }, cells: ok, layer };
}
// After any change: what no longer stands comes loose. Returns the plot and the things that go back in your bag.
export function tidy(plot) {
  let now = standing(plot); const loose = [];
  let roofs = now.roofs; const base = gridOf({ ...now, roofs: [] });
  roofs = roofs.filter((f) => [f.x, f.x + 1].some((c) => base.holds(c, f.r + 1)) && [f.x + f.w - 1, f.x + f.w - 2].some((c) => base.holds(c, f.r + 1)));
  if (roofs.length !== now.roofs.length) now = { ...now, roofs };
  for (;;) { const g = gridOf(now), bad = now.items.filter((it) => !stands(now, it, g)); if (!bad.length) break; loose.push(...bad); const ids = new Set(bad.map((q) => q.id)); now = { ...now, items: now.items.filter((q) => !ids.has(q.id)) }; }
  return { plot: now, loose };
}

// ── Rooms: a closed space, papered all over ──
const SEAT = ['sofa', 'armchair', 'wingback', 'rocker', 'ottoman', 'bench', 'chair', 'chair2', 'bed', 'bed2'], LIGHT = ['lamp', 'tablelamp', 'nightstand', 'candleset', 'fireplace'];
const TABLE = ['coffeetable', 'sidetable', 'roundtable', 'console', 'diningtable', 'desk', 'sideboard', 'worktop', 'nightstand', 'dresser', 'bigdresser', 'tvstand'];
const known = new WeakMap();      // a plot never changes in place, so its rooms are worked out once
export function roomsIn(plot) { let q = known.get(plot); if (!q) { q = findRooms(plot); known.set(plot, q); } return q; }
function findRooms(plot) {
  const g = gridOf(plot), seen = new Set(), out = [];
  for (let r = ROWS - 1; r >= 0; r--) for (let c = 0; c < COLS; c++) {
    if (seen.has(`${c},${r}`) || g.solid(c, r)) continue;
    const cells = [], todo = [[c, r]]; let open = false; seen.add(`${c},${r}`);
    while (todo.length) { const [a, b] = todo.pop(); cells.push([a, b]); near4.forEach(([x, y]) => { const m = a + x, n = b + y, k = `${m},${n}`; if (m < 0 || m >= COLS || n < 0) { open = true; return; } if (seen.has(k) || g.solid(m, n)) return; seen.add(k); todo.push([m, n]); }); }
    if (open || cells.length < 12) continue;
    const set = new Set(cells.map(String)), bare = cells.filter(([a, b]) => !plot.walls[`${a},${b}`]).length;
    const items = plot.items.filter((it) => { const b = boxOf(plot, it); return b && set.has(String(cellAt(b.cx, b.mid ?? (b.foot != null ? b.foot - 9 : b.top + 8)))); }), types = items.map((it) => defOf(it.key).type), has = (l) => types.some((t) => l.includes(t));
    const way = items.some((it) => defOf(it.key).door) || cells.some(([a, b]) => plot.blocks[`${a},${b}`] === 'ladder' || plot.blocks[`${a},${b + 1}`] === 'ladder');
    const needs = plot.flat ? [      // a flat has kitchens and bathrooms too: they need not have a seat or a table
      { id: 'wall', label: bare > 1 ? `paper on the last ${bare} squares` : 'paper on the last square', ok: !bare }, { id: 'way', label: 'a door or a ladder', ok: way }, { id: 'light', label: 'a lamp', ok: has(LIGHT) },
      { id: 'stuff', label: 'three pieces of furniture', ok: items.filter((it) => !it.fix && defOf(it.key).furniture).length > 2 },
    ] : [
      { id: 'wall', label: bare > 1 ? `paper on the last ${bare} squares` : 'paper on the last square', ok: !bare }, { id: 'way', label: 'a door or a ladder', ok: way },
      { id: 'light', label: 'a lamp', ok: has(LIGHT) }, { id: 'seat', label: 'a seat or a bed', ok: has(SEAT) }, { id: 'table', label: 'a table', ok: has(TABLE) },
    ];
    const papers = new Set(cells.map(([a, b]) => plot.walls[`${a},${b}`])), little = items.filter((it) => it.on).length;
    const loves = [{ label: 'something green', ok: items.some((it) => { const d = defOf(it.key); return d.plant || d.hang || d.type === 'plant' || d.type === 'flowerbox'; }) }, { label: 'a window or a picture', ok: items.some((it) => defOf(it.key).painting || defOf(it.key).type === 'window') },
      { label: 'two little things on a table or shelf', ok: little >= 2 }, { label: 'a pretty wallpaper', ok: WALLS.some((w) => !w.free && papers.has(w.id)) }];
    const lit = items.some((it) => LIGHT.includes(defOf(it.key).type) && !it.off), done = needs.every((n) => n.ok);
    out.push({ id: String(cells[0]), cells, set, items, needs, loves, lit, done, hearts: done ? 1 + loves.filter((l) => l.ok).length : 0 });
  }
  return out;
}

// ── Who lives there. Each finished room is home to one person; they leave a few coins every morning. ──
export function settleIn(player, plot, now) {
  const rooms = roomsIn(plot), guests = [], news = [], taken = new Set(housed(player)), full = new Set();
  (plot.guests ?? []).forEach((v) => { const room = rooms.find((q) => q.set.has(v.at) && !full.has(q.id) && q.needs[0].ok); if (room && CUSTOMERS[v.who] && !taken.has(v.who)) { guests.push(v); full.add(room.id); taken.add(v.who); } else news.push({ who: v.who, gone: true }); });
  const served = (k) => player.customerBook?.[k]?.served ?? 0, line2 = Object.keys(CUSTOMERS).sort((a, b) => served(b) - served(a));
  const next = () => { const free = line2.filter((k) => !taken.has(k)); return free.find((k) => served(k) > 0 && friendsOf(k).some((f) => taken.has(f))) ?? free[0]; };      // friends follow friends
  rooms.filter((q) => q.done && !full.has(q.id)).forEach((q) => { const who = next(); if (!who) return; const low = q.cells.reduce((a, b) => (b[1] > a[1] ? b : a)); guests.push({ who, at: String(low), since: now, paid: dayKey(now) }); news.push({ who, friend: friendsOf(who).find((f) => taken.has(f)) }); taken.add(who); });
  return { guests, news };
}
export const heartsIn = (player, room, who) => Math.min(5, (room?.hearts ?? 1) + (friendNear(player, who) ? 1 : 0));
export const giftOf = (hearts) => 6 + 4 * hearts;
export const giftReady = (v, now) => dayNum(dayKey(now)) > dayNum(v.paid);
// The balconies, as places to sit: the middle of every run of three squares or more.
export function decksOf(plot) {
  const is = (c, r) => plot.blocks[`${c},${r}`] === 'deck', out = [];
  Object.keys(plot.blocks).filter((k) => plot.blocks[k] === 'deck').forEach((k) => { const [c, r] = k.split(',').map(Number); if (is(c - 1, r)) return; let n = 1; while (is(c + n, r)) n++; if (n > 2) out.push({ x: (c + n / 2) * U, y: TOP + r * U }); });
  return out;
}
// An empty bit of floor in a room to stand on: the place with least in the way. avoid = places already taken.
export function spotIn(plot, room, avoid = [], near) {      // near: somebody to stand beside
  const g = gridOf(plot), out = [];
  room.cells.filter(([c, r]) => g.hard(c, r + 1) && !g.hard(c, r - 1)).forEach(([c, r]) => {
    const x = (c + 0.5) * U, l = [x - 16, TOP + (r - 1) * U, x + 16, TOP + (r + 1) * U - 6];
    const busy = plot.items.reduce((a, it) => { const b = !it.on && defOf(it.key).kind === 'floor' && !defOf(it.key).rug && boxOf(plot, it); return b && b.foot ? a + share(l, rectOf(b)) * (it.fix ? 1.6 : defOf(it.key).door ? 0.25 : 1) : a; }, 0);
    const edge = [c - 1, c + 1].some((m) => g.hard(m, r)) ? (near ? 0.8 : 0.3) : 0, up = plot.blocks[`${c},${r + 1}`] === 'platform' ? 1.2 : plot.blocks[`${c},${r}`] === 'ladder' ? 0.9 : 0;      // nobody stands about on a shelf
    out.push({ x, y: TOP + (r + 1) * U, v: busy + edge + up + (near ? Math.abs(Math.abs(near.x - x) - 60) / 90 + (Math.abs(near.y - TOP - (r + 1) * U) < 9 ? 0 : 3) : 0) + avoid.reduce((a, q) => a + (Math.abs(q.x - x) < (near ? 54 : 40) && Math.abs(q.y - TOP - (r + 1) * U) < 9 ? 2 : 0), 0) });
  });
  return out.sort((a, b) => a.v - b.v)[0] ?? null;
}
