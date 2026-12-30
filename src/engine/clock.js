// Time for a game that runs on the real clock. The clock can be wrong, put back, or jump over midnight, and none of that may freeze or empty a garden.
export const dayKey = (now) => { const d = new Date(now); return `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`; };
// Days are compared as numbers, so "a new day" means a later one, never just a different one.
export const dayNum = (key) => { const [y, m, d] = String(key ?? '').split('-').map(Number); return y ? y * 372 + m * 31 + d : 0; };
export const isNewDay = (saved, now) => dayNum(dayKey(now)) > dayNum(saved);

// The clock went back by `by` ms: everything that was timed against the wrong clock moves back with it.
const back = (o, keys, by) => { const out = { ...o }; keys.forEach((k) => { if (typeof out[k] === 'number') out[k] -= by; }); return out; };
export function rewind(state, by, now) {
  const p = state.player, today = dayKey(now), over = (o, f) => Object.fromEntries(Object.entries(o ?? {}).map(([k, v]) => [k, f(v)])), day = (k) => (dayNum(k) > dayNum(today) ? today : k);
  return {
    ...state, lastSeen: now, lastPassiveTick: Math.min(now, (state.lastPassiveTick ?? now) - by),
    slots: over(state.slots, (s) => back(s, ['plantedAt', 'lastWatered', 'shieldUntil'], by)),
    player: {
      ...p,
      adventures: over(p.adventures, (a) => back(a, ['startedAt', 'endsAt'], by)), petCare: over(p.petCare, (t) => t - by),
      pets: over(p.pets, (q) => ({ ...back(q, ['muddyAt', 'cleanUntil', 'sprayUntil'], by), day: day(q.day), gift: day(q.gift), cuddle: day(q.cuddle), played: day(q.played) })), petGifts: over(p.petGifts, day),
      strays: (p.strays ?? []).map((s) => back(s, ['at'], by)), lastStrayAt: p.lastStrayAt == null ? null : p.lastStrayAt - by, tidyUntil: over(p.tidyUntil, (t) => t - by),
      customers: p.customers ? { ...p.customers, day: day(p.customers.day) } : p.customers, herbalistDay: day(p.herbalistDay), wishDay: day(p.wishDay), napDay: day(p.napDay), washDay: day(p.washDay),
      wild: p.wild ? { ...p.wild, day: day(p.wild.day) } : p.wild, sold: p.sold ? { ...p.sold, day: day(p.sold.day) } : p.sold,
      tenants: over(p.tenants, (t) => ({ ...t, paid: day(t.paid), wishDay: day(t.wishDay) })),
    },
  };
}
