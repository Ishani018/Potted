import { roomsIn } from './plot';
import { LITTLE, TOPS, SMALL, isSmall, SIN, COS, isShelf } from './tops';
import { DECOR } from './decor';
import { STARTERS } from './starters';
import { HOME_ROOMS, roomKey } from './homes';
import { depthScale, clampToFloor, clampToWall, PX_PER_M } from './aptGeometry';
import { onSide, SLANT, wallsFor } from './wallSpots';
import { flatGarden } from './gardens';

// What a home is worth living in: what each piece costs, what it is good for, where things may stand, and how cosy a room has become.

// ── Prices (coins). Anything you put away goes to your storage and can be put out again for nothing. ──
const PRICE = {
  sofa: 120, armchair: 70, wingback: 80, rocker: 60, ottoman: 35, bench: 45, chair: 25, chair2: 25,
  coffeetable: 45, sidetable: 30, roundtable: 45, console: 60, sideboard: 90, tvstand: 80, diningtable: 90, desk: 90, worktop: 70,
  bed: 140, bed2: 160, nightstand: 35, wardrobe: 130, dresser: 90, bigdresser: 120, vanity: 100, mirror: 50, coatrack: 30,
  stove: 150, sink: 100, fridge: 140, hutch: 110, cabinet: 70, hood: 45, potrack: 45, wallshelf: 35,
  bath: 160, toilet: 60, basin: 70, bathmirror: 35, towelrail: 25, bookshelf: 90, ladder: 30, fireplace: 220,
  rug: 45, rugoval: 45, runner: 40, lamp: 45, window: 60, plant: 30,
  tablelamp: 25, teaset: 18, bookpile: 14, candleset: 14, mantelclock: 28, fruitbowl: 18, radio: 40,
  plank: 20, planklet: 14, petbed: 45, petbowl: 15, littertray: 25, scratchpost: 45,
};
export const PIECE_NAME = {
  sofa: 'Sofa', armchair: 'Armchair', wingback: 'Wingback chair', rocker: 'Rocking chair', ottoman: 'Footstool', bench: 'Bench', chair: 'Chair', chair2: 'Padded chair',
  coffeetable: 'Coffee table', sidetable: 'Side table', roundtable: 'Round table', console: 'Hall table', sideboard: 'Sideboard', tvstand: 'Low cabinet', diningtable: 'Dining table', desk: 'Desk', worktop: 'Worktop',
  bed: 'Bed', bed2: 'Four-poster bed', nightstand: 'Bedside table', wardrobe: 'Wardrobe', dresser: 'Chest of drawers', bigdresser: 'Wide drawers', vanity: 'Dressing table', mirror: 'Tall mirror', coatrack: 'Coat stand',
  stove: 'Stove', sink: 'Sink', fridge: 'Fridge', hutch: 'Dresser', cabinet: 'China cabinet', hood: 'Stove hood', potrack: 'Pot rack', wallshelf: 'Wall shelf',
  bath: 'Bath', toilet: 'Toilet', basin: 'Basin', bathmirror: 'Bathroom mirror', towelrail: 'Towel rail', bookshelf: 'Bookshelf', ladder: 'Library steps', fireplace: 'Fireplace',
  rug: 'Rug', rugoval: 'Oval rug', runner: 'Round rug', lamp: 'Floor lamp', window: 'Window', plant: 'Pot plant',
  tablelamp: 'Table lamp', teaset: 'Tea set', bookpile: 'Books', candleset: 'Candles', mantelclock: 'Clock', fruitbowl: 'Fruit bowl', radio: 'Radio',
  plank: 'Long shelf', planklet: 'Short shelf', petbed: 'Pet bed', petbowl: 'Pet bowls', littertray: 'Litter tray', scratchpost: 'Scratching post',
};
export const PLANT_FLOWERS = 1;        // a plant for the house takes one flower you grew
export const VASE_PRICE = 20;
export const PAPER_PRICE = 30;
export const priceOf = (def) => (def.furniture ? PRICE[def.type] ?? 50 : def.vase ? VASE_PRICE : 0);
export const nameOf = (def) => (def.furniture ? PIECE_NAME[def.type] ?? 'Piece' : def.vase ? 'Vase' : def.painting ? 'Picture' : 'Plant');

