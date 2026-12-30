import { HOME_ROOMS } from './homes';
import { WALL_SPOTS, SLANT, wallsFor } from './wallSpots';

// Where the floor and walls are in each room's picture (fractions of the picture). `room` is a key of HOME_ROOMS.
const geo = (room) => HOME_ROOMS[room] || HOME_ROOMS['1'];
const HOR = 322 / 768;                         // the eye's height: things shrink toward this line

// How big a piece is at depth y: true perspective, 1 at the middle of the floor.
export const PX_PER_M = 210 / 768;             // one metre there, as a fraction of the picture's height
export function depthScale(room, y) {
  return Math.max(0.6, Math.min(1.25, (y - HOR) / (0.832 - HOR))) * 0.94;
}

// Keep a floor piece inside the room. behind = how far its back reaches above its middle, side = half its width (fractions of the picture).
export function clampToFloor(room, x, y, behind = 0, side = 0.02) {
  const g = geo(room);
  const yy = Math.max(g.back + 0.005 + behind, Math.min(0.985, y));
  const t = Math.min(1, (yy - g.back) / Math.max(0.001, g.side - g.back));
  const xmin = g.bl * (1 - t) + side, xmax = g.br + (1 - g.br) * t - side;
  const xx = xmin > xmax ? 0.5 : Math.max(xmin, Math.min(xmax, x));
  // something built in (the stairs at home) already stands on part of the floor: step in front of it, or beside it if that is nearer
  if (g.block && yy < g.block[2] + behind && xx + side > g.block[0] && xx - side < g.block[1]) {
    const down = g.block[2] + behind - yy, right = g.block[1] + side - xx;
    if (right < down && g.block[1] + side <= xmax) return { x: g.block[1] + side, y: yy };
    return { x: xx, y: Math.min(0.985, g.block[2] + behind) };
  }
  return { x: xx, y: yy };
}

// Wall pieces hang on free wall, never over a door or a window: the nearest place the piece fits. flat = it may not hang on the slanted side wall.
export function clampToWall(room, x, y, halfH = 0, halfW = 0.03, flat = true, head = 0) {
  const mid = (lo, hi, v) => (lo > hi ? (lo + hi) / 2 : Math.max(lo, Math.min(hi, v)));
  let best = null, spots = wallsFor(room, halfW, halfH, flat, head);
  if (!spots.length) spots = [...(WALL_SPOTS[room] ?? WALL_SPOTS['1'])].filter((s) => !s[4]).sort((a, b) => (b[1] - b[0]) * (b[3] - b[2]) - (a[1] - a[0]) * (a[3] - a[2])).slice(0, 1);
  spots.forEach((s) => {
    const w = s[4] ? halfW * SLANT : halfW, q = { x: mid(s[0] + w, s[1] - w, x), y: mid(s[2] + halfH + head, s[3] - halfH, y) }, d = Math.hypot((q.x - x) * 1.8, q.y - y);
    if (!best || d < best.d) best = { ...q, d };
  });
  return { x: best.x, y: best.y };
}
