"""Facts for a memory's staged picks: tilt + people, via Apple Vision (on-device) with a line-finding fallback.

  uv run -q --with opencv-python-headless --with numpy --with pillow python tools/facts.py <slug>

Reads remotion/public/<slug>/preview/NN.jpg (local thumbnail copies; nothing leaves the Mac).
Writes .cache/runs/<slug>/facts.json and two review sheets:
  tilt-check.jpg    before | after for every suggested straightening (review; reject what looks worse)
  people-check.jpg  every pick, with Vision's people (red) and face (yellow) boxes
Tilt: Vision's horizon first (CSS rotate = −horizon); if none, tools/tilt.py line-finding (buildings).
People: Vision finds clear people and faces, NOT tiny figures (a few px in a 1024px thumbnail): still run
tools/closeup.py and look when the prompt says "no people".
"""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw

slug = sys.argv[1]
run = f".cache/runs/{slug}"
pub = f"remotion/public/{slug}/preview"
binary = ".cache/bin/vision_facts"
if not os.path.exists(binary) or os.path.getmtime(binary) < os.path.getmtime("tools/vision_facts.swift"):
    os.makedirs(".cache/bin", exist_ok=True)
    subprocess.run(["swiftc", "-O", "tools/vision_facts.swift", "-o", binary], check=True)

files = sorted(f for f in os.listdir(pub) if f.endswith(".jpg"))
vision = {}
res = subprocess.run([binary] + [os.path.join(pub, f) for f in files], capture_output=True, text=True, check=True)
for line in res.stdout.splitlines():
    d = json.loads(line)
    vision[os.path.basename(d["path"])[:2]] = d

subprocess.run([sys.executable, "tools/tilt.py", slug], capture_output=True, check=True)  # line-finding → tilt.json
lines = json.load(open(f"{run}/tilt.json"))

facts = {}
for f in files:
    nn = f[:2]
    v, l = vision.get(nn, {}), lines.get(nn, {})
    h = v.get("horizon_deg")
    if h is not None and 0.4 <= abs(h) <= 8:
        tilt = {"rotate": round(-h, 1), "source": "vision horizon"}
    elif l.get("rotate"):
        tilt = {"rotate": l["rotate"], "source": "lines (buildings)"}
    else:
        tilt = {"rotate": 0.0, "source": "none"}
    facts[nn] = {"tilt": tilt, "vision_horizon": h, "lines_measured": l.get("measured"),
                 "people": v.get("people", []), "faces": v.get("faces", [])}
json.dump(facts, open(f"{run}/facts.json", "w"), indent=1)

# tilt review: before | after, with level guide lines
sel = [nn for nn in facts if facts[nn]["tilt"]["rotate"]]
W, H = 360, 480
if sel:
    sheet = Image.new("RGB", (2 * W + 30, len(sel) * (H + 34)), "white"); d = ImageDraw.Draw(sheet)
    for r, nn in enumerate(sel):
        im = Image.open(f"{pub}/{nn}.jpg"); im.thumbnail((W, H)); w, h = im.size
        rot = facts[nn]["tilt"]["rotate"]; t = math.radians(abs(rot))
        s = max((w * math.cos(t) + h * math.sin(t)) / w, (w * math.sin(t) + h * math.cos(t)) / h)
        big = im.resize((int(w * s), int(h * s))).rotate(-rot, resample=Image.BICUBIC)  # PIL: positive = counter-clockwise
        bw, bh = big.size; fixed = big.crop(((bw - w) // 2, (bh - h) // 2, (bw - w) // 2 + w, (bh - h) // 2 + h))
        y = r * (H + 34) + 26
        for x0, img in ((0, im), (W + 30, fixed)):
            sheet.paste(img, (x0, y))
            for gy in range(0, h, h // 6):
                d.line((x0, y + gy, x0 + w, y + gy), fill=(220, 0, 0))
        d.text((4, y - 18), f"{nn} before", fill="black")
        d.text((W + 34, y - 18), f"{nn} after {rot:+.1f}° ({facts[nn]['tilt']['source']})", fill="black")
    sheet.save(f"{run}/tilt-check.jpg", quality=85)

# people review: every pick with Vision's boxes
TW, TH, COLS = 300, 400, 6
rows = (len(files) + COLS - 1) // COLS
sheet = Image.new("RGB", (COLS * TW, rows * TH), "black"); d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    nn = f[:2]; x0, y0 = (i % COLS) * TW, (i // COLS) * TH
    im = Image.open(f"{pub}/{f}"); im.thumbnail((TW - 6, TH - 26)); sheet.paste(im, (x0 + 3, y0 + 22))
    w, h = im.size
    for kind, colour in (("people", (255, 40, 40)), ("faces", (255, 220, 0))):
        for b in facts[nn][kind]:
            bx, by, bw2, bh2 = b["box"]
            d.rectangle((x0 + 3 + bx * w, y0 + 22 + by * h, x0 + 3 + (bx + bw2) * w, y0 + 22 + (by + bh2) * h), outline=colour, width=2)
    n_p, n_f = len(facts[nn]["people"]), len(facts[nn]["faces"])
    d.text((x0 + 4, y0 + 4), f"{nn}  people {n_p}  faces {n_f}", fill=(255, 80, 80) if (n_p or n_f) else (200, 200, 200))
sheet.save(f"{run}/people-check.jpg", quality=85)

flag = [nn for nn in facts if facts[nn]["people"] or facts[nn]["faces"]]
print(f"facts → {run}/facts.json · tilt suggestions: {', '.join(f'{nn} {facts[nn]['tilt']['rotate']:+.1f}° ({facts[nn]['tilt']['source']})' for nn in sel) or 'none'}")
print(f"people/faces found by Vision in: {', '.join(flag) or 'none'} (tiny figures need the close-up check)")
print(f"review → {run}/tilt-check.jpg · {run}/people-check.jpg")
