"""Make one 4x3 contact sheet per segment from local previews → .cache/trips/seg-NN.jpg.

Run: uv run --with pillow python tools/contact_sheets.py .cache/trips/proposed.json .cache/trips
"""
import json, os, sys
from PIL import Image, ImageDraw

segs = json.load(open(sys.argv[1]))
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
T = 256  # tile size
for s in segs:
    sheet = Image.new("RGB", (4 * T, 3 * T + 28), "white")
    for i, path in enumerate(s["sheet"][:12]):
        try:
            im = Image.open(path)
            im.thumbnail((T, T))
            sheet.paste(im, ((i % 4) * T + (T - im.width) // 2, 28 + (i // 4) * T + (T - im.height) // 2))
        except Exception:
            pass
    ImageDraw.Draw(sheet).text((6, 8), f"#{s['id']} {s['start']} → {s['end']} · {s['country']} · {s['photos']} photos", fill="black")
    sheet.save(os.path.join(out, f"seg-{s['id']:02d}.jpg"), quality=80)
print(f"{len(segs)} sheets → {out}")
