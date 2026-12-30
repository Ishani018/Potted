import React, { useEffect, useRef, useState } from 'react';
import { Image, Text, TouchableOpacity, View } from 'react-native';
import { PIXEL_FONT } from './Pixel';
import { GRANNY } from '../engine/assets';
import Bubble from './Bubble';

// Granny Mae strolls through the town on the map, forever. Coordinates are pixels of the town picture (1670x941);
// `k` converts them to screen pixels. Tap her and she stops to say something.
// She keeps to the shop pavement, then goes round the bend and up the cobbles toward the far market.
const NODES = {
  A: [420, 660], B: [551, 592], C: [734, 508], D: [902, 430], E: [1040, 362], F: [1169, 265], G: [1244, 158],
};
const EDGES = [['A', 'B'], ['B', 'C'], ['C', 'D'], ['D', 'E'], ['E', 'F'], ['F', 'G']];
const nbrs = (n) => EDGES.filter((e) => e.includes(n)).map((e) => (e[0] === n ? e[1] : e[0]));
const SPEED = 1.15;       // base px per update
const TICK = 36;          // about 28 updates a second: she glides
const FRAME_EVERY = 3;    // a new walking frame every 3 updates (about 9 a second)
const LINES = [
  'Good evening, dear! Mind the cobbles.',
  'The marigolds at the market are lovely today.',
  'I am just off to see about some herbs.',
  'Come and see me if you have a pest in the garden.',
  'Such a nice night for a walk.',
];
const USED = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21];
const WALK_BACK = [7, 8, 9, 10, 18, 19, 20, 21];
const WALK_FRONT = [1, 2, 3, 4, 5, 6];

const FrameImg = React.memo(function FrameImg({ src, w, h, show, flip }) {
  return <Image source={src} resizeMode="contain" style={{ position: 'absolute', left: 0, top: 0, width: w, height: h, opacity: show ? 1 : 0, transform: flip ? [{ scaleX: -1 }] : undefined }} />;
});

export default function GrannyWalker({ k, z = 8, onOpen, flag }) {
  const s = useRef({ x: NODES.B[0], y: NODES.B[1], from: 'B', to: 'C', prev: 'B', dx: 1, dy: -0.3, frame: 0, talk: -1, until: 0, sub: 0 }).current;
  const [, tick] = useState(0);

  useEffect(() => {
    const iv = setInterval(() => {
      const now = Date.now();
      if (s.talk >= 0) { if (now > s.until) s.talk = -1; }
      else {
        const [tx, ty] = NODES[s.to], dx = tx - s.x, dy = ty - s.y, d = Math.hypot(dx, dy);
        if (d <= SPEED * 1.5) {                                    // reached a junction: choose the next road (mostly not straight back)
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
  const depth = 0.98;                                         // the town is drawn from high above: everything keeps its size
  const up = s.dy < -0.08;                                     // heading up the screen, away from us
  const faceLeft = s.dx < 0;
  let n, flip = false;
  if (talking) { n = [11, 12, 13, 14, 15, 16, 17][Math.floor(Date.now() / 450) % 7]; flip = faceLeft; }   // full-body frames, hands clasped, while she chats
  else if (up) n = WALK_BACK[s.frame % WALK_BACK.length];
  else { n = WALK_FRONT[s.frame % WALK_FRONT.length]; flip = faceLeft; }   // walking towards us, facing the way she goes
  const f = GRANNY[n];
  const H = 64 * depth * k, w = H * f.w / f.h;
  const left = x * k - w / 2, top = y * k - H;

  // tapping Granny opens her herbalist menu (today's balm, herb swaps); she waits while it is open
  const poke = () => { s.talk = (s.talk + 1) % LINES.length; s.until = Date.now() + 3800; tick((m) => m + 1); onOpen && onOpen(); };

  return (
    <>
      <TouchableOpacity activeOpacity={1} onPress={poke} hitSlop={{ top: 14, bottom: 8, left: 16, right: 16 }} style={{ position: 'absolute', left, top, width: w, height: H, zIndex: z }}>
        <View pointerEvents="none" style={{ position: 'absolute', left: w * 0.08, top: H * 0.92, width: w * 0.84, height: H * 0.11, borderRadius: w, backgroundColor: 'rgba(30,18,26,0.42)' }} />
        {/* all frames stay mounted; only the current one is visible, so nothing reloads between steps (no flicker) */}
        {USED.map((i) => <FrameImg key={i} src={GRANNY[i].src} w={w} h={H} show={i === n} flip={flip} />)}
      </TouchableOpacity>
      {flag && !talking && (
        <View pointerEvents="none" style={{ position: 'absolute', left: left + w / 2 - 11, top: top - 25, width: 22, height: 22, borderRadius: 11, backgroundColor: '#fbecc8', borderWidth: 2, borderColor: '#8a5a2a', alignItems: 'center', justifyContent: 'center', zIndex: 60 }}>
          <Text style={{ fontFamily: PIXEL_FONT, fontSize: 14, lineHeight: 18, color: '#b0532f' }}>!</Text>
        </View>
      )}
      {talking && <Bubble width={Math.max(230, 260 * k * 1.1)} text={LINES[s.talk]} style={{ left: x * k - Math.max(230, 260 * k * 1.1) * 0.78, top: top - Math.max(230, 260 * k * 1.1) * 0.414 - 4, zIndex: 60 }} />}
    </>
  );
}
