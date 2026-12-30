// Made by tools/art/btable.py: the bouquet table's loose things. Backs and fronts are separate so flowers can stand in between.
export const BENCH_BG = require('../../assets/bench/table.webp');
export const BUCKETS = [
  { back: require('../../assets/bench/bucket_cream_back.webp'), front: require('../../assets/bench/bucket_cream_front.webp') },
  { back: require('../../assets/bench/bucket_sage_back.webp'), front: require('../../assets/bench/bucket_sage_front.webp') },
  { back: require('../../assets/bench/bucket_blue_back.webp'), front: require('../../assets/bench/bucket_blue_front.webp') },
];
// x, y, w, h in the 1376x768 picture
export const RACK = { src: require('../../assets/bench/rack.webp'), x: 1001.0, y: 97.0, w: 310.5, h: 216.5 };
export const TRAY = { src: require('../../assets/bench/tray.webp'), x: 1001.0, y: 367.0, w: 346.5, h: 240.5 };
export const WRAPS = {
  plain: { back: require('../../assets/bench/wrap_kraft_back.webp'), front: require('../../assets/bench/wrap_kraft_front.webp') },
  layered: { back: require('../../assets/bench/wrap_floral_back.webp'), front: require('../../assets/bench/wrap_floral_front.webp') },
  fancy: { back: require('../../assets/bench/wrap_floral_back.webp'), front: require('../../assets/bench/wrap_floral_front.webp') },
};
