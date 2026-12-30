import { PETS, CUSTOMERS, HANGING_PLANTS, POTTED_FLOWERS, PET_FOOD } from '../constants/gameData';
import { DECOR } from '../engine/decor';
import { itemsIn, priceOf, pictureUp, homeOfRoom, homesOf, PAPER_PRICE, PLANT_FLOWERS } from '../engine/house';
import { STRIPS, stripsOf } from '../engine/walls';
import { dealPrice } from '../engine/deals';
import { dayKey, dayNum, isNewDay } from '../engine/clock';
import { ready, settled, rentOf, rentDue, rentDays, newWish } from '../engine/tenants';
import { GOALS, isDone, claimed } from '../engine/goals';
import { itemOf, SERVINGS, MEAL, MEAL_HOURS, TREATS, TIDY, TIDY_MS, CLEAN_MS, SPRAY_MS, favouriteOf, petOf, heartsOf, isMuddy, whyNot, treatsToday, LOVE_STEPS } from '../engine/care';
import { makeRand } from '../engine/rand';
import { mine, shellOf, plotOf, defOf, fits, tidy, stands, settleIn, roomsIn, giftOf, heartsIn, giftReady, WALLS } from '../engine/plot';

// Homes, tenants, pet care and goals. Called for every action the main reducer does not know. Returns the same state when nothing may happen.
const say = (state, text, more = {}) => ({ ...state, notices: [...state.notices, { id: `n_${Date.now()}_${state.notices.length}`, text, ...more }] });
const player = (state, patch) => ({ ...state, player: { ...state.player, ...patch } });
const add = (o, k, n = 1) => { const out = { ...(o ?? {}) }; out[k] = (out[k] ?? 0) + n; if (out[k] <= 0) delete out[k]; return out; };
const petName = (p, k) => p.petNames?.[k] ?? PETS[k]?.name ?? 'Your pet';

// love for a pet, with a word when it reaches a new heart
function giveLove(state, k, n, patch = {}) {
  const p = state.player, now = petOf(p, k), before = heartsOf(p, k);
  let next = player(state, { pets: { ...(p.pets ?? {}), [k]: { ...now, ...patch, love: Math.min(LOVE_STEPS[4] + 50, now.love + n) } } });
  const after = heartsOf(next.player, k);
  if (after > before) next = say(next, after >= 5 ? `${petName(p, k)} adores you!` : `${petName(p, k)} loves you a little more: ${after} ${after === 1 ? 'heart' : 'hearts'}`);
  return next;
}

// What putting out one more of these takes: from your bag, a flower you grew, or coins. null = you can't.
function cost(p, def, now) {
  if (def.door || def.part) return { patch: {}, paid: 0 };
  if (def.painting) return !(p.ownedPaintings ?? []).includes(def.painting) || pictureUp(p, def.key) ? null : { patch: {}, paid: 0 };
  if (p.store?.[def.key] > 0) {      // bought a moment ago and put in the bag: it can still go back to the shop
    const list = p.recent ?? [], q = list.find((v) => v.key === def.key && now - v.bought < 600000);
    return { patch: { store: add(p.store, def.key, -1), ...(q ? { recent: list.filter((v) => v !== q) } : {}) }, paid: q?.paid ?? 0, bought: q?.bought };
  }
  if (def.plantKey) return (p.harvestedFlowers?.[def.plantKey] ?? 0) < PLANT_FLOWERS ? null : { patch: { harvestedFlowers: add(p.harvestedFlowers, def.plantKey, -PLANT_FLOWERS) }, paid: 0 };
  const price = dealPrice(def, now, priceOf(def));
  return p.coins < price ? null : { patch: { coins: p.coins - price }, paid: price };
}
const placeOf = (p, a) => (a.flat ? p.flats?.[a.flat] : plotOf(p));                                                  // your plot, or one of your flats
const keep = (p, a, plot) => (a.flat ? { flats: { ...p.flats, [a.flat]: plot } } : { plot });
// The plot after a change: loose things go back in the bag, and people come or go.
function plotTo(state, action, plot, now) {
  const { plot: next, loose } = tidy(plot); let store = state.player.store ?? {};
  loose.forEach((it) => { const d = defOf(it.key); if (d && !d.door && !d.part && !d.painting) store = add(store, it.key); });
  const recent = [...(state.player.recent ?? []), ...loose.filter((q) => justBought(q, now)).map(({ key, paid, bought }) => ({ key, paid, bought }))].filter((q) => justBought(q, now));
  const { guests, news } = action.flat ? { guests: [], news: [] } : settleIn(state.player, next, now);      // in a flat you choose who lives there
  let out = player(state, { store, recent, ...keep(state.player, action, { ...next, guests }) });
  const back = loose.filter((it) => !defOf(it.key)?.door && !defOf(it.key)?.part).length;
  const free = loose.filter((it) => defOf(it.key)?.part);
  if (free.length && !back) out = say(out, free.length === 1 ? `The ${{ window: 'window', chimney: 'chimney', flowerbox: 'flower box' }[defOf(free[0].key).type]} came down with it. Undo puts it back` : `${free.length} things came down with it. Undo puts them back`, { loose: true });
  if (back) out = say(out, back === 1 ? 'One thing came loose. It is back in your bag' : `${back} things came loose. They are back in your bag`, { loose: true });
  news.forEach((v) => { out = say(out, v.gone ? `${CUSTOMERS[v.who]?.name ?? 'Someone'} moved out: the room is open to the wind` : v.friend ? `${CUSTOMERS[v.who].name} has moved in, to be near ${CUSTOMERS[v.friend].name}!` : `${CUSTOMERS[v.who].name} has moved in!`, { loose: true }); });
  return out;
}