// ── Homes and their rooms ──
export const roomsOf = (home) => Object.keys(HOME_ROOMS).filter((k) => k === String(home) || k.startsWith(`${home}:`));
export const homeOfRoom = (room) => (room === 'home' ? 'home' : Number(String(room).split(':')[0]));
export const itemsIn = (player, room) => (player.apartmentItems ?? {})[room] ?? STARTERS[room] ?? [];
export const itemsOfHome = (player, home) => player.flats?.[home]?.items ?? roomsOf(home).flatMap((r) => itemsIn(player, r));
export const homesOf = (player) => ['home', ...(player.ownedApartments ?? [])];
// a picture hangs in one place at a time
export const pictureUp = (player, key) => homesOf(player).some((h) => itemsOfHome(player, h).some((it) => it.key === key)) || !!player.plot?.items.some((it) => it.key === key);

// ── What a piece is for ──
const SEAT = ['sofa', 'armchair', 'wingback', 'rocker', 'ottoman', 'bench', 'chair', 'chair2'], BED = ['bed', 'bed2'], LIGHT = ['lamp', 'tablelamp', 'nightstand', 'candleset', 'fireplace', 'desk'];
const TABLE = ['coffeetable', 'sidetable', 'roundtable', 'console', 'diningtable', 'desk', 'sideboard', 'worktop'];
export { TOPS, SMALL, isSmall, SIN, COS, isShelf };
const RUG = ['rug', 'rugoval', 'runner'];
const typeOf = (it) => DECOR[it.key]?.type;
const has = (items, list) => items.some((it) => list.includes(typeOf(it)));
const isPlant = (it) => { const d = DECOR[it.key]; return !!(d?.plant || d?.hang || d?.type === 'plant'); };
export const NEEDS = {
  bed: { label: 'a bed', ok: (items) => has(items, BED) },
  light: { label: 'a lamp or a fire', ok: (items) => has(items, LIGHT) },
  seat: { label: 'somewhere to sit', ok: (items) => has(items, SEAT) },
  table: { label: 'a table', ok: (items) => has(items, TABLE) },
  stove: { label: 'a stove', ok: (items) => has(items, ['stove']) },
};

