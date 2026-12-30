// A lived-in Potted save for pictures and films, and hands to play it with. Needs the game served on the web:
//   npx expo start --web --port 8123      then      PORT=8123 node tools/marketing/<script>.mjs
import { createRequire } from 'module';
const { chromium } = createRequire(process.env.PW || '/Users/ishani/Desktop/Projects/finlit/shots_tool/package.json')('playwright');
const PORT = process.env.PORT || 8124;
export async function browser() { return chromium.launch({ headless: true }); }

const X = (c) => c * 25;
export const HOUSE = () => {
  const B = {}, W = {}; const rect = (o, id, c0, c1, r0, r1) => { for (let c = c0; c <= c1; c++) for (let r = r0; r <= r1; r++) o[c + ',' + r] = id; };
  rect(B, 'stone', 18, 31, 17, 17); rect(B, 'brick', 18, 18, 12, 16); rect(B, 'brick', 31, 31, 12, 16); rect(B, 'wood', 18, 37, 11, 11); rect(B, 'wood', 18, 18, 6, 10); rect(B, 'wood', 37, 37, 6, 10); rect(B, 'ladder', 30, 30, 11, 16); rect(B, 'pillar', 36, 36, 12, 17); rect(B, 'deck', 13, 17, 11, 11); rect(B, 'rail', 13, 17, 10, 10); rect(B, 'fence', 38, 43, 17, 17); rect(B, 'fence', 10, 13, 17, 17);
  rect(W, 'peony', 19, 30, 12, 16); rect(W, 'stripe', 19, 36, 6, 10);
  const items = [['d', 'door', 20.6, 17], ['w1', 'o_win_square', 24.5, 0, 70 + X(13.9)], ['rg', 'f_red_rugoval', 24.4, 17], ['fp', 'f_red_fireplace', 28, 17], ['so', 'f_red_sofa', 24.4, 17], ['tn', 'f_red_nightstand', 22.4, 17], ['w2', 'o_win_flower', 24, 0, 70 + X(7.7)], ['rb', 'f_cream_rug', 24, 11], ['bd', 'f_red_bed', 24, 11], ['ns', 'f_red_nightstand', 21, 11], ['w3', 'o_win_arch', 32.5, 0, 70 + X(8)], ['ar', 'f_cream_armchair', 34.8, 11], ['st', 'f_red_sidetable', 29, 11], ['fb', 'o_flowerbox', 33.5, 18], ['fb2', 'o_flowerbox', 16.2, 18]]
    .map(([id, key, c, r, y]) => ({ id, key, x: X(c), ...(y ? { y } : { r }) }));
  return { blocks: B, walls: W, roofs: [{ id: 'r1', x: 18, w: 20, r: 5, c: 'clay' }], items: [...items, { id: 'ch', key: 'o_chimney', x: X(23), roof: 'r1' }], guests: [{ who: 'iris', at: '19,10', since: 1, paid: '2099-01-01' }, { who: 'clara', at: '19,16', since: 1, paid: '2099-01-01' }] };
};

