import { dayKey } from './petEffects';
import { makeRand } from './rand';

// Where wildflowers can come up across the 2402×1351 town picture (grassy pond banks, orchards, plaza trees, stream meadows).
const SPOTS = [
  [185, 520], [120, 625], [475, 552], [585, 860], [455, 985], [645, 1170],
  [880, 1140], [995, 1250], [1180, 1190], [1765, 395], [1890, 490], [1815, 605],
  [1245, 345], [885, 185], [1290, 915], [1740, 1145], [2060, 1240], [340, 1125],
];
const KINDS = ['daisy', 'poppy', 'marigold', 'petunia', 'jasmine'];
export const WILD_A_DAY = 5;

export function wildToday(now) {
  const day = dayKey(now);
  let seed = 7;
  for (const c of String(day)) seed = (seed * 31 + c.charCodeAt(0)) >>> 0;
  const rand = makeRand(seed);
  const pool = SPOTS.map((_, i) => i), out = [];
  while (out.length < WILD_A_DAY) {
    const i = pool.splice(Math.floor(rand() * pool.length), 1)[0];
    out.push({ spot: i, x: SPOTS[i][0], y: SPOTS[i][1], flower: KINDS[Math.floor(rand() * KINDS.length)] });
  }
  return out;
}
