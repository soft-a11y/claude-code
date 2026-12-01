"""Relight the ORIGINAL photo using the light/colour of the AI version.
Only a smooth, edge-aware gain map is taken from the AI image; every detail
(faces, text, objects) stays the original pixels."""
import sys, cv2, numpy as np
orig_path, ai_path, out_path, prev_path = sys.argv[1:5]
O8 = cv2.imread(orig_path); h, w = O8.shape[:2]
A8 = cv2.resize(cv2.imread(ai_path), (w, h), interpolation=cv2.INTER_AREA)

# Feature-based alignment of the AI image onto the original.
g = lambda im: cv2.createCLAHE(3.0, (8, 8)).apply(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY))
sift = cv2.SIFT_create(4000)
k1, d1 = sift.detectAndCompute(g(O8), None); k2, d2 = sift.detectAndCompute(g(A8), None)
good = [a for a, b in cv2.BFMatcher().knnMatch(d2, d1, k=2) if a.distance < 0.75 * b.distance]
H, inl = cv2.findHomography(np.float32([k2[m.queryIdx].pt for m in good]),
                            np.float32([k1[m.trainIdx].pt for m in good]), cv2.RANSAC, 4.0)
A8 = cv2.warpPerspective(A8, H, (w, h), borderMode=cv2.BORDER_REPLICATE)

O = O8.astype(np.float32) / 255; A = A8.astype(np.float32) / 255
s = max(w, h)
# Log gain at a medium scale (ignores fine AI detail such as redrawn faces).
pre = s / 250
lg = np.log(cv2.GaussianBlur(A, (0, 0), pre) + 0.02) - np.log(cv2.GaussianBlur(O, (0, 0), pre) + 0.02)

# Edge-aware smoothing guided by the original (box-filter guided filter).
def guided(I, p, r, e):
    f = lambda x: cv2.boxFilter(x, -1, (r, r))
    mI, mp = f(I), f(p)
    a = (f(I * p) - mI * mp) / (f(I * I) - mI * mI + e)
    b = mp - a * mI
    return f(a) * I + f(b)
I = cv2.cvtColor(O, cv2.COLOR_BGR2GRAY)
r = int(s / 60) | 1
lg = np.dstack([guided(I, lg[..., c], r, 4e-3) for c in range(3)])
lg = cv2.GaussianBlur(lg, (0, 0), s / 600)
out = O * np.exp(np.clip(lg, -1.3, 1.1))

# Soft highlight roll-off, then light grain.
k = 0.88
out = np.where(out > k, k + (1 - k) * np.tanh((out - k) / (1 - k)), out)
grain = cv2.GaussianBlur(np.random.default_rng(0).normal(0, 0.016, (h, w)).astype(np.float32), (0, 0), 0.7)
out = np.clip(out + grain[..., None], 0, 1)
res = (out * 255 + 0.5).astype(np.uint8)
cv2.imwrite(out_path, res, [cv2.IMWRITE_JPEG_QUALITY, 93])
cv2.imwrite(prev_path, cv2.resize(res, (w * 640 // s, h * 640 // s), interpolation=cv2.INTER_AREA))
print(out_path, (w, h), len(good), int(inl.sum()))
