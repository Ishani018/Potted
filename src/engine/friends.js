import { settled } from './tops';

// Who likes whom. Everyone is happier with a friend living close by: in one of your flats or on your plot, it does not matter which.
const GROUPS = [['clara', 'iris', 'marisol'], ['walt', 'ben'], ['posy', 'finn'], ['theo', 'nori']];
export const friendsOf = (who) => (GROUPS.find((g) => g.includes(who)) ?? []).filter((k) => k !== who);
export const friendNear = (player, who) => { const here = settled(player); return friendsOf(who).find((k) => here.includes(k)) ?? null; };
// What two friends get up to when one drops in on the other.
const TOGETHER = { 'clara iris': 'having tea', 'clara marisol': 'swapping books', 'iris marisol': 'looking at photographs', 'ben walt': 'talking about marigolds', 'finn posy': 'counting pebbles', 'nori theo': 'revising. Mostly chatting' };
export const together = (a, b) => TOGETHER[[a, b].sort().join(' ')] ?? 'having a chat';
// Which way somebody is drawn: everyone looks to the right, except Walt.
export const looksLeft = (who) => who === 'walt';
// Friends on the plot visit each other for ten minutes in every twenty. [guest, host], or nothing.
export function visits(guests, now) {
  if (Math.floor(now / 600000) % 2) return []; const out = [], busy = new Set();
  guests.forEach((v) => { if (busy.has(v.who)) return; const f = guests.find((o) => friendsOf(v.who).includes(o.who) && !busy.has(o.who)); if (!f) return; const turn = Math.floor(now / 1200000) % 2; busy.add(v.who); busy.add(f.who); out.push(turn ? [v.who, f.who] : [f.who, v.who]); });
  return out;
}
