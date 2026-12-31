import { modernRooms } from '../engine/legacyDecor';
import { count } from '../engine/words';
import { gardensOf } from '../engine/gardens';
import { STARTERS } from '../engine/starters';
import { createContext, useContext, useReducer, useEffect, useRef } from 'react';
import { AppState } from 'react-native';
import AsyncStorage from '@react-native-async-storage/async-storage';
import {
  INITIAL_PLAYER_STATE, TEST_KIT, START_SEEDS, RARE_PLANTS, ROOM_UNLOCK_COSTS, CATCH_UP, BOUQUET_SIZE,
  POTTED_FLOWERS, HANGING_PLANTS, PETS, ROOM_NAMES,
  seedType, evaluateBouquet, bouquetPaper,
  XP_CONFIG, SEED_LOCKS, LEVELS_ON, levelInfo, playerLevel, seedUnlockLevel, unlocksAtLevel, TRADE_FLOWERS, CUSTOMERS,
  roomScentShield, HERBALIST, HERBALIST_TRADES, REMEDIES, SACHET_MS, isShielded,
  PLACES, orderGrade, formatDuration,
} from '../constants/gameData';
import { maybeArriveStray } from '../engine/strays';
import { rollRewards } from '../engine/adventures';
import { makeRand } from '../engine/rand';
import { roomPetEffects, globalPetEffects, pestRewardFor, placedPets } from '../engine/petEffects';
import { dayKey, dayNum, isNewDay, rewind } from '../engine/clock';
import { TRIPS, tripsOut, isMuddy, petOf, heartsOf, isTidy, speciesOf } from '../engine/care';
import { soldToday, bouquetWorth } from '../engine/pace';
import { moveFlats } from '../engine/flats';
import homeReducer from './homeReducer';
import { wildToday } from '../engine/wild';
import { rollCustomerOrders, hashString, bouquetFillsOrder, hasStaleOrders } from '../engine/customers';
import {
  tickAllSlots,
  harvestPlant,
  waterPlant,
  plantSeed,
  createEmptySlot,
  calcHangingPassiveCoins,
  spawnPestsOffline,
  isThirsty,
  maxStageFor,
} from '../engine/gameEngine';
import { getSnapPoints, rehomePots } from '../engine/snapPoints';

const STORAGE_KEY = '@potted_save_v4';
const BACKUP_KEY = '@potted_save_v4_backup';   // the last save that opened well
const BAD_KEY = '@potted_save_v4_unreadable';   // a save that would not open is put here, never thrown away
const TICK_INTERVAL_MS = 60_000;

// slot: { slotId, room, type, flowerKey, stage, plantedAt, lastWatered, wilting, _budWatered }

const INVENTORY_CAP = 35; // 7×5 grid

// Small seeded PRNG (mulberry32) so TICK's pest rolls come from the action.

const initialState = {
  player: INITIAL_PLAYER_STATE,
  slots: {},
  inventory: (TEST_KIT ? [...Object.keys(POTTED_FLOWERS), ...Object.keys(HANGING_PLANTS), ...Object.keys(RARE_PLANTS)] : START_SEEDS).map((flowerKey, i) => ({ id: `start_${i}_${flowerKey}`, flowerKey })),       // { id, flowerKey } seed bags owned (shared across rooms)
  heldSeed: null,      // { invItemId, flowerKey } picked from inventory, awaiting a pot tap
  initialized: false,
  lastPassiveTick: Date.now(),
  lastSeen: Date.now(),  // last time the game was running (saved) — for catch-up
  lastAdventure: null,   // { petKey, rewards, full } a returned pet's box, shown until closed
  awaySummary: null,     // "while you were away" report, shown until dismissed
  heldRemedy: null,      // 'balm' | 'sachet' picked from the tray, awaiting a plant tap
  notices: [],           // pet messages ({ id, text }) shown one at a time, not saved
};

// Award XP; each level gained pays coins and queues a notice naming what it
// unlocked. Returns the new state.
function grantXp(state, amount) {
  if (!LEVELS_ON || !(amount > 0)) return state;   // no XP, no level-up notices while levels are off
  const oldXp = state.player.xp ?? 0;
  const before = levelInfo(oldXp).level;
  const xp = oldXp + Math.round(amount);
  const after = levelInfo(xp).level;
  let player = { ...state.player, xp };
  const notices = [...state.notices];
  for (let lv = before + 1; lv <= after; lv++) {
    const reward = XP_CONFIG.levelUpCoins * lv;
    player = { ...player, coins: player.coins + reward };
    const unlocks = unlocksAtLevel(lv);
    notices.push({
      id: `level_${lv}_${Date.now()}`,
      icon: '★',
      text: `Level ${lv}! +${reward} coins${unlocks.length ? ` · Unlocked ${unlocks.join(', ')}` : ''}`,
    });
  }
  return { ...state, player, notices };
}

// Mark an order done, give its XP and seed bonus, and queue a thank-you notice.
function completeOrder(state, order, message) {
  const list = state.player.customers.list.map((o) => (o.id === order.id ? { ...o, done: true } : o));
  const inventory = addSeed(state.inventory, order.seed, `c_${order.id}`);
  const met = state.player.customerBook?.[order.customer];
  const gotSeed = order.seed && inventory.length > state.inventory.length;
  const seedName = order.seed ? (POTTED_FLOWERS[order.seed]?.name ?? HANGING_PLANTS[order.seed]?.name) : '';
  const next = {
    ...state,
    inventory,
    player: {
      ...state.player,
      customers: { ...state.player.customers, list },
      customersServed: (state.player.customersServed ?? 0) + 1,
      // the customers page in the garden journal fills in as you serve people
      customerBook: {
        ...(state.player.customerBook ?? {}),
        [order.customer]: { served: (met?.served ?? 0) + 1, firstAt: met?.firstAt ?? Date.now() },
      },
    },
    // no "thanks" message on top of the screen: the customer reacts in person at the counter
    notices: gotSeed ? [...state.notices, { id: `cust_${order.id}_${Date.now()}`, icon: '🌱', text: `A ${seedName} seed from ${CUSTOMERS[order.customer].name}!` }] : state.notices,
  };
  // a regular brings you a present on the 3rd, 6th and 12th visit
  const visits = next.player.customerBook[order.customer].served, treat = { 3: 30, 6: 60, 12: 150 }[visits];
  if (treat) { next.player.coins += treat; next.notices = [...next.notices, { id: `reg_${order.id}`, text: `${CUSTOMERS[order.customer].name} is a regular now and brought you ${treat} coins as a present` }]; }
  return grantXp(next, order.xp);
}

// Put a seed in the inventory if there's room. Returns the new inventory.
function addSeed(inventory, flowerKey, tag) {   // a present may go past the bag's 35; settle() below keeps the extra ones waiting
  if (!flowerKey) return inventory;
  return [...inventory, { id: `inv_${Date.now()}_${tag}`, flowerKey }];
}

// Pets' once-a-day gifts (Storm digs up a seed, Aki fetches coins).
// Returns { player, inventory, notices } with the gifts applied.
function givePetGifts(player, inventory, now, rand) {
  const today = dayKey(now);
  const gifts = { ...(player.petGifts ?? {}) };
  let coins = player.coins;
  let inv = inventory;
  const notices = [];
  for (const { key, effect } of placedPets(player, now)) {
    const daily = effect.daily;
    if (!daily || !isNewDay(gifts[key], now)) continue;
    gifts[key] = today;
    const name = player.petNames?.[key] ?? PETS[key].name;
    if (daily.coins) {
      const [lo, hi] = daily.coins;
      const n = lo + Math.floor(rand() * (hi - lo + 1));
      coins += n;
      notices.push(`${name} fetched ${n} coins for you!`);
    }
    for (let i = 0; i < (daily.seed === true ? 1 : daily.seed ?? 0); i++) {
      const keys = [...Object.keys(POTTED_FLOWERS).filter((k) => !POTTED_FLOWERS[k].rare), ...Object.keys(HANGING_PLANTS)];
      const flowerKey = keys[Math.floor(rand() * keys.length)];
      const seedName = POTTED_FLOWERS[flowerKey]?.name ?? HANGING_PLANTS[flowerKey]?.name;
      inv = [...inv, { id: `inv_${now}_${key}_${i}`, flowerKey }];
      notices.push(`${name} dug up a ${seedName} seed!`);
    }
  }
  return { player: { ...player, coins, petGifts: gifts }, inventory: inv, notices };
}

