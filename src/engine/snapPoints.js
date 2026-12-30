import { projectPoint, projectSize } from './project';
import { GARDEN_BASE } from './gardens';

// Base resolution the snap coordinates were designed against
const BASE_W = 1376;
const BASE_H = 768;

// Project an authored point to screen space, matching resizeMode="cover" on the
// background image (so overlays line up with background features regardless of
// container aspect ratio).
export function scalePoint(rawX, rawY, screenWidth, screenHeight) {
  return projectPoint(rawX, rawY, screenWidth, screenHeight);
}

// Returns array of { id, x, y } for the given room and type, projected to screen
export function getSnapPoints(room, type, screenWidth, screenHeight) {
  const raw = rawPoints(room, type);
  return raw.map((pt) => {
    const p = projectPoint(pt.x, pt.y, screenWidth, screenHeight);
    return { id: pt.id, x: p.x, y: p.y, wire: pt.wire ? projectSize(pt.wire, screenWidth, screenHeight) : 0,
      ...(type === 'hanging' ? { hookY: p.y, unit: projectSize(1, screenWidth, screenHeight), up: Math.min(0, 9 - (pt.wire || 0)), down: LOWEST[GARDEN_BASE[room] ?? room] - pt.y } : null) };
  });
}

// How low a hanging pot may hang in each garden (the top of the pot, in base pixels).
const LOWEST = { 2: 300, 3: 180 };

// Where a pot hangs: its hook, plus the extra wire (`drop`, in base pixels; negative = pulled up higher) that its slot remembers.
export function hungPoint(pt, drop = 0) {
  const d = Math.max(pt.up, Math.min(pt.down, drop || 0));
  return { ...pt, y: pt.hookY + d * pt.unit, wire: pt.wire + d * pt.unit, drop: Math.round(d) };
}
// The hook nearest to a finger, with the pot hanging at the finger's height.
export function hangOn(hooks, x, y, reach = Infinity) {
  let best = null;
  for (const pt of hooks) if (!best || Math.abs(pt.x - x) < Math.abs(best.x - x)) best = pt;
  if (!best || Math.abs(best.x - x) > reach) return null;
  return hungPoint(best, (y - best.hookY) / best.unit);
}

// A flat's garden uses the places of the garden it is laid out like, under its own ids: r1_p3 becomes r6_p3.
function rawPoints(room, type) {
  const base = GARDEN_BASE[room] ?? room, pts = RAW_SNAP_POINTS[base]?.[type] ?? [];
  return base === room ? pts : pts.map((pt) => ({ ...pt, id: pt.id.replace(/^r\d/, `r${room}`) }));
}

// Raw snap coordinates — anchor: bottom-center for pots, top-center for hanging
const RAW_SNAP_POINTS = {
  1: {
    // the greenhouse: five pots along the planting bench under the windows, two on each low bench in front
    potted: [
      { id: 'r1_p1', x: 235, y: 416 },
      { id: 'r1_p2', x: 462, y: 416 },
      { id: 'r1_p3', x: 688, y: 416 },
      { id: 'r1_p4', x: 914, y: 416 },
      { id: 'r1_p5', x: 1141, y: 416 },
      { id: 'r1_p6', x: 200, y: 562 },
      { id: 'r1_p7', x: 402, y: 562 },
      { id: 'r1_p8', x: 974, y: 562 },
      { id: 'r1_p9', x: 1176, y: 562 },
    ],
    hanging: [],
  },
  2: {
    // the balcony: iron hooks under the pergola, in turn on the far beam (hanging low) and the near beam (hanging high)
    potted: [],
    hanging: [
      { id: 'r2_h1', x: 326, y: 196, wire: 78 },
      { id: 'r2_h2', x: 387, y: 84, wire: 26 },
      { id: 'r2_h3', x: 516, y: 196, wire: 78 },
      { id: 'r2_h4', x: 645, y: 84, wire: 26 },
      { id: 'r2_h5', x: 774, y: 196, wire: 78 },
      { id: 'r2_h6', x: 903, y: 84, wire: 26 },
      { id: 'r2_h7', x: 1032, y: 196, wire: 78 },
      { id: 'r2_h8', x: 1161, y: 84, wire: 26 },
    ],
  },
  3: {
    // the sunroom: five pots along the sill, four on each plant stand, four baskets on the beam
    potted: [
      { id: 'r3_p1', x: 344, y: 415 },
      { id: 'r3_p2', x: 516, y: 397 },
      { id: 'r3_p3', x: 688, y: 397 },
      { id: 'r3_p4', x: 860, y: 397 },
      { id: 'r3_p5', x: 1032, y: 415 },
      { id: 'r3_p6', x: 98, y: 432 },
      { id: 'r3_p7', x: 216, y: 432 },
      { id: 'r3_p8', x: 98, y: 606 },
      { id: 'r3_p9', x: 216, y: 606 },
      { id: 'r3_p10', x: 1160, y: 432 },
      { id: 'r3_p11', x: 1278, y: 432 },
      { id: 'r3_p12', x: 1160, y: 606 },
      { id: 'r3_p13', x: 1278, y: 606 },
    ],
    hanging: [
      { id: 'r3_h1', x: 430, y: 96, wire: 9 },
      { id: 'r3_h2', x: 602, y: 96, wire: 9 },
      { id: 'r3_h3', x: 774, y: 96, wire: 9 },
      { id: 'r3_h4', x: 946, y: 96, wire: 9 },
    ],
  },
};

