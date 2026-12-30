// The free wall in every room, clear of doors, windows, curtains and beams: [left, right, top, bottom] in fractions of the room picture.
// side = the wall that runs toward us on the left; only pictures hang there, drawn at a slant.
const T = 0.235, B = 0.53;
const BEDROOM = [[0.15, 0.222, T, B], [0.15, 0.53, T, 0.325], [0.365, 0.537, T, B], [0.775, 0.85, T, B]];
const KITCHEN = [[0.15, 0.392, T, B], [0.568, 0.85, T, B]];
const BATHROOM = [[0.15, 0.528, T, B], [0.682, 0.85, T, B]];
export const WALL_SPOTS = {
  home: [[0.004, 0.122, 0.2, 0.55, 'side'], [0.15, 0.295, 0.155, 0.275], [0.445, 0.62, 0.515, 0.585], [0.475, 0.615, 0.53, 0.72]],
  1: [[0.15, 0.222, T, B], [0.15, 0.652, T, 0.335], [0.442, 0.652, T, B], [0.65, 0.85, T, 0.315], [0.808, 0.85, T, B]],
  2: [[0.105, 0.143, T, B], [0.349, 0.408, T, B], [0.349, 0.541, T, 0.305], [0.499, 0.541, T, B], [0.562, 0.595, T, B], [0.815, 0.892, T, B]],
  3: [[0.212, 0.313, T, 0.315], [0.334, 0.355, T, B], [0.55, 0.58, T, B], [0.604, 0.632, T, B], [0.83, 0.896, T, B]],
  '1:bedroom': BEDROOM, '2:bedroom': BEDROOM, '3:bedroom': BEDROOM,
  '1:kitchen': KITCHEN, '2:kitchen': KITCHEN, '3:kitchen': KITCHEN,
  '1:bathroom': BATHROOM, '2:bathroom': BATHROOM, '3:bathroom': BATHROOM,
  '3:library': [[0.15, 0.198, T, B], [0.342, 0.658, T, B], [0.802, 0.85, T, B]],
};
export const SLANT = 0.62;                       // how narrow a picture looks on the side wall
export const onSide = (room, x) => (WALL_SPOTS[room] ?? []).some((s) => s[4] && x < s[1]);
// The places a piece this big fits into (halves in fractions of the picture).
// head = free wall it needs above it as well (a shelf, for the things on it).
export const wallsFor = (room, halfW, halfH, flat, head = 0) => (WALL_SPOTS[room] ?? []).filter((s) => (s[4] ? !flat && halfW * 2 * SLANT <= s[1] - s[0] : halfW * 2 <= s[1] - s[0]) && halfH * 2 + head <= s[3] - s[2]);