// A pet with two hearts or more, whose corner is fresh, leaves something by the door once a day: a flower, or a few coins.
function giveLoveGifts(player, now, rand) {
  const today = dayKey(now), notices = []; let p = player;
  for (const k of player.ownedPets ?? []) {
    const q = petOf(p, k), hearts = heartsOf(p, k);
    if (!PETS[k] || hearts < 2 || !(isTidy(p, speciesOf(k), now) || hearts >= 4) || !isNewDay(q.gift, now) || p.adventures?.[k]) continue;
    const name = p.petNames?.[k] ?? PETS[k].name, flowers = Object.keys(POTTED_FLOWERS).filter((f) => !POTTED_FLOWERS[f].rare);
    p = { ...p, pets: { ...(p.pets ?? {}), [k]: { ...q, gift: today } } };
    if (rand() < 0.5) { const f = flowers[Math.floor(rand() * flowers.length)]; p = { ...p, harvestedFlowers: { ...(p.harvestedFlowers ?? {}), [f]: (p.harvestedFlowers?.[f] ?? 0) + 1 } }; notices.push(`${name} left a ${POTTED_FLOWERS[f].name} by the door for you`); }
    else { const n = 2 + hearts * 2; p = { ...p, coins: p.coins + n }; notices.push(`${name} left ${n} coins by the door for you`); }
  }
  return { player: p, notices };
}

// What changed / needs attention after time away, per room. null = nothing to say.
function buildAwaySummary(before, after, awayMs, coins) {
  const rooms = {};
  let total = 0;
  for (const slot of Object.values(after)) {
    if (!slot.flowerKey) continue;
    const r = (rooms[slot.room] ??= { ready: 0, thirsty: 0, wilting: 0, pests: 0 });
    if (slot.stage >= maxStageFor(slot.type, slot.flowerKey)) r.ready++;
    else if (slot.pest) r.pests++;
    else if (slot.wilting) r.wilting++;
    else if (isThirsty(slot)) r.thirsty++;
  }
  for (const r of Object.values(rooms)) total += r.ready + r.thirsty + r.wilting + r.pests;
  const newPests = Object.values(after).filter((s) => s.pest && !before[s.slotId]?.pest).length;
  if (total === 0 && coins === 0) return null;
  return { awayMs, rooms, newPests, coins };
}

// Seeds you are given never get lost: when the bag is full the extra ones wait (player.waiting) and slip in as soon as there is room.
function settle(state) {
  const wait = state.player?.waiting ?? [], inv = state.inventory ?? [];
  if (inv.length > INVENTORY_CAP) return { ...state, inventory: inv.slice(0, INVENTORY_CAP), player: { ...state.player, waiting: [...wait, ...inv.slice(INVENTORY_CAP)] } };
  if (wait.length && inv.length < INVENTORY_CAP) { const n = INVENTORY_CAP - inv.length; return { ...state, inventory: [...inv, ...wait.slice(0, n)], player: { ...state.player, waiting: wait.slice(n) } }; }
  return state;
}
export function reducer(state, action) { const next = core(state, action); return next === state ? state : settle(next); }

