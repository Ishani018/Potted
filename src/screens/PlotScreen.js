import { friendsOf, friendNear, together, visits, looksLeft } from '../engine/friends';
import React, { useState, useRef, useEffect, useMemo } from 'react';
import { View, Image, ScrollView, Pressable, TouchableOpacity, StyleSheet } from 'react-native';
import { stagePan } from '../engine/stage';
import { useGame } from '../context/GameContext';
import { UI } from '../engine/ui';
import { SFX } from '../engine/assets';
import { playSfx } from '../engine/audio';
import { CUSTOMERS, APARTMENTS, PET_SPECIES } from '../constants/gameData';
import { DECOR, COLOURS, DECOR_TABS } from '../engine/decor';
import { U, ROWS, WORLD_W, WORLD_H, TOP, GROUND, PM, BLOCKS, WALLS, ROOFS, PLOT_ART, DOOR, plotOf, mine, blocked, boundsOf, defOf, fits, sizeOf, boxOf, cellAt, landing, strokeCells, partCells, PARTS, build, paper, roofOver, roofUnder, knock, roomsIn, spotIn, giftReady, heartsIn, decksOf } from '../engine/plot';
import { priceOf, pictureUp, homeHearts, GLOWS, GLOW, PAPER_PRICE, PLANT_FLOWERS } from '../engine/house';
import { dealPrice } from '../engine/deals';
import { isOut } from '../engine/adventures';
import { WallLayer, BlockLayer, PillarLayer, FenceLayer, Smoke, Roof, PlotItem, Dim, depthOf } from '../components/PlotArt';
import { BAR, Slot, PiecePic, Puff, TOOL_PIC } from '../components/BuildBar';
import { T, Hearts, Coins } from '../components/Sheet';
import CoinHUD from '../components/CoinHUD';
import BackSign from '../components/BackSign';
import PaintedButton from '../components/PaintedButton';
import CustomerSprite from '../components/CustomerSprite';
import PetSprite from '../components/PetSprite';
import { useToast } from '../components/Toast';
import { useBack } from '../engine/back';
import { flatGarden, gardenName } from '../engine/gardens';
import { rentDue, tenantHearts } from '../engine/tenants';
import MapTag from '../components/MapTag';
import TenantSheet from '../components/TenantSheet';
import useThings from '../components/useThings';

const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), GLOW_PIC = require('../../assets/ui/glow.webp');
const KITS = [{ t: 'block', label: 'Blocks' }, { t: 'wall', label: 'Walls' }, { t: 'part', label: 'Windows and outside' }, { t: 'roof', label: 'Roofs' }];
const RUG = { id: 'rugs', label: 'Rugs', match: (d, set) => d.rug && d.set === set };
const TABS = DECOR_TABS.filter((t) => t.furniture).flatMap((t) => (t.id === 'living' ? [{ ...t, match: (d, set) => !d.rug && t.match(d, set) }, RUG] : [t]));

const TAIL = require('../../assets/plot/tail.webp');
const B = { glove: require('../../assets/ui/b_glove.webp'), pick: require('../../assets/ui/b_pick.webp'), block: require('../../assets/ui/b_blocks.webp'), wall: require('../../assets/ui/b_wall.webp'), part: require('../../assets/ui/b_window.webp'), roof: require('../../assets/ui/b_roof.webp'), brush: require('../../assets/ui/b_brush.webp'), housing: require('../../assets/ui/b_housing.webp'),
  pot: { green: require('../../assets/ui/b_pot_green.webp'), purple: require('../../assets/ui/b_pot_purple.webp'), red: require('../../assets/ui/b_pot_red.webp'), cream: require('../../assets/ui/b_pot_cream.webp') } };
const FLAT_BG = { 1: require('../../assets/plot/flat_1.webp'), 2: require('../../assets/plot/flat_2.webp'), 3: require('../../assets/plot/flat_3.webp') };
const EMPTY = { flat: 1, blocks: {}, walls: {}, roofs: [], items: [], guests: [] };

