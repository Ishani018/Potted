// What stands in each room before you have moved anything. Every piece can be moved, turned, put away or swapped, like anything else you place.
// [furniture, x, y (fractions of the room's picture; y = the middle of its foot, or of a wall piece), turn in eighths, scale]
const floor = (set) => (type, x, y, turn = 0, scale = 1) => ({ key: `f_${set}_${type}`, kind: 'floor', x, y, turn, scale });
const wall = (set) => (type, x, y, scale = 1) => ({ key: `f_${set}_${type}`, kind: 'wall', x, y, turn: 0, scale });
// a small thing standing on piece number `n` of the same list; x = how far along its top (metres)
const on = (set, type, n, x = 0) => ({ key: `f_${set}_${type}`, kind: 'floor', x: 0.5, y: 0.9, turn: 0, scale: 1, on: `s${n}`, spot: { x, y: 0 } });
const R = floor('red'), G = floor('green'), C = floor('cream'), P = floor('purple');
const wR = wall('red'), wG = wall('green'), wC = wall('cream');

const ROOMS = {
  // the first house: a place to sit by the stairs, and room to add more
  home: [R('rug', 0.545, 0.93), R('sofa', 0.545, 0.80, 0, 0.88), C('coffeetable', 0.545, 0.925), R('wingback', 0.735, 0.885, 7, 0.86), C('lamp', 0.835, 0.76), R('ottoman', 0.385, 0.95), C('bookshelf', 0.085, 0.80, 1), C('plant', 0.235, 0.80, 0, 0.9), on('cream', 'bookpile', 2, -0.2)],
  // Little Green Door
  1: [G('rug', 0.545, 0.90), G('sofa', 0.545, 0.79), C('coffeetable', 0.545, 0.925), G('lamp', 0.835, 0.75), G('plant', 0.20, 0.75), on('green', 'teaset', 2)],
  '1:kitchen': [C('worktop', 0.345, 0.74), R('sink', 0.485, 0.74), R('stove', 0.69, 0.74), wC('hood', 0.695, 0.29), wC('wallshelf', 0.265, 0.36), R('fridge', 0.822, 0.75), C('roundtable', 0.485, 0.965), C('chair', 0.365, 0.955, 1), C('chair', 0.605, 0.955, 7)],
  '1:bedroom': [G('bed', 0.60, 0.80), G('nightstand', 0.44, 0.75), G('wardrobe', 0.812, 0.75, 0, 0.82), C('rugoval', 0.46, 0.92)],
  '1:bathroom': [R('bath', 0.42, 0.78), R('basin', 0.785, 0.74), wR('bathmirror', 0.785, 0.41), R('toilet', 0.625, 0.75), R('towelrail', 0.24, 0.76), C('rugoval', 0.52, 0.92, 0, 0.75)],
  // Cream Arch
  2: [C('rug', 0.27, 0.90), C('sofa', 0.27, 0.79), C('armchair', 0.375, 0.85, 7), C('coffeetable', 0.27, 0.925), C('lamp', 0.175, 0.76), C('diningtable', 0.56, 0.90), C('chair', 0.485, 0.90, 1), C('chair', 0.635, 0.90, 7), P('plant', 0.85, 0.76), on('cream', 'fruitbowl', 5)],
  '2:kitchen': [C('hutch', 0.20, 0.76), C('worktop', 0.345, 0.74), C('sink', 0.485, 0.74), C('stove', 0.69, 0.74), wC('hood', 0.695, 0.29), C('fridge', 0.822, 0.75), C('roundtable', 0.485, 0.965), C('chair', 0.365, 0.955, 1), C('chair', 0.605, 0.955, 7)],
  '2:bedroom': [P('bed', 0.60, 0.80), P('nightstand', 0.44, 0.75), P('wardrobe', 0.812, 0.75, 0, 0.82), C('rugoval', 0.46, 0.92)],
  '2:bathroom': [C('bath', 0.42, 0.78), C('basin', 0.785, 0.74), wC('bathmirror', 0.785, 0.41), C('toilet', 0.625, 0.75), C('towelrail', 0.24, 0.76), C('rugoval', 0.52, 0.92, 0, 0.75)],
  // Grand Suite
  3: [R('sofa', 0.165, 0.80), R('coffeetable', 0.165, 0.93), R('lamp', 0.325, 0.75), R('fireplace', 0.59, 0.73), R('rug', 0.59, 0.90), R('wingback', 0.505, 0.86, 1), R('wingback', 0.675, 0.86, 7), R('diningtable', 0.84, 0.92), R('chair', 0.765, 0.92, 1), R('chair', 0.915, 0.92, 7), on('red', 'candleset', 7), on('red', 'mantelclock', 3)],
  '3:kitchen': [R('hutch', 0.20, 0.76), R('worktop', 0.345, 0.74), R('sink', 0.485, 0.74), R('stove', 0.69, 0.74), wR('hood', 0.695, 0.29), R('fridge', 0.822, 0.75), R('diningtable', 0.485, 0.965), R('chair', 0.33, 0.955, 1), R('chair', 0.64, 0.955, 7)],
  '3:bedroom': [R('bed', 0.60, 0.80), R('nightstand', 0.44, 0.75), R('wardrobe', 0.812, 0.75, 0, 0.82), C('rug', 0.46, 0.92)],
  '3:bathroom': [G('bath', 0.42, 0.78), G('basin', 0.785, 0.74), wG('bathmirror', 0.785, 0.41), G('toilet', 0.625, 0.75), G('towelrail', 0.24, 0.76), C('rugoval', 0.52, 0.92, 0, 0.75)],
  '3:library': [R('bookshelf', 0.395, 0.735), R('bookshelf', 0.50, 0.735), R('bookshelf', 0.605, 0.735), R('ladder', 0.68, 0.77, 7), R('desk', 0.775, 0.79), G('rug', 0.50, 0.90), R('wingback', 0.27, 0.84, 1), R('roundtable', 0.16, 0.86, 0, 0.7), on('red', 'tablelamp', 7)],
};

export const STARTERS = Object.fromEntries(Object.entries(ROOMS).map(([room, list]) => [room, list.map((it, i) => ({ id: `s${i}`, ...it }))]));
