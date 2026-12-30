import { CUSTOMERS } from '../constants/gameData';
import { DECOR } from './decor';
import { NEEDS, itemsOfHome, homeHearts, PIECE_NAME, homesOf } from './house';
import { dayKey, dayNum } from './clock';
import { roomsIn } from './plot';
import { housed, settled } from './tops';
import { friendsOf, friendNear } from './friends';

// People from the florist queue who would love to live in one of your flats. A flat needs only a few plain things before someone can
// move in; how it looks is up to you. What they personally love makes them happier, and happier people pay more rent.
export const TASTE = {
  clara: { piece: 'bookshelf', set: 'red' }, theo: { piece: 'desk', set: 'green' }, iris: { piece: 'teaset', set: 'purple' },
  posy: { piece: 'rocker', set: 'cream' }, walt: { piece: 'wingback', set: 'green' }, finn: { piece: 'radio', set: 'red' },
  marisol: { piece: 'mirror', set: 'purple' }, ben: { piece: 'bench', set: 'green' }, nori: { piece: 'desk', set: 'cream' },
};
const fallback = { piece: 'armchair', set: 'cream' };
export const tasteOf = (who) => TASTE[who] ?? fallback;
const SETNAME = { green: 'green', purple: 'lilac', red: 'red', cream: 'cream' };
const lower = (s) => s.charAt(0).toLowerCase() + s.slice(1);

export function lovesOf(player, home, who) {
  const items = itemsOfHome(player, home), defs = items.map((it) => DECOR[it.key]).filter(Boolean), t = tasteOf(who), likes = CUSTOMERS[who].likes;
  return [
    { id: 'piece', label: `a ${lower(PIECE_NAME[t.piece])}`, ok: defs.some((d) => d.type === t.piece) },
    { id: 'set', label: `four ${SETNAME[t.set]} pieces`, ok: defs.filter((d) => d.set === t.set).length >= 4 },
    { id: 'flower', label: `a favourite flower: ${likes.slice(0, 2).map((k) => (FLOWER[k] ?? k)).join(' or ')}`, ok: defs.some((d) => likes.includes(d.plantKey)) },
    { id: 'friend', label: `a friend close by: ${friendsOf(who).map((k) => CUSTOMERS[k].name).join(' or ')}`, ok: !!friendNear(player, who) },
  ];
}
const FLOWER = { hydrenga: 'hydrangea', stringofpearls: 'string of pearls', Philodendron: 'philodendron', Bougainvillea: 'bougainvillea' };
export const needsOf = (player, home) => { const items = itemsOfHome(player, home).filter((it) => DECOR[it.key]), flat = player.flats?.[home]; return [...(flat ? [{ id: 'room', label: 'one finished room', ok: roomsIn(flat).some((r) => r.done) }] : []), ...Object.entries(NEEDS).map(([id, n]) => ({ id, label: n.label, ok: n.ok(items) }))]; };
export const ready = (player, home) => needsOf(player, home).every((n) => n.ok);
export { housed, settled };
// who is looking for a home: people you have served at the florist come first
export function lookers(player, home) {
  const taken = settled(player);
  return Object.keys(CUSTOMERS).filter((k) => !taken.includes(k) && (player.customerBook?.[k]?.served ?? 0) > 0)
    .sort((a, b) => (player.customerBook[b].served - player.customerBook[a].served)).slice(0, 4);
}
export function tenantHearts(player, home) {
  const t = player.tenants?.[home]; if (!t) return 0;
  if (!ready(player, home)) return 1;                              // something basic is missing: they stay, but they miss it
  return Math.min(5, Math.round(1 + lovesOf(player, home, t.who).filter((l) => l.ok).length + (homeHearts(player, home) - 1) / 4));
}
export const rentOf = (player, home) => 6 + 6 * tenantHearts(player, home) + 4 * (Number(home) - 1);
// rent for every day since they last paid, a week at most
export const rentDays = (player, home, now) => { const t = player.tenants?.[home]; if (!t) return 0; const day = (k) => { const [y, m, d] = String(k ?? '').split('-').map(Number); return y ? Date.UTC(y, m - 1, d) / 864e5 : 0; }; return Math.max(0, Math.min(7, Math.round(day(dayKey(now)) - day(t.paid)))); };
export const rentDue = (player, home, now) => { const t = player.tenants?.[home]; return !!t && dayNum(dayKey(now)) > dayNum(t.paid); };

// Every other day a tenant wishes for something small and easy to give. Nothing happens if you never do.
const WISHES = ['teaset', 'bookpile', 'tablelamp', 'candleset', 'mantelclock', 'fruitbowl', 'radio', 'rocker', 'ottoman', 'lamp', 'mirror', 'coatrack', 'armchair', 'petbed', 'vanity', 'bench'];
export function newWish(player, home, rand) {
  const have = new Set(itemsOfHome(player, home).map((it) => DECOR[it.key]?.type));
  const list = WISHES.filter((w) => !have.has(w));
  return list.length ? list[Math.floor(rand() * list.length)] : null;
}
export const wishLine = (type) => `I keep thinking how nice a ${lower(PIECE_NAME[type])} would be in here.`;
export function tenantLine(player, home) {
  const t = player.tenants[home], loves = lovesOf(player, home, t.who), miss = needsOf(player, home).find((n) => !n.ok), h = tenantHearts(player, home);
  if (miss) return `It is lovely here, but I could do with ${miss.label}.`;
  if (t.wish) return wishLine(t.wish);
  const next = loves.find((l) => !l.ok);
  if (h >= 5) return 'I tell everyone this is the best home in town.';
  return next ? `I am so happy here. You know what I love? ${next.label.charAt(0).toUpperCase() + next.label.slice(1)}.` : 'Thank you for making it feel like home.';
}
export { homesOf };
