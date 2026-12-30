// Made by tools/art/trade.py: the scales as separate pictures, so the beam can tip and the pans can swing.
// Places are [left, top, width, height] in the 1366x768 stall picture.
export const SCALE_PARTS = {
  stand: { src: require('../../assets/homes/scale_stand.webp'), at: [582.5, 210.5, 201.5, 353.5] },
  beam: { src: require('../../assets/homes/scale_beam.webp'), at: [437.5, 105.0, 491.5, 125.0] },
  left: { src: require('../../assets/homes/scale_left.webp'), at: [355.5, 224.5, 196.5, 259.0] },
  right: { src: require('../../assets/homes/scale_right.webp'), at: [814.5, 224.5, 196.5, 259.0] },
};
export const SCALE_PIVOT = [683.0, 189.5];
export const SCALE_HOOKS = [[453.4, 218.8], [912.6, 218.8]];
