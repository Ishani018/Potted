// One picture in Potted's own look: a game screen standing on a stone sill, plants and pets in front, the town's sky behind.
// card({ w, h, hour, shot, title, sub, left:[...], right:[...], hang:[...], look, layout }) -> html
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url)); export const ROOT = path.resolve(here, '../..'); const K = JSON.parse(fs.readFileSync(here + '/props.json'));
export const f = (p) => 'file://' + encodeURI(path.isAbsolute(p) ? p : path.join(ROOT, p));
const img = (src, x, y, w, h, more = '') => `<img src="${f(src)}" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;${more}">`;
const PX = { my_aki: [280, 340], my_brownie: [306, 330], my_cherry: [340, 191], my_ebonyandivory: [340, 210], my_george: [301, 340], my_koazysleeping: [340, 195], my_martin: [235, 340], my_milk: [239, 340], my_oreo: [340, 150], my_storm: [255, 340], my_tiger: [236, 340] };
export const SKY = process.env.SKY || new URL('../../potted_marketing_kit/skies', import.meta.url).pathname;
const NIGHT = { night: 'brightness(.80) saturate(.92)', evening: 'brightness(.86) saturate(.95)', dusk: 'brightness(.93)' };
const SILL = { sunrise: ['efd9c8', 'cdb0ab'], morning: ['f1e8d6', 'cfc3ae'], noon: ['f5ecd9', 'd3c6ae'], golden: ['f6dfb4', 'd2ad82'], sunset: ['e7c3a8', 'b58c88'], dusk: ['b9a3b4', '877a9c'], evening: ['8f8db4', '62648f'], night: ['7278a6', '4b5283'] };
const shadow = (cx, y, w, a = .30) => `<div style="position:absolute;left:${cx - w / 2}px;top:${y - w * .07}px;width:${w}px;height:${w * .16}px;border-radius:50%;background:radial-gradient(closest-side,rgba(40,24,40,${a}),rgba(40,24,40,0))"></div>`;
// a plant in its pot, standing with its foot at (x, y); u = how wide the pot is
export function potted(plant, pot, x, y, u, stage = 9) {
  const m = K.pots[pot], s = u / m.w, set = K.plants[plant], p = set[Math.min(stage, set.length) - 1], q = m.sw * s * .0044, X = x - u / 2, Y = y - m.h * s;
  return shadow(x + u * .06, y - u * .02, u * 1.25) + img(m.src, X, Y, u, m.h * s) + img(p.src, X + m.cx * s - p.ax * q, Y + (m.cy + 3) * s - p.ay * q, p.w * q, p.h * q);
}
export function pet(name, x, y, h, flip) { const [w, H] = PX[name], W = w / 340 * h * 1, HH = H / 340 * h; return shadow(x, y - h * .02, W * 1.05) + img(process.env.PETS && h > 330 ? `${process.env.PETS}/${name}.png` : `assets/pets2/${name}.webp`, x - W / 2, y - HH, W, HH, flip ? 'transform:scaleX(-1);' : ''); }
export function person(name, x, y, h, flip) { return shadow(x, y - h * .015, h * .42) + img(`assets/customers/${name}.png`, x - h / 3, y - h * .985, h * 2 / 3, h, flip ? 'transform:scaleX(-1);' : ''); }
export function thing(src, x, y, w, ratio) { const h = w * ratio; return shadow(x, y - w * .02, w * .9) + img(src, x - w / 2, y - h, w, h); }
// a hanging basket whose hook is above the top edge
export function hung(plant, pot, x, y, u) {
  const m = K.hpots[pot], s = u / m.w, set = K.hang[plant], [p, bk] = set.slice(-2), q = m.sw * s * .0060, X = x - u / 2, sx = X + m.cx * s, sy = y + m.cy * s; const pic = (v) => img(v.src, sx - v.ax * q, sy - v.ay * q, v.w * q, v.h * q);
  return `<div style="position:absolute;left:${x - u * .014}px;top:-10px;width:${u * .028}px;height:${y + 16}px;background:#4a2f1c"></div>` + pic(bk) + img(m.src, X, y, u, m.h * s) + pic(p);
}
const text = (t, size, o = {}) => `<div style="font:${size}px/1.06 Potted;color:${o.color || '#fff4da'};-webkit-text-stroke:${size * .17}px ${o.line || '#43220f'};paint-order:stroke fill;filter:drop-shadow(0 ${size * .05}px 0 rgba(40,18,8,.55));letter-spacing:${size * .005}px;text-wrap:balance;text-align:${o.align || 'center'};${o.css || ''}">${t}</div>`;
const small = (t, size, o = {}) => `<div style="text-wrap:balance;font:${size}px/1.25 Potted;color:#fff4da;-webkit-text-stroke:${size * .2}px ${o.line || '#43220f'};paint-order:stroke fill;text-align:${o.align || 'center'};${o.css || ''}">${t}</div>`;
export function sill(w, h, top, hour) {
  const [a, b] = SILL[hour], lip = (h - top) * .36, n = Math.max(4, Math.round(w / ((h - top) * 3.4))); let s = '';
  for (let i = 1; i < n; i++) { const x = w / n * i + (i % 2 ? 6 : -9); s += `<path d="M${x} ${top + lip + 4} q3 ${(h - top) * .3} -1 ${h - top}" /><path d="M${x + w / n * .4} ${top + 5} l${lip * .5} ${lip - 9}" stroke-opacity=".35"/>`; }
  return `<svg style="position:absolute;left:0;top:0" width="${w}" height="${h}"><rect y="${top}" width="${w}" height="${lip}" fill="#${a}"/><rect y="${top + lip}" width="${w}" height="${h}" fill="#${b}"/><rect y="${top + lip}" width="${w}" height="${lip * .34}" fill="#2a1420" fill-opacity=".20"/><g stroke="#4a2f2a" stroke-width="${Math.max(3, h / 330)}" fill="none" stroke-linecap="round" stroke-opacity=".55">${s}</g><g stroke="#3b2018" stroke-width="${Math.max(4, h / 240)}" fill="none"><path d="M0 ${top} Q${w * .3} ${top - 2} ${w * .55} ${top + 1} T${w} ${top}"/><path d="M0 ${top + lip} Q${w * .25} ${top + lip + 2} ${w * .5} ${top + lip} T${w} ${top + lip + 1}"/></g></svg>`;
}
export function device(shot, x, y, w, ratio = 9 / 16, pos = '50% 50%') {
  const b = w * .0165, r = w * .036, h = w * ratio;
  return `<div style="position:absolute;left:${x - b}px;top:${y - b}px;width:${w + b * 2}px;height:${h + b * 2}px;border-radius:${r + b}px;background:linear-gradient(#4a3a34,#2a1c18);box-shadow:0 0 0 ${w * .003}px #1c100c,0 ${w * .018}px ${w * .03}px rgba(40,20,30,.38),inset 0 ${w * .002}px 0 rgba(255,235,210,.28)"></div>` + (shot ? `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;border-radius:${r}px;overflow:hidden"><img src="${f(shot)}" style="width:100%;height:100%;object-fit:cover;object-position:${pos};display:block"></div>` : '');
}
export function sky(w, h, hour, look = .5, base = 1, zoom = 1) {     // look: which part of the wide sky; base: where its ground sits (1 = at the bottom)
  const s = Math.max(w / 3840, h * base / 2160) * zoom, W = 3840 * s, H = 2160 * s; return img(`${SKY}/sky_${hour}.jpg`, -(W - w) * look, h * base - H, W, H);
}
export function card(c) {
  const { w, h } = c, side = c.layout === 'side', portrait = h > w * 1.02, tall = !portrait && !side && h > w * .7; const sillH = c.sillH ?? (portrait ? h * .13 : h * .105), top = h - sillH; let o = sky(w, h, c.hour, c.look ?? .5, 1 - sillH / h * .55);
  const dim = `<div style="position:absolute;inset:0;${NIGHT[c.hour] ? 'filter:' + NIGHT[c.hour] : ''}">`; const foot = top + sillH * .24;
  let dw, dx, dy, head = '';
  if (side) { dw = Math.min(w * .60, (h - sillH) * .80 * 16 / 9); dx = w - dw - w * .066; dy = top + sillH * .04 - dw * 9 / 16 - dw * .0165; const tw = dx - w * .07, z = c.size || Math.min(w * .047, h * .11); head = `<div style="position:absolute;left:${w * .045}px;top:${h * .13}px;width:${tw + w * .01}px">${(c.title ? text(c.title, z, { align: 'left' }) : '')}${c.sub ? small(c.sub, z * .40, { align: 'left', css: `margin-top:${z * .30}px` }) : ''}</div>`; }
  else { const rt = c.ratio ?? 9 / 16, z = c.sign ? h * .062 : c.size || (portrait ? w * .098 : Math.min(w * (tall ? .068 : .054), h * .098)); dw = portrait ? w * .90 : Math.min(w * (tall ? .80 : .70), (h - sillH - z * (c.sub ? 2.6 : 1.8)) / rt * .97); dx = (w - dw) / 2; dy = portrait ? h * (c.at ?? .36) : top + sillH * .04 - dw * rt - dw * .0165; const room = dy - dw * .0165; head = `<div style="position:absolute;left:0;top:0;width:${w}px;height:${portrait ? room : room * 1.0}px;display:flex;flex-direction:column;align-items:center;justify-content:center">${c.logo ? `<img src="${f('potted_marketing/logos_icons/potted_logo_sign.png')}" style="width:${c.logo * w}px;margin-top:${-c.logo * w * .02}px">` : c.title ? text(c.title, z) : ''}${c.sub ? small(c.sub, c.subSize || z * .42, { css: `margin-top:${z * .22}px` }) : ''}</div>`; }
  const U = c.unit || (portrait ? w * .20 : side ? w * .058 : tall ? w * .088 : (w - dw) * .28);
  const put = (list, x0, dir) => (list || []).map(([kind, name, a, at = 0, up = 0, k = 1, flip]) => { if (tall) at *= .42; const x = x0 + dir * at * U, y = foot + sillH * up; return kind === 'plant' ? potted(name, a, x, y, U * k) : kind === 'pet' ? pet(name, x, y, U * 1.35 * k, flip) : kind === 'person' ? person(name, x, y, U * 2.9 * k, flip) : kind === 'can' ? thing('assets/cans3/blue_up.webp', x, y, U * 1.2 * k, 377 / 586) : thing(name, x, y, U * k, a); }).join('');
  const lx = side ? w * .055 + U * .5 : portrait ? w * .15 : tall ? w * .056 : dx * .46, rx = side ? w - w * .042 : portrait ? w * .85 : tall ? w * .944 : w - dx * .46;
  const back = dim + sill(w, h, top, c.hour) + (c.hang || []).map(([pl, po, x, y, k = 1]) => hung(pl, po, x * w, y * h, U * .9 * k)).join('') + '</div>' + (c.nodevice ? '' : device(c.shot, dx, dy, dw, c.ratio, c.pos)), front = dim + put(c.left, lx, 1) + put(c.right, rx, -1) + '</div>', words = head + (c.sign ? sign(c, w, h, dx, dy, dw, side, top, sillH) : '') + (c.extra || '');
  // for films the picture comes in two halves, with the moving game screen between them
  o = c.only === 'back' ? o + back : c.only === 'front' ? front : o + back + front + words;
  return page(w, h, o, c.only === 'front');
}
function sign(c, w, h, dx, dy, dw, side, top, sillH) {
  const lw = side ? w * .31 : dw * .40, lh = lw * 941 / 1672, x = side ? w * .025 : dx + dw / 2 - lw / 2, y = side ? h * .10 : Math.max(h * .012, dy - lh * .74);
  const z = side ? h * .052 : sillH * .40; return img('potted_marketing/logos_icons/potted_logo_sign.png', x, y, lw, lh, `filter:drop-shadow(0 ${lw * .012}px ${lw * .02}px rgba(40,20,30,.45));`) + (side ? `<div style="position:absolute;left:${w * .045}px;top:${y + lh + h * .012}px;width:${w * .27}px">${small(c.ledge, z)}</div>` : `<div style="position:absolute;left:0;width:${w}px;top:${h > w * .7 ? h * .055 : top + sillH * .43}px">${small(c.ledge, h > w * .7 ? h * .042 : z)}</div>`);
}
export const page = (w, h, body, clear) => `<!doctype html><meta charset="utf-8"><style>@font-face{font-family:Potted;src:url("${f('assets/fonts/PottedSerif.ttf')}")}*{box-sizing:border-box}body{margin:0;width:${w}px;height:${h}px;overflow:hidden;position:relative;background:${clear ? 'transparent' : '#20140c'}}</style><body>${body}</body>`;
export { text, small, img };