function core(state, action) {
  switch (action.type) {

    // Settings → START OVER: back to a brand-new game (the saved copy is overwritten
    // by the next autosave).
    case 'RESET_GAME': {
      const now = Date.now();
      return { ...initialState, initialized: true, lastSeen: now, lastPassiveTick: now, notices: [] };
    }

    case 'LOAD': {
      const loaded = { ...state, ...action.payload, initialized: true };
      // things added to the game since this save was made start at their usual values; a returned pet's box is announced again
      const trips = Object.fromEntries(Object.entries(loaded.player?.adventures ?? {}).map(([k, a]) => [k, { ...a, told: false }]));
      loaded.player = { ...INITIAL_PLAYER_STATE, ...loaded.player, adventures: trips, apartmentItems: modernRooms(loaded.player.apartmentItems) };
      loaded.player.tenants = Object.fromEntries(Object.entries(loaded.player.tenants ?? {}).filter(([, t]) => CUSTOMERS[t?.who]));   // someone this version does not know cannot live here
      if (loaded.player.flats) { const { flats: _f, ...rest } = loaded.player; loaded.player = rest; }
      if (!Number.isFinite(loaded.player.coins) || loaded.player.coins < 99999) loaded.player.coins = 99999;   // testing sandbox coins
      return { ...loaded, ...rehomePots(loaded.slots, loaded.inventory) };
    }

    // Runs every minute, on load, and when the app comes back to the foreground.
    // A long gap since lastSeen means the game was closed: simulate the pests
    // that arrived meanwhile and prepare the "while you were away" summary.
    case 'TICK': {
      const now = action.now;
      // the clock was put back: move everything that was timed against it back too, or the garden would stand still
      const wrong = (state.lastSeen ?? now) - now;
      if (wrong > 5 * 60000) return core(rewind(state, wrong, now), action);
      const rand = action.seed != null ? makeRand(action.seed) : null;
      const eff = roomPetEffects(state.player, now);
      // Full-bloom marigolds / jasmine make pests less likely anywhere in their room.
      const shield = roomScentShield(state.slots);
      for (const room of Object.keys(shield)) {
        eff[room] = { ...eff[room], pestChance: eff[room].pestChance * shield[room] };
      }
      const gap = now - (state.lastSeen ?? state.lastPassiveTick ?? now);
      let updatedSlots = tickAllSlots(state.slots, now, rand, eff);
      const gapMinutes = Math.min(Math.floor(gap / 60000) - 1, CATCH_UP.maxPestMinutes);
      if (rand && gapMinutes > 0) updatedSlots = spawnPestsOffline(updatedSlots, gapMinutes, rand, eff, now);
      const { coins, nextTick } = calcHangingPassiveCoins(state.slots, state.lastPassiveTick ?? now, now, eff);
      const summary = gap >= CATCH_UP.minAwayMs
        ? buildAwaySummary(state.slots, updatedSlots, gap, coins)
        : null;

      let player = { ...state.player, coins: state.player.coins + coins };
      let inventory = state.inventory;
      const notices = [];
      // A new day brings a new set of florist customers.
      const today = dayKey(now);
      if (!player.customers?.list?.length || isNewDay(player.customers.day, now) || hasStaleOrders(player.customers)) {
        // people you have not served yet come back tomorrow, so an order you are growing flowers for is never lost overnight
        const waiting = (player.customers?.list ?? []).filter((o) => !o.done && CUSTOMERS[o.customer] && dayNum(today) - dayNum(o.id.split('_')[0]) < 3).slice(0, 2);
        const growing = Object.values(state.slots).map((s) => s.flowerKey).filter(Boolean);
        player = {
          ...player,
          customers: { day: today, list: [...waiting, ...rollCustomerOrders(today, playerLevel(player), makeRand(hashString(today)), { have: Object.keys(player.harvestedFlowers ?? {}), growing, skip: waiting.map((o) => o.customer), first: !player.customers && !(player.customersServed > 0), wild: wildToday(now).map((f) => f.flower) })] },
        };
      }
      if (rand) {
        // Bug-catching pets (Tiger) sometimes clear a bug in their room.
        for (const [id, slot] of Object.entries(updatedSlots)) {
          if (!slot.pest || !(eff[slot.room]?.autoCatch > 0) || rand() >= eff[slot.room].autoCatch) continue;
          updatedSlots[id] = { ...slot, pest: null };
          const reward = pestRewardFor(player, slot.room);
          player = { ...player, coins: player.coins + reward, pestsCleared: (player.pestsCleared ?? 0) + 1 };
          const catcher = placedPets(player).find((p) => p.room === slot.room && p.effect.room?.autoCatch);
          notices.push(`${player.petNames?.[catcher?.key] ?? PETS[catcher?.key]?.name ?? 'Your pet'} caught a bug in the ${ROOM_NAMES[slot.room]}! +${reward}`);
        }
        // pets back from an adventure: say so once, with the box to open
        for (const [key, trip] of Object.entries(player.adventures ?? {})) {
          if (trip.told || now < trip.endsAt || !PETS[key]) continue;
          player = { ...player, adventures: { ...player.adventures, [key]: { ...trip, told: true } } };
          notices.push({ kind: 'back', petKey: key, title: `${player.petNames?.[key] ?? PETS[key].name} is back!`, text: 'And there is a box to open.' });
        }
        const arrived = maybeArriveStray(player, now, rand);
        if (arrived) { player = arrived.player; notices.push(arrived.notice); }
        const gifts = givePetGifts(player, inventory, now, rand);
        player = gifts.player;
        inventory = gifts.inventory;
        notices.push(...gifts.notices);
      }
      if (rand) {
        const kind = giveLoveGifts(player, now, rand); player = kind.player; notices.push(...kind.notices);
      }
      return {
        ...state,
        slots: updatedSlots,
        inventory,
        lastPassiveTick: nextTick,
        lastSeen: now,
        awaySummary: summary ?? state.awaySummary,
        player,
        notices: [...state.notices, ...notices.map((n, i) => (typeof n === 'string' ? { id: `${now}_${i}`, text: n } : { id: `${now}_${i}`, ...n }))],
      };
    }

    case 'DISMISS_SUMMARY': {
      return { ...state, awaySummary: null };
    }

    case 'WELCOMED': return { ...state, player: { ...state.player, newcomer: false } };

    // "Later": this customer goes to the end of the queue. action: { id }
    case 'LATER_CUSTOMER': {
      const list = state.player.customers?.list ?? [], order = list.find((o) => o.id === action.id);
      if (!order || order.done) return state;
      return { ...state, player: { ...state.player, customers: { ...state.player.customers, list: [...list.filter((o) => o !== order), order] } } };
    }

    case 'SHIFT_NOTICE': {
      return { ...state, notices: action.id ? state.notices.filter((n) => n.id !== action.id) : state.notices.slice(1) };
    }

    case 'INIT_SLOTS': {
      const { screenWidth, screenHeight } = action;
      const slots = { ...state.slots };
      for (const room of gardensOf(state.player)) {
        // Only auto-create hanging slots; potted pots are placed by dragging
        for (const type of ['hanging']) {
          const pts = getSnapPoints(room, type, screenWidth, screenHeight);
          for (const pt of pts) {
            if (!slots[pt.id]) {
              slots[pt.id] = createEmptySlot(pt.id, room, type);
            }
          }
        }
      }
      return { ...state, slots };
    }

    // Post Office: first visit of a day fixes today's baselines; quests count progress since then.
    case 'QUEST_START': {
      const { day } = action, q = state.player.quests;
      if (q?.day === day) return state;
      return { ...state, player: { ...state.player, quests: { day, base: { harvest: state.player.harvestCount ?? 0, served: state.player.customersServed ?? 0 }, claimed: [] } } };
    }
    case 'QUEST_CLAIM': {
      const { id, coins = 0, day } = action, q = state.player.quests;
      if (!q || q.day !== day || q.claimed.includes(id)) return state;
      return { ...state, player: { ...state.player, coins: state.player.coins + coins, quests: { ...q, claimed: [...q.claimed, id] } } };
    }

    // Buy a packed nursery gift box → goes into Bag closed until the player taps to unpack it!
    case 'BUY_BOX': {
      const { boxId, price = 0 } = action;
      if (!boxId || state.player.coins < price) return state;
      const id = `box_${Date.now()}_${Math.random().toString(36).slice(2, 7)}`;
      return {
        ...state,
        player: { ...state.player, coins: state.player.coins - price },
        inventory: [...state.inventory, { id, packed: true, boxId }],
      };
    }

    // Unpack a gift box inside the Bag after its unpacking animation plays.
    case 'UNPACK_BOX': {
      const { invItemId } = action;
      const item = state.inventory.find((i) => i.id === invItemId && i.packed);
      if (!item) return state;
      const [kind, key] = String(item.boxId || '').split(':');
      if (kind === 's') {
        return {
          ...state,
          inventory: state.inventory.map((i) => (i.id === invItemId ? { id: i.id, flowerKey: key } : i)),
        };
      }
      let player = { ...state.player };
      if (kind === 'p') {
        const pot = Number(key), owned = player.ownedPPots ?? [4];
        player = { ...player, ownedPPots: owned.includes(pot) ? owned : [...owned, pot], pottedPot: pot };
      } else if (kind === 'h') {
        const owned = player.ownedHPots ?? ['macrame'];
        player = { ...player, ownedHPots: owned.includes(key) ? owned : [...owned, key], hangingPot: key };
      } else if (kind === 'c') {
        const owned = player.ownedCans ?? ['blue'];
        player = { ...player, ownedCans: owned.includes(key) ? owned : [...owned, key], can: key };
      }
      return {
        ...state,
        player,
        inventory: state.inventory.filter((i) => i.id !== invItemId),
      };
    }

    // Café: steep a botanical flower tea (uses 1 harvested bloom if owned, otherwise house leaves for costCoins).
    case 'BREW_TEA': {
      const { teaKey, flowerKey, costCoins = 18 } = action;
      const haveBloom = (state.player.harvestedFlowers?.[flowerKey] ?? 0) > 0;
      if (!haveBloom && state.player.coins < costCoins) return state;
      const teas = { ...(state.player.cafeTeas ?? {}) };
      teas[teaKey] = (teas[teaKey] ?? 0) + 1;
      const harvested = { ...(state.player.harvestedFlowers ?? {}) };
      if (haveBloom) harvested[flowerKey] = harvested[flowerKey] - 1;
      return {
        ...state,
        player: {
          ...state.player,
          coins: haveBloom ? state.player.coins : state.player.coins - costCoins,
          harvestedFlowers: harvested,
          cafeTeas: teas,
        },
      };
    }

    // Café: serve a steeped tea to a visiting townsperson at a café table for coins + friendship!
    case 'SERVE_CAFE': {
      const { customerKey, teaKey, rewardCoins = 55, day } = action;
      const teas = { ...(state.player.cafeTeas ?? {}) };
      if (!(teas[teaKey] > 0) || !CUSTOMERS[customerKey]) return state;
      const servedKey = `${day}:${customerKey}`;
      if (state.player.cafeServed?.[servedKey]) return state;
      teas[teaKey] -= 1;
      const met = state.player.customerBook?.[customerKey];
      return {
        ...state,
        player: {
          ...state.player,
          coins: state.player.coins + rewardCoins,
          cafeTeas: teas,
          cafeServed: { ...(state.player.cafeServed ?? {}), [servedKey]: true },
          customersServed: (state.player.customersServed ?? 0) + 1,
          customerBook: {
            ...(state.player.customerBook ?? {}),
            [customerKey]: { served: (met?.served ?? 0) + 1, firstAt: met?.firstAt ?? Date.now() },
          },
        },
      };
    }

    // Café: share a daily cake treat with pets visiting the café floor.
    case 'CAFE_PET_TREAT': {
      const { day, now = Date.now() } = action;
      if (state.player.cafeTreatDay === day) return state;
      const pets = { ...(state.player.pets ?? {}) };
      const petCare = { ...(state.player.petCare ?? {}) };
      (state.player.ownedPets ?? []).forEach((k) => {
        const cur = petOf(state.player, k);
        pets[k] = { ...cur, love: (cur.love ?? 0) + 2 };
        petCare[k] = Math.max(petCare[k] ?? 0, now) + 4 * 3600000;
      });
      return {
        ...state,
        player: { ...state.player, cafeTreatDay: day, pets, petCare },
      };
    }

    // Buy a seed in the nursery → charge coins, add a bag to the shared inventory.
    // action: { flowerKey, price }
    case 'BUY_SEED': {
      const { flowerKey, price = 0 } = action;
      if (SEED_LOCKS && playerLevel(state.player) < seedUnlockLevel(flowerKey)) return state; // not unlocked yet
      if (state.player.coins < price) return state;          // can't afford
      if (state.inventory.length >= INVENTORY_CAP) return state; // inventory full
      const id = `inv_${Date.now()}_${Math.random().toString(36).slice(2)}`;
      return {
        ...state,
        player: { ...state.player, coins: state.player.coins - price },
        inventory: [...state.inventory, { id, flowerKey }],
      };
    }

    // Pick a seed from the inventory to plant next (held until a pot is tapped).
    case 'HOLD_SEED': {
      const { invItemId, flowerKey } = action;
      return { ...state, heldSeed: { invItemId, flowerKey }, heldRemedy: null };
    }

    case 'CLEAR_HELD': {
      return { ...state, heldSeed: null };
    }

    // Tap an empty pot while holding a seed → plant it, consume from inventory.
    // The seed must match the pot: shelf flowers → potted, hanging plants → hanging.
    case 'PLANT_HELD': {
      const { slotId } = action;
      const held = state.heldSeed;
      if (!held) return state;
      const slot = state.slots[slotId];
      if (!slot || !slot.hasPot) return state; // a pot has to be placed first
      if (slot.flowerKey) return state;
      if (seedType(held.flowerKey) !== slot.type) return state; // wrong pot type
      return {
        ...state,
        slots: { ...state.slots, [slotId]: plantSeed(slot, held.flowerKey) },
        inventory: state.inventory.filter((i) => i.id !== held.invItemId),
        heldSeed: null,
      };
    }

    case 'PLACE_POT': {
      const { slotId, room } = action;
      // Reject if pot already placed (hasPot:true) or if slot has a plant
      if (state.slots[slotId]?.hasPot) return state;
      const type = slotId.includes('_h') ? 'hanging' : 'potted';
      return {
        ...state,
        // the pot gets the style that is selected right now and keeps it (later changes on other pots don't touch it)
        slots: { ...state.slots, [slotId]: { ...createEmptySlot(slotId, room, type, true), drop: action.drop ?? 0, pot: type === 'hanging' ? (state.player.hangingPot ?? 'macrame') : ((state.player.ownedPPots ?? [4]).includes(action.pot) ? action.pot : (state.player.pottedPot ?? 4)) } },
      };
    }

    case 'WATER_PLANT': {
      const { slotId } = action;
      const slot = state.slots[slotId];
      if (!slot || !slot.flowerKey) return state;
      const watered = waterPlant(slot, roomPetEffects(state.player)[slot.room], !(state.player.harvestCount > 0) && !Object.keys(state.player.flowerBook ?? {}).length);
      // First time reaching full bloom fills that flower's page in the book.
      const max = maxStageFor(slot.type, slot.flowerKey);
      let player = state.player;
      const firstBloom = watered.stage === max && slot.stage < max && !player.flowerBook?.[slot.flowerKey];
      if (watered.stage === max && slot.stage < max) {
        const book = { ...(player.flowerBook ?? {}) };
        const prev = book[slot.flowerKey];
        book[slot.flowerKey] = {
          grown: (prev?.grown ?? 0) + 1,
          firstAt: prev?.firstAt ?? Date.now(),
        };
        player = { ...player, flowerBook: book };
      }
      let next = { ...state, player, slots: { ...state.slots, [slotId]: watered } };
      if (firstBloom) next.notices = [...state.notices, { id: `bloom_${slotId}_${Date.now()}`, text: `First ${POTTED_FLOWERS[slot.flowerKey]?.name ?? HANGING_PLANTS[slot.flowerKey]?.name ?? 'bloom'}! It has a page in your journal now.` }];
      if (watered.stage > slot.stage) {
        // Growing a stage earns XP; the first full bloom of a flower earns extra.
        next = grantXp(next, XP_CONFIG.water + (firstBloom ? XP_CONFIG.firstBloom : 0));
      }
      return next;
    }

    // Tap a pest off a plant → it can grow again, and you get a small reward.
    case 'REMOVE_PEST': {
      const { slotId } = action;
      const slot = state.slots[slotId];
      if (!slot?.pest) return state;
      return grantXp({
        ...state,
        notices: [...state.notices.filter((x) => !x.pick), { id: `bug_${Date.now()}`, pick: true, text: `Bug shooed! +${pestRewardFor(state.player, slot.room)} coins` }],
        slots: { ...state.slots, [slotId]: { ...slot, pest: null } },
        player: {
          ...state.player,
          coins: state.player.coins + pestRewardFor(state.player, slot.room),
          pestsCleared: (state.player.pestsCleared ?? 0) + 1,
        },
      }, XP_CONFIG.pest);
    }

    case 'HARVEST_PLANT': {
      const { slotId } = action;
      const slot = state.slots[slotId];
      if (!slot) return state;
      const { flowerKey, amount: baseAmount, slot: clearedSlot } = harvestPlant(slot, roomPetEffects(state.player)[slot.room]);
      if (!flowerKey || baseAmount <= 0) return state; // not harvestable
      // Lucky pets (Milk): chance of one extra flower. Roll seeded by the plant
      // so the same harvest always gives the same result.
      const luck = roomPetEffects(state.player)[slot.room]?.harvestLuck ?? 0;
      const lucky = luck > 0 && makeRand((((slot.plantedAt ?? 0) + (slot.picked ?? 0) * 7919) % 1e6) / 1e6)() < luck;
      const amount = baseAmount + (lucky ? 1 : 0);
      const harvested = { ...(state.player.harvestedFlowers ?? {}) };
      harvested[flowerKey] = (harvested[flowerKey] ?? 0) + amount;
      const luckyPet = lucky && placedPets(state.player).find((p) => p.room === slot.room && p.effect.room?.harvestLuck);
      // say what went into the bag; picking several in a row keeps only the newest line
      const word = TRADE_FLOWERS[flowerKey]?.name ?? 'flower';
      const last = state.notices.find((x) => x.pick && x.word && Date.now() - x.at < 1200);          // "Pick all": one line for the lot
      const n = amount + (last?.n ?? 0), same = !last || last.word === word;
      const picked = { id: `pick_${Date.now()}_${slotId}`, pick: true, at: Date.now(), n, word: same ? word : 'flower', text: `Picked ${count(n, same ? word : 'flower')}` };
      const kept = state.notices.filter((x) => !x.pick);
      return grantXp({
        ...state,
        notices: lucky
          ? [...kept, picked, { id: `harvest_${Date.now()}`, text: `${state.player.petNames?.[luckyPet?.key] ?? PETS[luckyPet?.key]?.name ?? 'Your pet'} found an extra flower!` }]
          : [...kept, picked],
        slots: { ...state.slots, [slotId]: { ...clearedSlot, hasPot: slot.hasPot, pot: slot.pot, drop: slot.drop } },
        player: {
          ...state.player,
          harvestedFlowers: harvested,
          harvestCount: (state.player.harvestCount ?? 0) + 1,
        },
      }, TRADE_FLOWERS[flowerKey]?.base ?? 10); // XP = the flower's base value
    }

    // Trade harvested flowers for coins at the market.
    // action: { flowerKey, qty, unitPrice }
    case 'TRADE_FLOWERS': {
      const { flowerKey, qty, unitPrice } = action;
      const have = state.player.harvestedFlowers?.[flowerKey] ?? 0;
      const n = Math.min(qty, have);
      if (n <= 0) return state;
      const harvested = { ...(state.player.harvestedFlowers ?? {}) };
      harvested[flowerKey] = have - n;
      if (harvested[flowerKey] <= 0) delete harvested[flowerKey];
      return {
        ...state,
        player: {
          ...state.player,
          coins: state.player.coins + n * unitPrice,
          harvestedFlowers: harvested,
        },
      };
    }

    // Tie BOUQUET_SIZE harvested flowers into a bouquet and sell it at once.
    // action: { flowers: [flowerKey, ...] }
    case 'SELL_BOUQUET': {
      const { flowers, paper = 'plain', ribbon = null, customerId = null, neat = false, bowOk = true } = action;
      if (!Array.isArray(flowers) || flowers.length !== BOUQUET_SIZE) return state;
      // Delivering to a customer: the order must be open and the bouquet must fit it.
      const order = customerId ? state.player.customers?.list?.find((o) => o.id === customerId) : null;
      if (customerId && (!order || order.done)) return state;
      // you may hand over the wrong bouquet: the customer pays less and leaves angry
      const flowersOk = !order || bouquetFillsOrder(order, flowers);
      if (state.player.coins < bouquetPaper(paper).cost) return state; // can't afford the paper
      if (playerLevel(state.player) < bouquetPaper(paper).level) return state; // paper not unlocked yet
      const harvested = { ...(state.player.harvestedFlowers ?? {}) };
      for (const k of flowers) {
        if (!(harvested[k] > 0)) return state; // don't have enough of this flower
        harvested[k] -= 1;
      }
      for (const k of Object.keys(harvested)) if (harvested[k] <= 0) delete harvested[k];
      const { recipe, net } = bouquetWorth(state.player, evaluateBouquet(flowers, globalPetEffects(state.player).bouquetMult, paper), !!order);
      const bouquetBook = { ...(state.player.bouquetBook ?? {}) };
      if (recipe) {
        const prev = bouquetBook[recipe.id];
        bouquetBook[recipe.id] = { made: (prev?.made ?? 0) + 1, firstAt: prev?.firstAt ?? Date.now() };
      }
      const newRecipe = recipe && !state.player.bouquetBook?.[recipe.id];
      // a neatly folded and tied bouquet sells for 10% more
      const neatBonus = neat && net > 0 ? Math.round(net * 0.1) : 0;
      // a customer pays the price plus a tip; the tip depends on how well paper and ribbon match the order
      const tip = order ? Math.round(order.tip * (flowersOk ? orderGrade(order, paper, ribbon, bowOk).mult : 0.4)) : 0;
      let delivered = {
        ...state,
        player: {
          ...state.player,
          coins: state.player.coins + net + neatBonus + tip, // sale minus the paper used, plus neat bonus and any tip
          harvestedFlowers: harvested,
          bouquetBook,
          bouquetsSold: (state.player.bouquetsSold ?? 0) + 1,
          sold: order ? state.player.sold : { day: dayKey(Date.now()), n: soldToday(state.player) + 1 },
        },
      };
      if (order) {
        const upset = !flowersOk || orderGrade(order, paper, ribbon, bowOk).mult < 1;   // got neither the paper nor the ribbon they asked for
        delivered = completeOrder(delivered, order, upset ? `${CUSTOMERS[order.customer].name} wasn't happy with the bouquet. +${tip} tip` : `${CUSTOMERS[order.customer].name} loved the bouquet! +${tip} tip`);
        // what they were given, so they can carry it
        delivered = { ...delivered, player: { ...delivered.player, customers: { ...delivered.player.customers, list: delivered.player.customers.list.map((o) => (o.id === order.id ? { ...o, made: { flowers, ribbon } } : o)) } } };
        if (upset) delivered = { ...delivered, player: { ...delivered.player, customers: { ...delivered.player.customers, list: delivered.player.customers.list.map((o) => (o.id === order.id ? { ...o, upset: true } : o)) } } };
      }
      return grantXp(delivered, Math.max(0, net) / XP_CONFIG.bouquetDivisor + (newRecipe ? XP_CONFIG.newRecipe : 0));
    }

    // ── Herbalist ─────────────────────────────────────────────────────────────
    // One free Bug Balm per day.
    case 'CLAIM_DAILY_REMEDY': {
      const today = dayKey(Date.now());
      if (!isNewDay(state.player.herbalistDay, Date.now())) return state;
      const rem = { ...(state.player.remedies ?? {}) };
      rem.balm = (rem.balm ?? 0) + 1;
      return {
        ...state,
        player: { ...state.player, remedies: rem, herbalistDay: today },
        notices: [...state.notices, { id: `rem_daily_${Date.now()}`, icon: '🌿', text: `${HERBALIST.name} gave you a ${REMEDIES.balm.name}!` }],
      };
    }

    // ── The town ──────────────────────────────────────────────────────────────
    // One wish a day at the well in the park. Nothing is lost by missing a day.
    case 'WISH': {
      const today = dayKey(Date.now());
      if (!isNewDay(state.player.wishDay, Date.now())) return state;
      const g = action.gift;
      const player = { ...state.player, wishDay: today };
      if (g.kind === 'coins') player.coins += g.n;
      if (g.kind === 'balm') player.remedies = { ...(player.remedies ?? {}), balm: (player.remedies?.balm ?? 0) + 1 };
      const inventory = g.kind === 'seed' ? [...state.inventory, { id: `wish_${Date.now()}`, flowerKey: g.key }] : state.inventory;
      return { ...state, player, inventory };
    }
    // Wildflowers grow in a few new places every day; a picked one joins the harvested flowers.
    case 'PICK_WILD': {
      const today = dayKey(Date.now());
      if (dayNum(state.player.wild?.day) > dayNum(today)) return state;
      const got = state.player.wild?.day === today ? state.player.wild.got : [];
      if (got.includes(action.spot)) return state;
      const h = state.player.harvestedFlowers ?? {};
      return { ...state, player: { ...state.player, wild: { day: today, got: [...got, action.spot] }, harvestedFlowers: { ...h, [action.flower]: (h[action.flower] ?? 0) + 1 } } };
    }

    // Swap harvested flowers for a remedy. action: { id } (see HERBALIST_TRADES)
    case 'TRADE_REMEDY': {
      const trade = HERBALIST_TRADES.find((t) => t.id === action.id);
      if (!trade) return state;
      const harvested = { ...(state.player.harvestedFlowers ?? {}) };
      for (const [k, n] of Object.entries(trade.give)) {
        if ((harvested[k] ?? 0) < n) return state;       // not enough of this flower
      }
      for (const [k, n] of Object.entries(trade.give)) {
        harvested[k] -= n;
        if (harvested[k] <= 0) delete harvested[k];
      }
      const rem = { ...(state.player.remedies ?? {}) };
      rem[trade.get] = (rem[trade.get] ?? 0) + trade.qty;
      return {
        ...state,
        player: { ...state.player, harvestedFlowers: harvested, remedies: rem },
        notices: [...state.notices, { id: `rem_trade_${Date.now()}`, icon: '🌿', text: `${HERBALIST.thanks} +${trade.qty} ${REMEDIES[trade.get].name}` }],
      };
    }

    // Pick a remedy from the tray (tap again to put it back).
    case 'HOLD_REMEDY': {
      const { kind } = action;
      if (!REMEDIES[kind] || (state.player.remedies?.[kind] ?? 0) <= 0) return state;
      return { ...state, notices: state.notices.filter((x) => !x.pick), heldRemedy: state.heldRemedy === kind ? null : kind, heldSeed: null };
    }

    case 'CLEAR_REMEDY': {
      return { ...state, heldRemedy: null };
    }

    // Use the held remedy on a plant. Balm: clears its bug. Sachet: pests stay
    // off it for SACHET_MS. Invalid targets change nothing (the room shows a hint).
    case 'USE_REMEDY': {
      const kind = state.heldRemedy;
      const slot = state.slots[action.slotId];
      if (!kind || !slot?.flowerKey) return state;
      const left = state.player.remedies?.[kind] ?? 0;
      if (left <= 0) return { ...state, heldRemedy: null };
      let used;
      if (kind === 'balm') {
        if (!slot.pest) return state;
        used = { ...slot, pest: null };
      } else {
        if (slot.stage >= maxStageFor(slot.type, slot.flowerKey) || isShielded(slot)) return state;
        used = { ...slot, shieldUntil: Date.now() + SACHET_MS };
      }
      const rem = { ...state.player.remedies, [kind]: left - 1 };
      return {
        ...state,
        notices: [...state.notices.filter((x) => !x.pick), { id: `bug_${Date.now()}`, pick: true, text: kind === 'balm' ? 'The bug is gone!' : `Safe from bugs for ${formatDuration(SACHET_MS)}` }],
        slots: { ...state.slots, [action.slotId]: used },
        player: { ...state.player, remedies: rem },
        heldRemedy: left - 1 > 0 ? kind : null,    // stay armed while you have more
      };
    }

    // Hand a customer the flowers they asked for.
    case 'FULFILL_CUSTOMER': {
      const order = state.player.customers?.list?.find((o) => o.id === action.id);
      if (!order || order.done || order.type !== 'flowers') return state;
      const have = state.player.harvestedFlowers?.[order.flowerKey] ?? 0;
      if (have < order.qty) return state;
      const harvested = { ...state.player.harvestedFlowers };
      harvested[order.flowerKey] = have - order.qty;
      if (harvested[order.flowerKey] <= 0) delete harvested[order.flowerKey];
      const paid = {
        ...state,
        player: { ...state.player, coins: state.player.coins + order.coins, harvestedFlowers: harvested },
      };
      return completeOrder(paid, order, `${CUSTOMERS[order.customer].name} paid ${order.coins} coins`);
    }

    // Flowers handed over in the box on the counter. action: { id, given: [flowerKey, ...] }.
    // Right flowers pay in full; the wrong ones pay a little and the customer storms off.
    case 'DELIVER_FLOWERS': {
      const order = state.player.customers?.list?.find((o) => o.id === action.id);
      const given = action.given ?? [];
      if (!order || order.done || order.type !== 'flowers' || given.length !== order.qty) return state;
      const harvested = { ...(state.player.harvestedFlowers ?? {}) };
      for (const k of given) {
        if (!(harvested[k] > 0)) return state;
        harvested[k] -= 1;
      }
      for (const k of Object.keys(harvested)) if (harvested[k] <= 0) delete harvested[k];
      const right = given.every((k) => k === order.flowerKey);
      const coins = right ? order.coins : Math.round(order.coins * 0.4);
      let paid = { ...state, player: { ...state.player, coins: state.player.coins + coins, harvestedFlowers: harvested } };
      paid = completeOrder(paid, order, right ? `${CUSTOMERS[order.customer].name} paid ${coins} coins` : `${CUSTOMERS[order.customer].name} wasn't happy with the flowers. ${coins} coins`);
      if (!right) paid = { ...paid, player: { ...paid.player, customers: { ...paid.player.customers, list: paid.player.customers.list.map((o) => (o.id === order.id ? { ...o, upset: true } : o)) } } };
      return paid;
    }

    case 'REMOVE_PLANT': {
      const { slotId, deletePot } = action;
      const slot = state.slots[slotId];
      if (!slot) return state;
      // deletePot (room 2) or potted: remove the pot too. For hanging slots that
      // are auto-created by INIT_SLOTS, reset to hasPot:false instead of deleting
      // so the empty rod hook (drag target) reappears.
      if (slot.type === 'potted') {
        const { [slotId]: _, ...rest } = state.slots;
        return { ...state, slots: rest };
      }
      if (deletePot) {
        return {
          ...state,
          slots: { ...state.slots, [slotId]: createEmptySlot(slotId, slot.room, slot.type, false) },
        };
      }
      // Hanging default: clear the plant but preserve hasPot so the empty pot stays
      return {
        ...state,
        slots: { ...state.slots, [slotId]: { ...createEmptySlot(slotId, slot.room, slot.type, true), pot: slot.pot, drop: slot.drop } },
      };
    }

    case 'BUY_PAINTING': {
      const { paintingKey, price } = action;
      if (state.player.coins < price) return state;
      if ((state.player.ownedPaintings ?? []).includes(paintingKey)) return state;
      return {
        ...state,
        player: {
          ...state.player,
          coins: state.player.coins - price,
          ownedPaintings: [...(state.player.ownedPaintings ?? []), paintingKey],
        },
      };
    }

    case 'BUY_APARTMENT': {
      const { aptId, price } = action;
      if (state.player.coins < price) return state;
      if ((state.player.ownedApartments ?? []).includes(aptId)) return state;
      return {
        ...state,
        player: {
          ...state.player,
          coins: state.player.coins - price,
          ownedApartments: [...(state.player.ownedApartments ?? []), aptId],
        },
      };
    }

    case 'MOVE_APT_ITEM': case 'STAND_APT_ITEM': case 'FLIP_APT_ITEM': case 'TURN_APT_ITEM': case 'SCALE_APT_ITEM': {
      const { aptId } = action;
      const all = state.player.apartmentItems ?? {};
      const list = all[aptId] ?? STARTERS[aptId];   // a room you have never touched still has what it came with
      if (!list?.some((it) => it.id === action.id)) return state;
      const change = (it) => {
        if (action.type === 'MOVE_APT_ITEM') return { ...it, x: action.x, y: action.y, on: action.on ?? null, spot: action.spot ?? null };
        if (action.type === 'SCALE_APT_ITEM') return { ...it, scale: Math.max(0.7, Math.min(1.5, (it.scale || 1) * action.by)) };
        if (action.type === 'TURN_APT_ITEM') return { ...it, turn: ((it.turn || 0) + 1) % 8 };
        if (action.type === 'FLIP_APT_ITEM') return { ...it, flip: !it.flip };
        return { ...it, stand: action.stand };
      };
      return { ...state, player: { ...state.player, apartmentItems: { ...all, [aptId]: list.map((it) => (it.id === action.id ? change(it) : it)) } } };
    }

    case 'BUY_CAN': {   // buy a watering can and start using it
      const { can, price } = action;
      const owned = state.player.ownedCans ?? ['blue'];
      if (owned.includes(can) || state.player.coins < price) return state;
      return { ...state, player: { ...state.player, coins: state.player.coins - price, ownedCans: [...owned, can], can } };
    }

    case 'TOGGLE_FAV': {   // heart / un-heart a nursery item
      const favs = state.player.favourites ?? [];
      return { ...state, player: { ...state.player, favourites: favs.includes(action.id) ? favs.filter((x) => x !== action.id) : [...favs, action.id] } };
    }

    case 'USE_CAN': {
      if (!(state.player.ownedCans ?? ['blue']).includes(action.can)) return state;
      return { ...state, player: { ...state.player, can: action.can } };
    }

    case 'BUY_PPOT': {   // buy a shelf pot style (once)
      const { pot, price } = action;
      const owned = state.player.ownedPPots ?? [4];
      if (owned.includes(pot) || state.player.coins < price) return state;
      return { ...state, player: { ...state.player, coins: state.player.coins - price, ownedPPots: [...owned, pot] } };
    }

    case 'PICK_PPOT': {   // choose which owned pot new shelf pots use
      if (!(state.player.ownedPPots ?? [4]).includes(action.pot)) return state;
      return { ...state, player: { ...state.player, pottedPot: action.pot } };
    }

    case 'SET_SLOT_PPOT': {   // put an owned shelf pot style on one shelf slot (and make it the default for new ones)
      const { slotId, pot } = action;
      const slot = state.slots[slotId];
      if (!slot || !(state.player.ownedPPots ?? [4]).includes(pot)) return state;
      return { ...state, slots: { ...state.slots, [slotId]: { ...slot, pot } }, player: { ...state.player, pottedPot: pot } };
    }

    case 'PICK_HPOT': {   // choose which owned hanging pot new ones use
      if (!(state.player.ownedHPots ?? ['macrame']).includes(action.pot)) return state;
      return { ...state, player: { ...state.player, hangingPot: action.pot } };
    }

    case 'HANG_POT': {   // hang a pot higher or lower (drop), or on another free hook (toId)
      const { slotId, toId = slotId, drop = 0 } = action;
      const slot = state.slots[slotId];
      if (!slot?.hasPot || slot.type !== 'hanging') return state;
      if (toId === slotId) return { ...state, slots: { ...state.slots, [slotId]: { ...slot, drop } } };
      if (!state.slots[toId] || state.slots[toId].type !== 'hanging' || state.slots[toId].hasPot) return state;
      return { ...state, slots: { ...state.slots, [toId]: { ...slot, slotId: toId, drop }, [slotId]: createEmptySlot(slotId, slot.room, 'hanging', false) } };
    }

    case 'BUY_HPOT': {   // buy a hanging pot style (once)
      const { pot, price } = action;
      const owned = state.player.ownedHPots ?? ['macrame'];
      if (owned.includes(pot) || state.player.coins < price) return state;
      return { ...state, player: { ...state.player, coins: state.player.coins - price, ownedHPots: [...owned, pot] } };
    }

    case 'SET_SLOT_POT': {   // put an owned pot style on one hanging slot (and make it the default for new ones)
      const { slotId, pot } = action;
      const slot = state.slots[slotId];
      if (!slot || !(state.player.ownedHPots ?? ['macrame']).includes(pot)) return state;
      return { ...state, slots: { ...state.slots, [slotId]: { ...slot, pot } }, player: { ...state.player, hangingPot: pot } };
    }

    case 'BUY_PET': {
      const { petKey, price } = action;
      if (state.player.coins < price) return state;
      if ((state.player.ownedPets ?? []).includes(petKey)) return state;
      // Adopt and auto-place in the current room (user can reassign later).
      const next = {
        ...state,
        player: {
          ...state.player,
          coins: state.player.coins - price,
          ownedPets: [...(state.player.ownedPets ?? []), petKey],
          petPlacements: { ...(state.player.petPlacements ?? {}), [petKey]: 'all' },
          // a stray leaves the Foster Center (its finder is remembered for the book)
          strays: (state.player.strays ?? []).filter((s) => s.key !== petKey),
          petFound: { ...(state.player.petFound ?? {}), ...(state.player.strays ?? []).filter((s) => s.key === petKey).reduce((o, s) => ({ ...o, [petKey]: s.finder }), {}) },
        },
      };
      return { ...next, notices: next.notices.filter((x) => !(x.kind === 'stray' && x.petKey === petKey)) };
    }

    // Send a pet out for ADVENTURE.hours. It must be owned and home. Whether it was
    // fed when it left is remembered, because that decides how much it brings back.
    case 'SEND_ADVENTURE': {
      const { petKey } = action, to = PLACES[action.to] ? action.to : 'market';
      const now = action.now ?? Date.now();
      if (!(state.player.ownedPets ?? []).includes(petKey)) return state;
      if (state.player.adventures?.[petKey]) return state;
      if (tripsOut(state.player, now) >= TRIPS || isMuddy(state.player, petKey, now)) return state;   // two at a time, and not with muddy paws
      const fed = (state.player.petCare?.[petKey] ?? 0) > now;
      return {
        ...state,
        player: {
          ...state.player,
          adventures: { ...(state.player.adventures ?? {}), [petKey]: { startedAt: now, endsAt: now + PLACES[to].hours * 3600000, fed, to, more: (PLACES[to].loves === speciesOf(petKey) ? 1 : 0) + (petOf(state.player, petKey).extra ? 1 : 0) + (heartsOf(state.player, petKey) >= 3 ? 1 : 0) } },
          pets: { ...(state.player.pets ?? {}), [petKey]: { ...petOf(state.player, petKey), extra: false } },
        },
      };
    }

    // Open the box a returned pet brought. action: { petKey, now, seed }
    case 'COLLECT_ADVENTURE': {
      const { petKey } = action;
      const now = action.now ?? Date.now();
      const adv = state.player.adventures?.[petKey];
      if (!adv || now < adv.endsAt) return state;
      const rewards = rollRewards(adv.fed, makeRand(action.seed ?? Math.random()), adv.more ?? 0, adv.to);
      let coins = state.player.coins, inv = state.inventory;
      const harvested = { ...(state.player.harvestedFlowers ?? {}) };
      rewards.forEach((r, i) => {
        if (r.type === 'coins') coins += r.amount;
        else if (r.type === 'flower') harvested[r.flowerKey] = (harvested[r.flowerKey] ?? 0) + r.amount;
        else inv = [...inv, { id: `inv_${now}_adv${i}`, flowerKey: r.flowerKey }];   // past 35 they wait, see settle()
      });
      const adventures = { ...state.player.adventures }; delete adventures[petKey];
      return {
        ...state, inventory: inv, notices: state.notices.filter((x) => !(x.kind === 'back' && x.petKey === petKey)),
        lastAdventure: { petKey, rewards, tale: (PLACES[adv.to] ?? PLACES.market).tales[Math.floor((adv.endsAt / 1000) % 3)], full: inv.length > INVENTORY_CAP },
        player: { ...state.player, coins, harvestedFlowers: harvested, adventures, adventureCount: (state.player.adventureCount ?? 0) + 1,
          // most trips end with muddy paws, unless it was washed or sprayed
          pets: { ...(state.player.pets ?? {}), [petKey]: { ...petOf(state.player, petKey), love: petOf(state.player, petKey).love + 2, muddyAt: (petOf(state.player, petKey).cleanUntil ?? 0) > now || (petOf(state.player, petKey).sprayUntil ?? 0) > now ? null : now } } },
      };
    }

    case 'CLOSE_ADVENTURE': {
      return { ...state, lastAdventure: null };
    }

    // Give an owned pet a custom name (empty = back to its default name).
    case 'NAME_PET': {
      const { petKey, name } = action;
      if (!(state.player.ownedPets ?? []).includes(petKey)) return state;
      const names = { ...(state.player.petNames ?? {}) };
      const clean = (name ?? '').trim().slice(0, 12).trim();
      if (clean) names[petKey] = clean; else delete names[petKey];
      return { ...state, player: { ...state.player, petNames: names } };
    }

    // Assign an owned pet to a room (room = number, or null to hide it).
    case 'PLACE_PET': {
      const { petKey, room } = action;
      if (!(state.player.ownedPets ?? []).includes(petKey)) return state;
      return {
        ...state,
        player: {
          ...state.player,
          petPlacements: { ...(state.player.petPlacements ?? {}), [petKey]: room },
        },
      };
    }

    // Put a pet up for adoption: remove it from the collection + refund coins.
    case 'GIVE_UP_PET': {
      const { petKey } = action;
      if (!(state.player.ownedPets ?? []).includes(petKey)) return state;
      const refund = Math.floor((PETS[petKey]?.price ?? 0) / 2);
      const pets = { ...(state.player.pets ?? {}) };
      delete pets[petKey];
      const placements = { ...(state.player.petPlacements ?? {}) };
      delete placements[petKey];
      const petNames = { ...(state.player.petNames ?? {}) };
      delete petNames[petKey];
      const petCare = { ...(state.player.petCare ?? {}) };
      delete petCare[petKey];
      const adventures = { ...(state.player.adventures ?? {}) };
      delete adventures[petKey];
      return {
        ...state, notices: state.notices.filter((x) => !(x.kind === 'back' && x.petKey === petKey)),
        player: {
          ...state.player,
          coins: state.player.coins + refund,
          ownedPets: state.player.ownedPets.filter((k) => k !== petKey),
          petPlacements: placements,
          petNames,
          petCare,
          pets,
          adventures,
        },
      };
    }

    case 'PLACE_DECOR': {
      const { room, slot: decorSlot, value } = action;
      const placedDecor = { ...state.player.placedDecor };
      placedDecor[`room${room}`] = { ...(placedDecor[`room${room}`] ?? {}), [decorSlot]: value };
      return { ...state, player: { ...state.player, placedDecor } };
    }

    case 'SET_ROOM': {
      return { ...state, player: { ...state.player, currentRoom: action.room } };
    }

    case 'SET_WALL_COLOR': {
      const { room, color } = action;
      return {
        ...state,
        player: {
          ...state.player,
          wallColor: { ...state.player.wallColor, [`room${room}`]: color },
        },
      };
    }

    case 'UNLOCK_ROOM': {
      const { room } = action;
      const cost = ROOM_UNLOCK_COSTS[room];
      if (state.player.coins < cost) return state;
      if (state.player.unlockedRooms.includes(room)) return state;
      return {
        ...state,
        player: {
          ...state.player,
          coins: state.player.coins - cost,
          unlockedRooms: [...state.player.unlockedRooms, room],
        },
      };
    }

    default:
      return homeReducer(state, action);   // homes, tenants, pet care and goals
  }
}

