# The backdrop of every Potted store picture, post and video: the sky over the castle, one for each hour of a day in town.
# Built in layers, back to front: sky bands, sun or moon, clouds, castle, wooded hill, town roofs. All flat paint, like the street picture.
# python sky.py OUT_DIR [hour ...]
import sys, numpy as np, cv2
W, H = 3840, 2160
HX = lambda s: np.array([int(s[i:i+2], 16) for i in (0, 2, 4)], np.float32)
# sky from the top down to the horizon, cloud (light, dark), castle (lit, shade), hill (near, far), roofs, window light (0..1), sun (x, y, r, colour)
HOURS = {
 'sunrise': dict(sky='6f8fd0 9a9fd6 c6a8d0 eeb3b8 fbc6a0 fddc9a', cloud='fbd0b8 d9a9c6', castle='8f86b8 756fa6', hill='55618f 6e7aa6', town='4a4f74', house='b79fb4 7c5a7c 514a6c', win=.45, sun=(.70, .66, 120, 'fff0c0')),
 'morning': dict(sky='4f97d8 6fb0e2 95c8ea bcdcec dfeadd f7efc9', cloud='ffffff cfe2f0', castle='9fb0d8 8398c8', hill='5f8a78 7fa3a4', town='56688c', house='e9e2d2 a8605a 6e5550', win=0, sun=(.80, .22, 110, 'fff6cf')),
 'noon': dict(sky='3f8fd6 5aa6e0 7fbde8 a6d3ee c9e4ee e6f0e2', cloud='ffffff c7dff2', castle='a4b8de 879ccd', hill='4f8a5e 79ab86', town='6a7da6', house='f3ead2 b9604c 77554a', win=0, sun=(.18, .16, 100, 'fffbe0')),
 'golden': dict(sky='5d9bd2 8db4d4 c3c9c4 ecd3a0 f7c97c f6b765', cloud='fff0cf eac79a', castle='8f8bb6 7373a6', hill='6d7a52 8c9474', town='6a5a72', house='f0d6a6 a4584c 6b4a48', win=.35, sun=(.24, .60, 130, 'fff1b8')),
 'sunset': dict(sky='5a8fd0 8b92cc c391bd ec9a90 fba676 fcc873', cloud='f7a47c b489bd', castle='6a6fa8 525c97', hill='3f4a78 565f90', town='3a3f66', win=.8, sun=(.76, .70, 130, 'ffe3a0')),
 'dusk': dict(sky='3f5da6 5b6bb2 8674b4 b77fab e08d95 f0a783', cloud='c98bb0 7a6cb0', castle='565d9c 434d8a', hill='30396a 434d82', town='2c3158', win=1, sun=None),
 'evening': dict(sky='28376f 354682 4a5594 6a66a2 9474a6 c0869f', cloud='6d68a6 46528f', castle='434f8b 333e78', hill='232c5a 313b70', town='1f2549', win=1, sun=(.22, .24, 82, 'fdf3cf')),
 'night': dict(sky='172350 1e2c5e 28386f 354881 485a92 6470a2', cloud='35457d 27376c', castle='34437f 27346b', hill='17204a 22305f', town='141b3d', win=1, sun=(.78, .22, 90, 'fbf3d4')),
}
def noise(h, w, cy, cx, r):
    g = r.random((cy + 3, cx + 3)).astype(np.float32); return cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)
def fbm(h, w, cy, cx, r, n=5):
    o, a, t = 0, 1, 0
    for _ in range(n): o = o + a * noise(h, w, cy, cx, r); t += a; a *= .52; cy *= 2; cx *= 2
    return o / t
def fill(im, pts, col): cv2.fillPoly(im, [np.round(np.array(pts, float) * 16).astype(np.int32)], [float(c) for c in col], cv2.LINE_AA, 4)
def castle(im, lit, sh, x, y, k, win, glow):
    def tower(cx, w, top, roof, base=0):
        l, r_ = x + (cx - w / 2) * k, x + (cx + w / 2) * k
        fill(im, [(l, y - base * k), (l, y - top * k), (r_, y - top * k), (r_, y - base * k)], sh)
        fill(im, [(l, y - base * k), (l, y - top * k), (l + (r_ - l) * .36, y - top * k), (l + (r_ - l) * .36, y - base * k)], lit)
        o = w * .16; a, b = l - o * k, r_ + o * k; ap = ((l + r_) / 2, y - (top + roof) * k)
        fill(im, [(a, y - top * k), ((a * 2 + ap[0]) / 3 + 2, y - (top + roof * .30) * k), ap, ((b * 2 + ap[0]) / 3 - 2, y - (top + roof * .30) * k), (b, y - top * k)], sh * .93)
        fill(im, [(a, y - top * k), ((a * 2 + ap[0]) / 3 + 2, y - (top + roof * .30) * k), ap, ((l + r_) / 2 - w * .12 * k, y - top * k)], lit * .95)
        for j in range(2):
            wx, wy = x + cx * k + w * .1 * k, y - (top - 16 - j * 34) * k
            if win > .3 and top - base > 40 + j * 34: cv2.rectangle(im, (int(wx - 2.4 * k), int(wy)), (int(wx + 2.4 * k), int(wy + 9 * k)), glow, -1)
    def wall(a, b, top):
        fill(im, [(x + a * k, y), (x + a * k, y - top * k), (x + b * k, y - top * k), (x + b * k, y)], sh)
        for q in np.arange(a, b - 3, 14): fill(im, [(x + q * k, y - top * k + 1), (x + q * k, y - (top + 7) * k), (x + (q + 7) * k, y - (top + 7) * k), (x + (q + 7) * k, y - top * k + 1)], sh)
    wall(-190, 190, 52); wall(-110, 110, 96)
    for t in [(-176, 30, 84, 58), (176, 30, 78, 54), (-122, 34, 128, 78), (122, 34, 120, 72), (-66, 26, 146, 84), (62, 28, 156, 88), (0, 46, 196, 124), (-28, 16, 176, 60), (32, 15, 184, 58)]: tower(*t)
