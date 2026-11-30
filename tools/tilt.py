"""Estimate how far each staged photo is tilted (camera roll), from straight lines in the thumbnail.

  uv run -q --with opencv-python-headless --with numpy python tools/tilt.py <slug>
Reads .cache/runs/<slug>/staged.json + remotion/public/<slug>/preview/NN.jpg (local copies only).
Writes .cache/runs/<slug>/tilt.json: {NN: {"rotate": deg, "lines": n, "confidence": 0..1}}
`rotate` is the CSS rotation that levels the photo (positive = clockwise). 0 when there is no clear evidence.
Also writes .cache/runs/<slug>/tilt-check.jpg (before | after, with level guide lines) for every suggested rotation.
Perspective (railings, shooting upward) can fool it: review the check sheet and set "rotate": 0 for any that look worse.
"""
import json, math, sys
import cv2
import numpy as np

MAX_TILT = 8.0   # beyond this it's probably intentional or perspective
MIN_TILT = 0.4   # below this, leave it
slug = sys.argv[1]
staged = json.load(open(f".cache/runs/{slug}/staged.json"))
out = {}
for s in staged:
    nn = f"{s['nn']:02d}"
    img = cv2.imread(f"remotion/public/{slug}/preview/{nn}.jpg", cv2.IMREAD_GRAYSCALE)
    h, w = img.shape
    edges = cv2.Canny(cv2.GaussianBlur(img, (3, 3), 0), 60, 160)
    lines = cv2.HoughLinesP(edges, 1, np.pi / 720, threshold=60, minLineLength=int(0.18 * min(w, h)), maxLineGap=6)
    devs, weights = [], []
    for x1, y1, x2, y2 in (lines.reshape(-1, 4) if lines is not None else []):
        a = math.degrees(math.atan2(y2 - y1, x2 - x1))      # image coords: y points down
        a = (a + 90) % 180 - 90                              # (-90, 90]
        if abs(a) <= MAX_TILT:                               # near-horizontal: deviation = a
            d = a
        elif abs(abs(a) - 90) <= MAX_TILT:                   # near-vertical: deviation from 90
            d = a - 90 if a > 0 else a + 90
        else:
            continue
        devs.append(d); weights.append(math.hypot(x2 - x1, y2 - y1))
    if len(devs) < 4:
        out[nn] = {"rotate": 0.0, "lines": len(devs), "confidence": 0.0}
        continue
    order = np.argsort(devs); d = np.array(devs)[order]; wt = np.array(weights)[order]
    median = float(d[np.searchsorted(np.cumsum(wt), wt.sum() / 2)])  # length-weighted median
    spread = float(np.average(np.abs(d - median), weights=wt))
    conf = max(0.0, min(1.0, (len(devs) / 20) * (1.5 / (spread + 0.5))))
    rot = -median if MIN_TILT <= abs(median) <= MAX_TILT and conf >= 0.35 else 0.0
    out[nn] = {"rotate": round(rot, 1), "lines": len(devs), "confidence": round(conf, 2), "measured": round(-median, 1)}
json.dump(out, open(f".cache/runs/{slug}/tilt.json", "w"), indent=1)
for nn, v in out.items():
    flag = f"→ rotate {v['rotate']:+.1f}°" if v["rotate"] else ""
    print(f"{nn}  measured {v.get('measured', 0):+5.1f}°  lines {v['lines']:3d}  conf {v['confidence']:.2f}  {flag}")

# before/after sheet for review
sel = [nn for nn, v in out.items() if v["rotate"]]
if sel:
    W, H = 360, 480
    sheet = np.full((len(sel) * (H + 30), 2 * W + 30, 3), 255, np.uint8)
    for r, nn in enumerate(sel):
        im = cv2.imread(f"remotion/public/{slug}/preview/{nn}.jpg")
        im = cv2.resize(im, (W, int(W * im.shape[0] / im.shape[1])))[:H]
        h, w = im.shape[:2]
        rot = out[nn]["rotate"]; th = math.radians(abs(rot))
        sc = max((w * math.cos(th) + h * math.sin(th)) / w, (w * math.sin(th) + h * math.cos(th)) / h)
        M = cv2.getRotationMatrix2D((w / 2, h / 2), -rot, sc)  # cv2: positive = counter-clockwise
        fixed = cv2.warpAffine(im, M, (w, h))
        y = r * (H + 30) + 24
        for x0, img in ((0, im), (W + 30, fixed)):
            sheet[y:y + h, x0:x0 + w] = img
            for gy in range(0, h, h // 6):
                cv2.line(sheet, (x0, y + gy), (x0 + w, y + gy), (0, 0, 255), 1)
        cv2.putText(sheet, f"{nn} before", (4, y - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
        cv2.putText(sheet, f"{nn} after {rot:+.1f} deg", (W + 34, y - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
    cv2.imwrite(f".cache/runs/{slug}/tilt-check.jpg", sheet)
    print(f"review → .cache/runs/{slug}/tilt-check.jpg")
