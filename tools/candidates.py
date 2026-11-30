"""Pick candidate photos from .cache/index.jsonl for one memory. Read-only.

  python3 -I tools/candidates.py <slug> [--tz Nepal] [--from 2024-01-01] [--to 2026-12-31]
      [--any Trail,Ridge,...] [--me Glasses,People,...] [--limit 240] [--min-me 60] [--gap 120]

Writes .cache/runs/<slug>/candidates.json: [{n, uuid, date, score, me, labels, preview}], ordered by date.
"""
import argparse, json, os
from datetime import datetime

TZ = {"India": {"GMT+0530", "Asia/Kolkata"}, "Nepal": {"GMT+0545", "Asia/Kathmandu"}}

ap = argparse.ArgumentParser()
ap.add_argument("slug")
ap.add_argument("--index", default=".cache/index.jsonl")
ap.add_argument("--tz")
ap.add_argument("--from", dest="start")
ap.add_argument("--to", dest="end")
ap.add_argument("--any", default="")
ap.add_argument("--me", default="")
ap.add_argument("--none", default="", help="drop photos with any of these labels (e.g. people)")
ap.add_argument("--limit", type=int, default=240)
ap.add_argument("--min-me", type=int, default=0)
ap.add_argument("--gap", type=int, default=120, help="seconds; keep best photo per burst")
a = ap.parse_args()

want = {x.strip() for x in a.any.split(",") if x.strip()}
me = {x.strip() for x in a.me.split(",") if x.strip()}
none = {x.strip() for x in a.none.split(",") if x.strip()}
rows = []
for line in open(a.index):
    r = json.loads(line)
    if r["movie"] or r["screenshot"] or not r["preview"] or not r["date"]:
        continue
    if a.tz and r["tz"] not in TZ[a.tz]:
        continue
    d = r["date"][:10]
    if (a.start and d < a.start) or (a.end and d > a.end):
        continue
    labels = set(r["labels"] or [])
    if want and not labels & want:
        continue
    if labels & none:
        continue
    r["me"] = bool(labels & me)
    r["t"] = datetime.fromisoformat(r["date"]).timestamp()
    rows.append(r)

# bursts: keep the best-scored photo within each gap window
rows.sort(key=lambda r: r["t"])
kept, burst = [], []
for r in rows + [None]:
    if burst and (r is None or r["t"] - burst[-1]["t"] > a.gap):
        kept.append(max(burst, key=lambda x: x["score"] or 0))
        burst = []
    if r:
        burst.append(r)

by_score = sorted(kept, key=lambda r: r["score"] or 0, reverse=True)
mine = [r for r in by_score if r["me"]][: a.min_me]
rest = [r for r in by_score if r not in mine][: max(0, a.limit - len(mine))]
chosen = sorted(mine + rest, key=lambda r: r["t"])

out = [{"n": i + 1, "uuid": r["uuid"], "date": r["date"], "score": r["score"], "me": r["me"],
        "labels": r["labels"], "preview": r["preview"]} for i, r in enumerate(chosen)]
os.makedirs(f".cache/runs/{a.slug}", exist_ok=True)
json.dump(out, open(f".cache/runs/{a.slug}/candidates.json", "w"), indent=1)
print(f"{len(rows)} matches → {len(kept)} after bursts → {len(out)} candidates "
      f"({sum(r['me'] for r in out)} with you) → .cache/runs/{a.slug}/candidates.json")
