import React from 'react';
import { View, Image } from 'react-native';
import { TRADE_IMAGES, BOW_IMAGES } from '../engine/assets';
import { TRADE_FLOWERS } from '../constants/gameData';

// A happy customer with the very bouquet you made: the pose with plain greenery in the bag, your three flowers in it and your bow on the front.
// [picture, middle of the flowers x, y, middle of the bow x, y], as parts of the picture's width and height
const HOLDS = {
  ben: [require('../../assets/customers/poses/ben_bunch.png'), 0.68, 0.375, 0.655, 0.533],
  clara: [require('../../assets/customers/poses/clara_bunch.png'), 0.7, 0.37, 0.69, 0.503],
  finn: [require('../../assets/customers/poses/finn_bunch.png'), 0.715, 0.43, 0.68, 0.553],
  iris: [require('../../assets/customers/poses/iris_bunch.png'), 0.665, 0.42, 0.635, 0.563],
  maemae: [require('../../assets/customers/poses/maemae_bunch.png'), 0.705, 0.39, 0.69, 0.548],
  marisol: [require('../../assets/customers/poses/marisol_bunch.png'), 0.725, 0.36, 0.7, 0.493],
  nori: [require('../../assets/customers/poses/nori_bunch.png'), 0.69, 0.41, 0.685, 0.543],
  posy: [require('../../assets/customers/poses/posy_bunch.png'), 0.715, 0.47, 0.7, 0.583],
  theo: [require('../../assets/customers/poses/theo_bunch.png'), 0.67, 0.375, 0.625, 0.523],
  walt: [require('../../assets/customers/poses/walt_bunch.png'), 0.67, 0.4, 0.595, 0.553],
};
const BOW_COLOR = { ribbonRed: 'red', ribbonPink: 'pink', ribbonCream: 'cream', ribbonPinkFloral: 'pinkfloral', ribbonGreen: 'green', ribbonCreamFloral: 'creamfloral' };
const FAN = [{ i: 0, x: -0.066, y: 0, rot: '-14deg' }, { i: 2, x: 0.082, y: 0.006, rot: '14deg' }, { i: 1, x: 0.008, y: 0.014, rot: '0deg' }];

export const canHold = (customer, made) => !!HOLDS[customer] && made?.flowers?.length === 3;

// w: how wide the picture is drawn (it is 2 wide to 3 high)
export default function CustomerBouquet({ customer, made, w }) {
  const [src, fx, fy, bx, by] = HOLDS[customer], h = w * 1.5, d = w * 0.195, b = w * 0.21, bow = (BOW_IMAGES[BOW_COLOR[made.ribbon]] || [])[0];
  return (
    <View pointerEvents="none" style={{ width: w, height: h }}>
      <Image source={src} style={{ width: w, height: h }} resizeMode="contain" />
      {FAN.map((q) => {
        const f = TRADE_FLOWERS[made.flowers[q.i]];
        return f ? <Image key={q.i} source={TRADE_IMAGES[f.img]} resizeMode="contain" style={{ position: 'absolute', left: (fx + q.x) * w - d / 2, top: (fy + q.y) * h - d / 2, width: d, height: d, transform: [{ rotate: q.rot }] }} /> : null;
      })}
      {bow ? <Image source={bow} resizeMode="contain" style={{ position: 'absolute', left: bx * w - b / 2, top: by * h - b / 2, width: b, height: b }} /> : null}
    </View>
  );
}