def trees(im, col, line, r, size, lit=.10):
    # a wood: rows of round tree tops, the lit side a little lighter, each row nearer and a little darker
    for row in range(3):
        c = col * (1 + .07 * (1 - row)); x = -60
        while x < W + 60:
            q = size * r.uniform(.7, 1.35); y = line(x) + row * size * .62
            fill(im, [(x - q, y), (x - q, H), (x + q, H), (x + q, y)], c)
            for k in range(6): a = r.uniform(np.pi, 2 * np.pi); cv2.circle(im, (int(x + np.cos(a) * q * .62), int(y + np.sin(a) * q * .5)), int(q * .5), [float(v) for v in c], -1, cv2.LINE_AA)
            for k in range(3): cv2.circle(im, (int(x - q * r.uniform(.1, .5)), int(y - q * r.uniform(.35, .75))), int(q * r.uniform(.10, .2)), [float(v) for v in np.minimum(255, c * (1 + lit) + 6)], -1, cv2.LINE_AA)
            x += q * r.uniform(1.0, 1.5)
def house(im, col, x, y, k, r, win, glow, side, cols=None):
    w, h, rf = 200 * k, 150 * k, 120 * k; wall = np.minimum(255, col * 1.22 + 10); wood = col * .74; roof = col * .92; wall, roof, wood = cols or (wall, roof, wood); S = lambda c: [float(v) for v in c]
    if side:   # the long side with its roof sloping towards us
        w *= 1.5; fill(im, [(x, y), (x, y - h), (x + w, y - h), (x + w, y)], wall); fill(im, [(x - 14 * k, y - h + 10 * k), (x + 26 * k, y - h - rf * .8), (x + w - 26 * k, y - h - rf * .8), (x + w + 14 * k, y - h + 10 * k)], roof)
        for j in range(1, 4): cv2.line(im, (int(x - 14 * k + 40 * k * j / 4), int(y - h + 10 * k - (rf * .8 + 10 * k) * j / 4)), (int(x + w + 14 * k - 40 * k * j / 4), int(y - h + 10 * k - (rf * .8 + 10 * k) * j / 4)), S(roof * .92), max(1, int(3 * k)), cv2.LINE_AA)
        fill(im, [(x + w * .7, y - h - rf * .5), (x + w * .7, y - h - rf * 1.15), (x + w * .7 + 34 * k, y - h - rf * 1.15), (x + w * .7 + 34 * k, y - h - rf * .5)], wood); at = [.2, .5, .8]
    else:      # the gable end, with its timbers
        fill(im, [(x, y), (x, y - h), (x + w / 2, y - h - rf), (x + w, y - h), (x + w, y)], wall)
        for p, q in (((0, h), (w, h)), ((0, 0), (0, h)), ((w, 0), (w, h)), ((w * .5, h), (w * .5, h + rf * .8)), ((w * .22, h), (w * .5, h + rf * .55)), ((w * .78, h), (w * .5, h + rf * .55))): cv2.line(im, (int(x + p[0]), int(y - p[1])), (int(x + q[0]), int(y - q[1])), S(wood), max(2, int(8 * k)), cv2.LINE_AA)
        t = 26 * k; o = 22 * k; fill(im, [(x - o, y - h + o), (x + w / 2, y - h - rf - t), (x + w + o, y - h + o), (x + w + o - t * .6, y - h + o + t * .5), (x + w / 2, y - h - rf + t * .5), (x - o + t * .6, y - h + o + t * .5)], roof); at = [.3, .7]
    for q in at:
        cx, cy = x + w * q, y - h * .62; g = np.array(glow) if win and r.random() < .4 + win * .6 else col * .62
        fill(im, [(cx - 21 * k, cy + 34 * k), (cx - 21 * k, cy - 34 * k), (cx + 21 * k, cy - 34 * k), (cx + 21 * k, cy + 34 * k)], wood); fill(im, [(cx - 15 * k, cy + 28 * k), (cx - 15 * k, cy - 28 * k), (cx + 15 * k, cy - 28 * k), (cx + 15 * k, cy + 28 * k)], g)
        cv2.line(im, (int(cx), int(cy - 28 * k)), (int(cx), int(cy + 28 * k)), S(wood), max(1, int(4 * k)), cv2.LINE_AA); cv2.line(im, (int(cx - 15 * k), int(cy)), (int(cx + 15 * k), int(cy)), S(wood), max(1, int(4 * k)), cv2.LINE_AA)
