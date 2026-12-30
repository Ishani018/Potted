import { dayKey } from './clock';

// The shop buys five bouquets a day at the full price; after that the vases are full and it pays half. Customers who ordered one always pay in full.
export const FULL_PRICE_A_DAY = 5;
export const soldToday = (p, now = Date.now()) => (p.sold?.day === dayKey(now) ? p.sold.n : 0);
export const shopFull = (p, now) => soldToday(p, now) >= FULL_PRICE_A_DAY;
export function bouquetWorth(p, result, forOrder) {
  if (!result || forOrder || !shopFull(p)) return result;
  const value = Math.round(result.value * 0.5);
  return { ...result, value, net: value - result.paperCost, half: true };
}
