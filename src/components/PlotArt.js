import React, { useEffect, useRef } from 'react';
import { View, Image, Animated, Easing } from 'react-native';
import { U, COLS, ROWS, TOP, GROUND, BLOCKS, SHELL, WALLS, ROOFS, PLOT_ART, THIN, roofBox, defOf, sizeOf, boxOf, gridOf } from '../engine/plot';
import { TOPS } from '../engine/house';
import PottedArt, { pottedLayout } from './PottedArt';
import HangingArt, { hangingBox } from './HangingArt';

const at = (left, top, width, height, more) => ({ position: 'absolute', left, top, width, height, ...more });
// a piece of a repeating picture, always lined up with the squares of the world, so neighbouring pieces join without a seam
const Cut = ({ src, x, y, w, h, pw, ph, ox = 0, oy = 0 }) => (
  <View style={at(x, y, w, h, { overflow: 'hidden' })}><Image source={src} resizeMode="stretch" style={at(-ox - 0.5, -oy - 0.5, pw + 1, ph + 1)} /></View>
);
// Join equal squares into as few boxes as possible; a box never crosses the edge of the repeating picture (nc x nr squares).
function boxes(cells, nc, nr) {
  const left = { ...cells }, out = [];
  Object.keys(left).map((k) => k.split(',').map(Number)).sort((a, b) => a[1] - b[1] || a[0] - b[0]).forEach(([c, r]) => {
    const id = left[`${c},${r}`]; if (!id) return; let w = 1, h = 1;
    while ((c + w) % nc && left[`${c + w},${r}`] === id) w++;
    const row = (q) => { for (let i = 0; i < w; i++) if (left[`${c + i},${q}`] !== id) return false; return true; };
    while ((r + h) % nr && row(r + h)) h++;
    for (let i = 0; i < w; i++) for (let j = 0; j < h; j++) delete left[`${c + i},${r + j}`];
    out.push({ id, c, r, w, h });
  });
  return out;
}
// runs of squares along a line where test() holds
function runs(n, m, test, max = 16) { const out = []; for (let j = 0; j < m; j++) { let s = -1; for (let i = 0; i <= n; i++) { const on = i < n && test(i, j); if (on && s < 0) s = i; if (s >= 0 && (!on || (i % max === 0 && i > s))) { out.push([s, i, j]); s = on ? i : -1; } } } return out; }

