// The plain game screens that go inside the store pictures.  node shots.mjs phone|tablet|ipad OUT_DIR [name ...]
import { browser, page, patch, go, table, HOUSE } from './world.mjs';
const [dev, out, ...only] = process.argv.slice(2); const D = { phone: [860, 484, 2.4], tablet: [1280, 800, 2], ipad: [1376, 1032, 2] }[dev]; const b = await browser();
const snap = (p, n) => p.screenshot({ path: `${out}/${dev}_${n}.png` }); const errs = [];
const drag = async (p, a, c) => { const [x0, y0] = await table(p, ...a), [x1, y1] = await table(p, ...c); await p.mouse.move(x0, y0); await p.mouse.down(); for (let i = 1; i <= 9; i++) { await p.mouse.move(x0 + (x1 - x0) * i / 9, y0 + (y1 - y0) * i / 9); await p.waitForTimeout(16); } await p.mouse.up(); await p.waitForTimeout(380); };
const jobs = {
  street: async (p) => { await go(p, 'Main', undefined, 2600); }, greenhouse: async (p) => { await go(p, 'Garden', { room: 1 }); }, balcony: async (p) => { await go(p, 'Garden', { room: 2 }); }, sunroom: async (p) => { await go(p, 'Garden', { room: 3 }); },
  petshop: async (p) => { await go(p, 'PetShop'); }, nursery: async (p) => { await go(p, 'Nursery'); }, town: async (p) => { await go(p, 'Map'); }, florist: async (p) => { await go(p, 'Counter', undefined, 3200); }, home: async (p) => { await go(p, 'Home', undefined, 2600); }, flat: async (p) => { await go(p, 'Flat', { flat: 3 }, 3600); }, market: async (p) => { await go(p, 'Trade', undefined, 2400); }, petfood: async (p) => { await go(p, 'PetFood', undefined, 2400); },
  build: async (p) => { await patch(p, { plot: HOUSE(), ownedPets: ['milk', 'aki'] }); await go(p, 'Plot', undefined, 6500); },
  bouquet: async (p) => { await go(p, 'Bouquet'); await drag(p, [820, 130], [750, 420]); for (const f of [[98, 125], [252, 125], [406, 290]]) await drag(p, f, [750, 420]); await p.waitForTimeout(700); await drag(p, [1077, 151], [750, 470]); await p.waitForTimeout(1500); await drag(p, [1112, 395], [750, 470]); await p.waitForTimeout(1100); },
};
const names = only.length ? only : Object.keys(jobs); let i = 0;
await Promise.all([0, 1, 2].map(async () => { while (i < names.length) { const n = names[i++]; const p = await page(b, ...D); try { await jobs[n](p); await snap(p, n); } catch (e) { errs.push(n + ': ' + e.message.split('\n')[0]); } errs.push(...p.errs); await p.context().close(); } }));
await b.close(); console.log(dev, 'done', errs);