// Building a home square by square: on your own plot (you put up everything), or in a flat (route.params.flat: the outside walls stay as they are).
export default function PlotScreen({ navigation, route }) {
  const flat = route?.params?.flat ?? null;
  const { state, dispatch: send } = useGame(), p = state.player, plot = flat ? p.flats?.[flat] ?? EMPTY : plotOf(p), now = Date.now();
  const dispatch = (a) => send(flat && a.type.startsWith('PLOT_') ? { ...a, flat } : a);
  const [box, setBox] = useState({ w: 0, h: 0 }), sw = box.w, sh = box.h;
  const [edit, setEdit] = useState(!flat && !p.plot), [who, setWho] = useState(false);
  const [tool, setToolTo] = useState({ t: 'hand' });
  const [words, setWords] = useState(null), hush = useRef(null), tell = (id, text) => { clearTimeout(hush.current); setWords({ who: id, text }); playSfx(SFX.pop, 0.4); hush.current = setTimeout(() => setWords(null), 3200); };      // what somebody says, over their head
  useEffect(() => () => clearTimeout(hush.current), []);
  const last = useRef({ part: 'win_square', block: 'wood', wall: 'plaster', roof: 'clay', brush: 'red' });
  const [shop, setShop] = useState(false), [pulling, setPulling] = useState(false), [tab, setTab] = useState('living'), [colour, setColour] = useState('red');
  const [cam, setCam] = useState(null), [ghost, setGhost] = useState(null), [trace, setTrace] = useState(null), [picked, setPicked] = useState(null), [puffs, setPuffs] = useState([]);
  const undo = (state.past ?? []).filter((u) => u.flat === flat).length;
  const [fresh, setFresh] = useState(null);
  const [toast, showToast] = useToast(2400, edit ? BAR + 12 : 60, true);
  const [use, things] = useThings({ navigation, showToast, light: (it) => dispatch({ type: 'PLOT_LIGHT', id: it.id }), pet: (pet) => navigation.navigate('Home', { pet }) });
  const root = useRef(null), frame = useRef(null), hand = useRef({});
  // The camera. Looking: the whole house fills the screen. Building: close to the squares, or stepped back to see all of it.
  const [far, setFar] = useState(false), outdoors = flat || roomsIn(plot).some((q) => q.done) ? 0 : Math.min(4, (p.ownedPets ?? []).filter((k) => !isOut(p, k)).length);      // pets wait outside until there is a finished room
  const all = useMemo(() => { const b = boundsOf(plot); if (!outdoors) return b; const low = Object.keys(plot.blocks).filter((k) => k.endsWith(`,${ROWS - 1}`) && !['fence', 'rail', 'pillar'].includes(plot.blocks[k])).map((k) => parseInt(k, 10)), step = low.length ? Math.min(...low) * U : b.x0; return { ...b, step, x0: edit ? b.x0 : Math.max(0, Math.min(b.x0, step - 30 - outdoors * 48)) }; }, [plot, outdoors, edit]), FOOT = GROUND + 28;
  const fit = (room) => clamp(Math.min((sw - 60) / (all.x1 - all.x0), room / (FOOT - all.top + 10)), Math.max(0.75, sw / WORLD_W, sh / WORLD_H), 1.6);
  const z = !sw ? 1 : !edit ? fit(sh) : far ? Math.min(fit(sh - BAR - 40), 1) : 1.35, vw = sw / z, vh = sh / z;     // vw, vh: how much of the plot is on the screen
  const floorY = edit ? BAR / z - 6 : 0, maxY = Math.max(0, FOOT - vh) + floorY, minY = flat ? Math.min(maxY, Math.max(0, all.top - 52 / z)) : 0;       // while you build, the ground sits above the bar
  const lowX = flat ? Math.min((all.x0 + all.x1 - vw) / 2, all.x0 - 40) : 0, highX = Math.max(lowX, flat ? Math.max((all.x0 + all.x1 - vw) / 2, all.x1 + 40 - vw) : WORLD_W - vw);      // in a flat there is nothing to see past its walls
  const view = cam ? { x: clamp(cam.x, lowX, highX), y: clamp(cam.y, minY, maxY) } : { x: (all.x0 + all.x1) / 2 - vw / 2, y: maxY };
  const camera = { x: clamp(view.x, lowX, highX), y: view.y };
  const at = (x, y) => [(x - camera.x) * z, (y - camera.y) * z];                                 // a spot on the plot, as a spot on the screen
  const middle = camera.x + vw / 2, was = useRef(null);
  useEffect(() => { if (was.current != null) setCam(edit ? { x: far ? (all.x0 + all.x1 - vw) / 2 : was.current - vw / 2, y: maxY } : null); }, [edit, far]);      // stay with what you were looking at
  useEffect(() => { if (edit && far && !hand.current.from) setCam((q) => { const x = q?.x ?? camera.x, lo = all.x1 + 16 - vw, hi = all.x0 - 16; return { x: lo > hi ? (all.x0 + all.x1 - vw) / 2 : clamp(x, lo, hi), y: maxY }; }); }, [all]);      // seeing it all stays that way as the house grows
  if (sw) was.current = middle;

  useEffect(() => { if (edit) dispatch({ type: 'PLOT_START' }); }, [edit]);      // Undo goes back as far as when you started building
  const rooms = useMemo(() => roomsIn(plot), [plot]);
  const guests = plot.guests ?? [], slot = Math.floor(now / 600000);
  const people = useMemo(() => {        // everyone finds a clear bit of floor
    const taken = [], put = (room, k) => { const q = room && spotIn(plot, room, taken); if (q) taken.push(q); return q; };
    const who = guests.map((v) => { const room = rooms.find((q) => q.set.has(v.at)); return { v, q: put(room) }; }).filter((x) => x.q);
    visits(who.map((o) => o.v), slot * 600000).forEach(([a, b]) => { const g = who.find((o) => o.v.who === a), h = who.find((o) => o.v.who === b), room = rooms.find((r) => r.set.has(h.v.at)), q = room && spotIn(plot, room, taken, h.q); if (q && q.v < 1.6) { taken.push(q); g.q = q; g.with = b; h.with = a; g.left = g.q.x > h.q.x; h.left = !g.left; } });      // friends drop in on each other
    if (flat) { const t = p.tenants?.[flat], best = t && rooms.map((room) => ({ room, q: spotIn(plot, room) })).filter((o) => o.q).sort((a, b) => (a.q.v - a.room.hearts * 0.05) - (b.q.v - b.room.hearts * 0.05))[0]; return { who: best ? [{ v: { who: t.who, at: String(best.room.cells[0]) }, q: best.q }] : [], pets: [] }; }      // whichever room has the clearest floor
    const cosy = rooms.filter((q) => q.done), decks = decksOf(plot), pets = (p.ownedPets ?? []).filter((k) => !isOut(p, k)).slice(0, 4).map((k, i) => ({ k, q: (PET_SPECIES[k] === 'cat' && cosy.length && decks.length && { ...decks.shift(), deck: true }) || (cosy.length && put(cosy[i % cosy.length])) || { x: Math.max(30, (all.step ?? all.x0) - 40 - i * 48), y: GROUND + 8 } }));
    return { who, pets };
  }, [plot, rooms, p.ownedPets, p.tenants, all, slot]);

  // a kit's piece as a tool: some are dragged out like blocks, some are set down like furniture
  const kitTool = (t, id) => { const q = t === 'part' && PARTS.find((o) => o.id === id); return !q ? { t, id } : q.stroke ? { t: 'block', id, kit: 'part' } : { t: 'put', key: q.key, id, kit: 'part' }; };
  const setTool = (t) => { setToolTo(t); const k = t.kit ?? t.t; if (last.current[k] !== undefined && t.id) last.current[k] = t.id; setShop(false); setPicked(null); setGhost(null); setTrace(null); hand.current.ghost = null; playSfx(SFX.tap, 0.5); };
  const stop = () => { setEdit(false); setToolTo({ t: 'hand' }); setGhost(null); setTrace(null); setPicked(null); setShop(false); };
  useBack(edit, () => (shop ? setShop(false) : tool.t !== 'hand' ? setTool({ t: 'hand' }) : stop()));
  const measure = () => root.current?.measureInWindow?.((x, y, w) => { if (w) frame.current = { x, y, w }; });
  // the screen slides in when it opens, so it is measured again once it has come to rest
  useEffect(() => { const off = navigation.addListener('transitionEnd', measure), late = [350, 900].map((ms) => setTimeout(measure, ms)); return () => { off(); late.forEach(clearTimeout); }; }, [edit]);
  const world = (px, py) => { const q = frame.current ?? { x: 0, y: 0, w: sw }, k = q.w / sw || 1, sx = (px - q.x) / k, sy = (py - q.y) / k; return { sx, sy, x: sx / z + camera.x, y: sy / z + camera.y }; };

  const offer = (def) => {
    if (def.door || def.part) return { free: true };
    const spare = p.store?.[def.key] ?? 0;
    if (def.painting) return { free: true, no: pictureUp(p, def.key) ? 'That picture is already on a wall' : null };
    if (spare) return { spare };
    if (def.plantKey) { const n = p.harvestedFlowers?.[def.plantKey] ?? 0; return { flower: n, no: n < PLANT_FLOWERS ? 'Grow one of these in a garden first' : null }; }
    const full = priceOf(def), price = dealPrice(def, now, full); return { price, deal: price < full, no: p.coins < price ? `You need ${price - p.coins} more coins` : null };
  };
  const owns = (id) => { const w = WALLS.find((q) => q.id === id); return w.free || (p.ownedPapers ?? []).includes(id) || Object.values(p.wallpaper ?? {}).flat().includes(id); };
  // what shows below the feet of the furniture is the rug it stands on
  const rugAt = (x, y) => plot.items.find((it) => { const y0 = TOP + it.r * U; return defOf(it.key).rug && Math.abs(x - it.x) <= boxOf(plot, it).rw / 2 && y > y0 + 2 && y < y0 + 17; });
  const itemAt = (x, y) => rugAt(x, y) ?? [...plot.items].sort((a, b) => depthOf(b) - depthOf(a)).find((it) => { const b = boxOf(plot, it); if (!b) return false; const cy = b.mid ?? (b.foot != null ? b.foot - b.rh / 2 : b.top + b.h / 2); return Math.abs(x - b.cx) <= Math.max(11, b.rw / 2) && Math.abs(y - cy) <= Math.max(11, b.rh / 2); });

  // ── The hand: furniture ──
  const aim = (it, x, y) => { const def = defOf(it.key), q = sizeOf(def), g = landing(plot, it, x, def.kind === 'floor' ? y + Math.min(q.h * 0.3, 16) : y), o = it.old ? {} : offer(def); const n = { ...g, old: it.old, no: o.no ?? g.no, cant: !!o.no, price: o.price }; hand.current.ghost = n; setGhost(n); };
  const letGo = () => {
    const g = hand.current.ghost; hand.current.ghost = null; setGhost(null); if (!g) return;
    if (g.no) { playSfx(SFX.nope, 0.5); showToast(g.no); if (g.cant) setToolTo({ t: 'hand' }); return; }
    const { old, no, cant, price, ...it } = g; if (!old) it.id = now.toString(36) + Math.floor(Math.random() * 1e4);
    dispatch({ type: 'PLOT_PUT', item: it, now: Date.now() }); playSfx(price ? SFX.coin : SFX.pop, 0.7); setFresh(`${it.id}@${Date.now()}`);
    const b = boxOf({ ...plot, items: [...plot.items.filter((q) => q.id !== it.id), it] }, it); if (b?.foot) dust([[b.cx, b.foot, b.rw]]);
    if (!old && !tool.kit && (p.store?.[g.key] ?? 0) < 2) { setToolTo({ t: 'hand' }); setPicked(it.id); }
  };
  const dust = (list) => { const id = Date.now(); setPuffs(list.slice(0, 7).map(([x, y, w], i) => ({ id: `${id}${i}`, x, y, w }))); setTimeout(() => setPuffs((q) => (q[0]?.id.startsWith(String(id)) ? [] : q)), 700); };
  // ── Building ──
  const commit = (next, cells, why) => {
    if (why) { showToast(why); playSfx(SFX.nope, 0.5); return; } if (!next) return;
    dispatch({ type: 'PLOT_BUILD', plot: next, paper: tool.t === 'wall' ? tool.id : undefined, now: Date.now() });
    playSfx(tool.t === 'break' ? SFX.whoosh : SFX.pop, 0.8); const n = Math.max(1, Math.ceil(cells.length / 6)); dust(cells.filter((_, i) => i % n === 0).map(([c, r]) => [(c + 0.5) * U, TOP + (r + 0.7) * U, U]));
  };
  const plan = (a, b) => {
    if (tool.t === 'block') return { cells: partCells(plot, tool.id, a, b) };
    if (tool.t === 'wall') return { cells: strokeCells('box', a, b) };
    if (tool.t === 'break') return { cells: strokeCells(plot.blocks[a.join()] ? 'line' : 'box', a, b).filter((q) => plot[plot.blocks[a.join()] ? 'blocks' : 'walls'][q.join()]) };
    return { roof: roofOver(plot, tool.id, a, b), cells: [] };
  };
  const down = (px, py) => {
    measure();
    const w = world(px, py); hand.current = { from: w, cam: camera, a: cellAt(w.x, w.y), moved: 0 };
    if (tool.t === 'hand') { const hit = edit && itemAt(w.x, w.y), it = hit && !hit.fix ? hit : null; hand.current.it = it; if (it) { const b = boxOf(plot, it); hand.current.off = [b.cx - w.x, (it.on ? b.foot ?? b.base : defOf(it.key).kind === 'wall' ? b.cy : ['hang', 'roof'].includes(defOf(it.key).kind) ? b.top : b.foot - 12) - w.y]; } }
    else if (tool.t === 'put') aim({ key: tool.key, id: 'new' }, w.x, w.y);
    else if (tool.t === 'brush') brush(w);
    else if (tool.t === 'housing') housing(w);
    else setTrace(plan(hand.current.a, hand.current.a));
  };
  const housing = (w) => {
    const [c, r] = cellAt(w.x, w.y), room = rooms.find((q) => q.set.has(`${c},${r}`));
    if (!room) { showToast('Not a room yet: close it in with walls, a floor and a roof'); playSfx(SFX.nope, 0.5); return; }
    const miss = room.needs.filter((n) => !n.ok);
    if (miss.length) showToast(`Not a home yet. Needs ${miss.map((n) => n.label).join(', ')}`);
    else { const type = room.items.some((o) => defOf(o.key).type === 'bed') ? 'Bedroom' : room.items.some((o) => defOf(o.key).type === 'stove') ? 'Kitchen' : room.items.some((o) => ['bookshelf', 'desk'].includes(defOf(o.key).type)) ? 'Study' : 'Living room'; showToast(`${type}: a valid home! ${'\u2665'.repeat(room.hearts)} Somebody will move in. ${room.loves.filter((l) => !l.ok).map((l) => l.label)[0] ? `Cosier with ${room.loves.find((l) => !l.ok).label}` : ''}`); }
    playSfx(SFX.pop, 0.6);
  };
  const brush = (w) => { const it = itemAt(w.x, w.y), d = it && defOf(it.key), key = d?.furniture && `f_${tool.id}_${d.type}`; if (key && DECOR[key] && key !== it.key) { dispatch({ type: 'PLOT_PAINT', id: it.id, set: tool.id }); playSfx(SFX.pop, 0.6); } };
  const move = (px, py, g) => {
    const w = world(px, py), h = hand.current; if (!h.from) return; h.moved = Math.max(h.moved, Math.hypot(g.dx, g.dy)); h.at = [px, py];
    if (tool.t === 'hand') { if (h.moved < 6) return; if (h.it) { h.g = g; h.edge = [w.sx < 40 ? -1 : w.sx > sw - 40 ? 1 : 0, w.sy < 40 ? -1 : w.sy > sh - BAR - 26 && w.sy < sh - BAR + 6 ? 1 : 0]; setPicked(null); aim({ ...h.it, old: true }, w.x + h.off[0], w.y + h.off[1] - (defOf(h.it.key).kind === 'floor' && !h.it.on ? 16 : 0)); } else setCam({ x: clamp(h.cam.x - g.dx / z, lowX, highX), y: clamp(h.cam.y - g.dy / z, minY, maxY) }); return; }
    h.edge = [w.sx < 40 ? -1 : w.sx > sw - 40 ? 1 : 0, w.sy < 34 ? -1 : w.sy > sh - (edit ? BAR + 16 : 16) ? 1 : 0];
    if (tool.t === 'put') aim({ key: tool.key, id: 'new' }, w.x, w.y); else if (tool.t === 'brush') brush(w); else { h.b = cellAt(w.x, w.y); setTrace(plan(h.a, h.b)); }
  };
  const up = (px, py) => {
    const h = hand.current; if (!h.from) return; const g = h.ghost; h.edge = null;
    if (tool.t === 'hand') {
      if (h.it && h.moved >= 6 && g) { const w = world(px, py); if (w.sy > sh - BAR + 6) { hand.current.ghost = null; setGhost(null); away(h.it.id); } else letGo(); } else if (h.moved < 6) tapAt(h.from);
    } else if (tool.t === 'put') letGo();
    else if (tool.t !== 'brush') {
      const q = plan(h.a, h.b ?? h.a); setTrace(null);
      if (tool.t === 'roof') commit(!q.roof.no && { ...plot, blocks: { ...plot.blocks, ...q.roof.posts }, roofs: [...plot.roofs, q.roof.f] }, Array.from({ length: q.roof.f.w }, (_, i) => [q.roof.f.x + i, q.roof.f.r]), q.roof.no);
      else if (tool.t === 'break') {
        const it = h.moved < 6 && itemAt(h.from.x, h.from.y), roof = h.moved < 6 && !plot.blocks[h.a.join()] && roofUnder(plot, h.from.x, h.from.y);
        if (it) away(it.id); else if (roof) commit({ ...plot, roofs: plot.roofs.filter((f) => f !== roof) }, [[roof.x, roof.r], [roof.x + roof.w - 1, roof.r]]); else { const k = knock(plot, h.a, q.cells); commit(k.plot, k.cells ?? [], k.no); }
      } else {
        if (tool.t === 'wall' && !owns(tool.id) && p.coins < PAPER_PRICE) commit(null, [], `You need ${PAPER_PRICE - p.coins} more coins for that paper`);
        else { const k = (tool.t === 'wall' ? paper : build)(plot, tool.id, q.cells); commit(k.plot, k.cells ?? [], k.no); }
      }
    }
    hand.current = {};
  };
  const away = (id) => { if (plot.items.find((q) => q.id === id)?.fix) { showToast('That door stays where it is'); playSfx(SFX.nope, 0.5); return; } dispatch({ type: 'PLOT_TAKE', id }); setPicked(null); playSfx(SFX.whoosh, 0.6); };
  const through = (to) => { playSfx(SFX.tap, 0.7); if (to === 'garden') { send({ type: 'SET_ROOM', room: flatGarden(flat) }); navigation.navigate('Garden'); } else navigation.navigate('Building'); };
  const tapAt = (w) => {
    const it = itemAt(w.x, w.y);
    if (edit && !it) { const b = plot.blocks[cellAt(w.x, w.y).join()]; if (['fence', 'rail', 'pillar', 'deck'].includes(b)) showToast(`Use the pickaxe to take that ${{ fence: 'fence', rail: 'railing', pillar: 'pillar', deck: 'balcony' }[b]} down`); }
    if (edit) { setPicked(it && !it.fix && picked !== it.id ? it.id : null); return; }
    if (it?.fix) through(it.fix); else if (it) use(defOf(it.key).type, it);
  };
  const fns = useRef({}); fns.current = { measure, down, move, up, world, aim, letGo, camera, aimPull: () => { const q = hand.current.pull, w = q && world(q.x, q.y); if (q) aim({ key: q.key, id: 'new' }, w.x, w.y); } };
  const pan = useRef(stagePan({
    onStartShouldSetPanResponder: () => true, onMoveShouldSetPanResponder: () => true, onPanResponderTerminationRequest: () => false,
    onPanResponderGrant: (_, g) => fns.current.down(g.x0, g.y0), onPanResponderMove: (_, g) => fns.current.move(g.moveX, g.moveY, g),
    onPanResponderRelease: (_, g) => fns.current.up(g.moveX || g.x0, g.moveY || g.y0), onPanResponderTerminate: () => { hand.current = {}; setGhost(null); setTrace(null); },
  })).current;
  // building toward the edge of the screen carries you along
  useEffect(() => {
    if (!edit) return undefined;
    const t = setInterval(() => { const e = hand.current.edge; if (!e || (!e[0] && !e[1])) return; const c = fns.current.camera, n = { x: clamp(c.x + e[0] * 7 / z, lowX, highX), y: clamp(c.y + e[1] * 3.5 / z, minY, maxY) }; if (n.x !== c.x || n.y !== c.y) { setCam(n); const h = hand.current; if (h.pull) fns.current.aimPull(); else if (h.it && h.at) fns.current.move(h.at[0], h.at[1], h.g); } }, 30);
    return () => clearInterval(t);
  }, [edit, vw, maxY]);
  const pull = (key) => ({
    onPull: () => { measure(); setPulling(shop); setTool({ t: 'put', key }); },
    onPullMove: (x, y) => { const w = fns.current.world(x, y); hand.current.over = w.sy < sh - BAR; hand.current.pull = { key, x, y }; hand.current.edge = hand.current.over ? [w.sx < 40 ? -1 : w.sx > sw - 40 ? 1 : 0, w.sy < 40 ? -1 : 0] : null; if (hand.current.over) fns.current.aimPull(); },
    onPullEnd: (x) => { setPulling(false); const drop = x != null && hand.current.over && hand.current.ghost && !hand.current.ghost.no; if (x != null && hand.current.over) fns.current.letGo(); if (!drop) { setToolTo({ t: 'hand' }); setGhost(null); } hand.current = {}; },
  });

  const have = [
    { def: DOOR, n: 1 },
    ...Object.keys(p.store ?? {}).filter((k) => p.store[k] > 0 && fits(DECOR[k])).map((k) => ({ def: DECOR[k], n: p.store[k] })),
    ...(p.ownedPaintings ?? []).filter((k) => DECOR['w_' + k] && !pictureUp(p, 'w_' + k)).map((k) => ({ def: DECOR['w_' + k], n: 1 })),
    ...Object.values(DECOR).filter((d) => d.plantKey && (p.harvestedFlowers?.[d.plantKey] ?? 0) >= PLANT_FLOWERS && !(p.store?.[d.key] > 0)).map((d) => ({ def: d, n: p.harvestedFlowers[d.plantKey] })),
  ];
  if (tool.t === 'put' && !tool.kit && !pulling && !have.some((q) => q.def.key === tool.key)) have.unshift({ def: defOf(tool.key), n: 1 });      // what you hold from the shop is shown, lit, in the bar
  const cur = TABS.find((t) => t.id === tab), tabItems = Object.values(DECOR).filter((d) => fits(d) && d.type !== 'window' && cur.match(d, colour) && !d.painting);
  const sel = picked && plot.items.find((q) => q.id === picked), selBox = sel && boxOf(plot, sel);
  const hour = new Date().getHours(), dusk = hour >= 19 || hour < 6;
  const shown = plot.items.filter((q) => !(ghost?.old && (q.id === ghost.id || q.on === ghost.id))), order = [...shown].sort((a, b) => depthOf(a) - depthOf(b));
  const burning = plot.items.some((q) => !q.off && ['fireplace', 'stove'].includes(defOf(q.key).type));
  const ghostPlot = ghost && { ...plot, items: [...plot.items.filter((q) => q.id !== ghost.id), ghost] }, gb = ghost && boxOf(ghostPlot, ghost);
  // the room you are working on, and what it still needs
  const mid = middle, focus = rooms.filter((q) => !q.done).sort((a, b) => Math.abs(a.cells[0][0] * U - mid) - Math.abs(b.cells[0][0] * U - mid))[0];
  const step = !rooms.length ? (flat || plot.roofs.length ? 'Close the room in: walls at both sides and something overhead' : 'This hut has no roof. Drag one across, from wall to wall') : focus ? `This room needs ${focus.needs.find((n) => !n.ok).label}` : rooms.some((q) => q.hearts < 5) ? `Cosier with ${rooms.find((q) => q.hearts < 5).loves.find((n) => !n.ok).label}` : flat ? 'Every room is lovely' : 'Everyone is happy here. Room for one more?';
  const kit = KITS.find((k) => k.t === (tool.kit ?? tool.t)), kitList = tool.kit ? PARTS.filter((q) => !flat || q.id !== 'chimney').map((q) => ({ ...q, src: q.src ?? q.views[0][0], fit: true })) : tool.t === 'block' ? [...BLOCKS, { id: 'platform', name: 'Platform', src: PLOT_ART.platform, fit: true }, { id: 'ladder', name: 'Ladder', src: PLOT_ART.ladder, fit: true }] : tool.t === 'wall' ? WALLS : ROOFS.map((r) => ({ ...r, src: r.src[4], fit: true }));

  return (
    <View ref={root} collapsable={false} style={s.root} onLayout={(e) => { setBox({ w: e.nativeEvent.layout.width, h: e.nativeEvent.layout.height }); setTimeout(() => fns.current.measure(), 80); }}>
      {sw > 0 && (
        <View {...pan.panHandlers} accessibilityLabel="plot" style={StyleSheet.absoluteFill}>
          <View pointerEvents="none" style={{ position: 'absolute', left: -camera.x * z, top: -camera.y * z, width: WORLD_W, height: WORLD_H + 90, transformOrigin: '0% 0%', transform: [{ scale: z }] }}>
            <Image source={flat ? FLAT_BG[flat] : PLOT_ART.bg} resizeMode="stretch" style={{ position: 'absolute', left: 0, top: 0, width: WORLD_W, height: flat ? 660 : WORLD_H }} />
            {!flat && <View style={{ position: 'absolute', left: 0, right: 0, top: WORLD_H - 1, height: 90, backgroundColor: '#587a3f' }} />}
            {dusk && <View style={{ position: 'absolute', left: 0, right: 0, top: 0, height: WORLD_H + 80, backgroundColor: '#33255c', opacity: 0.36 }} />}
            <WallLayer walls={plot.walls} blocks={plot.blocks} roofs={plot.roofs} />
            {order.filter((q) => depthOf(q) <= 5).map((q) => <PlotItem key={q.id} plot={plot} it={q} />)}
            <BlockLayer blocks={plot.blocks} roofs={plot.roofs} />
            <PillarLayer blocks={plot.blocks} />
            {plot.roofs.map((f) => <Roof key={f.id} f={f} />)}
            {order.filter((q) => depthOf(q) > 5).map((q) => <PlotItem key={fresh?.startsWith(q.id + '@') ? fresh : q.id} plot={plot} it={q} bounce={fresh?.startsWith(q.id + '@')} />)}
            {people.pets.filter((o) => !o.q.deck).map(({ k, q }) => <View key={k} style={{ position: 'absolute', left: q.x - 27, top: q.y - 43, width: 54, height: 46 }}><PetSprite petKey={k} w={54} h={46} size={43} roam={14} /></View>)}
            {people.who.map(({ v, q, with: pal, left }) => (
              <View key={v.who} style={{ position: 'absolute', left: q.x - 29, top: q.y - 84, width: 58, alignItems: 'center', transform: [{ scaleX: pal && !!left !== looksLeft(v.who) ? -1 : 1 }] }}><CustomerSprite customerKey={v.who} height={87} /></View>
            ))}
            <FenceLayer blocks={plot.blocks} />
            {/* a cat likes the hand rail best */}
            {people.pets.filter((o) => o.q.deck).map(({ k, q }) => <View key={k} style={{ position: 'absolute', left: q.x - 27, top: q.y - 34 - 43, width: 54, height: 46 }}><PetSprite petKey={k} w={54} h={46} size={40} roam={10} /></View>)}
            {burning && plot.items.filter((q) => q.roof && q.id !== ghost?.id).map((q) => { const b = boxOf(plot, q); return b && <Smoke key={'k' + q.id + q.x} x={b.cx} y={b.top} />; })}
            {rooms.map((q) => <Dim key={q.id} cells={[...q.cells, ...Object.keys(plot.blocks).filter((k) => ['deck', 'platform'].includes(plot.blocks[k])).map((k) => k.split(',').map(Number)).filter(([c, r]) => q.set.has(`${c},${r + 1}`))].filter((c) => plot.walls[c.join()])} lit={q.lit || (!dusk && q.items.some((o) => defOf(o.key).type === 'window'))} />)}
            {plot.items.filter((q) => !q.off && GLOWS.includes(defOf(q.key).type) && !(ghost?.id === q.id)).map((q) => { const b = boxOf(plot, q), [up2, r] = GLOW[defOf(q.key).type]; return <Image key={'g' + q.id} source={GLOW_PIC} style={{ position: 'absolute', left: b.cx - r * PM, top: b.base - up2 * PM - r * PM, width: r * PM * 2, height: r * PM * 2, opacity: dusk ? 0.7 : 0.5 }} />; })}

            {/* where the next blocks will go */}
            {trace?.cells.filter(([c, r]) => mine(plot, c, r)).map(([c, r, k]) => [c, r, tool.t === 'break' || (tool.t === 'block' && blocked(plot, k ?? tool.id, c, r)), k]).map(([c, r, red, k]) => <View key={`${c},${r}`} style={{ position: 'absolute', left: c * U + 0.5, top: TOP + r * U + 0.5, width: U - 1, height: U - 1, borderRadius: 4, overflow: 'hidden', borderWidth: 2, borderColor: red ? '#e0705c' : '#fffbe6', backgroundColor: red ? 'rgba(224,112,92,0.6)' : 'rgba(255,250,220,0.35)' }}>{!red && <Image source={k ? PLOT_ART[k] : kitList.find((q) => q.id === tool.id)?.src} resizeMode={k || tool.kit || tool.id === 'platform' || tool.id === 'ladder' ? 'stretch' : 'cover'} style={{ width: U, height: U, opacity: 0.75 }} />}</View>)}
            {trace?.roof && <View style={trace.roof.no && { opacity: 0.4 }}><Roof f={trace.roof.f} faint /></View>}
            {ghost && gb && (
              <>
                <View style={{ position: 'absolute', left: gb.cx - gb.rw / 2 - 5, top: gb.mid != null ? gb.mid - gb.rh / 2 - 5 : gb.foot != null ? gb.foot - 9 : gb.top - 4, width: gb.rw + 10, height: gb.mid != null ? gb.rh + 10 : gb.foot != null ? 14 : gb.h + 6, borderRadius: 9, backgroundColor: ghost.no ? '#e0705c' : '#b9e08a', opacity: 0.6 }} />
                <PlotItem plot={ghostPlot} it={ghost} faint />
                {plot.items.filter((q) => q.on === ghost.id).map((q) => <PlotItem key={q.id} plot={ghostPlot} it={q} faint />)}
              </>
            )}
            {selBox && !ghost && <View style={[s.ring, { left: selBox.left - 3, top: selBox.top - 3, width: selBox.w + 6, height: selBox.h + 6 }]} />}
            {puffs.map((q) => <Puff key={q.id} {...q} />)}
          </View>
        </View>
      )}
      {/* somebody has left you something */}
      {!edit && people.who.map(({ v, q, with: pal }) => {
        const room = rooms.find((r) => r.set.has(v.at)), due = flat ? rentDue(p, flat, now) : giftReady(v, now);
        return (
          <Pressable key={v.who} accessibilityLabel={CUSTOMERS[v.who].name} style={{ position: 'absolute', left: at(q.x - 30, 0)[0], top: at(0, q.y - 88)[1] - 18, width: 60 * z, height: 88 * z + 18, alignItems: 'center' }} onPress={() => { if (flat) setWho(true); else if (due) { dispatch({ type: 'PLOT_GIFT', who: v.who, now: Date.now() }); playSfx(SFX.coin, 0.7); } else { const want = room?.loves.find((l) => !l.ok); tell(v.who, pal ? `${CUSTOMERS[pal].name} and I are ${together(v.who, pal)}` : `${want ? `I would love ${want.label}` : !friendNear(p, v.who) ? `I do miss ${CUSTOMERS[friendsOf(v.who)[0]].name}` : 'I never want to live anywhere else'}`); } }}>
            {due ? <Image source={UI.coin.src} style={{ width: 22, height: 22 }} resizeMode="contain" /> : pal || words?.who === v.who ? null : <Hearts n={flat ? tenantHearts(p, flat) : heartsIn(p, room, v.who)} size={10} gap={1} />}
          </Pressable>
        );
      })}

      {!edit && words && people.who.filter((o) => o.v.who === words.who).map(({ q }) => { const [x, y] = at(q.x, q.y - 92); return (
        <View key="words" pointerEvents="none" style={{ position: 'absolute', left: clamp(x - 130, 8, sw - 268), top: Math.max(48, y - 88), width: 260, height: 88, justifyContent: 'flex-end', alignItems: 'center', zIndex: 14 }}><View style={s.words}><T size={14.5} style={{ textAlign: 'center' }}>{words.text}</T></View><Image source={TAIL} resizeMode="stretch" style={{ width: 16, height: 11, marginTop: -2, transform: [{ translateX: x - 130 - clamp(x - 130, 8, sw - 268) }] }} /></View>); })}
      {!edit && plot.items.filter((q) => q.fix).map((q, i) => { const b = boxOf(plot, q), [x, y] = at(b.cx, b.top); return (
        <TouchableOpacity key={q.id} activeOpacity={0.8} accessibilityLabel={q.fix === 'out' ? 'Landing' : gardenName(flatGarden(flat))} onPress={() => through(q.fix)} style={{ position: 'absolute', left: x - 70, width: 140, top: y - 28, alignItems: 'center', zIndex: 12 }}><MapTag label={q.fix === 'out' ? 'Landing' : gardenName(flatGarden(flat))} u={0.55} delay={i * 180} /></TouchableOpacity>); })}
      {!edit && flat && <View pointerEvents="none" style={s.name}><T size={16}>{APARTMENTS[flat].name}</T><Hearts n={p.tenants?.[flat] ? tenantHearts(p, flat) : Math.round(homeHearts(p, flat))} size={13} /></View>}
      {!edit && <BackSign onPress={() => navigation.navigate(flat ? 'Building' : 'Home')} />}
      {!edit && <CoinHUD beside />}
      {edit && !shop && !trace && !ghost && <View pointerEvents="none" style={[s.step, { alignSelf: 'flex-start', left: 14 }, state.notices?.length > 0 && { top: 48 }]}><T size={15}>{step}</T></View>}
      {ghost && (ghost.price || ghost.no) && gb && <View pointerEvents="none" style={[s.price, { left: clamp(at(gb.cx, 0)[0] - 120, 4, sw - 244), top: Math.max(8, at(0, gb.top ?? 0)[1] - 30) }]}><View style={s.priceIn}>{ghost.no && !ghost.cant ? <T size={13} color="#a33c2c">{ghost.no}</T> : <Coins n={ghost.price} size={14} color={ghost.no ? '#a33c2c' : '#8a5a10'} />}</View></View>}
      {edit && sel && !ghost && (
        <View style={{ position: 'absolute', flexDirection: 'row', gap: 8, zIndex: 38, left: clamp(at(selBox.cx, 0)[0] - 30, 8, sw - 170), top: clamp(at(0, selBox.top)[1] - 48, 8, sh - BAR - 60) }}>
          <TouchableOpacity accessibilityLabel="Put away" onPress={() => away(picked)}><Image source={UI.i_bag.src} style={{ width: 42, height: 43 }} resizeMode="contain" /></TouchableOpacity>
          {sel.paid && now - sel.bought < 600000 && <PaintedButton label={`Return for ${sel.paid}`} h={36} fontSize={14} onPress={() => { dispatch({ type: 'PLOT_RETURN', id: picked, now: Date.now() }); setPicked(null); playSfx(SFX.coin, 0.7); }} />}
        </View>
      )}
      <View style={[s.corner, edit ? { top: state.notices?.length ? 52 : 8 } : { top: 10 }, shop && { display: 'none' }]}>
        {edit && undo > 0 && <PaintedButton label="Undo" h={40} fontSize={15} onPress={() => { setPicked(null); dispatch({ type: 'PLOT_UNDO' }); playSfx(SFX.whoosh, 0.6); }} />}
        {edit && <PaintedButton label={far ? 'Closer' : 'See it all'} h={40} fontSize={15} onPress={() => { setFar(!far); setPicked(null); }} />}
        {!edit && flat && <PaintedButton label={p.tenants?.[flat] ? CUSTOMERS[p.tenants[flat].who].name : 'Who lives here'} h={40} fontSize={15} onPress={() => setWho(true)} />}
        <PaintedButton tone="green" label={edit ? 'Done' : 'Build'} h={40} fontSize={15} onPress={() => { if (edit) stop(); else { setEdit(true); measure(); } }} />
      </View>

      {edit && !shop && (
        <View style={s.bar}>
          <Slot label="Move things" on={tool.t === 'hand'} onHold={() => setTool({ t: 'hand' })}><Image source={B.glove} style={s.tool} resizeMode="contain" /></Slot>
          <Slot label="Knock down" on={tool.t === 'break'} onHold={() => setTool({ t: 'break' })}><Image source={B.pick} style={s.tool} resizeMode="contain" /></Slot>
          <Slot label="Is this a home? (housing check)" on={tool.t === 'housing'} onHold={() => { setTool({ t: 'housing' }); showToast('Tap a room to see what it still needs, and who would live there'); }}><Image source={B.housing} style={s.tool} resizeMode="contain" /></Slot>
          {KITS.filter((k) => !flat || k.t !== 'roof').map((k) => { const id = last.current[k.t], src = k.t === 'part' ? ((q) => q.src ?? q.views[0][0])(PARTS.find((q) => q.id === id)) : k.t === 'block' ? (BLOCKS.find((q) => q.id === id)?.src ?? PLOT_ART[id]) : k.t === 'wall' ? WALLS.find((q) => q.id === id).src : ROOFS.find((q) => q.id === id).src[4]; return (
            <Slot key={k.t} label={k.label} on={(tool.kit ?? tool.t) === k.t} onHold={() => setTool(kitTool(k.t, id))}><Image source={B[k.t]} style={s.tool} resizeMode="contain" /></Slot>); })}
          <Slot label="Paint brush" on={tool.t === 'brush'} onHold={() => setTool({ t: 'brush', id: last.current.brush })}><Image source={B.brush} style={s.tool} resizeMode="contain" /></Slot>
          <View style={s.gap} />
          <ScrollView key={kit?.t ?? (tool.t === 'brush' ? 'brush' : 'bag')} horizontal showsHorizontalScrollIndicator={false} style={{ flex: 1 }} contentContainerStyle={{ gap: kit ? 10 : 6, alignItems: 'center', paddingRight: 8 }}>
            {kit || tool.t === 'brush' ? (tool.t === 'brush' ? COLOURS.map((c) => <TouchableOpacity key={c.id} accessibilityLabel={`Paint ${c.id}`} onPress={() => setTool({ t: 'brush', id: c.id })} style={[s.pot, tool.id === c.id && s.potOn]}><Image source={B.pot[c.id] ?? B.pot.cream} style={{ width: 44, height: 44 }} resizeMode="contain" /></TouchableOpacity>)
              : kitList.map((q) => (
                <TouchableOpacity key={q.id} activeOpacity={0.8} accessibilityLabel={q.name} onPress={() => setTool(kitTool(kit.t, q.id))} style={{ alignItems: 'center' }}>
                  <View style={[s.swatch, q.fit && { backgroundColor: '#f3deb6' }, tool.id === q.id && s.on]}><Image source={q.src} style={{ width: 50, height: 32 }} resizeMode={q.fit ? 'contain' : 'cover'} /></View>
                  {tool.t === 'wall' && !owns(q.id) ? <Coins n={PAPER_PRICE} size={11} /> : <T size={11.5} lines={1}>{q.name}</T>}
                </TouchableOpacity>
              ))) : have.map(({ def, n }) => <Slot key={def.key} label={def.key} count={n} on={tool.t === 'put' && tool.key === def.key} onHold={() => setTool({ t: 'put', key: def.key })} {...pull(def.key)}><PiecePic def={def} h={40} /></Slot>)}
          </ScrollView>
          <View style={s.gap} />
          <Pressable accessibilityLabel="Furniture shop" onPress={() => { setTool({ t: 'hand' }); setShop(true); }} style={{ flexDirection: 'row', alignItems: 'center', gap: 6, paddingHorizontal: 6 }}><Image source={UI.i_cart.src} style={{ width: 32, height: 34 }} resizeMode="contain" /><View><T size={15}>Shop</T><Coins n={p.coins} size={13} /></View></Pressable>
        </View>
      )}
      {edit && shop && <Pressable accessibilityLabel="Close shop" onPress={() => setShop(false)} style={[StyleSheet.absoluteFill, { zIndex: 41 }]} />}
      {/* stays (out of sight) while you pull something out of it: the finger still belongs to it */}
      {edit && (shop || pulling) && (
        <View pointerEvents={shop ? 'auto' : 'none'} style={[s.bar, !shop && { opacity: 0, zIndex: -1 }, { height: 124, flexDirection: 'column', alignItems: 'stretch', gap: 0, paddingTop: 4 }]}>
          <View style={{ flexDirection: 'row', alignItems: 'center', height: 30 }}>
            <View style={{ flexDirection: 'row', gap: 7, marginRight: 12 }}>{COLOURS.map((c) => <TouchableOpacity key={c.id} accessibilityLabel={`${c.id} furniture`} hitSlop={6} onPress={() => setColour(c.id)} style={[s.dot, { width: 20, height: 20, backgroundColor: c.dot }, colour === c.id && s.on]} />)}</View>
            <ScrollView horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={{ gap: 18, alignItems: 'center' }}>{TABS.map((t) => <TouchableOpacity key={t.id} onPress={() => setTab(t.id)} style={{ borderBottomWidth: 2.5, borderBottomColor: tab === t.id ? '#7f9f6b' : 'transparent' }}><T size={15} color={tab === t.id ? '#4a2a10' : '#a07c54'}>{t.label}</T></TouchableOpacity>)}</ScrollView>
            <Coins n={p.coins} size={16} style={{ marginHorizontal: 10 }} />
            <TouchableOpacity accessibilityLabel="Close shop" hitSlop={8} onPress={() => setShop(false)}><Image source={UI.i_close.src} style={{ width: 28, height: 29 }} resizeMode="contain" /></TouchableOpacity>
          </View>
          <ScrollView key={tab + colour} horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={{ gap: 12, alignItems: 'center' }} style={{ flex: 1 }}>
            {tabItems.map((d) => { const o = offer(d); return (
              <View key={d.key} style={[{ alignItems: 'center' }, o.no && { opacity: 0.45 }]}>
                <Slot label={d.key} onHold={() => setTool({ t: 'put', key: d.key })} {...pull(d.key)} style={{ width: 76, height: 58, backgroundColor: 'transparent' }}><PiecePic def={{ ...d, kind: d.views ? 'wall' : d.kind }} h={52} /></Slot>
                {o.price ? <Coins n={o.price} size={13} color={o.deal ? '#3f7a2e' : '#8a5a10'} /> : <T size={12.5} color="#7a5030">{o.spare ? `have ${o.spare}` : 'yours'}</T>}
              </View>); })}
          </ScrollView>
        </View>
      )}
      {who && <TenantSheet home={flat} onClose={() => setWho(false)} />}
      {things}
      {toast}
    </View>
  );
}

