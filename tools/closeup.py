"""Close-up check: picks at full thumbnail size, 6 per sheet, to spot small things the storyboard hides
(tiny people, shadows, signs). Local thumbnails only.

  uv run -q --with pillow python tools/closeup.py <slug> 2,3,6,...
Writes .cache/runs/<slug>/closeup/c1.jpg, c2.jpg, …
"""
import json, os, sys
from PIL import Image, ImageDraw

slug, nums = sys.argv[1], [int(x) for x in sys.argv[2].split(",") if x.strip()]
cands = {c["n"]: c for c in json.load(open(f".cache/runs/{slug}/candidates.json"))}
out = f".cache/runs/{slug}/closeup"
os.makedirs(out, exist_ok=True)
for f in os.listdir(out):
    os.remove(os.path.join(out, f))
TW, TH = 520, 700
for p in range(0, len(nums), 6):
    sheet = Image.new("RGB", (3 * TW, 2 * TH), "black")
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(nums[p:p + 6]):
        x, y = (i % 3) * TW, (i // 3) * TH
        im = Image.open(cands[n]["preview"]); im.thumbnail((TW - 4, TH - 4))
        sheet.paste(im, (x, y))
        tag = f"{p + i + 1:02d} · #{n}"
        d.rectangle((x, y, x + 8 + 7 * len(tag), y + 18), fill="black")
        d.text((x + 4, y + 3), tag, fill="yellow")
    sheet.save(f"{out}/c{p // 6 + 1}.jpg", quality=85)
print(f"{(len(nums) + 5) // 6} close-up sheets → {out}")
