"""Numbered contact sheets (5x4) from a candidates.json, so Claude can pick by number.

  uv run -q --with pillow python tools/sheet.py .cache/runs/<slug>/candidates.json
Writes .cache/runs/<slug>/sheets/sheet-NN.jpg
"""
import json, os, sys
from PIL import Image, ImageDraw

cands = json.load(open(sys.argv[1]))
out = os.path.join(os.path.dirname(sys.argv[1]), "sheets")
os.makedirs(out, exist_ok=True)
T, COLS, ROWS = 220, 5, 4
per = COLS * ROWS
for s in range(0, len(cands), per):
    page = cands[s:s + per]
    sheet = Image.new("RGB", (COLS * T, ROWS * T), "white")
    d = ImageDraw.Draw(sheet)
    for i, c in enumerate(page):
        x, y = (i % COLS) * T, (i // COLS) * T
        try:
            im = Image.open(c["preview"]); im.thumbnail((T - 6, T - 6))
            sheet.paste(im, (x + (T - im.width) // 2, y + (T - im.height) // 2))
        except Exception:
            pass
        tag = f"{c['n']} {c['date'][:10]}"
        d.rectangle((x + 2, y + 2, x + 8 + 7 * len(tag), y + 16), fill="black")
        d.text((x + 5, y + 3), tag, fill="yellow")
    sheet.save(os.path.join(out, f"sheet-{s // per + 1:02d}.jpg"), quality=78)
print(f"{(len(cands) + per - 1) // per} sheets → {out}")