const pic = (list, id) => list.find((q) => q.id === id) ?? list[0];
export const WallLayer = React.memo(function WallLayer({ walls, blocks, roofs }) {
  const g = gridOf({ walls, blocks: Object.fromEntries(Object.entries(blocks).filter(([, v]) => v !== 'platform' && v !== 'deck')), roofs, items: [] }), behind = (c, r) => !!walls[`${c},${r}`] && !g.hard(c, r);
  return (
    <>
      {boxes(walls, 8, 56).flatMap((b) => { const q = pic(WALLS, b.id), ph = q.tall ?? 175, out = []; for (let r = b.r; r < b.r + b.h;) { const oy = (r * U) % ph, h = Math.min(ph - oy, (b.r + b.h - r) * U); out.push(<Cut key={`${b.c},${r}`} src={q.src} x={b.c * U} y={TOP + r * U} w={b.w * U + 1} h={h + 1} pw={200} ph={ph} ox={(b.c % 8) * U} oy={oy} />); r += h / U; } return out; })}
      {/* the shade a beam throws on the wall under it, and a post on the wall beside it */}
      {runs(COLS, ROWS, (c, r) => behind(c, r) && g.hard(c, r - 1)).map(([a, b, r]) => <Image key={`s${a},${r}`} source={PLOT_ART.shade} resizeMode="stretch" style={at(a * U, TOP + r * U, (b - a) * U, 20)} />)}
      {runs(ROWS, COLS, (r, c) => behind(c, r) && g.hard(c - 1, r), 99).map(([a, b, c]) => <Image key={`v${a},${c}`} source={PLOT_ART.shadeV} resizeMode="stretch" style={at(c * U, TOP + a * U, 14, (b - a) * U)} />)}
      {/* a papered bit of wall that ends in the open has an edge */}
      {runs(COLS, ROWS + 1, (c, r) => behind(c, r) !== behind(c, r - 1) && !g.hard(c, r) && !g.hard(c, r - 1)).map(([a, b, r]) => <Cut key={`h${a},${r}`} src={PLOT_ART.eh} x={a * U} y={TOP + r * U - 3} w={(b - a) * U} h={6} pw={400} ph={6} ox={(a % 16) * U} />)}
      {runs(ROWS, COLS + 1, (r, c) => behind(c, r) !== behind(c - 1, r) && !g.hard(c, r) && !g.hard(c - 1, r), 99).map(([a, b, c]) => <Cut key={`w${a},${c}`} src={PLOT_ART.ev} x={c * U - 3} y={TOP + a * U} w={6} h={(b - a) * U} pw={6} ph={450} oy={0} />)}
      {/* boards on the ground indoors */}
      {runs(COLS, 1, (c) => behind(c, ROWS - 1)).map(([a, b]) => <Cut key={`g${a}`} src={PLOT_ART.lip} x={a * U} y={GROUND - 1} w={(b - a) * U} h={9} pw={400} ph={9} ox={(a % 16) * U} />)}
    </>
  );
});
export const BlockLayer = React.memo(function BlockLayer({ blocks, roofs }) {
  const real = Object.fromEntries(Object.entries(blocks).filter(([, v]) => !THIN.includes(v) && v !== 'platform' && v !== 'deck')), id = (c, r) => real[`${c},${r}`], g = gridOf({ blocks, roofs, items: [], walls: {} });
  return (
    <>
      {boxes(real, 8, 8).map((b) => <Cut key={`${b.c},${b.r}`} src={(b.id === 'shell' ? SHELL : pic(BLOCKS, b.id)).src} x={b.c * U} y={TOP + b.r * U} w={b.w * U + 1} h={b.h * U + 1} pw={200} ph={200} ox={(b.c % 8) * U} oy={(b.r % 8) * U} />)}
      {runs(COLS, ROWS, (c, r) => !!id(c, r) && (!g.hard(c, r - 1) || (r === ROWS - 1 && id(c, r) === 'shell' && id(c, r - 1) !== 'shell'))).map(([a, b, r]) => <Cut key={`l${a},${r}`} src={PLOT_ART.lip} x={a * U} y={TOP + r * U} w={(b - a) * U} h={9} pw={400} ph={9} ox={(a % 16) * U} />)}
      {runs(COLS, ROWS + 1, (c, r) => id(c, r) !== id(c, r - 1)).map(([a, b, r]) => <Cut key={`h${a},${r}`} src={PLOT_ART.eh} x={a * U - 1} y={TOP + r * U - 3} w={(b - a) * U + 2} h={6} pw={402} ph={6} ox={(a % 16) * U} />)}
      {runs(ROWS, COLS + 1, (r, c) => id(c, r) !== id(c - 1, r), 99).map(([a, b, c]) => <Cut key={`v${a},${c}`} src={PLOT_ART.ev} x={c * U - 3} y={TOP + a * U - 1} w={6} h={(b - a) * U + 2} pw={6} ph={452} />)}
      {Object.keys(blocks).filter((k) => ['ladder', 'platform', 'deck'].includes(blocks[k])).map((k) => { const [c, r] = k.split(',').map(Number); return <Image key={k} source={PLOT_ART[blocks[k]]} resizeMode="stretch" style={at(c * U - 0.5, TOP + r * U - 0.2, U + 1, U + 0.4)} />; })}
      {/* a balcony is carried by a bracket on the wall it comes out of */}
      {runs(COLS, ROWS, (c, r) => blocks[`${c},${r}`] === 'deck', 99).flatMap(([a, b, r]) => [[a, 1], [b - 1, -1]].filter(([c, s]) => !!id(c - s, r + 1)).map(([c, s]) => <Image key={`d${c},${r},${s}`} source={PLOT_ART.brace} resizeMode="stretch" style={at(s > 0 ? a * U : b * U - Math.min(50, (b - a) * U), TOP + r * U + 10, Math.min(50, (b - a) * U), Math.min(45.8, (b - a) * 23), { transform: [{ scaleX: s }] })} />))}
    </>
  );
});
// pillars, behind the furniture: a shaft, with a cap and a foot at its ends
export const PillarLayer = React.memo(function PillarLayer({ blocks }) {
  const list = Object.keys(blocks).filter((k) => blocks[k] === 'pillar').map((k) => k.split(',').map(Number)), is = (c, r) => blocks[`${c},${r}`] === 'pillar';
  return list.map(([c, r]) => (
    <React.Fragment key={`${c},${r}`}>
      <Image source={PLOT_ART.pillar} resizeMode="stretch" style={at(c * U, TOP + r * U - 0.2, U, U + 0.4)} />
      {!is(c, r - 1) && <Image source={PLOT_ART.pillarTop} resizeMode="stretch" style={at(c * U, TOP + r * U, U, 10)} />}
      {!is(c, r + 1) && <Image source={PLOT_ART.pillarFoot} resizeMode="stretch" style={at(c * U, TOP + (r + 1) * U - 10, U, 10)} />}
    </React.Fragment>
  ));
});
// fences and railings, in front of everybody
export const FenceLayer = React.memo(function FenceLayer({ blocks }) {
  const H = 100 / 2.4;
  return ['fence', 'rail'].flatMap((id) => runs(COLS, ROWS, (c, r) => blocks[`${c},${r}`] === id, 99).map(([a, b, r]) => { const foot = TOP + (r + 1) * U; return (
    <React.Fragment key={`${id}${a},${r}`}>
      {Array.from({ length: b - a }, (_, i) => <Image key={i} source={PLOT_ART[id]} resizeMode="stretch" style={at((a + i) * U - 0.5, foot - H, U + 1, H)} />)}
      {[a * U + 2, b * U - 2].map((x) => <Image key={x} source={PLOT_ART.post} resizeMode="stretch" style={at(x - 6.25, foot - 45, 12.5, 45)} />)}
    </React.Fragment>); }));
});
// Soft smoke from a chimney, while something burns in the house.
const PUFFS = [0, 1, 2, 3, 4];
export function Smoke({ x, y }) {
  const a = useRef(PUFFS.map(() => new Animated.Value(0))).current;
  useEffect(() => { const all = a.map((v) => Animated.loop(Animated.sequence([Animated.timing(v, { toValue: 1, duration: 5000, easing: Easing.linear, useNativeDriver: true }), Animated.timing(v, { toValue: 0, duration: 0, useNativeDriver: true })]))), wait = all.map((q, i) => setTimeout(() => q.start(), i * 1000)); return () => { wait.forEach(clearTimeout); all.forEach((q) => q.stop()); }; }, []);
  return a.map((v, i) => <Animated.View key={i} pointerEvents="none" style={at(x - 9, y - 10, 18, 15, { opacity: v.interpolate({ inputRange: [0, 0.08, 0.55, 1], outputRange: [0, 1, 0.8, 0] }), transform: [{ translateX: v.interpolate({ inputRange: [0, 0.5, 1], outputRange: [0, 7, 20] }) }, { translateY: v.interpolate({ inputRange: [0, 1], outputRange: [0, -36] }) }, { scale: v.interpolate({ inputRange: [0, 1], outputRange: [0.45, 1.7] }) }] })}><Image source={PLOT_ART.puff} resizeMode="stretch" style={{ width: 18, height: 15 }} /></Animated.View>);
}
const COLD = { red: require('../../assets/furn/red_fireplace_cold.webp'), green: require('../../assets/furn/green_fireplace_cold.webp'), cream: require('../../assets/furn/cream_fireplace_cold.webp'), purple: require('../../assets/furn/purple_fireplace_cold.webp') };      // the fire is out
const evening = () => { const h = new Date().getHours(); return h >= 19 || h < 6; };
export const Roof = React.memo(function Roof({ f, faint }) { const b = roofBox(f); return <Image source={pic(ROOFS, f.c).src[f.w] ?? pic(ROOFS, f.c).src[24]} resizeMode="stretch" style={{ position: 'absolute', ...b, opacity: faint ? 0.7 : 1 }} />; });

