# The pets are pixel drawings. For posters they are shown big, so their blocky steps are smoothed into clean curves, same shapes and same colours.
#   python smooth_pets.py OUT_DIR
import sys, os, cv2, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); out = sys.argv[1]; os.makedirs(out, exist_ok=True); K, UP = 26, 4
for n in ('my_aki', 'my_brownie', 'my_cherry', 'my_ebonyandivory', 'my_george', 'my_koazysleeping', 'my_martin', 'my_milk', 'my_oreo', 'my_storm', 'my_tiger'):
    a = cv2.imread(f'{ROOT}/assets/pets2/{n}.webp', -1); h, w = a.shape[:2]; op = a[..., 3] > 127; lab = cv2.cvtColor(a[..., :3], cv2.COLOR_BGR2LAB).astype(np.float32); px = lab[op]; cv2.setRNGSeed(3)
    _, l, c = cv2.kmeans(px, K, None, (3, 40, .3), 2, cv2.KMEANS_PP_CENTERS); m = np.full((h, w), K, np.int32); m[op] = l[:, 0]; W, H = w * UP, h * UP; best = np.full((H, W), -1, np.float32); idx = np.zeros((H, W), np.int32)
    for k in range(K + 1):
        q = cv2.GaussianBlur(cv2.copyMakeBorder((m == k).astype(np.float32), 8, 8, 8, 8, cv2.BORDER_CONSTANT, value=float(k == K)), (0, 0), 1.35)[8:-8, 8:-8]; q = cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC) * (1.22 if k < K and c[k][0] < 60 else 1.15 if k < K and c[k][0] > 225 else 1); s = q > best; best[s] = q[s]; idx[s] = k
    rgb = cv2.cvtColor(np.clip(c, 0, 255).astype(np.uint8)[None], cv2.COLOR_LAB2BGR)[0]; img = np.vstack([rgb, [[0, 0, 0]]]).astype(np.uint8)[idx]; al = (idx < K).astype(np.uint8) * 255
    solid = cv2.morphologyEx(np.pad(al, 24), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); ring = (solid > 0) & (cv2.erode(solid, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))) == 0); al = solid[24:-24, 24:-24]; img[ring[24:-24, 24:-24]] = (18, 14, 16)      # one unbroken outline
    fill = cv2.dilate(img * (al[..., None] > 0), np.ones((7, 7), np.uint8)); img = np.where(al[..., None] > 0, img, fill); r = np.dstack([cv2.GaussianBlur(img, (0, 0), 1.6), cv2.GaussianBlur(al, (0, 0), 1.2)]); r = cv2.resize(r, (W // 2 * 1, H // 2 * 1), interpolation=cv2.INTER_AREA); cv2.imwrite(f'{out}/{n}.png', r)
