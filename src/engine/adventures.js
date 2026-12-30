import { POTTED_FLOWERS, HANGING_PLANTS, ADVENTURE, PLACES, RARE_KEYS } from '../constants/gameData';

// A pet can go on an adventure: it leaves its rooms for ADVENTURE.hours and comes back
// with the cardboard box. A pet that is fed when it leaves brings back twice as much.
// Everything is rolled from a seed given by the action, so it is testable.

// [{ type: 'coins', amount } | { type: 'seed', flowerKey } | { type: 'flower', flowerKey, amount }]
// more = extra things for a treat before the trip, and for a pet that loves you
export function rollRewards(fed, rand, more = 0, to = 'market') {
  const place = PLACES[to] ?? PLACES.market, odds = place.odds;
  const rolls = (fed ? ADVENTURE.fedRolls : ADVENTURE.rolls) + (place.extra ?? 0) + more;
  const out = [];
  const seeds = [...Object.keys(POTTED_FLOWERS).filter((k) => !POTTED_FLOWERS[k].rare), ...Object.keys(HANGING_PLANTS)];
  const flowers = Object.keys(POTTED_FLOWERS).filter((k) => !POTTED_FLOWERS[k].rare);
  const pick = (list) => list[Math.min(list.length - 1, Math.floor(rand() * list.length))];
  for (let i = 0; i < rolls; i++) {
    const r = rand();
    if (r < odds.coins) {
      const [lo, hi] = place.coins ?? ADVENTURE.coins;
      out.push({ type: 'coins', amount: lo + Math.floor(rand() * (hi - lo + 1)) });
    } else if (r < odds.coins + odds.seed) {
      // some seeds are rare ones (a fed pet finds them more often)
      out.push({ type: 'seed', flowerKey: rand() < (place.rareSeed ?? (fed ? ADVENTURE.fedRareSeed : ADVENTURE.rareSeed)) ? pick(RARE_KEYS) : pick(seeds) });
    } else {
      out.push({ type: 'flower', flowerKey: pick(flowers), amount: 1 + (rand() < 0.3 ? 1 : 0) });
    }
  }
  return out;
}

// Pets that are away right now (sent out and not yet collected).
// still out: once the trip is over the pet is home again, with its box waiting to be opened
export const isOut = (player, key, now = Date.now()) => (player.adventures?.[key]?.endsAt ?? 0) > now;
export const isAway = (player, key) => !!player.adventures?.[key];
export const adventureLeftMs = (player, key, now) => Math.max(0, (player.adventures?.[key]?.endsAt ?? 0) - now);