// ──────────────────────────────────────────────────────────────────────────────
// ROOM 1 — WATERING CAN rest position (anchor: center of can image)
// ──────────────────────────────────────────────────────────────────────────────
// Where the watering can sits when NOT being dragged.
// x = 1235 → near the right edge.  Decrease to move left.
// y = 280  → upper area.           Increase to move down.
// ──────────────────────────────────────────────────────────────────────────────
// ──────────────────────────────────────────────────────────────────────────────
// WATERING CAN rest positions (anchor: the middle of the can's foot)
// Increase x to move right, increase y to move down.
// ──────────────────────────────────────────────────────────────────────────────
export const WATERING_CAN_POSITIONS = {
  // every garden has one low stool for it: this is where its foot stands on the seat
  1: { x: 688, y: 672 },
  2: { x: 396, y: 633 },
  3: { x: 977, y: 601 }
};

// ──────────────────────────────────────────────────────────────────────────────
// ROOM 2 — FLOOR SEED BAG SLOTS (anchor: center of bag)
// Arranged as 2 rows × 3, clustered bottom-left.
//   Back row  (slots 1-3): higher up, smaller y.
//   Front row (slots 4-6): lower & nudged right so bags interlock like a pile.
// y = floor level (increase to move DOWN). x = horizontal (increase to move RIGHT).
// ──────────────────────────────────────────────────────────────────────────────
// The rooms were rearranged, so an older save can hold pots on places that are gone.
// Move those to a free place that takes the same kind of pot; if there is none, the plant's seed goes back in the bag.
export function rehomePots(slots = {}, inventory = []) {
  const places = { potted: [], hanging: [] };
  for (const room of [1, 2, 3]) {
    for (const type of ['potted', 'hanging']) {
      for (const pt of RAW_SNAP_POINTS[room]?.[type] ?? []) places[type].push({ id: pt.id, room });
    }
  }
  const known = new Set([...places.potted, ...places.hanging].map((p) => p.id));
  for (const room of [4, 5, 6]) for (const type of ['potted', 'hanging']) for (const pt of rawPoints(room, type)) known.add(pt.id);
  const lost = Object.keys(slots).filter((id) => /^r[1-6]_[ph]\d+$/.test(id) && !known.has(id));
  if (!lost.length) return { slots, inventory };
  const next = { ...slots }, bag = [...inventory];
  for (const id of lost) {
    const slot = next[id];
    delete next[id];
    if (!slot?.hasPot && !slot?.flowerKey) continue;
    const type = id.includes('_h') ? 'hanging' : 'potted';
    const free = places[type].filter((p) => !next[p.id]?.hasPot && !next[p.id]?.flowerKey).sort((a, b) => (b.room === slot.room) - (a.room === slot.room))[0];
    if (free) next[free.id] = { ...slot, slotId: free.id, room: free.room };
    else if (slot.flowerKey) bag.push({ id: `inv_back_${id}`, flowerKey: slot.flowerKey });
  }
  return { slots: next, inventory: bag };
}

