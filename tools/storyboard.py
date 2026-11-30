"""Storyboard: the chosen picks in story order on one image, for review before any render.

  uv run -q --with pillow python tools/storyboard.py <slug> 2,116,22,...   # from candidate numbers
  uv run -q --with pillow python tools/storyboard.py <slug>                # from the last staged picks
Writes .cache/runs/<slug>/storyboard.jpg. Uses local previews only.
"""
import json, os, sys
from PIL import Image, ImageDraw

slug = sys.argv[1]
run = f".cache/runs/{slug}"
cands = {c["n"]: c for c in json.load(open(f"{run}/candidates.json"))}
if len(sys.argv) > 2:
    nums = [int(x) for x in sys.argv[2].split(",") if x.strip()]
else:
    nums = [s["cand"] for s in json.load(open(f"{run}/staged.json"))]

COLS, TW, TH, HEAD = 6, 240, 320, 44
rows = (len(nums) + COLS - 1) // COLS
sheet = Image.new("RGB", (COLS * TW, HEAD + rows * TH), (24, 22, 20))
d = ImageDraw.Draw(sheet)
d.text((12, 14), f"{slug} · storyboard · {len(nums)} shots in order · reply with changes or 'go'", fill="white")
for i, n in enumerate(nums):
    c = cands[n]
    x, y = (i % COLS) * TW, HEAD + (i // COLS) * TH
    try:
        im = Image.open(c["preview"]); im.thumbnail((TW - 10, TH - 34))
        sheet.paste(im, (x + (TW - im.width) // 2, y + 4 + (TH - 34 - im.height) // 2))
    except Exception:
        pass
    d.text((x + 8, y + TH - 24), f"{i + 1:02d}  ·  #{n}  ·  {c['date'][:10]}", fill=(230, 220, 200))
out = f"{run}/storyboard.jpg"
sheet.save(out, quality=82)
print(f"storyboard → {out}")
