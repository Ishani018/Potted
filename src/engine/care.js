import { PETS, STRAYS, PET_FOOD, PET_SPECIES } from '../constants/gameData';
import { isOut } from './adventures';
import { dayKey } from './clock';

// Looking after pets. Everything from the pet food aisle goes into your cupboard and is used on a pet, one serving at a time.
// Pets never suffer: a pet you forget simply waits, and mud dries and drops off by itself.
const H = 3600000;
export const SERVINGS = { dogfood: 4, catfood: 4, puppyfood: 4, kittenfood: 4, grainfree: 5, seniorcare: 5, wetcat: 2, wetdog: 2, biscuits: 4, treats: 4, dental: 4, training: 3, catlitter: 3, puppypads: 3, wipes: 5, deodoriser: 4, shampoo: 3, homemade: 1 };
export const MEAL = ['dogfood', 'catfood', 'puppyfood', 'kittenfood', 'grainfree', 'seniorcare', 'wetcat', 'wetdog'];
export const MEAL_HOURS = { dogfood: 12, catfood: 12, puppyfood: 12, kittenfood: 12, grainfree: 18, seniorcare: 18, wetcat: 10, wetdog: 10 };
export const FULL_HOURS = 24;                    // a pet with this much left in its tummy is not hungry
export const TREATS = ['biscuits', 'treats', 'dental', 'training', 'homemade'], TREATS_A_DAY = 3;
export const WASH = ['wipes', 'shampoo', 'deodoriser'], TIDY = ['catlitter', 'puppypads'];
export const MUD_MS = 12 * H, CLEAN_MS = 48 * H, SPRAY_MS = 72 * H, TIDY_MS = 72 * H;
export const HOMEMADE = { key: 'homemade', name: 'Homemade Treat', for: 'any', scope: 'one' };
export const itemOf = (key) => (key === 'homemade' ? HOMEMADE : PET_FOOD.find((f) => f.key === key));
export const WHAT = {   // one plain line on what a thing is for
  dogfood: 'A good dinner. Keeps a dog full for 12 hours.', catfood: 'A good dinner. Keeps a cat full for 12 hours.',
  puppyfood: 'Dinner that growing dogs love. Full for 12 hours.', kittenfood: 'Dinner that growing cats love. Full for 12 hours.',
  grainfree: 'A big dinner. Keeps a dog full for 18 hours.', seniorcare: 'A big gentle dinner. Any pet stays full for 18 hours.',
  wetcat: 'A tin of something fishy. Cats adore it.', wetdog: 'A tin of something meaty. Dogs adore it.',
  biscuits: 'A crunchy treat. Makes a dog love you more.', treats: 'A little treat. Makes a cat love you more.',
  dental: 'A chewy treat. Extra love, and clean teeth.', training: 'A smart treat. The next adventure brings home one more thing.',
  catlitter: 'Keeps the cats’ corner fresh for 3 days. Happy cats bring you more.', puppypads: 'Keeps the dogs’ corner fresh for 3 days. Happy dogs bring you more.',
  wipes: 'Wipes muddy paws clean.', deodoriser: 'Mud will not stick to this pet for 3 days.', shampoo: 'A proper wash. Clean for 2 days, and lots of love.',
  homemade: 'Baked at your own stove. Everyone loves these.',
};
export const speciesOf = (k) => PET_SPECIES[k] ?? STRAYS[k]?.species ?? 'cat';
const LIKES = { dog: ['puppyfood', 'grainfree', 'wetdog', 'dogfood', 'seniorcare'], cat: ['wetcat', 'kittenfood', 'catfood', 'seniorcare'], rabbit: ['seniorcare'] };
// every pet has one favourite dinner; finding it out is part of getting to know them
export function favouriteOf(k) { const list = LIKES[speciesOf(k)] ?? LIKES.cat; let h = 0; for (const c of k) h = (h * 31 + c.charCodeAt(0)) >>> 0; return list[h % list.length]; }
export const suits = (item, k) => !!item && !!PETS[k] && (item.for === 'any' || item.for === speciesOf(k));

export const LOVE_STEPS = [6, 18, 38, 65, 100];
export const petOf = (player, k) => ({ love: 0, treats: 0, ...(player.pets?.[k] ?? {}) });
export const heartsOf = (player, k) => LOVE_STEPS.filter((s) => petOf(player, k).love >= s).length;
export const nextStep = (player, k) => LOVE_STEPS.find((s) => petOf(player, k).love < s) ?? null;
export const isMuddy = (player, k, now = Date.now()) => { const t = petOf(player, k).muddyAt; return !!t && now - t < MUD_MS; };
export const isFull = (player, k, now = Date.now()) => (player.petCare?.[k] ?? 0) - now > (FULL_HOURS - 10) * H;
export const isHungry = (player, k, now = Date.now()) => (player.petCare?.[k] ?? 0) <= now;
export const isTidy = (player, sp, now = Date.now()) => (player.tidyUntil?.[sp] ?? 0) > now;
export const treatsToday = (player, k, now = Date.now()) => { const p = petOf(player, k); return p.day === dayKey(now) ? p.treats ?? 0 : 0; };
// The one thing a pet would like right now, for its thought bubble. null = it is content.
export function wants(player, k, now = Date.now()) {
  if (isOut(player, k, now)) return null;
  if (player.adventures?.[k]) return 'box';
  if (isMuddy(player, k, now)) return 'wash';
  if (isHungry(player, k, now)) return 'food';
  if (treatsToday(player, k, now) === 0) return 'love';
  return null;
}
export const TRIPS = 2;                          // how many pets can be out exploring at once
export const tripsOut = (player, now = Date.now()) => Object.values(player.adventures ?? {}).filter((a) => a.endsAt > now).length;
// Why this item cannot be used on this pet right now (null = it can).
export function whyNot(player, k, key, now = Date.now()) {
  const item = itemOf(key), name = player.petNames?.[k] ?? PETS[k]?.name;
  if (!(player.pantry?.[key] > 0)) return 'You have run out';
  if (isOut(player, k, now)) return `${name} is out exploring`;
  if (!suits(item, k)) return `That is for ${item.for}s`;
  if (MEAL.includes(key) && isFull(player, k, now)) return `${name} is full`;
  if (TREATS.includes(key) && treatsToday(player, k, now) >= TREATS_A_DAY) return `${name} has had enough treats today`;
  if (key === 'wipes' && !isMuddy(player, k, now)) return `${name} is clean`;
  if (key === 'shampoo' && !isMuddy(player, k, now) && (petOf(player, k).cleanUntil ?? 0) > now) return `${name} is squeaky clean`;
  if (key === 'deodoriser' && (petOf(player, k).sprayUntil ?? 0) > now) return 'Still working';
  if (TIDY.includes(key) && isTidy(player, item.for, now)) return 'Their corner is still fresh';
  return null;
}
