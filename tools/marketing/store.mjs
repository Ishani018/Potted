// Every picture the shops ask for.  node store.mjs RAW_DIR OUT_DIR [only-set]
import fs from 'fs'; import { card, page, sky, sill, potted, pet, person, hung, text, small, img, thing } from './card.mjs'; import { render } from './render.mjs';
const main = process.argv[1].endsWith('store.mjs'), [raw, out, only] = main ? process.argv.slice(2) : [process.env.RAW]; const R = (n) => `${raw}/phone_${n}.png`;
export const CARDS = [
  { id: '1_welcome', hour: 'sunrise', look: .5, shot: R('home'), sign: 1, size: 10, sub: '', ledge: 'Your own little plant shop, in a town under a castle', left: [['plant', 'peony', 11, 0, 0, 1], ['pet', 'my_aki', 0, 0.82, .34, .82, 1]], right: [['plant', 'hydrenga', 18, 0, 0, 1], ['can', '', 0, 1.05, .36, .72]] },
  { id: '2_grow', hour: 'morning', look: .22, shot: R('greenhouse'), title: 'Grow a garden', sub: 'Plant it, water it, watch it bloom', left: [['plant', 'daisy', 5, 0, 0, 1], ['can', '', 0, 1.0, .36, .75]], right: [['plant', 'poppy', 14, 0, 0, 1], ['pet', 'my_milk', 0, 1.0, .34, .8, 1]] },
  { id: '3_customers', hour: 'noon', look: .8, shot: R('florist'), title: 'Meet the neighbours', sub: 'Everyone has a favourite flower', left: [['person', 'clara', 0, .02, .1, 1], ['plant', 'marigold', 22, .95, .4, .62]], right: [['person', 'walt', 0, 0, .1, 1, 1], ['plant', 'rose', 17, .95, .4, .62]] },
  { id: '4_bouquets', hour: 'golden', look: .1, shot: R('bouquet'), title: 'Tie every bouquet by hand', sub: 'Pick the flowers, the paper and the ribbon', left: [['plant', 'rose', 2, 0, 0, 1], ['pet', 'my_martin', 0, .55, .42, .74]], right: [['plant', 'snapdragon', 3, 0, 0, 1], ['plant', 'daisy', 13, 1.0, .4, .6]] },
  { id: '5_pets', hour: 'sunset', look: .62, shot: R('petshop'), title: 'Bring a friend home', sub: 'Cats and dogs to feed, wash and spoil', left: [['pet', 'my_storm', 0, .04, .02, 1.25], ['pet', 'my_oreo', 0, 1.15, .42, .8]], right: [['pet', 'my_brownie', 0, .06, .02, 1.12], ['pet', 'my_koazysleeping', 0, 1.15, .42, .78, 1]] },
  { id: '6_town', hour: 'dusk', look: .36, shot: R('town'), title: 'A whole town to wander', sub: 'A nursery, a market, a café and a florist', left: [['person', 'nori', 0, .02, .1, 1]], right: [['person', 'theo', 0, 0, .1, 1, 1], ['pet', 'my_cherry', 0, 1.15, .42, .75, 1]] },
  { id: '7_build', hour: 'evening', look: .7, shot: R('build'), title: 'Build your dream house', sub: 'Square by square, from the ladder to the roof', left: [['plant', 'moonbell', 20, 0, 0, 1], ['thing', 'assets/ui/t_hammer.webp', 1, 1.0, .36, .62]], right: [['plant', 'goldenrose', 30, 0, 0, 1], ['pet', 'my_tiger', 0, 1.0, .34, .8, 1]] },
  { id: '8_home', hour: 'night', look: .5, shot: R('flat'), title: 'Make it cosy', sub: 'Fires to light, sofas to choose, room for everyone', left: [['plant', 'frostrose', 9, 0, 0, 1], ['pet', 'my_ebonyandivory', 0, 1.1, .42, .85]], right: [['plant', 'midnightlily', 24, 0, 0, 1], ['pet', 'my_george', 0, 1.0, .34, .8, 1]] },
];
if (main) {
const SETS = { android_phone: [1920, 1080], android_tablet: [2560, 1440], ios_iphone_6_9: [2868, 1320, 'side'], ios_ipad_13: [2752, 2064] }; const jobs = [];
for (const [set, [w, h, layout]] of Object.entries(SETS)) { if (only && only !== set) continue; fs.mkdirSync(`${out}/${set}`, { recursive: true }); for (const c of CARDS) { const s = layout === 'side' && c.title ? { title: { '2_grow': 'Grow<br>a garden', '3_customers': 'Meet the<br>neighbours', '4_bouquets': 'Tie every<br>bouquet<br>by hand', '5_pets': 'Bring a<br>friend home', '6_town': 'A whole town<br>to wander', '7_build': 'Build your<br>dream house', '8_home': 'Make it<br>cosy' }[c.id] } : {}; jobs.push({ out: `${out}/${set}/${c.id}.png`, w, h, html: card({ ...c, ...s, w, h, layout }) }); } }
if (!only || only === 'feature') {
  const w = 1024, h = 500, top = 436; let o = sky(w, h, 'sunset', .5, 1.02, 1.0) + sill(w, h, top, 'sunset') + hung('petunia', 'basket', 104, 8, 84) + hung('jasmine', 'macrame', 930, 4, 76);
  o += potted('hydrenga', 18, 92, 458, 120) + potted('daisy', 5, 210, 470, 84) + pet('my_aki', 292, 474, 112) + potted('poppy', 14, 934, 458, 120) + potted('peony', 11, 818, 470, 84) + pet('my_milk', 738, 474, 108, 1);
  o += img('potted_marketing/logos_icons/potted_logo_sign.png', 512 - 262, 60, 524, 524 * 941 / 1672); jobs.push({ out: `${out}/feature_graphic_1024x500.png`, w, h, html: page(w, h, o) });
}
await render(jobs); console.log(jobs.length, 'pictures');
}
