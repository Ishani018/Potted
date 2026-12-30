import { FURN as FURNITURE } from './furniture';
import { PAINTING_IMAGES } from './assets';
import { PX_PER_M } from './aptGeometry';

// Everything you can put in a room of a flat. kind: 'floor' (stands on the floor, y = the middle of its foot),
// 'hang' (hangs from the ceiling beams) or 'wall' (hangs on the wall). size = height as a fraction of the room picture.
const PLANTS = ['daisy', 'snapdragon', 'poppy', 'marigold', 'peony', 'hydrenga', 'rose'];
const HANGERS = ['stringofpearls', 'Philodendron', 'jasmine', 'petunia', 'Bougainvillea'];

export const DECOR = {};
PLANTS.forEach((k) => { DECOR['p_' + k] = { key: 'p_' + k, kind: 'floor', size: 0.2, plant: true, plantKey: k }; });
HANGERS.forEach((k) => { DECOR['h_' + k] = { key: 'h_' + k, kind: 'hang', size: 0.23, hang: true, plantKey: k }; });
Object.keys(PAINTING_IMAGES).forEach((k) => { DECOR['w_' + k] = { key: 'w_' + k, kind: 'wall', img: PAINTING_IMAGES[k], size: 0.17, painting: k }; });

// Furniture: every piece in four colours, drawn from eight sides (engine/furniture.js).
export const COLOURS = [
  { id: 'green', dot: '#7f9f6b' }, { id: 'purple', dot: '#9a86b8' }, { id: 'red', dot: '#b9534a' }, { id: 'cream', dot: '#efdcc0' },
];
const WALL = ['window', 'potrack', 'bathmirror', 'hood', 'wallshelf', 'plank', 'planklet'], FLAT = ['rug', 'rugoval', 'runner'];
Object.keys(FURNITURE).forEach((set) => Object.keys(FURNITURE[set]).forEach((type) => {
  const key = `f_${set}_${type}`, wall = WALL.includes(type);
  DECOR[key] = { key, kind: wall ? 'wall' : 'floor', furniture: true, set, type, rug: FLAT.includes(type), views: FURNITURE[set][type] };
}));

// Empty vases and planters. m = height in metres.
const VASES = {
  vase_01: { img: require('../../assets/stands2/vase_01.webp'), w: 205, h: 420, m: 0.9 },
  vase_02: { img: require('../../assets/stands2/vase_02.webp'), w: 257, h: 238, m: 0.38 },
  vase_03: { img: require('../../assets/stands2/vase_03.webp'), w: 249, h: 253, m: 0.4 },
  vase_04: { img: require('../../assets/stands2/vase_04.webp'), w: 213, h: 306, m: 0.55 },
  vase_05: { img: require('../../assets/stands2/vase_05.webp'), w: 305, h: 253, m: 0.4 },
  vase_06: { img: require('../../assets/stands2/vase_06.webp'), w: 241, h: 261, m: 0.45 },
  vase_07: { img: require('../../assets/stands2/vase_07.webp'), w: 229, h: 314, m: 0.6 },
  vase_08: { img: require('../../assets/stands2/vase_08.webp'), w: 340, h: 180, m: 0.28 },
};
Object.keys(VASES).forEach((k) => { const v = VASES[k]; DECOR[k] = { key: k, kind: 'floor', img: v.img, vase: true, aspect: v.w / v.h, size: v.m * PX_PER_M }; });

// What a potted plant stands on. w = its width as a share of the plant's, ratio = height / width.
export const STANDS = {
  pedestal: { img: require('../../assets/stands2/pedestal.webp'), w: 0.44, ratio: 418 / 201 },
  column: { img: require('../../assets/stands2/column.webp'), w: 0.42, ratio: 435 / 189 },
  iron: { img: require('../../assets/stands2/iron.webp'), w: 0.48, ratio: 411 / 222 },
};
export const STAND_ORDER = ['pedestal', 'column', 'iron', 'none'];
export const standOf = (item) => (item.stand === 'none' ? 'none' : (STAND_ORDER.includes(item.stand) ? item.stand : 'pedestal'));

// The decorating tray. Furniture tabs show one colour at a time.
const has = (list) => (d, set) => d.furniture && d.set === set && list.includes(d.type);
export const DECOR_TABS = [
  { id: 'paper', label: 'Wallpaper', paper: true, match: () => false },
  { id: 'living', label: 'Living', furniture: true, match: has(['sofa', 'armchair', 'wingback', 'rocker', 'ottoman', 'bench', 'coffeetable', 'sidetable', 'roundtable', 'console', 'sideboard', 'tvstand', 'fireplace', 'chair', 'chair2', 'lamp', 'rug', 'rugoval', 'runner', 'window']) },
  { id: 'bedroom', label: 'Bedroom', furniture: true, match: has(['bed', 'bed2', 'nightstand', 'wardrobe', 'dresser', 'bigdresser', 'vanity', 'mirror', 'bench']) },
  { id: 'kitchen', label: 'Kitchen', furniture: true, match: has(['stove', 'sink', 'fridge', 'hutch', 'diningtable', 'chair', 'chair2', 'potrack', 'cabinet', 'worktop', 'hood', 'wallshelf']) },
  { id: 'bathroom', label: 'Bathroom', furniture: true, match: has(['bath', 'toilet', 'basin', 'bathmirror', 'towelrail', 'cabinet', 'wallshelf']) },
  { id: 'library', label: 'Study', furniture: true, match: has(['bookshelf', 'ladder', 'desk', 'cabinet', 'coatrack', 'chair', 'wingback', 'roundtable']) },
  { id: 'little', label: 'Little things', furniture: true, match: (d, set) => d.vase || has(['plank', 'planklet', 'tablelamp', 'teaset', 'bookpile', 'candleset', 'mantelclock', 'fruitbowl', 'radio', 'plant'])(d, set) },
  { id: 'pets', label: 'Pets', furniture: true, match: has(['petbed', 'petbowl', 'littertray', 'scratchpost']) },
  { id: 'plants', label: 'Plants', match: (d) => d.plant || d.hang },
  { id: 'wall', label: 'Pictures', match: (d) => !!d.painting },
];

// where a new item first appears (fractions of the room picture)
export const DECOR_START_Y = { floor: 0.86, hang: 0.3, wall: 0.38 };
export const HANG_Y = [0.2, 0.5];