// ── Cosiness: 1 to 5 hearts for a room. Useful things, light, something green, a picture and matching colours all help; cramming it full does not. ──
export const ROOMY = 13;               // more than this in one room starts to feel crowded
const STEPS = [4, 7, 9, 11, 13];
// A bath belongs in a bathroom and a stove in a kitchen; anywhere else they don't make a room cosier. (The first house is all one room, so it may have a stove.)
const WET = ['bath', 'toilet', 'basin', 'towelrail', 'bathmirror'], COOK = ['stove', 'sink', 'fridge', 'hood', 'potrack', 'worktop'];
const belongs = (d, room) => { const r = room === 'home' ? 'home' : String(room ?? '').split(':')[1] ?? 'living'; return WET.includes(d.type) ? r === 'bathroom' : COOK.includes(d.type) ? r === 'kitchen' || r === 'home' : true; };
export function cosiness(items, room) {
  const defs = items.map((it) => DECOR[it.key]).filter(Boolean), stray = defs.find((d) => d.furniture && !belongs(d, room));
  const useful = new Set(defs.filter((d) => d.furniture && belongs(d, room) && !LITTLE.includes(d.type) && !RUG.includes(d.type) && d.type !== 'plant').map((d) => d.type)).size;
  const little = new Set(defs.filter((d) => LITTLE.includes(d.type) || d.vase).map((d) => d.type ?? d.key)).size;
  const plants = items.filter(isPlant).length, pictures = defs.filter((d) => d.painting).length;
  const sets = {}; defs.filter((d) => d.furniture).forEach((d) => { sets[d.set] = (sets[d.set] ?? 0) + 1; });
  const total = Object.values(sets).reduce((a, b) => a + b, 0), top2 = Object.values(sets).sort((a, b) => b - a).slice(0, 2).reduce((a, b) => a + b, 0);
  const matching = total >= 4 && top2 / total >= 0.8;
  const crowd = Math.max(0, items.length - ROOMY);
  const parts = [
    { id: 'useful', got: Math.min(5, useful), max: 5, tip: 'Add another useful piece of furniture' },
    { id: 'light', got: has(items, LIGHT) ? 1 : 0, max: 1, tip: 'Put in a lamp or a fire' },
    { id: 'rug', got: has(items, RUG) ? 1 : 0, max: 1, tip: 'Lay a rug' },
    { id: 'plant', got: Math.min(2, plants), max: 2, tip: 'Bring in a plant you grew' },
    { id: 'picture', got: Math.min(1, pictures), max: 1, tip: 'Hang a picture from the café' },
    { id: 'little', got: Math.min(3, little), max: 3, tip: 'Set something small on a table' },
    { id: 'match', got: matching ? 1 : 0, max: 1, tip: 'Keep to two colours' },
  ];
  const points = parts.reduce((a, p) => a + p.got, 0) - Math.ceil(crowd / 2);
  const hearts = items.length ? Math.max(1, STEPS.filter((s) => points >= s).length) : 0;
  const tip = crowd > 0 ? 'A little crowded. Put something away' : stray ? `${nameOf(stray)}? That belongs in the ${WET.includes(stray.type) ? 'bathroom' : 'kitchen'}` : hearts >= 5 ? 'As cosy as can be' : [...parts].filter((p) => p.got < p.max).sort((a, b) => b.max - b.got - (a.max - a.got) || 0)[0]?.tip;
  return { hearts, points, parts, crowd, tip };
}
export function homeHearts(player, home) {
  const flat = player.flats?.[home];
  if (flat) { const q = roomsIn(flat); return q.length ? Math.round((q.reduce((a, r) => a + r.hearts, 0) / q.length) * 10) / 10 : 0; }
  const rooms = roomsOf(home), sum = rooms.reduce((a, r) => a + cosiness(itemsIn(player, r), r).hearts, 0);
  return Math.round((sum / rooms.length) * 10) / 10;
}
// A cosy home makes its own gardens grow quicker: 4% for every heart, up to 20%.
export function cosyGrowth(player) {
  const out = {}, first = 1 - 0.04 * homeHearts(player, 'home');
  [1, 2, 3].forEach((r) => { out[r] = first; });
  (player.ownedApartments ?? []).forEach((a) => { out[flatGarden(a)] = 1 - 0.04 * homeHearts(player, a); });
  return out;
}

