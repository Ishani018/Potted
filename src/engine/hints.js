import { isThirsty, maxStageFor, msUntilThirsty } from './gameEngine';
import { GOALS, isDone, claimed } from './goals';

// The first few minutes: one thing to do next, until you have grown a flower, sold it and set something out at home. After that the game leaves you to it.
export function nextHint(state, now = Date.now()) {
  const p = state.player; if (p.newcomer) return null;
  if ((p.harvestCount ?? 0) === 0 && (p.customersServed ?? 0) === 0) {
    const pots = Object.values(state.slots).filter((s) => s.hasPot && s.type === 'potted'), grown = pots.filter((s) => s.flowerKey);
    const ready = grown.find((s) => s.stage >= maxStageFor(s.type, s.flowerKey)), dry = grown.find((s) => isThirsty(s, now));
    if (ready) return { id: 'pick', slot: ready };
    if (dry) return { id: 'water', slot: dry };
    if (grown.length) return { id: 'wait', slot: grown[0], ms: Math.min(...grown.map((s) => msUntilThirsty(s, now) ?? 1e9)) };
    if (pots.length) return { id: state.heldSeed ? 'sow' : 'seed', slot: pots[0] };
    return { id: 'pot' };
  }
  if ((p.customersServed ?? 0) === 0 && Object.values(p.harvestedFlowers ?? {}).some((n) => n > 0)) return { id: 'deliver' };
  const set = GOALS.find((g) => g.id === 'set1');
  if ((p.customersServed ?? 0) > 0 && (p.customersServed ?? 0) < 4 && set && !isDone(p, set) && !claimed(p, set)) return { id: 'decorate' };
  return null;
}