export async function page(b, w, h, dsf, video) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: dsf }); const p = await ctx.newPage(); p.setDefaultTimeout(9000); if (video) await p.clock.install(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.goto(`http://localhost:${PORT}/`); await p.waitForFunction(() => globalThis.__pottedNav?.isReady?.() && globalThis.__pottedGame?.stateRef.current.initialized, null, { timeout: 30000 }); await p.waitForTimeout(700);
  await p.evaluate(() => {
    const g = globalThis.__pottedGame, s = g.stateRef.current, now = Date.now(), slots = {};
    const put = (id, room, type, flowerKey, stage, pot, more) => { slots[id] = { slotId: id, room, type, flowerKey, stage, plantedAt: now, lastWatered: now, wilting: false, pest: null, shieldUntil: null, hasPot: true, pot, ...more }; };
    [['daisy', 3, 5], ['rose', 2, 14], ['poppy', 3, 30], ['marigold', 3, 11], ['peony', 3, 17], ['hydrenga', 3, 18], ['snapdragon', 3, 3], ['goldenrose', 2, 22], ['moonbell', 2, 8]].forEach((a, i) => put('r1_p' + (i + 1), 1, 'potted', ...a));
    [['petunia', 3, 'basket'], ['jasmine', 3, 'macrame'], ['Bougainvillea', 3, 'terracotta'], ['stringofpearls', 3, 'bowl'], ['Philodendron', 3, 'macramethin'], ['petunia', 2, 'chain'], ['jasmine', 2, 'barrel'], ['Bougainvillea', 2, 'macrame']].forEach((a, i) => put('r2_h' + (i + 1), 2, 'hanging', ...a));
    [['peony', 3, 5], ['daisy', 2, 11], ['hydrenga', 3, 14], ['midnightlily', 2, 30], ['poppy', 2, 18], ['rose', 3, 17], ['snapdragon', 2, 5], ['ivoryhibiscus', 2, 3], ['marigold', 3, 22], ['frostrose', 2, 8], ['daisy', 3, 14], ['blushmonstera', 2, 30], ['goldenrose', 2, 11]].forEach((a, i) => put('r3_p' + (i + 1), 3, 'potted', ...a));
    [['petunia', 3, 'macrame'], ['Philodendron', 3, 'basket'], ['stringofpearls', 3, 'terracotta'], ['jasmine', 3, 'bowl']].forEach((a, i) => put('r3_h' + (i + 1), 3, 'hanging', ...a));
    const F = {}; ['daisy', 'poppy', 'rose', 'hydrenga', 'petunia', 'jasmine', 'marigold', 'peony', 'snapdragon'].forEach((x, i) => { F[x] = 3 + (i * 2) % 5; }); const book = {}; ['daisy', 'rose', 'poppy', 'peony', 'petunia', 'jasmine', 'hydrenga', 'moonbell'].forEach((k) => { book[k] = { grown: 2, firstAt: now }; });
    g.dispatch({ type: 'LOAD', payload: { ...s, notices: [], slots: { ...s.slots, ...slots }, player: { ...s.player, newcomer: false, coins: 2480, xp: 5000, customersServed: 12, harvestCount: 30, strays: [], lastStrayAt: now, decorated: true, ownedPPots: [4, 5, 14, 30, 11, 17], flowerBook: book, harvestedFlowers: F, ownedApartments: [1, 3], ownedPets: ['aki', 'storm', 'milk', 'cherry'], petPlacements: { storm: 'all', milk: 'all' }, customerBook: { clara: { served: 3 }, iris: { served: 2 }, ben: { served: 2 } }, tenants: { 3: { who: 'clara', since: 1, paid: '2099-01-01' } } } } });
  });
  await p.waitForTimeout(200); await patch(p, {}, { notices: [] }); p.errs = errs; return p;
}
export const patch = (p, player, top = {}) => p.evaluate(([player, top]) => { const g = globalThis.__pottedGame, s = g.stateRef.current; g.dispatch({ type: 'LOAD', payload: { ...s, ...top, player: { ...s.player, ...player } } }); }, [player, top]);
export async function go(p, name, params, ms = 1900) {
  if (name === 'Garden' && params?.room) await p.evaluate((r) => globalThis.__pottedGame.dispatch({ type: 'SET_ROOM', room: r }), params.room);
  await p.evaluate(([n, q]) => globalThis.__pottedNav.reset({ index: 0, routes: [{ name: n, params: q }] }), [name, params]); await p.waitForTimeout(ms);
}
// a point given in the bouquet table's own 1376 x 768 picture
export const table = async (p, x, y) => { const r = await p.evaluate(() => { const t = [...document.querySelectorAll('img')].filter((i) => /(\/|%2F)(table|counter_bg)\.webp/.test(i.src) && i.parentElement.getBoundingClientRect().width).pop(); const q = t.parentElement.parentElement.getBoundingClientRect(), z = t.parentElement.getBoundingClientRect(); const u = z.width ? z : q; return [u.left, u.top, u.width, u.height]; }); return [r[0] + x / 1376 * r[2], r[1] + y / 768 * r[3]]; };
