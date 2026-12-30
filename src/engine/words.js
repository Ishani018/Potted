// "1 Daisy", "3 Daisies", "2 Strings of Pearls"
export function plural(word) {
  if (/ of /.test(word)) { const [a, ...b] = word.split(' of '); return `${plural(a)} of ${b.join(' of ')}`; }
  if (/[^aeiou]y$/i.test(word)) return `${word.slice(0, -1)}ies`;
  if (/(s|x|ch|sh)$/i.test(word)) return `${word}es`;
  return `${word}s`;
}
export const count = (n, word) => `${n} ${n === 1 ? word : plural(word)}`;
