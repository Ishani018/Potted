import { strayFits, STRAY_KEYS, STRAYS, STRAY_MS, STRAY_MAX, FOSTER_SEATS, CUSTOMERS } from '../constants/gameData';

// Customers bring strays to the Foster Center. Called on every TICK: if there's a
// free seat, an unmet animal left, and STRAY_MS has passed since the last one (the
// very first waits for your first harvest or order), one turns up. Returns { player, notice } or
// null. `rand` returns 0..1.
export function maybeArriveStray(player, now, rand) {
  const present = player.strays ?? [];
  if (present.length >= STRAY_MAX) return null;
  if (player.lastStrayAt == null && !((player.customersServed ?? 0) > 0 || (player.harvestCount ?? 0) > 0)) return null;   // let a new player settle in first
  if (player.lastStrayAt != null && now - player.lastStrayAt < STRAY_MS) return null;

  const taken = new Set([...present.map((s) => s.key), ...(player.ownedPets ?? [])]);
  const keys = STRAY_KEYS.filter((k) => !taken.has(k));
  const free = FOSTER_SEATS.filter((seat) => !present.some((s) => s.seat === seat.id));
  if (keys.length === 0 || free.length === 0) return null;

  const pick = (list) => list[Math.min(list.length - 1, Math.floor(rand() * list.length))];
  const key = pick(keys);
  // someone you already know is likelier to be the finder
  const met = Object.keys(player.customerBook ?? {}).filter((c) => CUSTOMERS[c]);
  const finder = pick(met.length ? met : Object.keys(CUSTOMERS));
  // somewhere it fits (a big dog does not go on the little bench)
  const seats = free.filter((seat) => strayFits(STRAYS[key], seat));
  if (seats.length === 0) return null;
  const seat = pick(seats).id;
  const stray = { key, finder, seat, at: now };
  return {
    player: { ...player, strays: [...present, stray], lastStrayAt: now },
    // a notice with buttons (see NoticeToast): dismiss, or go and see it
    notice: { kind: 'stray', petKey: key, icon: '🐾', title: 'A stray turned up!', text: `${CUSTOMERS[finder].name} brought a ${STRAYS[key].breed} to the foster room.` },
  };
}