// ── Where things may stand ──
const ang = (turn) => ((turn || 0) * Math.PI) / 4;
// How big things are drawn where this piece is: smaller further back on the floor, always the same on the wall.
export const scaleAt = (room, it) => (DECOR[it.key]?.kind === 'floor' ? depthScale(room, it.y) : 1);
const shelfTop = (pd) => pd.views[0][8] / 240 - 0.095;                        // from the middle of a shelf up to where things stand on it
// Turn a spot on a tabletop (metres, the table's own directions) into a step across the picture: right, and up.
export function topSpot(parent, spot) {
  const pd = DECOR[parent.key], t = TOPS[pd?.type]; if (!t) return null;
  if (t.shelf) return { right: spot.x * (parent.scale || 1), up: shelfTop(pd) * (parent.scale || 1) };
  const a = ang(parent.turn), k = parent.scale || 1, c = Math.cos(a), s = Math.sin(a);
  const wx = spot.x * c - spot.y * s, wy = spot.x * s + spot.y * c;            // y points away from us
  return { right: wx * k, up: (t.h * COS + wy * SIN) * k };
}
// How wide a small thing is, in metres.
const wide = (it) => { const d = DECOR[it?.key]; return !d ? 0.2 : d.views ? d.views[0][7] / 120 : d.plant ? 0.2 : 0.16; };
// The free place on a top nearest to where the thing was let go. Things never stand inside one another; full = nothing more fits.
function place(items, base, id, t, x, y) {
  const me = wide(items.find((q) => q.id === id) ?? place.held), others = items.filter((q) => q.on === base.id && q.id !== id).map((q) => ({ x: q.spot?.x ?? 0, y: q.spot?.y ?? 0, w: wide(q) }));
  const cx = Math.max(-t.w, Math.min(t.w, x)), cy = Math.max(-t.d, Math.min(t.d, y)); let best = null;
  const rows = [cy, ...(t.d > 0.15 ? [-t.d, 0, t.d] : [])], n = Math.round((t.w * 2) / 0.04);
  rows.forEach((ry) => [cx, ...Array.from({ length: n + 1 }, (_, i) => -t.w + (i / n) * t.w * 2)].forEach((rx) => {
    if (others.some((o) => Math.abs(o.x - rx) < ((o.w + me) / 2) * 0.74 && Math.abs(o.y - ry) < 0.2)) return;
    const d = Math.hypot(rx - cx, (ry - cy) * 0.6); if (!best || d < best.d) best = { x: rx, y: ry, d };
  }));
  return best ? { spot: { x: best.x, y: best.y } } : { spot: { x: cx, y: cy }, full: true };
}
// Which table a small thing was dropped on, if any. (x, y) = its foot, in fractions of the picture.
export function tableUnder(room, items, id, x, y, held) {
  place.held = held;
  const art = HOME_ROOMS[room], ratio = art.w / art.h;
  let best = null;
  items.forEach((it) => {
    const t = TOPS[DECOR[it.key]?.type]; if (!t || it.id === id || it.on) return;
    if (t.shelf) {
      const m = PX_PER_M * (it.scale || 1), lx = ((x - it.x) * ratio) / m, dy = (it.y - y) / m - shelfTop(DECOR[it.key]);
      if (Math.abs(lx) < t.w + 0.1 && dy > -0.22 && dy < 0.7 && (!best || !best.dy || dy < best.dy)) best = { on: it.id, y: it.y + 1, ...place(items, it, id, t, lx, 0), dy };
      return;
    }
    const m = PX_PER_M * depthScale(room, it.y) * (it.scale || 1);
    const wx = ((x - it.x) * ratio) / m, wy = ((it.y - y) / m - t.h * COS) / SIN, a = -ang(it.turn);
    const lx = wx * Math.cos(a) - wy * Math.sin(a), ly = wx * Math.sin(a) + wy * Math.cos(a);
    const over = Math.max(Math.abs(lx) / t.w, Math.abs(ly) / (t.d + 0.42));   // a drop a little high or low still lands on it
    // let go in front of its legs: down there it would be hidden, so it goes on top too
    const legs = wy < 0 && y <= it.y + 0.012 && Math.abs(((x - it.x) * ratio) / m) <= Math.max(t.w * Math.abs(Math.cos(a)), t.d * Math.abs(Math.sin(a))) * 1.05;
    if ((over <= 1.12 || legs) && (!best || it.y > best.y)) best = { on: it.id, y: it.y, ...place(items, it, id, t, lx, ly) };
  });
  return best;
}
// How much floor a piece takes: half width and half depth in the picture, in metres.
function foot(it) {
  const d = DECOR[it.key]; if (!d || d.kind !== 'floor' || d.rug || it.on) return null;
  const k = it.scale || 1;
  if (!d.views) return { a: (d.plant ? 0.16 : 0.14) * k, b: 0.05 * k };
  if (LITTLE.includes(d.type)) return { a: 0.12 * k, b: 0.04 * k };
  const v0 = d.views[0], v2 = d.views[2 % d.views.length], w = v0[7] / 120, deep = Math.max(0.2, (v2[7] / 120 - 0.438 * w) / 0.9), a = ang(it.turn), c = Math.abs(Math.cos(a)), s = Math.abs(Math.sin(a));
  return { a: ((w * c + deep * s) / 2) * 0.92 * k, b: ((w * s + deep * c) / 2) * SIN * 0.92 * k };
}
const TALL = ['stove', 'fridge', 'hutch', 'wardrobe', 'bookshelf', 'dresser', 'bigdresser', 'vanity', 'mirror', 'cabinet', 'sink', 'worktop', 'fireplace', 'sideboard', 'tvstand', 'console', 'basin', 'coatrack'];
const TUCK = ['chair', 'chair2', 'ottoman', 'petbowl', 'ladder'];        // these may slide partly under a table or against something
const LOW = ['petbowl', 'littertray', 'petbed'];                        // low things: behind something big they are lost
const area = (room, it, x, y) => {
  const f = foot(it); if (!f) return null;
  const art = HOME_ROOMS[room], m = PX_PER_M * depthScale(room, y), w = (f.a * m * art.h) / art.w, h = f.b * m;
  return [x - w, y - h, x + w, y + h];
};
export function overlap(room, item, x, y, items) {
  const A = area(room, item, x, y); if (!A) return 0;
  let worst = 0;
  const wee = DECOR[item.key]?.furniture && LITTLE.includes(DECOR[item.key].type);
  items.forEach((o) => {
    if (o.id === item.id) return;
    const B = area(room, o, o.x, o.y); if (!B) return;
    // a small thing never stands out of sight behind something big
    if ((wee || LOW.includes(DECOR[item.key]?.type)) && DECOR[o.key].furniture && !LITTLE.includes(DECOR[o.key].type) && y < o.y && y > o.y - 0.1 && (A[0] + A[2]) / 2 > B[0] && (A[0] + A[2]) / 2 < B[2]) worst = Math.max(worst, 1.5);
    const w = Math.min(A[2], B[2]) - Math.max(A[0], B[0]), h = Math.min(A[3], B[3]) - Math.max(A[1], B[1]);
    // a tall piece never stands right in front of another one and hides it
    const [front, back, F] = y > o.y ? [item, o, B] : [o, item, A];
    if (TALL.includes(DECOR[front.key]?.type) && DECOR[back.key]?.furniture && !LITTLE.includes(DECOR[back.key].type) && w > (F[2] - F[0]) * 0.14 && Math.abs(y - o.y) > 0.012 && Math.abs(y - o.y) < 0.24) worst = Math.max(worst, 1.5);
    if (w <= 0 || h <= 0) return;
    const part = (w * h) / Math.min((A[2] - A[0]) * (A[3] - A[1]), (B[2] - B[0]) * (B[3] - B[1]));
    const soft = TUCK.includes(DECOR[item.key]?.type) || TUCK.includes(DECOR[o.key]?.type) ? 0.45 : 1;
    const big = Math.min(foot(item).a, foot(o).a) > 0.28;
    worst = Math.max(worst, (part * soft) / (big ? 0.13 : 0.34));      // 1 = as close as they may stand
  });
  return worst;
}
// Two big pieces may hardly touch; something little may stand close in front of a bigger one.
const near = (room, item, x, y, items) => overlap(room, item, x, y, items) <= 1;
// Where a wall piece hangs without covering another one. full = this room has no free wall left for it.
const half = (it) => { const d = DECOR[it.key], k = it.scale || 1; return d.views ? { w: (d.views[0][7] / 240) * PX_PER_M * k, h: (d.views[0][8] / 240) * PX_PER_M * k } : { w: ((d.size || 0) / 2) * k, h: ((d.size || 0) / 2) * k }; };
// the wall a shelf needs above it, so that what stands on it is against wall too. Only the first house has a railing right over its walls.
export const headFor = (room, def) => (room === 'home' && isShelf(def) ? 0.13 : 0);
export function settleWall(room, item, x, y, items) {
  const r = HOME_ROOMS[room].h / HOME_ROOMS[room].w, A = half(item), flat = !DECOR[item.key].painting, up = (it) => (isShelf(DECOR[it.key]) ? 0.085 : 0);
  const others = items.filter((o) => o.id !== item.id && DECOR[o.key]?.kind === 'wall').map((o) => ({ x: o.x, y: o.y, ...half(o), up: up(o), k: onSide(room, o.x) ? SLANT : 1 }));
  const clear = (q) => { const k = onSide(room, q.x) ? SLANT : 1; return others.every((o) => Math.abs(o.x - q.x) >= (o.w * o.k + A.w * k) * r * 0.97 || q.y + A.h <= o.y - o.h - o.up + 0.004 || q.y - A.h - up(item) >= o.y + o.h - 0.004); };
  const head = headFor(room, DECOR[item.key]), at = (px, py) => clampToWall(room, px, py, A.h, A.w * r, flat, head), first = at(x, y);
  if (!wallsFor(room, A.w * r, A.h, flat, head).length) return { ...first, full: true };
  if (clear(first)) return first;
  let best = null;
  for (let px = 0.02; px < 0.98; px += 0.012) for (let py = 0.17; py < 0.72; py += 0.02) { const q = at(px, py), d = Math.hypot((q.x - x) * 1.8, q.y - y); if ((!best || d < best.d) && clear(q)) best = { ...q, d }; }
  return best ? { x: best.x, y: best.y } : { ...first, full: true };
}
// The nearest place to (x, y) where the piece is not standing inside another one. If the room is full it stays where it was dropped.
export function settle(room, item, x, y, items) {
  const art = HOME_ROOMS[room], ratio = art.h / art.w, f = foot(item), side = f ? (f.a * PX_PER_M * ratio) : 0.02, back = f ? f.b * PX_PER_M : 0;
  const start = clampToFloor(room, x, y, back, side);
  if (!f || near(room, item, start.x, start.y, items)) return { ...start, moved: false, full: false };
  for (let r = 1; r <= 26; r++) {
    for (let k = 0; k < 16; k++) {
      const a = (k / 16) * Math.PI * 2, q = clampToFloor(room, x + Math.cos(a) * r * 0.022, y + Math.sin(a) * r * 0.011, back, side);
      if (near(room, item, q.x, q.y, items)) return { ...q, moved: true, full: false };
    }
  }
  return { ...start, moved: false, full: true };
}

