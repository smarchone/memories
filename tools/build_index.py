"""Build .cache/index.jsonl: one line per photo/video, read-only from Photos.

Fields: uuid, date (local ISO), tz, labels, score, live, movie, screenshot, missing, preview.
Run with any python: `python3 tools/build_index.py`. If osxphotos isn't importable (e.g. installed with
pipx), it re-runs itself via `osxphotos run`. Takes ~7 min on a 1GB database.
"""
import json, os, shutil, sys, time
try:
    import osxphotos
except ImportError:
    exe = shutil.which("osxphotos")
    if not exe:
        sys.exit("osxphotos not found: install it first (pipx install osxphotos, or pip install osxphotos)")
    os.execv(exe, [exe, "run", os.path.abspath(__file__), *sys.argv[1:]])

out_path = sys.argv[1] if len(sys.argv) > 1 else ".cache/index.jsonl"
os.makedirs(os.path.dirname(out_path), exist_ok=True)
t0 = time.time()
db = osxphotos.PhotosDB()
print(f"loaded db in {time.time()-t0:.0f}s", file=sys.stderr)

n = 0
with open(out_path + ".tmp", "w") as f:
    for p in db.photos(intrash=False):
        ds = [d for d in (p.path_derivatives or []) if os.path.exists(d)]
        try:
            score = round(p.score.overall, 3) if p.score and p.score.overall is not None else None
        except Exception:
            score = None
        f.write(json.dumps({
            "uuid": p.uuid,
            "date": p.date.isoformat() if p.date else None,
            "tz": p.tzname,
            "labels": p.labels,
            "score": score,
            "live": bool(p.live_photo),
            "movie": bool(p.ismovie),
            "screenshot": bool(getattr(p, "screenshot", False)),
            "missing": bool(p.ismissing),
            "preview": max(ds, key=os.path.getsize) if ds else None,
        }) + "\n")
        n += 1
os.replace(out_path + ".tmp", out_path)
print(f"wrote {n} rows to {out_path} in {time.time()-t0:.0f}s", file=sys.stderr)