// One thing you have put out, in its place.
export function PlotItem({ plot, it, faint, bounce }) {
  const def = defOf(it.key), b = boxOf(plot, it), land = useRef(new Animated.Value(bounce ? 1 : 0)).current;
  useEffect(() => { if (bounce) Animated.spring(land, { toValue: 0, friction: 4, tension: 170, useNativeDriver: true }).start(); }, []);
  if (!b) return null;
  let body;
  if (def.plant) {
    const potW = it.on ? 17 : 27, L = pottedLayout(it.pot || 4, def.plantKey, 3, potW);
    body = <View style={{ position: 'absolute', left: b.w / 2 - L.anchorX, bottom: -2 }}><PottedArt layout={L} potW={potW} shadow={false} /></View>;
  } else if (def.hang) { const q = hangingBox(it.pot || 'macrame', b.h); body = <View style={{ position: 'absolute', left: b.w / 2 - q.hookX, top: -1 }}><HangingArt pot={it.pot || 'macrame'} plantKey={def.plantKey} stage={3} h={b.h} /></View>; }
  else body = <Image source={it.off && def.type === 'fireplace' ? COLD[it.key.split('_')[1]] : def.night && evening() ? def.night : def.views ? def.views[0][0] : def.img} resizeMode="stretch" style={{ width: b.w, height: b.h }} />;
  return <Animated.View pointerEvents="none" style={at(b.left, b.top, b.w, b.h, { opacity: faint ? 0.85 : 1, transform: [{ translateY: land.interpolate({ inputRange: [0, 1], outputRange: [0, -9] }) }] })}>{body}</Animated.View>;
}
// what stands in front of what: pictures, then big things, then low things and tables, then what is on them
export const depthOf = (it) => { const d = defOf(it.key), q = sizeOf(d, !!it.on); return it.on ? 60 : d.kind === 'roof' ? 1 : d.kind === 'wall' ? 2 : d.door ? 3 : d.rug ? 5.5 : d.kind === 'hang' ? 5 : TOPS[d.type] ? 40 : 30 - Math.min(20, q.h / 6); };

// A room nobody has lit is dim; put in a lamp and it brightens.
export const Dim = React.memo(function Dim({ cells, lit }) {
  const a = useRef(new Animated.Value(lit ? 0 : 1)).current;
  useEffect(() => { Animated.timing(a, { toValue: lit ? 0 : 1, duration: 700, easing: Easing.out(Easing.quad), useNativeDriver: false }).start(); }, [lit]);
  const map = Object.fromEntries(cells.map(([c, r]) => [`${c},${r}`, 'x']));
  return <Animated.View pointerEvents="none" style={{ position: 'absolute', left: 0, top: 0, opacity: a.interpolate({ inputRange: [0, 1], outputRange: [0, 0.42] }) }}>{boxes(map, 99, 99).map((b) => <View key={`${b.c},${b.r}`} style={at(b.c * U, TOP + b.r * U, b.w * U, b.h * U, { backgroundColor: '#2a1430' })} />)}</Animated.View>;
}, (p, q) => p.lit === q.lit && p.cells.length === q.cells.length && String(p.cells[0]) === String(q.cells[0]));
