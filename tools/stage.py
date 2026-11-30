"""Copy picked previews into the Remotion project (read-only on the library; no download).

  python3 -I tools/stage.py <slug> 3,7,4,10,... [set]
Reads .cache/runs/<slug>/candidates.json, writes remotion/public/<slug>[/<set>]/preview/NN.jpg
and .cache/runs/<slug>/staged[-<set>].json (NN → uuid, date, preview size, soft flag).
Use a set (e.g. "poster") when a poster and a video of the same memory need different picks.
"""
import json, os, shutil, subprocess, sys

slug, nums = sys.argv[1], [int(x) for x in sys.argv[2].split(",") if x.strip()]
pset = sys.argv[3] if len(sys.argv) > 3 else ""
cands = {c["n"]: c for c in json.load(open(f".cache/runs/{slug}/candidates.json"))}
dest = f"remotion/public/{slug}/{pset + '/' if pset else ''}preview"
os.makedirs(dest, exist_ok=True)
for f in os.listdir(dest):  # our own folder only
    os.remove(os.path.join(dest, f))
staged = []
for i, n in enumerate(nums, 1):
    c = cands[n]
    out = os.path.join(dest, f"{i:02d}.jpg")
    shutil.copyfile(c["preview"], out)
    r = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", out], capture_output=True, text=True).stdout.split()
    w, h = int(r[-3]), int(r[-1])
    staged.append({"nn": i, "cand": n, "uuid": c["uuid"], "date": c["date"], "w": w, "h": h, "soft": max(w, h) < 1000})
json.dump(staged, open(f".cache/runs/{slug}/staged{'-' + pset if pset else ''}.json", "w"), indent=1)
soft = [s["nn"] for s in staged if s["soft"]]
print(f"staged {len(staged)} previews → {dest} · soft at 1080p: {soft or 'none'}")
