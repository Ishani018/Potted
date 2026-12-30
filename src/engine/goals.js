import { itemsIn, homeHearts, homesOf, itemsOfHome } from './house';
import { heartsOf } from './care';
import { DECOR } from './decor';

// Something to aim for. Three are shown at a time, in this order; a finished one waits for you to collect its present.
// need = how many, have = how far along. gift: coins, a piece of furniture for your storage, a remedy, or a pet treat.
const served = (p) => p.customersServed ?? 0, grown = (p) => Object.keys(p.flowerBook ?? {}).length;
const best = (p) => Math.max(0, ...(p.ownedPets ?? []).map((k) => heartsOf(p, k)));
const placedNew = (p) => (p.placedCount ?? 0);
const onTables = (p) => homesOf(p).reduce((a, h) => a + itemsOfHome(p, h).filter((it) => it.on && !/^s\d+$/.test(it.id)).length, 0);
export const GOALS = [
  { id: 'plant1', text: 'Grow your first flower', hint: 'Plant a seed in a garden and water it whenever it is thirsty.', need: 1, have: (p) => p.harvestCount ?? 0, gift: { coins: 20 } },
  { id: 'serve1', text: 'Help your first customer', hint: 'They wait at the florist, in the town.', need: 1, have: served, gift: { piece: 'f_cream_teaset' } },
  { id: 'set1', text: 'Set something on a table at home', hint: 'Press Decorate, open the shop, and drag a little thing onto a table.', need: 1, have: onTables, gift: { coins: 25 } },
  { id: 'grow4', text: 'Grow 4 different flowers', hint: 'The nursery sells the seeds.', need: 4, have: grown, gift: { coins: 40 } },
  { id: 'cosy4', text: 'Make your house 4 hearts cosy', hint: 'Light, something green, a picture and matching colours all help.', need: 4, have: (p) => Math.floor(homeHearts(p, 'home')), gift: { piece: 'f_red_radio' } },
  { id: 'pet1', text: 'Bring a pet home', hint: 'From the pet shop, or a stray at the foster room.', need: 1, have: (p) => (p.ownedPets ?? []).length, gift: { food: 'biscuits', food2: 'treats' } },
  { id: 'bouquet3', text: 'Sell 3 bouquets', hint: 'Tie them at the workshop table behind the florist.', need: 3, have: (p) => p.bouquetsSold ?? 0, gift: { coins: 45 } },
  { id: 'trip1', text: 'Send a pet on an adventure', hint: 'Tap a pet, then the map in the corner.', need: 1, have: (p) => p.adventureCount ?? 0, gift: { food: 'training' } },
  { id: 'love2', text: 'Earn 2 hearts from a pet', hint: 'Feed it, treat it and keep it clean.', need: 2, have: best, gift: { piece: 'f_cream_petbed' } },
  { id: 'serve10', text: 'Help 10 customers', hint: 'The day’s orders are at the florist.', need: 10, have: served, gift: { coins: 80 } },
  { id: 'flat1', text: 'Buy a flat', hint: 'The apartment building is by the town square.', need: 1, have: (p) => (p.ownedApartments ?? []).length, gift: { piece: 'f_green_tablelamp' } },
  { id: 'tenant1', text: 'Find someone to live in your flat', hint: 'Tap Who lives here inside the flat.', need: 1, have: (p) => Object.keys(p.tenants ?? {}).length, gift: { coins: 80 } },
  { id: 'recipe3', text: 'Discover 3 bouquet recipes', hint: 'Some flowers belong together. Try different mixes.', need: 3, have: (p) => Object.keys(p.bouquetBook ?? {}).length, gift: { coins: 90 } },
  { id: 'wish1', text: 'Make a tenant’s wish come true', hint: 'Put what they wish for in their flat.', need: 1, have: (p) => p.wishesGranted ?? 0, gift: { piece: 'f_purple_rocker' } },
  { id: 'grow9', text: 'Grow 9 different flowers', hint: 'Hanging plants count too.', need: 9, have: grown, gift: { coins: 150 } },
  { id: 'love4', text: 'Earn 4 hearts from a pet', hint: 'Every pet has a favourite dinner. Can you find it?', need: 4, have: best, gift: { piece: 'f_red_scratchpost' } },
  { id: 'pets5', text: 'Look after 5 pets', hint: 'Strays turn up at the foster room.', need: 5, have: (p) => (p.ownedPets ?? []).length, gift: { coins: 180 } },
  { id: 'serve40', text: 'Help 40 customers', hint: 'Regulars bring you presents.', need: 40, have: served, gift: { coins: 250 } },
  { id: 'tenants3', text: 'Fill every flat', hint: 'Three flats, three happy people.', need: 3, have: (p) => Object.keys(p.tenants ?? {}).length, gift: { piece: 'f_cream_fireplace' } },
  { id: 'cosy5', text: 'Make a home 5 hearts cosy', hint: 'Every room counts.', need: 5, have: (p) => Math.max(...homesOf(p).map((h) => Math.round(homeHearts(p, h)))), gift: { coins: 400 } },
];
export const progress = (p, g) => Math.min(g.need, Math.max(0, g.have(p)));
export const isDone = (p, g) => progress(p, g) >= g.need;
export const claimed = (p, g) => (p.goals ?? []).includes(g.id);
export const openGoals = (p) => { const left = GOALS.filter((g) => !claimed(p, g)); return [...left.filter((g) => isDone(p, g)), ...left.filter((g) => !isDone(p, g))].slice(0, 3); };
export const waiting = (p) => GOALS.filter((g) => !claimed(p, g) && isDone(p, g)).length;
export { itemsIn, placedNew, DECOR };
