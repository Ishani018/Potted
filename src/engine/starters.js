// What stands in each room before you have moved anything.
// Home starts cozy; the three apartments (1, 2, 3) start completely empty so you can furnish them yourself!
const floor = (set) => (type, x, y, turn = 0, scale = 1) => ({ key: `f_${set}_${type}`, kind: 'floor', x, y, turn, scale });
const on = (set, type, n, x = 0) => ({ key: `f_${set}_${type}`, kind: 'floor', x: 0.5, y: 0.9, turn: 0, scale: 1, on: `s${n}`, spot: { x, y: 0 } });
const R = floor('red'), C = floor('cream');

const ROOMS = {
  home: [R('rug', 0.545, 0.93), R('sofa', 0.545, 0.80, 0, 0.88), C('coffeetable', 0.545, 0.925), R('wingback', 0.735, 0.885, 7, 0.86), C('lamp', 0.835, 0.76), R('ottoman', 0.385, 0.95), C('bookshelf', 0.085, 0.80, 1), C('plant', 0.235, 0.80, 0, 0.9), on('cream', 'bookpile', 2, -0.2)],
};

export const STARTERS = Object.fromEntries(Object.entries(ROOMS).map(([room, list]) => [room, list.map((it, i) => ({ id: `s${i}`, ...it }))]));