// ── Undo while you build ──
// Each change to a home is remembered with what it took and gave, and Undo turns exactly that back: the home as it was, and the difference in coins, bag and flowers.
const COUNTS = ['store', 'harvestedFlowers'], SUMS = ['coins', 'placedCount', 'wishesGranted'], KEEP = ['PLOT_BUILD', 'PLOT_PUT', 'PLOT_TAKE', 'PLOT_RETURN', 'PLOT_PAINT'];
function undone(state, action) {
  const past = state.past ?? [], u = past[past.length - 1], p = state.player; if (!u || u.flat !== (action.flat ?? null)) return state;
  const patch = keep(p, action, u.before.plot);
  SUMS.forEach((k) => { patch[k] = Math.max(0, (p[k] ?? 0) + (u.before[k] ?? 0) - (u.after[k] ?? 0)); });
  COUNTS.forEach((k) => { let o = p[k] ?? {}; new Set([...Object.keys(u.before[k] ?? {}), ...Object.keys(u.after[k] ?? {})]).forEach((q) => { const d = (u.before[k]?.[q] ?? 0) - (u.after[k]?.[q] ?? 0); if (d) o = { ...o, [q]: Math.max(0, (o[q] ?? 0) + d) }; }); patch[k] = o; });
  if (u.before.tenants !== u.after.tenants) patch.tenants = u.before.tenants;
  if (u.before.ownedPapers !== u.after.ownedPapers) patch.ownedPapers = u.before.ownedPapers;
  patch.recent = u.before.recent;
  return { ...player(state, patch), past: past.slice(0, -1), notices: (state.notices ?? []).filter((n) => !n.loose) };
}
export default function homeReducer(state, action) {
  if (action.type === 'PLOT_START') return { ...state, past: [] };
  if (action.type === 'PLOT_UNDO') return undone(state, action);
  const next = change(state, action); if (next === state || !KEEP.includes(action.type)) return next;
  const pick = (p) => ({ plot: placeOf(p, action), ...Object.fromEntries([...SUMS, ...COUNTS, 'tenants', 'ownedPapers', 'recent'].map((k) => [k, p[k]])) });
  return { ...next, past: [...(state.past ?? []).slice(-29), { flat: action.flat ?? null, before: pick(state.player), after: pick(next.player) }] };
}
const JUST = 600000, justBought = (q, now) => q.paid && now - q.bought < JUST;                // how long a piece can go back to the shop
function change(state, action) {
  const p = state.player, now = action.now ?? Date.now();
  switch (action.type) {
    // Put something in a room: from your storage if it is there, otherwise it is bought. A plant takes a flower you grew; a picture hangs in one place.
    case 'PLACE_APT_ITEM': {
      const room = action.aptId, it = action.item, def = DECOR[it?.key];
      if (!def || !homesOf(p).includes(homeOfRoom(room))) return state;
      const list = itemsIn(p, room);
      if (list.length >= 40 || list.some((q) => q.id === it.id)) return state;
      let patch = {}, paid = 0;
      if (def.painting) { if (!(p.ownedPaintings ?? []).includes(def.painting) || pictureUp(p, def.key)) return state; }
      else if (p.store?.[def.key] > 0) patch = { store: add(p.store, def.key, -1) };
      else if (def.plantKey) {
        if ((p.harvestedFlowers?.[def.plantKey] ?? 0) < PLANT_FLOWERS) return state;
        patch = { harvestedFlowers: add(p.harvestedFlowers, def.plantKey, -PLANT_FLOWERS) };
      } else {
        const price = dealPrice(def, now, priceOf(def));
        if (p.coins < price) return state;
        patch = { coins: p.coins - price }; paid = price;
      }
      const granted = p.tenants?.[homeOfRoom(room)]?.wish === def.type && !!def.type;   // a present for a tenant is theirs: it cannot be taken back to the shop
      let next = player(state, { ...patch, apartmentItems: { ...(p.apartmentItems ?? {}), [room]: [...list, paid && !granted ? { ...it, paid, bought: now } : it] }, placedCount: (p.placedCount ?? 0) + 1 });
      // a tenant's wish comes true
      const home = homeOfRoom(room), t = p.tenants?.[home];
      if (t?.wish && def.type === t.wish) {
        const gift = 30 + Math.round(priceOf(def) * 0.6);
        next = player(next, { coins: next.player.coins + gift, wishesGranted: (p.wishesGranted ?? 0) + 1, tenants: { ...p.tenants, [home]: { ...t, wish: null, wishDay: dayKey(now) } } });
        next = say(next, `${CUSTOMERS[t.who].name}: “You remembered!” Here is ${gift} coins to say thank you.`);
      }
      return next;
    }
    case 'REMOVE_APT_ITEM': case 'RETURN_APT_ITEM': {                  // put away, or taken back to the shop for what it cost if it is only just bought
      const list = itemsIn(p, action.aptId), it = list.find((q) => q.id === action.id), back = action.type === 'RETURN_APT_ITEM';
      if (!it || (back && !(it.paid && now - it.bought < 600000))) return state;
      const gone = new Set([it.id]); for (let n = 0; n !== gone.size;) { n = gone.size; list.forEach((q) => gone.has(q.on) && gone.add(q.id)); }
      const kids = list.filter((q) => q !== it && gone.has(q.id));      // what stood on it goes away with it
      let store = p.store ?? {};
      [it, ...kids].forEach((q) => { if (!DECOR[q.key]?.painting && !(back && q === it)) store = add(store, q.key); });
      return player(state, { store, coins: p.coins + (back ? it.paid : 0), apartmentItems: { ...(p.apartmentItems ?? {}), [action.aptId]: list.filter((q) => !gone.has(q.id)) } });
    }
    case 'PAINT_APT_ITEM': {                                           // a new coat of paint, as often as you like
      const list = itemsIn(p, action.aptId), it = list.find((q) => q.id === action.id), d = it && DECOR[it.key], key = d?.furniture && `f_${action.set}_${d.type}`;
      if (!key || !DECOR[key] || key === it.key) return state;
      return player(state, { apartmentItems: { ...(p.apartmentItems ?? {}), [action.aptId]: list.map((q) => (q.id === it.id ? { ...q, key } : q)) } });
    }
    case 'LIGHT_APT_ITEM': {
      const list = itemsIn(p, action.aptId);
      return player(state, { apartmentItems: { ...(p.apartmentItems ?? {}), [action.aptId]: list.map((q) => (q.id === action.id ? { ...q, off: !q.off } : q)) } });
    }
    case 'SET_WALLPAPER': {                                            // paper: null = the one it came with. A roll is bought once and then papers any room.
      const { room, paper } = action, owned = p.ownedPapers ?? [], used = Object.values(p.wallpaper ?? {}).flat();
      if (!homesOf(p).includes(homeOfRoom(room))) return state;
      const free = !paper || owned.includes(paper) || used.includes(paper);
      if (!free && p.coins < PAPER_PRICE) return state;
      return player(state, { coins: p.coins - (free ? 0 : PAPER_PRICE), ownedPapers: paper && !owned.includes(paper) ? [...owned, paper] : owned, wallpaper: { ...(p.wallpaper ?? {}), [room]: paper } });
    }

    case 'ROLL_WALL': {                                                // one strip of the wall: { room, strip, paper }
      const { room, strip, paper } = action, owned = p.ownedPapers ?? [], was = stripsOf(p.wallpaper?.[room]);
      if (!homesOf(p).includes(homeOfRoom(room)) || !(strip >= 0 && strip < STRIPS) || was[strip] === (paper ?? null)) return state;
      const free = !paper || owned.includes(paper) || Object.values(p.wallpaper ?? {}).flat().includes(paper);
      if (!free && p.coins < PAPER_PRICE) return state;
      const now2 = was.map((q, i) => (i === strip ? paper ?? null : q));
      return player(state, { coins: p.coins - (free ? 0 : PAPER_PRICE), ownedPapers: paper && !owned.includes(paper) ? [...owned, paper] : owned, wallpaper: { ...(p.wallpaper ?? {}), [room]: now2.every((q) => q === now2[0]) ? now2[0] : now2 } });
    }

    // ── Your own plot ──
    case 'PLOT_BUILD': {                                               // blocks, papers and roofs are free, except a wallpaper you don't have yet
      const id = action.paper, w = id && WALLS.find((q) => q.id === id), owned = p.ownedPapers ?? [], free = !w || w.free || owned.includes(id) || Object.values(p.wallpaper ?? {}).flat().includes(id);
      if (!free && p.coins < PAPER_PRICE) return state;
      const was = placeOf(p, action); if (!was) return state;
      const inside = (o) => Object.fromEntries(Object.entries(o).filter(([k]) => mine(was, ...k.split(',').map(Number))));
      const next = action.flat ? { ...was, blocks: { ...inside(action.plot.blocks), ...shellOf(action.flat) }, walls: inside(action.plot.walls) } : { ...was, blocks: action.plot.blocks, walls: action.plot.walls, roofs: action.plot.roofs };
      return plotTo(free ? state : player(state, { coins: p.coins - PAPER_PRICE, ownedPapers: [...owned, id] }), action, next, now);
    }
    case 'PLOT_PUT': {                                                 // something new, or something moved to a new place
      const { no, nudge, ...it } = action.item, def = defOf(it.key), was = placeOf(p, action), old = was?.items.find((q) => q.id === it.id);
      if (!was || old?.fix || it.key === 'gdoor') return state;
      if (!fits(def) || no || (!old && was.items.length >= 150)) return state;
      const pay = old ? { patch: {}, paid: 0 } : cost(p, def, now); if (!pay) return state;
      const t = action.flat && !old && p.tenants?.[action.flat], wished = !!t?.wish && def.type === t.wish;      // a present for a tenant is theirs: it cannot be taken back to the shop
      const next = { ...was, items: [...was.items.filter((q) => q.id !== it.id).map((q) => (nudge?.[q.id] != null && q.on === it.on ? { ...q, dx: nudge[q.id] } : q)), pay.paid && !wished ? { ...it, paid: pay.paid, bought: pay.bought ?? now } : it] };
      if (!stands(next, it)) return state;
      const done = plotTo(player(state, { ...pay.patch, ...(old ? {} : { placedCount: (p.placedCount ?? 0) + 1 }) }), action, next, now);
      if (!wished) return done;
      const gift = 30 + Math.round(priceOf(def) * 0.6);
      return say(player(done, { coins: done.player.coins + gift, wishesGranted: (p.wishesGranted ?? 0) + 1, tenants: { ...p.tenants, [action.flat]: { ...t, wish: null, wishDay: dayKey(now) } } }), `${CUSTOMERS[t.who].name}: “You remembered!” Here is ${gift} coins to say thank you.`);
    }
    case 'PLOT_TAKE': case 'PLOT_RETURN': {
      const was = placeOf(p, action), it = was?.items.find((q) => q.id === action.id), back = action.type === 'PLOT_RETURN'; if (!it || it.fix || (back && !(it.paid && now - it.bought < 600000))) return state;
      const gone = was.items.filter((q) => q.id === it.id || q.on === it.id); let store = p.store ?? {};
      gone.forEach((q) => { const d = defOf(q.key); if (!d.door && !d.part && !d.painting && !(back && q === it)) store = add(store, q.key); });
      const recent = [...(p.recent ?? []), ...gone.filter((q) => justBought(q, now) && !(back && q === it)).map(({ key, paid, bought }) => ({ key, paid, bought }))];
      return plotTo(player(state, { store, recent, coins: p.coins + (back ? it.paid : 0) }), action, { ...was, items: was.items.filter((q) => !gone.includes(q)) }, now);
    }
    case 'PLOT_LIGHT': { const was = placeOf(p, action); return !was ? state : player(state, keep(p, action, { ...was, items: was.items.map((q) => (q.id === action.id ? { ...q, off: !q.off } : q)) })); }
    case 'PLOT_PAINT': { const was = placeOf(p, action); return !was ? state : player(state, keep(p, action, { ...was, items: was.items.map((q) => { const d = defOf(q.key), key = d?.furniture && `f_${action.set}_${d.type}`; return q.id === action.id && DECOR[key] ? { ...q, key, paid: undefined, bought: undefined } : q; }) })); }      // once painted, it is yours to keep
    case 'PLOT_GIFT': {                                                // the few coins somebody leaves you each morning
      const was = plotOf(p), v = (was.guests ?? []).find((q) => q.who === action.who); if (!v || !giftReady(v, now)) return state;
      const n = giftOf(heartsIn(p, roomsIn(was).find((q) => q.set.has(v.at)), v.who));
      return say(player(state, { coins: p.coins + n, plot: { ...was, guests: was.guests.map((q) => (q === v ? { ...q, paid: dayKey(now) } : q)) } }), `${CUSTOMERS[v.who].name} left you ${n} coins`);
    }

    // ── Things furniture does ──
    case 'NAP': {                                                      // once a day: two hours pass for the plants and the pets who are out
      if (!isNewDay(p.napDay, now)) return state;
      const H2 = 2 * 3600000, slots = Object.fromEntries(Object.entries(state.slots).map(([k, s]) => [k, s.flowerKey && s.lastWatered ? { ...s, lastWatered: s.lastWatered - H2 } : s]));
      const adventures = Object.fromEntries(Object.entries(p.adventures ?? {}).map(([k, a]) => [k, { ...a, endsAt: a.endsAt - H2 }]));
      return say({ ...player(state, { napDay: dayKey(now), adventures }), slots }, 'A lovely nap. Two hours went by in your gardens.');
    }
    case 'BAKE': {
      const { flowerKey } = action;
      if ((p.harvestedFlowers?.[flowerKey] ?? 0) < 1) return state;
      return say(player(state, { harvestedFlowers: add(p.harvestedFlowers, flowerKey, -1), pantry: add(p.pantry, 'homemade') }), 'Fresh from the oven: a homemade pet treat');
    }
    case 'BATH_PETS': {                                                // your own bath washes everyone who is muddy, once a day
      const muddy = (p.ownedPets ?? []).filter((k) => isMuddy(p, k, now) && !(p.adventures?.[k]?.endsAt > now));
      if (!muddy.length || !isNewDay(p.washDay, now)) return state;
      let next = player(state, { washDay: dayKey(now) });
      muddy.forEach((k) => { next = giveLove(next, k, 2, { muddyAt: null }); });
      return say(next, muddy.length === 1 ? `${petName(p, muddy[0])} had a bubble bath` : `${muddy.length} pets had a bubble bath`);
    }

    // ── Pet care ──
    case 'BUY_CARE': {
      const item = PET_FOOD.find((f) => f.key === action.itemKey);
      if (!item || p.coins < item.price || (p.pantry?.[item.key] ?? 0) + SERVINGS[item.key] > 40) return state;
      return player(state, { coins: p.coins - item.price, pantry: add(p.pantry, item.key, SERVINGS[item.key]) });
    }
    case 'USE_CARE': {                                                 // action: { petKey, itemKey }
      const { petKey: k, itemKey: key } = action, item = itemOf(key);
      if (!item || !(p.ownedPets ?? []).includes(k) || whyNot(p, k, key, now)) return state;
      const base = player(state, { pantry: add(p.pantry, key, -1) }), q = petOf(p, k), today = dayKey(now);
      if (MEAL.includes(key)) {
        const fav = favouriteOf(k) === key, had = p.petCare?.[k] ?? 0;
        let next = player(base, { petCare: { ...(p.petCare ?? {}), [k]: Math.max(now, had) + MEAL_HOURS[key] * 3600000 } });
        next = giveLove(next, k, fav ? 5 : 2, fav ? { fav: true } : {});
        return fav && !q.fav ? say(next, `You found it! ${petName(p, k)}’s favourite dinner is ${item.name}.`) : next;
      }
      if (TREATS.includes(key)) return giveLove(base, k, key === 'homemade' ? 4 : key === 'dental' ? 3 : 2, { day: today, treats: treatsToday(p, k, now) + 1, ...(key === 'training' ? { extra: true } : {}) });
      if (key === 'wipes') return giveLove(base, k, 1, { muddyAt: null });
      if (key === 'shampoo') return giveLove(base, k, 4, { muddyAt: null, cleanUntil: now + CLEAN_MS });
      if (key === 'deodoriser') return giveLove(base, k, 1, { sprayUntil: now + SPRAY_MS });
      if (TIDY.includes(key)) return player(base, { tidyUntil: { ...(p.tidyUntil ?? {}), [item.for]: now + TIDY_MS } });
      return state;
    }
    case 'STROKE_PET': {                                               // a cuddle: a little love once a day
      const { petKey: k } = action;
      if (!(p.ownedPets ?? []).includes(k) || !isNewDay(petOf(p, k).cuddle, now)) return state;
      return giveLove(state, k, 1, { cuddle: dayKey(now) });
    }

    case 'PET_HOME': return say(state, `${action.name || petName(p, action.petKey)} is waiting for you at home`);
    case 'PLAY_PET': {                                                 // a game of fetch: a little love once a day, and as much fun as you like
      const { petKey: k } = action;
      if (!(p.ownedPets ?? []).includes(k) || !isNewDay(petOf(p, k).played, now)) return state;
      return giveLove(state, k, 2, { played: dayKey(now) });
    }

    // ── People who live in your flats ──
    case 'MOVE_IN': {
      const { home, who } = action;
      if (!(p.ownedApartments ?? []).includes(home) || !CUSTOMERS[who] || p.tenants?.[home] || settled(p).includes(who) || !ready(p, home) || !(p.customerBook?.[who]?.served > 0)) return state;
      return player(state, { tenants: { ...(p.tenants ?? {}), [home]: { who, since: now, paid: dayKey(now), wish: null, wishDay: null } } });
    }
    case 'MOVE_OUT': {
      const tenants = { ...(p.tenants ?? {}) }; if (!tenants[action.home]) return state;
      delete tenants[action.home]; return player(state, { tenants });
    }
    case 'COLLECT_RENT': {
      const { home } = action; if (!rentDue(p, home, now)) return state;
      const t = p.tenants[home], days = Math.max(1, rentDays(p, home, now)), pay = rentOf(p, home) * days, wish = t.wish ?? (!t.wishDay || dayNum(dayKey(now)) - dayNum(t.wishDay) >= 2 ? newWish(p, home, makeRand(action.seed ?? Math.random())) : null);
      return say(player(state, { coins: p.coins + pay, tenants: { ...p.tenants, [home]: { ...t, paid: dayKey(now), wish } } }), `${CUSTOMERS[t.who].name} paid ${pay} coins rent${days > 1 ? ` for ${days} days` : ''}`);
    }

    // ── Goals ──
    case 'CLAIM_GOAL': {
      const g = GOALS.find((q) => q.id === action.id);
      if (!g || claimed(p, g) || !isDone(p, g)) return state;
      const { coins = 0, piece, food, food2 } = g.gift;
      let pantry = p.pantry; [food, food2].filter(Boolean).forEach((f) => { pantry = add(pantry, f, SERVINGS[f]); });
      return player(state, { goals: [...(p.goals ?? []), g.id], coins: p.coins + coins, store: piece ? add(p.store, piece) : p.store, pantry });
    }
    default: return state;
  }
}
export { giveLove, say, HANGING_PLANTS, POTTED_FLOWERS };