// Open floor for pets to sit on: the spots furthest from the furniture, from each other and from the corner buttons. In the room picture's fractions.
export function openFloor(room, items, count) {
  const areas = items.map((it) => area(room, it, it.x, it.y)).filter(Boolean), out = [], cand = [];
  for (let x = 0.1; x <= 0.92; x += 0.04) for (const y of [0.8, 0.85, 0.9, 0.95]) {
    const q = clampToFloor(room, x, y, 0, 0.05);
    if (Math.abs(q.y - y) > 0.02 || Math.abs(q.x - x) > 0.03 || (y > 0.84 && (x < 0.27 || x > 0.8))) continue;
    if (areas.some((r) => q.x > r[0] - 0.02 && q.x < r[2] + 0.02 && r[3] > q.y + 0.005 && r[3] - q.y < 0.17)) continue;      // behind a piece: it would be half hidden
    // hides: a pet sitting just in front of a piece covers it, so room is measured to what stands behind it too
    const gap = Math.min(0.3, ...areas.map((a) => Math.hypot(Math.max(a[0] - q.x, q.x - a[2], 0), Math.max(a[1] - q.y, (q.y - a[3]) * 0.8, 0) * 1.6)));
    cand.push({ x: q.x, y: q.y, gap });
  }
  while (out.length < count && cand.length) {
    let best = null;
    cand.forEach((c) => { const near = Math.min(0.22, ...out.map((o) => Math.hypot(o.x - c.x, (o.y - c.y) * 0.8))), v = Math.min(c.gap, 0.1) * 1.4 + near; if (!best || v > best.v) best = { ...c, v }; });
    out.push(best); cand.splice(cand.findIndex((c) => c.x === best.x && c.y === best.y), 1);
  }
  return out;
}

// ── What happens when you tap a piece (not while decorating) ──
export const USE = {
  lamp: 'light', tablelamp: 'light', nightstand: 'light', candleset: 'light', fireplace: 'light', bed: 'nap', bed2: 'nap', desk: 'prices', bookshelf: 'journal',
  fridge: 'cupboard', petbowl: 'cupboard', stove: 'bake', bath: 'wash', radio: 'radio', mantelclock: 'clock',
};
export const GLOWS = ['lamp', 'tablelamp', 'nightstand', 'candleset', 'fireplace'];
// where the light sits: metres above the floor, and how far it reaches
export const GLOW = { lamp: [1.42, 1.25], tablelamp: [0.3, 0.8], nightstand: [0.95, 0.85], candleset: [0.2, 0.55], fireplace: [0.35, 1.3] };
// where a pet can curl up: metres above the floor to the seat, how far to the side it may be, and how big it sleeps
export const PERCH = { sofa: 0.52, armchair: 0.55, wingback: 0.54, bench: 0.47, bed: 0.72, bed2: 0.76, ottoman: 0.42, petbed: 0.2, scratchpost: 0.9, rug: 0.01, rugoval: 0.01, runner: 0.01 };
export { roomKey };
