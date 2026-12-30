import { DECOR } from './decor';
import { STARTERS } from './starters';
import { mainPaper } from './walls';
import { isSmall } from './tops';
import { U, TOP, ROWS, FLATS, FLAT_TOP, WALLS, shellOf, defOf, fits, sizeOf, boxOf, landing } from './plot';

// A flat, seen from the side: two storeys inside the building. It comes divided into rooms, papered and with a few pieces in it, and all of that is yours to change.
const SLAB = 11;                                       // the row of the floor between the storeys
const LAYOUT = {      // walls: columns of the dividing walls upstairs and downstairs. ladders: columns. paper: what each room comes with
  1: { up: [27], down: [27], ladders: [26, 28], rooms: { living: 'plaster', kitchen: 'gingham', bedroom: 'swallow', bathroom: 'mint' }, wood: 'wood' },
  2: { up: [27], down: [27], ladders: [26, 28], rooms: { living: 'damask', kitchen: 'mint', bedroom: 'stripe', bathroom: 'plaster' }, wood: 'wood' },
  3: { up: [22, 33], down: [28], ladders: [21, 27], rooms: { living: 'peony', kitchen: 'plaster', bedroom: 'damask', library: 'boards', bathroom: 'mint' }, wood: 'wood' },
};
const UP = { 1: ['bedroom', 'bathroom'], 2: ['bedroom', 'bathroom'], 3: ['bedroom', 'library', 'bathroom'] };
// each room as [first column, last column, top row, the row of its floor]
function roomsOfFlat(id) {
  const { c0, c1 } = FLATS[id], L = LAYOUT[id], out = {}, cut = (walls, names, r0, r1) => names.forEach((n, i) => { out[n] = [(i ? walls[i - 1] : c0) + 1, (walls[i] ?? c1) - 1, r0, r1]; });
  cut(L.down, ['living', 'kitchen'], SLAB + 1, ROWS - 1); cut(L.up, UP[id], FLAT_TOP + 1, SLAB); return out;
}
const FIRST = ['sofa', 'bed', 'bed2', 'stove', 'sink', 'bath', 'toilet', 'basin', 'fridge', 'fireplace', 'wardrobe', 'worktop', 'desk', 'bookshelf', 'coffeetable', 'nightstand', 'lamp'], rank = (it) => { const i = FIRST.indexOf(DECOR[it.key].type); return i < 0 ? 99 : i; };      // what a room cannot do without finds its place first
const ABOVE = { hood: 'stove', bathmirror: 'basin', wallshelf: 'worktop' }, LIGHTS = ['lamp', 'tablelamp', 'nightstand', 'candleset', 'fireplace'];
// Bring the furniture of the old rooms along: each piece goes where it was, or as near as it fits. What finds no place goes in the bag.
export function makeFlat(id, rooms, papers = {}) {
  const L = LAYOUT[id], { c0, c1 } = FLATS[id], where = roomsOfFlat(id), blocks = { ...shellOf(id) }, walls = {}, bag = []; let n = 0;
  for (let c = c0 + 1; c < c1; c++) blocks[`${c},${SLAB}`] = L.wood;
  L.down.forEach((c) => { for (let r = SLAB; r < ROWS - 1; r++) blocks[`${c},${r}`] = L.wood; }); L.up.forEach((c) => { for (let r = FLAT_TOP + 1; r <= SLAB; r++) blocks[`${c},${r}`] = L.wood; });
  L.ladders.forEach((c) => { for (let r = SLAB; r < ROWS - 1; r++) blocks[`${c},${r}`] = 'ladder'; });
  const id2 = (v) => (WALLS.some((w) => w.id === v) ? v : null);
  Object.entries(where).forEach(([name, [a, b, r0, r1]]) => { const w = id2(papers[name]) ?? L.rooms[name]; for (let c = a; c <= b; c++) for (let r = r0; r < r1; r++) walls[`${c},${r}`] = w; });
  let plot = { flat: id, blocks, walls, roofs: [], guests: [], items: [{ id: 'out', key: 'door', fix: 'out', x: (c0 + 2.6) * U, r: ROWS - 1 }, { id: 'garden', key: 'gdoor', fix: 'garden', x: (c1 - 1.6) * U, r: ROWS - 1 }] };
  // the way into the third room upstairs is a door from the library side
  if (id === 3) plot.items.push({ id: 'd3', key: 'door', x: (L.up[1] + 2.6) * U, r: SLAB });
  const size = (it) => sizeOf(defOf(it.key), false).w;
  Object.entries(rooms).forEach(([name, list]) => {
    const rect = where[name], now = {}; if (!rect) { bag.push(...list); return; }
    const [a, b, r0, r1] = rect, put = (it, x, y, strict = 0) => {
      const q = landing(plot, { id: now[it.id], key: it.key, off: it.off, pot: it.pot }, x, y); if (q.no) return false;
      const box = boxOf({ ...plot, items: [...plot.items, q] }, q), c = Math.floor(box.cx / U), r = Math.floor(((box.mid ?? (box.foot != null ? box.foot - 9 : box.top + 8)) - TOP) / U);
      if (c < a || c > b || r < r0 || r >= r1) return false;
      if (strict && !q.on) {      // nothing in front of anything else, and the ladders kept clear
        const kind = defOf(it.key).kind, l = box.cx - box.rw / 2, R = box.cx + box.rw / 2, over = (m, n) => Math.min(R, n) - Math.max(l, m) > 3;
        if (kind === 'floor' && !defOf(it.key).rug && plot.items.some((o) => { const d = defOf(o.key), v = !o.on && d.kind === 'floor' && !d.rug && boxOf(plot, o); return v && Math.abs(v.foot - box.foot) < 5 && over(v.cx - v.rw / 2, v.cx + v.rw / 2); })) return false;
        if (kind === 'wall' && plot.items.some((o) => o.fix && Math.abs(boxOf(plot, o).foot - TOP - r1 * U) < 14 && over(o.x - 34, o.x + 34))) return false;      // no picture behind a door
        if (strict > 1 && L.ladders.some((k) => (r0 > SLAB || r1 === SLAB) && over(k * U + 3, k * U + U - 3))) return false;
      }
      const { no, nudge, ...ok } = q; if (nudge) plot = { ...plot, items: plot.items.map((o) => (nudge[o.id] != null ? { ...o, dx: nudge[o.id] } : o)) }; Object.keys(ok).forEach((k) => ok[k] === undefined && delete ok[k]); plot = { ...plot, items: [...plot.items, ok] }; return true;
    };
    const good = list.filter((it) => { if (fits(DECOR[it.key])) return true; if (DECOR[it.key]) bag.push(it); return false; });
    good.forEach((it) => { now[it.id] = /^s\d+$/.test(it.id) ? `s${n++}` : it.id; });
    const again = new Set(), twin = Object.fromEntries(good.map((it) => { const t = DECOR[it.key].type, q = again.has(t); again.add(t); return [it.id, t && q ? 50 : 0]; }));      // one of each kind before a second of any
    const big = good.filter((it) => !(DECOR[it.key].kind === 'floor' && isSmall(DECOR[it.key]))) .sort((p, q) => (DECOR[p.key].rug ? 0.5 : DECOR[p.key].kind === 'floor' ? 0 : 1) - (DECOR[q.key].rug ? 0.5 : DECOR[q.key].kind === 'floor' ? 0 : 1) || rank(p) + twin[p.id] - rank(q) - twin[q.id] || size(q) - size(p)), wee = good.filter((it) => !big.includes(it));
    // a little thing goes on top of something in the room, or nowhere
    const onto = (it, first) => {
      const tops = plot.items.filter((q) => !q.on && !q.fix).map((q) => ({ q, box: boxOf(plot, q) })).filter(({ box }) => box.cx > a * U && box.cx < (b + 1) * U && (box.foot ?? box.mid) > TOP + r0 * U && (box.foot ?? box.mid) <= TOP + r1 * U + 14).sort((m, n) => (n.q.id === first) - (m.q.id === first));
      return tops.some(({ q, box }) => { const was = plot; if (!put(it, box.cx, (box.mid != null ? box.mid - box.rh / 2 : box.foot - box.rh) + 6)) return false; if (plot.items[plot.items.length - 1].on) return true; plot = was; return false; });
    };
    const here = () => plot.items.filter((q) => Object.values(now).includes(q.id));
    big.forEach((it) => {
      if (['chair', 'chair2'].includes(DECOR[it.key].type) && !here().some((q) => ['roundtable', 'diningtable', 'desk'].includes(DECOR[q.key].type))) { bag.push(it); return; }      // a chair needs something to be pulled up to
      const kind = DECOR[it.key].kind, f = Math.max(0, Math.min(1, (it.x - 0.14) / 0.72)), x0 = a * U + size(it) / 2 + 3, x1 = (b + 1) * U - size(it) / 2 - 3, mate = ABOVE[DECOR[it.key].type], anchor = DECOR[it.key].rug && ['sofa', 'bed', 'bed2', 'bath', 'desk'].map((t) => plot.items.find((q) => { const v = DECOR[q.key]?.type === t && boxOf(plot, q); return v && v.cx > a * U && v.cx < (b + 1) * U && Math.abs(v.foot - TOP - r1 * U) < 14; })).find(Boolean), under = anchor || mate && plot.items.find((q) => { const v = DECOR[q.key]?.type === mate && boxOf(plot, q); return v && v.cx > a * U && v.cx < (b + 1) * U && Math.abs(v.foot - TOP - r1 * U) < 14; }), want = under ? under.x : x0 + f * (x1 - x0), y = kind === 'floor' ? TOP + (r1 - 0.6) * U : kind === 'wall' ? TOP + (r0 + 1.9) * U : TOP + (r0 + 0.5) * U;
      const tries = [want]; for (let x = x0; x <= x1; x += U / 2) tries.push(x); tries.sort((p, q) => Math.abs(p - want) - Math.abs(q - want));
      if (![2, 1, ...(rank(it) < 9 ? [0] : [])].some((s) => tries.some((x) => put(it, x, y, s)))) bag.push(it);
    });
    // no room is left in the dark: a lamp on a table there, or a standing one
    if (!good.some((it) => LIGHTS.includes(DECOR[it.key].type) && !it.off && plot.items.some((q) => q.id === now[it.id])) && !wee.some((it) => LIGHTS.includes(DECOR[it.key].type) && !it.off)) {
      const lamp = { id: `lamp_${name}`, key: 'f_cream_tablelamp' }, tall = { ...lamp, key: 'f_cream_lamp' }, xs = []; now[lamp.id] = lamp.id; for (let x = (b + 0.5) * U; x > a * U; x -= U / 2) xs.push(x);
      if (!onto(lamp)) [2, 1, 0].some((s) => xs.some((x) => put(tall, x, TOP + (r1 - 0.6) * U, s)));
    }
    wee.forEach((it) => { if (!onto(it, now[it.on])) bag.push(it); });      // on the table it stood on, or else on another one in the room
  });
  // a window in every room, where nothing tall stands in front of it
  Object.entries(where).forEach(([name, [a, b, r0]]) => {
    const main = { bedroom: 'o_win_flower', bathroom: 'o_win_round', library: 'o_win_arch' }[name] ?? 'o_win_square';
    [main, 'o_win_square', 'o_win_round'].some((key) => { const half = sizeOf(defOf(key)).w / 2 + 6, xs = [], mid = (a + b + 1) / 2 * U;
    for (let x = a * U + half; x <= (b + 1) * U - half; x += U / 2) xs.push(x); xs.sort((p, q) => Math.abs(p - mid) - Math.abs(q - mid));
    return [2.1, 1.6].some((up) => xs.some((x) => {
      const q = landing(plot, { id: `w_${name}`, key }, x, TOP + (r0 + up) * U); if (q.no || Math.abs(q.x - x) > U) return false;
      if (L.ladders.some((c) => blocks[`${c},${r0}`] === 'ladder' && Math.abs((c + 0.5) * U - q.x) < half + 8)) return false;
      if (plot.items.some((o) => { if (o.on) return false; const d = defOf(o.key), v = boxOf(plot, o), top = v.mid != null ? v.cy - v.rh / 2 : v.foot != null ? v.foot - v.rh : v.top, low = v.mid != null ? v.cy + v.rh / 2 : v.foot ?? v.top + v.h, m = sizeOf(defOf(key)); return Math.abs(v.cx - q.x) < (v.rw + m.w) / 2 + 2 && top < q.y + m.h / 2 - (d.kind === 'floor' ? 14 : 0) && low > q.y - m.h / 2; })) return false;
      const { no, off, paid, bought, pot, ...ok } = q; plot = { ...plot, items: [...plot.items, ok] }; return true;
    })); });
  });
  return { plot, bag };
}
// Any flat you own that is still the old kind of rooms becomes one of these.
export function moveFlats(p) {
  const todo = (p.ownedApartments ?? []).filter((id) => FLATS[id] && !p.flats?.[id]); if (!todo.length) return p;
  const flats = { ...(p.flats ?? {}) }, items = { ...(p.apartmentItems ?? {}) }, paper = { ...(p.wallpaper ?? {}) }, store = { ...(p.store ?? {}) }, own = new Set(p.ownedPapers ?? []);
  todo.forEach((id) => {
    const keys = Object.keys(roomsOfFlat(id)).map((r) => [r, r === 'living' ? String(id) : `${id}:${r}`]);
    const rooms = Object.fromEntries(keys.map(([r, k]) => [r, items[k] ?? STARTERS[k] ?? []])), papers = Object.fromEntries(keys.map(([r, k]) => [r, paper[k] ? mainPaper(paper[k]) : null]));
    const { plot, bag } = makeFlat(id, rooms, papers); flats[id] = plot;
    bag.forEach((it) => { if (!DECOR[it.key].painting) store[it.key] = (store[it.key] ?? 0) + 1; });
    keys.forEach(([, k]) => { [paper[k]].flat().forEach((q) => q && own.add(q)); delete items[k]; delete paper[k]; });
  });
  return { ...p, flats, apartmentItems: items, wallpaper: paper, store, ownedPapers: [...own] };
}
