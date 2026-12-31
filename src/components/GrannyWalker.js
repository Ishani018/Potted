import React, { useEffect, useRef, useState } from 'react';
import { Image, Text, TouchableOpacity, View } from 'react-native';
import { PIXEL_FONT } from './Pixel';
import { GRANNY } from '../engine/assets';
import Bubble from './Bubble';

// Granny Mae strolls along the pavements and plazas of the 2402×1351 town picture.
// Every node is in 2402×1351 town pixels and multiplied by `k`, so she stays right on the sidewalk at any zoom level.
const NODES = {
  A: [535, 526],   // pavement in front of Nursery
  B: [615, 488],   // pavement between Nursery & Adopt
  C: [692, 449],   // pavement in front of Adopt
  D: [770, 412],   // pavement in front of Florist
  E: [848, 372],   // corner by Florist
  F: [935, 326],   // upper market lane by Conservatory
  G: [1045, 260],  // upper market street
  H: [950, 415],   // cross-street top corner beside Apartments
  I: [1155, 345],  // avenue between Apartments & Café
  J: [1375, 470],  // Café terrace corner
  K: [1520, 540],  // Fountain plaza south-west walk
  L: [1325, 650],  // intersection between Apartments & My Plot
  M: [1140, 745],  // cross-street bottom corner in front of Apartments
  N: [960, 655],   // street along Apartments front steps
  O: [775, 558],   // lower market street intersection
  P: [1540, 770],  // sidewalk along My Plot fence
};
const EDGES = [
  ['A', 'B'], ['B', 'C'], ['C', 'D'], ['D', 'E'], ['E', 'F'], ['F', 'G'],
  ['E', 'H'], ['H', 'I'], ['I', 'J'], ['J', 'K'], ['J', 'L'],
  ['L', 'M'], ['M', 'N'], ['N', 'O'], ['O', 'A'], ['H', 'O'], ['L', 'P'],
];
const nbrs = (n) => EDGES.filter((e) => e.includes(n)).map((e) => (e[0] === n ? e[1] : e[0]));
const SPEED = 0.62;       // 2402×1351 town px per update — calm evening stroll
const TICK = 36;
const FRAME_EVERY = 3;
const LINES = [
  'Good evening, dear! Mind the cobbles.',
  'The marigolds at the market are lovely today.',
  'I am just off to see about some herbs.',
  'Come and see me if you have a pest in the garden.',
  'Such a nice night for a walk by the fountain.',
];
const USED = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21];
const WALK_BACK = [7, 8, 9, 10, 18, 19, 20, 21];
const WALK_FRONT = [1, 2, 3, 4, 5, 6];

const FrameImg = React.memo(function FrameImg({ src, w, h, show, flip }) {
  return <Image source={src} resizeMode="contain" style={{ position: 'absolute', left: 0, top: 0, width: w, height: h, opacity: show ? 1 : 0, transform: flip ? [{ scaleX: -1 }] : undefined }} />;
});

export default function GrannyWalker({ k, z = 14, onOpen, flag }) {
  const s = useRef({ x: NODES.C[0], y: NODES.C[1], from: 'B', to: 'C', prev: 'B', dx: 1, dy: -0.3, frame: 0, talk: -1, until: 0, sub: 0 }).current;
  const [, tick] = useState(0);

  useEffect(() => {
    const iv = setInterval(() => {
      const now = Date.now();
      if (s.talk >= 0) { if (now > s.until) s.talk = -1; }
      else {
        const [tx, ty] = NODES[s.to], dx = tx - s.x, dy = ty - s.y, d = Math.hypot(dx, dy);
        if (d <= SPEED * 1.6) {
          s.x = tx; s.y = ty;
          const opts = nbrs(s.to), fwd = opts.filter((o) => o !== s.from);
          const next = fwd.length && Math.random() < 0.92 ? fwd[Math.floor(Math.random() * fwd.length)] : opts[Math.floor(Math.random() * opts.length)];
          s.prev = s.from; s.from = s.to; s.to = next;
        } else { s.x += (dx / d) * SPEED; s.y += (dy / d) * SPEED; s.dx = dx / d; s.dy = dy / d; }
        s.sub += 1;
        if (s.sub >= FRAME_EVERY) { s.sub = 0; s.frame += 1; }
      }
      tick((n) => n + 1);
    }, TICK);
    return () => clearInterval(iv);
  }, []);

  const x = s.x, y = s.y;
  const talking = s.talk >= 0;
  const up = s.dy < -0.08;
  const faceLeft = s.dx < 0;
  let n, flip = false;
  if (talking) { n = [11, 12, 13, 14, 15, 16, 17][Math.floor(Date.now() / 450) % 7]; flip = faceLeft; }
  else if (up) n = WALK_BACK[s.frame % WALK_BACK.length];
  else { n = WALK_FRONT[s.frame % WALK_FRONT.length]; flip = faceLeft; }
  const f = GRANNY[n];
  const H = 31 * k, w = H * f.w / f.h;
  const left = x * k - w / 2, top = y * k - H;

  const poke = () => { s.talk = (s.talk + 1) % LINES.length; s.until = Date.now() + 3800; tick((m) => m + 1); onOpen && onOpen(); };

  return (
    <>
      <TouchableOpacity activeOpacity={1} onPress={poke} hitSlop={{ top: 14, bottom: 8, left: 16, right: 16 }} style={{ position: 'absolute', left, top, width: w, height: H, zIndex: z }}>
        <View pointerEvents="none" style={{ position: 'absolute', left: w * 0.08, top: H * 0.92, width: w * 0.84, height: H * 0.11, borderRadius: w, backgroundColor: 'rgba(30,18,26,0.42)' }} />
        {USED.map((i) => <FrameImg key={i} src={GRANNY[i].src} w={w} h={H} show={i === n} flip={flip} />)}
      </TouchableOpacity>
      {flag && !talking && (
        <View pointerEvents="none" style={{ position: 'absolute', left: left + w / 2 - 9 * Math.max(0.8, k * 0.7), top: top - 20 * Math.max(0.8, k * 0.7), width: 18 * Math.max(0.8, k * 0.7), height: 18 * Math.max(0.8, k * 0.7), borderRadius: 10 * Math.max(0.8, k * 0.7), backgroundColor: '#fbecc8', borderWidth: 1.8, borderColor: '#8a5a2a', alignItems: 'center', justifyContent: 'center', zIndex: 60 }}>
          <Text style={{ fontFamily: PIXEL_FONT, fontSize: Math.max(10, Math.round(11 * k * 0.8)), lineHeight: Math.max(13, Math.round(14 * k * 0.8)), color: '#b0532f' }}>!</Text>
        </View>
      )}
      {talking && <Bubble width={Math.max(200, 190 * k)} text={LINES[s.talk]} style={{ left: x * k - Math.max(200, 190 * k) * 0.78, top: top - Math.max(200, 190 * k) * 0.414 - 4, zIndex: 60 }} />}
    </>
  );
}