def make(name, shift=0):
    q = HOURS[name]; r = np.random.default_rng(11 + shift); hz = int(H * .80)
    sky = [HX(c) for c in q['sky'].split()]; n = 11
    wob = fbm(H, W, 5, 3, r, 4); v = np.linspace(0, 1, H, dtype=np.float32)[:, None] * (H / hz) + (wob - wob.mean()) * .30
    stops = np.linspace(0, 1, len(sky)); im = np.zeros((H, W, 3), np.float32)
    cols = np.array([[np.interp(t, stops, [s[c] for s in sky]) for c in range(3)] for t in np.linspace(0, 1, n)], np.float32)
    im = cols[np.clip((v * (n - 1) + .5).astype(int), 0, n - 1)]
    im = np.ascontiguousarray(im.astype(np.float32))
    if q['sky'].startswith(('17', '28')):
        for _ in range(170 if name == 'night' else 80):
            a, b = r.integers(0, W), int(r.random() ** 1.4 * hz * .72); s = r.choice([2, 2, 3, 4]); cv2.circle(im, (int(a), b), int(s), (255, 246, 214), -1, cv2.LINE_AA)
    if q['sun']:
        sx, sy, sr, sc = q['sun']; sx, sy, c = int(sx * W), int(sy * H), HX(sc)
        for i, a in ((2.6, .16), (1.85, .22), (1.35, .30)):
            m = np.zeros((H, W), np.float32); cv2.circle(m, (sx, sy), int(sr * i), 1, -1, cv2.LINE_AA); im = im * (1 - m[..., None] * a) + c * (m[..., None] * a)
        im = np.ascontiguousarray(im); cv2.circle(im, (sx, sy), sr, [float(z) for z in c], -1, cv2.LINE_AA)
    cl, cd = [HX(c) for c in q['cloud'].split()]
    f = fbm(H, W, 16, 5, r, 5); f = (f - f.mean()) / f.std(); yy = np.linspace(0, 1, H)[:, None]; lift = np.exp(-((yy - .34) / .24) ** 2) * .55 + np.exp(-((yy - .60) / .10) ** 2) * .4
    for th, c in ((1.55, cd), (2.0, cl)):
        m = (np.clip((f + lift - th) * 26, 0, 1))[..., None] * .9; im = im * (1 - m) + c * m
    im = np.ascontiguousarray(im.astype(np.float32)); (cL, cS), (hN, hF) = [[HX(c) for c in q[k].split()] for k in ('castle', 'hill')]
    glow = (255., 222., 140.)
    r2 = np.random.default_rng(5); mound = lambda x: hz + 40 - 150 * np.exp(-((x / W - .5) / .17) ** 2) - 30 * np.sin(x / W * 9)
    trees(im, hF * .98, lambda x: mound(x) - 10, r2, 46); castle(im, cL, cS, W * .5, hz - 62, 2.5, q['win'], glow); trees(im, hF * .94, lambda x: mound(x) + 60, r2, 52)
    tn = HX(q['town'])
    for u, y, k, sd in ((.03, 250, .95, 0), (.085, 262, .9, 1), (.17, 250, .85, 0), (.27, 280, .85, 1), (.36, 292, .8, 0), (.62, 292, .8, 0), (.675, 284, .85, 1), (.79, 250, .9, 0), (.86, 262, .85, 1), (.945, 250, 1.0, 0)): house(im, tn, u * W, hz + y, k, r2, q['win'], glow, sd, [HX(c) for c in q['house'].split()] if 'house' in q else None)
    trees(im, hN * .92, lambda x: hz + 292 - 26 * np.sin(x / W * 7 + 1), r2, 62)
    g = np.random.default_rng(3).normal(0, 1.1, (H, W, 1)).astype(np.float32); im = im + g   # the faintest paper grain, so the flat paint does not band
    return np.clip(im, 0, 255).astype(np.uint8)[..., ::-1]
if __name__ == '__main__':
    out = sys.argv[1]
    for h in sys.argv[2:] or HOURS: cv2.imwrite(f'{out}/sky_{h}.jpg', make(h), [cv2.IMWRITE_JPEG_QUALITY, 92])