export const FLOOR_SILL_POINTS = {
  2: [
    { id: 'r2_sill_1', x: 370, y: 661 },
    { id: 'r2_sill_2', x: 469, y: 661 },
    { id: 'r2_sill_3', x: 568, y: 661 },
    { id: 'r2_sill_4', x: 321, y: 710 },
    { id: 'r2_sill_5', x: 420, y: 710 },
    { id: 'r2_sill_6', x: 518, y: 710 },
  ],
};

// Room 2 decor positions
export const DECOR_POSITIONS = {
  room2: {
    photoFrame: { x: 1093, y: 130 },
  },
};

// ──────────────────────────────────────────────────────────────────────────────
// ROOM 1 — DRAGGABLE POT SOURCE on the window sill (anchor: bottom-center)
// ──────────────────────────────────────────────────────────────────────────────
// This is the "infinite pot" the user drags FROM to place pots on shelves.
// x = 100  → near the left edge.  Increase to move right.
// y = 348  → on the sill ledge.   Increase to move down.
// ──────────────────────────────────────────────────────────────────────────────
// ──────────────────────────────────────────────────────────────────────────────
// DRAGGABLE POT SOURCE positions (anchor: bottom-center)
// Room 1: empty pot on window sill (infinite source)
// Room 2: hanging pot on stool (infinite source)
// Increase x to move right, increase y to move down.
// ──────────────────────────────────────────────────────────────────────────────
export const POT_SOURCE_POSITIONS = {
  1: { x: 741, y: 702 },   // greenhouse: floor, right of the seed bags
  2: { x: 214, y: 653 },   // balcony: floor by the door
  3: { x: 247, y: 661 },   // sunroom: floor, left
};

// Hanging-pot source (stool) for rooms with hooks AND a separate shelf pot
// source. Room 2 uses POT_SOURCE_POSITIONS[2] for its only (hanging) pot.
export const HANGING_POT_SOURCE_POSITIONS = {
  3: { x: 247, y: 726 },   // sunroom: floor, below the pot
};

export const SNAP_RADIUS = 40;

// ──────────────────────────────────────────────────────────────────────────────
// ROOM 1 — WINDOW SILL seed bag slots (anchor: center of bag)
// ──────────────────────────────────────────────────────────────────────────────
// These are where seed bags sit on the window sill (up to 4 bags).
// All share the same y = 275 (vertical position on the ledge).
// x values are spaced ~130 px apart. Decrease gap to pack tighter.
//
// ALSO: the Ghost Bag (pulsing hint) uses sill_1's position.
//       It's hardcoded in GardenScreen.js line ~203 as projectPoint(190, 275).
//       If you change sill_1 here, update GardenScreen.js too!
// ──────────────────────────────────────────────────────────────────────────────
const RAW_SILL_POINTS = [
  { id: 'sill_1', x: 132, y: 694 },
  { id: 'sill_2', x: 247, y: 694 },
  { id: 'sill_3', x: 362, y: 694 },
  { id: 'sill_4', x: 477, y: 694 },
  { id: 'sill_5', x: 593, y: 694 },
];

export function getSillPoints(screenWidth, screenHeight) {
  return RAW_SILL_POINTS.map((pt) => {
    const p = projectPoint(pt.x, pt.y, screenWidth, screenHeight);
    return { id: pt.id, x: p.x, y: p.y };
  });
}

// Ordered list of storage-bag slot IDs for a room (room 1 = window sill,
// room 2 = floor bags). Used to find the first free spot when buying a seed.
export function getSillSlotIds(room) {
  if (room === 2) return (FLOOR_SILL_POINTS[2] ?? []).map((p) => p.id);
  if (room === 1) return RAW_SILL_POINTS.map((p) => p.id);
  return [];
}

