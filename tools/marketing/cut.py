# Puts the films together: python cut.py CLIPS LAYERS SKY OUT.mp4 trailer | long | reel NAME
import sys, json, os, subprocess, numpy as np, cv2
here = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(here)); clips, layers, skyd, out, what = sys.argv[1:6]; ST = json.load(open(here + '/story.json')); names = json.load(open(layers + '/names.json')); FPS = 30; SONG = ROOT + '/assets/Sunlight_on_the_Sprouts.mp3'
F = ST[what] if what in ('trailer', 'long') else ST['reels'][sys.argv[6]]; tall = what == 'reel'; W, H = (1080, 1920) if tall else (1920, 1080); name = sys.argv[6] if tall else ''
rd = lambda p, m=cv2.IMREAD_UNCHANGED: cv2.imread(p, m)
def pre(p): a = rd(p).astype(np.float32); al = a[..., 3:] / 255; return a[..., :3] * al, al
sm = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
def pop(t): t = np.clip(t, 0, 1); return 1 + 2.2 * (t - 1) ** 3 + 1.2 * (t - 1) ** 2
def stick(im, L, cx, cy, s, a):
    c, al = L; h, w = al.shape[:2]; h, w = al.shape[0], al.shape[1]; nw, nh = max(2, int(w * s)), max(2, int(h * s)); x, y = int(cx - nw / 2), int(cy - nh / 2); M = np.float32([[s, 0, cx - w * s / 2], [0, s, cy - h * s / 2]])
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + nw + 2), min(H, y + nh + 2)
    if x1 <= x0 or y1 <= y0: return im
    M[0, 2] -= x0; M[1, 2] -= y0; z = (x1 - x0, y1 - y0); q = cv2.INTER_AREA if s < .7 else cv2.INTER_LINEAR; C = cv2.warpAffine(c, M, z, flags=q); A = cv2.warpAffine(al, M, z, flags=q)[..., None] * a; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - A) + C * a; return im
class Clip:
    def __init__(s, n, start, speed): s.v = cv2.VideoCapture(f'{clips}/{n}.mp4'); s.i = -1; s.f = None; s.a = start; s.k = speed; s.n = int(s.v.get(7))
    def at(s, t):
        w = min(s.n - 1, int(round((s.a + t * s.k) * FPS)))
        while s.i < w: ok, g = s.v.read(); s.i += 1; s.f = g if ok else s.f
        return s.f
rng = np.random.default_rng(4); BITS = [(rng.random(), rng.random(), rng.uniform(.5, 1), rng.uniform(0, 6.3), rng.uniform(.6, 1.3)) for _ in range(34)]
def petals(im, t, a=1.0, night=False):
    for i, (x, y, z, p, v) in enumerate(BITS):
        if night:   # fireflies
            X = (x + .02 * np.sin(t * .7 * v + p)) * W; Y = H * (.35 + .5 * y) + 14 * np.sin(t * v + p * 2); g = (.5 + .5 * np.sin(t * 1.9 * v + p)) * a; r = int(9 + 9 * z); X, Y = int(X), int(Y)
            if r < X < W - r and r < Y < H - r:
                yy, xx = np.mgrid[-r:r + 1, -r:r + 1]; m = np.clip(1 - np.hypot(xx, yy) / r, 0, 1) ** 2 * g; m[np.hypot(xx, yy) < r * .22] = g; b = im[Y - r:Y + r + 1, X - r:X + r + 1]; b[:] = b * (1 - m[..., None]) + np.array([130, 225, 255], np.float32) * m[..., None]
        else:
            Y = ((y + t * .055 * v) % 1.1 - .05) * H; X = ((x + t * .022 * v + .02 * np.sin(t * v + p)) % 1.06 - .03) * W; s = 13 * z * (W / 1080 if tall else 1.15); an = np.degrees(p + t * v); sq = .35 + .5 * abs(np.sin(t * v * 1.4 + p)); c = [(196, 170, 246), (206, 190, 250), (230, 236, 255)][i % 3]
            cv2.ellipse(im, ((X, Y), (s * 2, s * 2 * sq * .8), an), [float(q) for q in c], -1, cv2.LINE_AA); cv2.ellipse(im, ((X, Y), (s * 2, s * 2 * sq * .8), an), (96., 70., 140.), 1, cv2.LINE_AA)
    return im
SC, t0 = [], 0
for c in F['scenes']: c = dict(c); c['t0'] = t0; t0 = c['to']; SC.append(c)
for c in SC:
    if 'clip' in c: c['v'] = Clip(c['clip'], c.get('from', 0), c.get('speed', 1))
    if 'sky' in c: c['im'] = rd(f"{skyd}/sky_{c['sky']}.jpg", 1)
    if 'end' in c: c['im'] = rd(f"{layers}/end_{c['end']}.png", 1); c['sign'] = pre(f'{layers}/sign.png')
    if c.get('title'): c['T'] = pre(f"{layers}/t_{names['|'.join(['tall' if tall else 'wide', c['title'], c.get('sub', '')])]}.png")
