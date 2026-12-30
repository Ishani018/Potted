// Which pieces small things can stand on, and which things are small. (On its own, so that house.js and plot.js can both use it.)
export const LITTLE = ['tablelamp', 'teaset', 'bookpile', 'candleset', 'mantelclock', 'fruitbowl', 'radio'];
// Tops that small things can be set on: height, half width and half depth in metres, and how many fit.
export const TOPS = {
  coffeetable: { h: 0.46, w: 0.46, d: 0.24 }, roundtable: { h: 0.75, w: 0.34, d: 0.3 }, sidetable: { h: 0.6, w: 0.2, d: 0.18 }, console: { h: 0.8, w: 0.55, d: 0.12 },
  sideboard: { h: 0.82, w: 0.6, d: 0.16 }, tvstand: { h: 0.58, w: 0.65, d: 0.13 }, diningtable: { h: 0.785, w: 0.44, d: 0.38 }, dresser: { h: 1.05, w: 0.38, d: 0.12 },
  plank: { shelf: true, w: 0.44, d: 0 }, planklet: { shelf: true, w: 0.22, d: 0 },       // on the wall: fill it with small things
  bigdresser: { h: 0.88, w: 0.6, d: 0.15 }, worktop: { h: 0.9, w: 0.4, d: 0.18 }, desk: { h: 0.78, w: 0.34, d: 0.16 }, fireplace: { h: 1.06, w: 0.66, d: 0.1 },
};
export const SMALL = [...LITTLE];
export const isSmall = (def) => !!def && ((def.furniture && LITTLE.includes(def.type)) || (def.vase && def.key !== 'vase_01') || !!def.plant);
export const SIN = Math.sin(Math.PI / 9), COS = Math.cos(Math.PI / 9);       // the furniture is drawn looking down 20 degrees
export const isShelf = (def) => !!TOPS[def?.type]?.shelf;
// everybody who already has a home with you, in a flat or on your plot
export const settled = (player) => [...housed(player), ...(player.plot?.guests ?? []).map((v) => v.who)];
// everybody who already lives in one of your flats
export const housed = (player) => Object.values(player.tenants ?? {}).map((t) => t.who);
