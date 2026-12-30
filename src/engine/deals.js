import { DECOR } from './decor';
import { dayKey } from './clock';
import { makeRand } from './rand';

// Today's finds: eight pieces at two thirds of the price, different ones every day.
const hash = (s) => { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return (h >>> 0) / 4294967296; };
let memo = { day: null, list: [] };
export function dealsOf(now = Date.now()) {
  const day = dayKey(now); if (memo.day === day) return memo.list;
  const rand = makeRand(hash('finds' + day)), sets = ['green', 'purple', 'red', 'cream'], types = [...new Set(Object.values(DECOR).filter((d) => d.furniture).map((d) => d.type))], list = [];
  while (list.length < 8 && types.length) { const t = types.splice(Math.floor(rand() * types.length), 1)[0], k = `f_${sets[Math.floor(rand() * 4)]}_${t}`; if (DECOR[k]) list.push(k); }
  memo = { day, list }; return list;
}
export const dealPrice = (def, now, price) => (dealsOf(now).includes(def.key) ? Math.ceil(price * 0.67) : price);