const s = StyleSheet.create({
  root: { flex: 1, userSelect: 'none', backgroundColor: '#8fb6c4', overflow: 'hidden' },
  name: { position: 'absolute', top: 10, alignSelf: 'center', alignItems: 'center', backgroundColor: '#fdf0d6', borderRadius: 14, paddingHorizontal: 16, paddingTop: 3, paddingBottom: 5, zIndex: 11 },
  ring: { position: 'absolute', borderWidth: 2, borderRadius: 10, borderColor: '#fff0c4', borderStyle: 'dashed' },
  words: { backgroundColor: '#fdf0d6', borderRadius: 14, paddingHorizontal: 13, paddingVertical: 6, borderWidth: 1.5, borderColor: '#4a2a10' },
  step: { position: 'absolute', top: 10, alignSelf: 'center', backgroundColor: '#fdf0d6', borderRadius: 16, paddingHorizontal: 16, paddingVertical: 5, zIndex: 30 },
  price: { position: 'absolute', width: 240, alignItems: 'center', zIndex: 40 },
  priceIn: { backgroundColor: '#fdf0d6', borderRadius: 11, paddingHorizontal: 9, paddingVertical: 2 },
  corner: { position: 'absolute', right: 14, zIndex: 40, flexDirection: 'row', gap: 8 },
  dot: { width: 34, height: 34, borderRadius: 17, borderWidth: 2, borderColor: '#8a6a4a' },
  pot: { width: 54, height: 54, borderRadius: 14, alignItems: 'center', justifyContent: 'center', backgroundColor: '#f3deb6', borderWidth: 2.5, borderColor: 'transparent' },
  potOn: { backgroundColor: '#fffaf0', borderColor: '#7f9f6b' },
  on: { borderColor: '#4a2a10', borderWidth: 3.5 },
  swatch: { borderRadius: 9, borderWidth: 2, borderColor: '#cbb08a', overflow: 'hidden' },
  bar: { position: 'absolute', left: 0, right: 0, bottom: 0, height: BAR, flexDirection: 'row', alignItems: 'center', gap: 6, paddingHorizontal: 12, backgroundColor: '#fdf0d6', borderTopLeftRadius: 20, borderTopRightRadius: 20, zIndex: 42, shadowColor: '#3a1e0c', shadowOpacity: 0.35, shadowRadius: 10, shadowOffset: { width: 0, height: -2 }, elevation: 12 },
  tool: { width: 38, height: 40 },
  chip: { borderRadius: 7, overflow: 'hidden', borderWidth: 1.5, borderColor: '#5a3418' },
  gap: { width: 2, height: 40, borderRadius: 1, backgroundColor: '#ead2a4', marginHorizontal: 3 },
});
