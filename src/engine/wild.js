import { dayKey } from './petEffects';
import { makeRand } from './rand';

// Where wildflowers can come up in the town (pixels of the town picture), and what grows there today.
const SPOTS = [[150, 170], [345, 160], [100, 425], [205, 625], [215, 850], [330, 895], [415, 800], [505, 720], [860, 730], [975, 905], [1120, 620], [1070, 830], [1150, 480], [1085, 270], [1160, 170], [1320, 180], [1395, 190], [1250, 80]];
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