if tall:
    back = rd(f'{layers}/r_{name}_back.png', 1).astype(np.float32); front = pre(f'{layers}/r_{name}_front.png'); dw = int(W * .90); dx = (W - dw) // 2; dy = int(round(H * .232)); dh = int(round(dw * .86)); r = int(dw * .036)
    k = np.zeros((dh * 2, dw * 2), np.uint8); q = r * 2; cv2.rectangle(k, (q, 0), (dw * 2 - q, dh * 2), 255, -1); cv2.rectangle(k, (0, q), (dw * 2, dh * 2 - q), 255, -1); [cv2.circle(k, p, q, 255, -1) for p in ((q, q), (dw * 2 - q, q), (q, dh * 2 - q), (dw * 2 - q, dh * 2 - q))]; hole = cv2.resize(k, (dw, dh), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
g = np.linspace(0, 1, 360, dtype=np.float32) ** 1.6 * .42
def body(c, T):       # the moving picture of one scene, at film time T
    t = max(0, T - c['t0']); d = c['to'] - c['t0']
    if 'sky' in c:
        u = sm(t / (d + .3)); h, w = c['im'].shape[:2]; cw = w * (.62 - .06 * u); ch = cw * H / W; x = (w - cw) / 2; y = (h - ch) * u; M = np.float32([[W / cw, 0, -x * W / cw], [0, H / ch, -y * H / ch]]); return petals(cv2.warpAffine(c['im'], M, (W, H), flags=cv2.INTER_AREA).astype(np.float32), T)
    if 'end' in c: s = 1.05 - .05 * sm(t / d); M = np.float32([[s, 0, W / 2 * (1 - s)], [0, s, H / 2 * (1 - s)]]); return petals(cv2.warpAffine(c['im'], M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32), T, 1, True)
    f = c['v'].at(t)
    # the camera: look = [x, y, zoom] or [x, y, zoom, x, y, zoom], in the clip's own pixels
    q = c.get('look', [960, 540, 1]); q = q if len(q) == 6 else [*q, q[0], q[1], q[2] * 1.06]; u = float(sm(t / d)); x, y, z = [q[i] + (q[i + 3] - q[i]) * u for i in range(3)]
    ow, oh = (dw, dh) if tall else (W, H); ch = 1080 / z; cw = ch * ow / oh; x = min(max(x, cw / 2), 1920 - cw / 2); y = min(max(y, ch / 2), 1080 - ch / 2); s = oh / ch; M = np.float32([[s, 0, ow / 2 - x * s], [0, s, oh / 2 - y * s]])
    im = cv2.warpAffine(f, M, (ow, oh), flags=cv2.INTER_LINEAR if s > .8 else cv2.INTER_AREA).astype(np.float32)
    if tall: return im
    if c.get('title') and 'ty' not in c: e = sm(t / .4) * (1 - sm((t - c['title_end']) / .4)); im[-360:] *= 1 - (g * e)[:, None, None]
    return im
for c in SC: at = c.get('at', -1 if tall and c is SC[0] else .25); c['at'] = at; c['title_end'] = min(c['to'] - c['t0'] - .15, max(at, 0) + c.get('hold', 9))
X = .27; N = int(round(SC[-1]['to'] * FPS)); song = F.get('song', 0); dur = N / FPS
loop = ['-stream_loop', '4'] if dur + song > 54 else []; fin = f'afade=t=in:d=0.15,afade=t=out:st={dur - 2.0}:d=2.0' if (tall or what == 'long') else 'anull'
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *loop, '-ss', str(song), '-i', SONG, '-t', str(dur), '-map', '0:v', '-map', '1:a', '-af', fin + ',loudnorm=I=-14:TP=-1.2:LRA=9', '-ar', '48000', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '256k', out], stdin=subprocess.PIPE)
j = 0
for n in range(N):
    T = n / FPS
    while j < len(SC) - 1 and T >= SC[j]['to']: j += 1
    c = SC[j]; t = T - c['t0']; prev = SC[j - 1] if j and t < X else None; a = sm(t / X) if prev else 1.; end = 'end' in c; im = body(c, T)
    if tall and not end:
        if prev: im = body(prev, T) * (1 - a) + im * a
        im2 = back.copy(); z = im2[dy:dy + dh, dx:dx + dw]; z[:] = z * (1 - hole) + im * hole; petals(im2[:dy - 40], T, 1) if name[0] in '123' else None; im2 = im2 * (1 - front[1]) + front[0]; im = im2
    elif prev:
        p = body(prev, T)
        if tall: q = back.copy(); z = q[dy:dy + dh, dx:dx + dw]; z[:] = z * (1 - hole) + p * hole; p = q * (1 - front[1]) + front[0]
        im = p * (1 - a) + im * a
    im = np.ascontiguousarray(im)
    if end: u = pop((t - .25) / .55); im = stick(im, c['sign'], W / 2, H * (.36 if not tall else .33), max(.01, u) * (.88 if not tall else .86), float(sm((t - .2) / .25)))
    if 'T' in c:
        u, v = (t - c['at'] - (.7 if end else 0)) / .42, (t - c['title_end']) / .25; al = float(sm(u * 1.6) * (1 if end else 1 - sm(v)))
        if al > .004: im = stick(im, c['T'], W * c.get('tx', .5), H * c['ty'] if 'ty' in c else (H * (.45 if 'sky' in c else .70 if end else .885)) if not tall else H * (.60 if end else .138), .72 + .28 * pop(u), al)
    if n < 8 and what != 'reel': im *= (n + 1) / 9
    if not tall and N - n <= 20: im *= max(0, (N - n - 1) / 20)
    ff.stdin.write(np.clip(im, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print(os.path.basename(out), N, 'frames', round(dur, 2), 's')
