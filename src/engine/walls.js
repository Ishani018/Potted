// A wall is papered in strips, so you can roll one paper over part of it and another over the rest.
export const STRIPS = 12;
// saved as one paper for the whole room, or as a list of strips. null = the paper it came with.
export const stripsOf = (v) => (Array.isArray(v) && v.length === STRIPS ? v : Array(STRIPS).fill(Array.isArray(v) ? null : v ?? null));
// neighbouring strips of the same paper, as [paper, first, past the last]
export function runsOf(v) {
  const out = [];
  stripsOf(v).forEach((q, i) => { const l = out[out.length - 1]; if (l && l[0] === q) l[2] = i + 1; else out.push([q, i, i + 1]); });
  return out.filter((r) => r[0]);
}
// the paper there is most of, for the glimpse through a doorway
export function mainPaper(v) {
  const n = {}; stripsOf(v).forEach((q) => { n[q ?? ''] = (n[q ?? ''] ?? 0) + 1; });
  return Object.keys(n).sort((a, b) => n[b] - n[a])[0] || null;
}
