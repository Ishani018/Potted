// Rooms saved with the first furniture drawings: turn an old piece's key into the matching piece of today's set.
const T = {
  g: ['sofa', 'armchair', 'armchair', 'coffeetable', 'console', 'lamp', 'sidetable', 'tvstand', 'bookshelf', 'cabinet', 'wardrobe', 'dresser', 'desk', 'chair', 'roundtable', 'chair', 'bed', 'bed', 'nightstand', 'nightstand', 'vanity', 'mirror', 'bigdresser', 'coatrack', 'sink', 'stove', 'potrack', 'console', 'hutch', 'diningtable', 'chair', 'chair', 'fridge'],
  pr: ['sofa', 'armchair', 'coffeetable', 'bookshelf', 'lamp', 'sidetable', 'tvstand', 'mirror', 'bed', 'wardrobe', 'vanity', 'desk', 'cabinet', 'dresser', 'rug', 'sink', 'stove', 'potrack', 'fridge', 'diningtable', 'chair', 'bench', 'console', 'coatrack', 'coatrack', 'plant',
       'sofa', 'armchair', 'coffeetable', 'bookshelf', 'lamp', 'sidetable', 'tvstand', 'mirror', 'bed', 'nightstand', 'wardrobe', 'vanity', 'rug', 'cabinet', 'bigdresser', 'rug', 'sink', 'stove', 'potrack', 'fridge', 'chair', 'bench', 'console', 'plant'],
  // sharper sheets (gb/gl green, rl/rb red, pp pink); where one exists, the old piece of the same colour and type is hidden
  gb: ['bed', 'dresser', 'armchair', 'sidetable', 'cabinet', 'lamp', 'ottoman', 'tvstand', 'rug'],
  gl: ['sofa', 'armchair', 'coffeetable', 'bookshelf', 'lamp', 'sidetable', 'tvstand', 'rug'],
  rl: ['fireplace', 'window', 'armchair', 'hutch', 'armchair', 'ottoman', 'coffeetable', 'plant', 'rug', 'tvstand'],
  rb: ['bed', 'dresser', 'vanity', 'wardrobe', 'ottoman', 'lamp', 'nightstand', 'bench', 'rug'],
  pp: ['sofa', 'armchair', 'coffeetable', 'bookshelf', 'lamp', 'sidetable', 'tvstand', 'rug'],
  pk: [null, null, null, null, null, null, null, null, 'sofa', 'armchair', 'coffeetable', 'bookshelf', 'lamp', 'sidetable', 'tvstand', 'rug'],
};
// pr numbering skips 39 and 42 (pieces that stuck together), so its list above runs 1-38 then 40-41 then 43-50
const PR_NUMS = [...Array(38).keys()].map((i) => i + 1).concat([40, 41], [...Array(8).keys()].map((i) => i + 43));
const typeOf = (key) => {
  const [pre, num] = key.split('_'); const n = Number(num);
  if (pre === 'pr') return T.pr[PR_NUMS.indexOf(n)];
  return T[pre][n - 1];
};
const NEW_SETS = { gb: 'green', gl: 'green', rl: 'red', rb: 'red', pp: 'pink' };
const setOf = (f) => (NEW_SETS[f.key.split('_')[0]] || (f.key.startsWith('g_') ? 'green' : f.key.startsWith('pk_') ? 'pink' : Number(f.key.split('_')[1]) <= 26 ? 'purple' : 'red'));

const VIEW = { front: 0, left: 1, right: 7, side: 2 };
export function modernItem(it) {
  if (!it || !it.key) return null;
  const rot = /^rot_(\w+?)_(front|left|right|side)$/.exec(it.key);
  if (rot) return { ...it, key: `f_green_${rot[1]}`, turn: VIEW[rot[2]] };
  if (!/^(g|pr|pk|gb|gl|rl|rb|pp)_\d+$/.test(it.key)) return it;
  const type = typeOf(it.key), set = setOf(it);
  if (!type) return null;
  const wall = type === 'potrack' || type === 'window';
  return { ...it, key: `f_${set === 'pink' ? 'cream' : set}_${type}`, kind: wall ? 'wall' : 'floor', turn: 0, flip: false };
}
export function modernRooms(rooms = {}) {
  const out = {};
  Object.keys(rooms).forEach((k) => { out[k] = (rooms[k] || []).map(modernItem).filter(Boolean); });
  return out;
}