const GameContext = createContext(null);

export function GameProvider({ children }) {
  const [state, dispatch] = useReducer(reducer, initialState);
  const stateRef = useRef(state);
  stateRef.current = state;
  if (__DEV__) globalThis.__pottedGame = { dispatch, stateRef, reducer };   // development only: for the test script

  const mayWrite = useRef(true);
  useEffect(() => {
    (async () => {
      try {
        // Read the save. A hiccup is tried again; a save that will not open is kept aside and the last good copy is used instead.
        let raw = null, saved = null, read = false;
        for (let i = 0; i < 4 && !read; i++) { try { raw = await AsyncStorage.getItem(STORAGE_KEY); read = true; } catch { await new Promise((r) => setTimeout(r, 250 * (i + 1))); } }
        const open = (text) => { try { const o = JSON.parse(text); return o && typeof o === 'object' && o.player && typeof o.player === 'object' ? o : null; } catch { return null; } };
        saved = raw ? open(raw) : null;
        if (raw && saved) AsyncStorage.setItem(BACKUP_KEY, raw).catch(() => {});
        if (!saved && (raw || !read)) {
          if (raw) await AsyncStorage.setItem(BAD_KEY, raw).catch(() => {});
          saved = open(await AsyncStorage.getItem(BACKUP_KEY).catch(() => null));
          if (!saved && !read) mayWrite.current = false;   // the storage itself is failing: play on, but never write over what may still be there
        }
        if (saved) {
          // Migrate old sill/floor storage into the shared inventory (one-time).
          const legacyBags = [...(saved.windowSill ?? []), ...(saved.windowSill2 ?? [])];
          if (legacyBags.length && !saved.inventory) {
            saved.inventory = legacyBags.map((b) => ({
              id: b.id ?? `inv_${Math.random().toString(36).slice(2)}`,
              flowerKey: b.flowerKey,
            }));
          }
          delete saved.windowSill;
          delete saved.windowSill2;
          // Migrate old potted slots: only mark hasPot:true if they have/had a plant
          if (saved.slots) {
            Object.values(saved.slots).forEach((s) => {
              if (s.type === 'potted' && s.hasPot === undefined) {
                s.hasPot = !!(s.flowerKey || s.plantedAt);
              }
              // Empty hanging slots must not claim a pot — the pot is drag-placed.
              // Fixes stale dev saves where hanging slots got hasPot:true with no plant.
              if (s.type === 'hanging' && s.hasPot && !s.pot && !s.flowerKey && !s.plantedAt) {
                s.hasPot = false;
              }
            });
          }
          // Migrate legacy pet keys: old saves split the duo as separate
          // `ebony`/`ivory` pets (and could list duplicates), which rendered the
          // pair twice in the balcony. Fold them into `ebonyandivory` and dedupe.
          if (saved.player?.ownedPets) {
            const seen = new Set();
            saved.player.ownedPets = saved.player.ownedPets
              .map((k) => (k === 'ebony' || k === 'ivory' ? 'ebonyandivory' : k))
              .filter((k) => (seen.has(k) ? false : (seen.add(k), true)));
          }
          if (saved.player?.petPlacements) {
            delete saved.player.petPlacements.ebony;
            delete saved.player.petPlacements.ivory;
          }
          // Saves from before catch-up existed: lastPassiveTick was the last tick time.
          saved.lastSeen = saved.lastSeen ?? saved.lastPassiveTick ?? Date.now();
          dispatch({ type: 'LOAD', payload: { ...initialState, ...saved, initialized: true } });
          // Catch up on the time the game was closed (pests, coins, summary).
          dispatch({ type: 'TICK', now: Date.now(), seed: Math.random() });
        } else {
          dispatch({ type: 'LOAD', payload: { ...initialState, initialized: true } });
        dispatch({ type: 'TICK', now: Date.now(), seed: Math.random() });   // brings today's customers in
        }
      } catch {
        dispatch({ type: 'LOAD', payload: { ...initialState, initialized: true } });
        dispatch({ type: 'TICK', now: Date.now(), seed: Math.random() });   // brings today's customers in
      }
    })();
  }, []);

  const saveState = async (s) => {
    if (!s.initialized || !mayWrite.current) return;   // never write the empty starting game over a save that is still being read
    try {
      const toSave = {
        player: s.player, slots: s.slots, inventory: s.inventory,
        lastPassiveTick: s.lastPassiveTick, lastSeen: Date.now(),
      };
      await AsyncStorage.setItem(STORAGE_KEY, JSON.stringify(toSave));
    } catch {}
  };

  useEffect(() => {
    const interval = setInterval(() => {
      dispatch({ type: 'TICK', now: Date.now(), seed: Math.random() });
      saveState(stateRef.current);
    }, TICK_INTERVAL_MS);
    return () => clearInterval(interval);
  }, []);

  // Back in the foreground → tick now (catches up if timers were paused), and
  // save when leaving so lastSeen marks when the player went away.
  useEffect(() => {
    const sub = AppState.addEventListener('change', (next) => {
      if (next === 'active') dispatch({ type: 'TICK', now: Date.now(), seed: Math.random() });
      else saveState(stateRef.current);
    });
    return () => sub.remove();
  }, []);

  useEffect(() => {
    if (state.initialized) saveState(state);
  }, [state.player, state.slots, state.inventory]);

  return (
    <GameContext.Provider value={{ state, dispatch }}>
      {children}
    </GameContext.Provider>
  );
}

export function useGame() {
  return useContext(GameContext);
}
