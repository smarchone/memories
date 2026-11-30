"""Propose trip/chapter boundaries from .cache/index.jsonl → .cache/trips/proposed.json.

Signals (no GPS): time-zone changes (hard, exact), gaps of >= GAP_DAYS without photos,
and shifts in distinctive scene labels (TF-IDF, 7-photo-day windows on each side).
"""
import json, math, sys
from collections import Counter, defaultdict
from datetime import date, datetime

INDEX = sys.argv[1] if len(sys.argv) > 1 else ".cache/index.jsonl"
OUT = sys.argv[2] if len(sys.argv) > 2 else ".cache/trips/proposed.json"
START = date(2023, 9, 1)
GAP_DAYS = 6          # no photos for this many days → boundary
MIN_TZ_RUN = 2        # tz runs shorter than this are merged into neighbours
WIN = 7               # photo-days on each side when comparing labels
SIM_SPLIT = 0.35      # cosine below this (local minimum) → label boundary
MIN_SEG = 10          # calendar days, for label boundaries only
TZ_NAME = {"GMT+0530": "India", "Asia/Kolkata": "India", "GMT+0545": "Nepal", "Asia/Kathmandu": "Nepal"}

rows = [json.loads(l) for l in open(INDEX)]
days = defaultdict(lambda: {"n": 0, "tz": Counter(), "labels": Counter(), "best": []})
for r in rows:
    if not r["date"] or r["screenshot"]:
        continue
    d = datetime.fromisoformat(r["date"]).date()
    if d < START:
        continue
    day = days[d]
    day["n"] += 1
    day["tz"][TZ_NAME.get(r["tz"], r["tz"] or "?")] += 1
    day["labels"].update(set(r["labels"] or []))
    if r["preview"] and not r["movie"]:
        day["best"].append((r["score"] or 0, r["preview"]))

order = sorted(days)
for d in order:
    days[d]["country"] = days[d]["tz"].most_common(1)[0][0]

# smooth short tz blips
i = 0
while i < len(order):
    j = i
    while j + 1 < len(order) and days[order[j + 1]]["country"] == days[order[i]]["country"]:
        j += 1
    if j - i + 1 < MIN_TZ_RUN and 0 < i and j + 1 < len(order):
        for k in range(i, j + 1):
            days[order[k]]["country"] = days[order[i - 1]]["country"]
    i = j + 1

# idf over photo-days
df = Counter()
for d in order:
    df.update(days[d]["labels"].keys())
N = len(order)
idf = {l: math.log(N / c) for l, c in df.items() if c / N < 0.6}  # drop near-universal labels

def vec(ds):
    v = Counter()
    for d in ds:
        tot = days[d]["n"] or 1
        for l, c in days[d]["labels"].items():
            if l in idf:
                v[l] += (c / tot) * idf[l]
    return v

def cos(a, b):
    num = sum(a[k] * b.get(k, 0) for k in a)
    den = math.sqrt(sum(x * x for x in a.values())) * math.sqrt(sum(x * x for x in b.values()))
    return num / den if den else 1.0

cuts = {}  # index in order → reason
for i in range(1, N):
    a, b = order[i - 1], order[i]
    if days[a]["country"] != days[b]["country"]:
        cuts[i] = f"time zone {days[a]['country']}→{days[b]['country']}"
    elif (b - a).days >= GAP_DAYS:
        cuts[i] = f"{(b - a).days - 1} days without photos"

sims = {}
for i in range(WIN, N - WIN):
    sims[i] = cos(vec(order[i - WIN:i]), vec(order[i:i + WIN]))
last = 0
for i in sorted(sims):
    s = sims[i]
    is_min = s <= sims.get(i - 1, 1) and s <= sims.get(i + 1, 1)
    if s < SIM_SPLIT and is_min:
        near = [c for c in cuts if abs(c - i) <= 3]
        if near:
            continue
        prev_cut = max([c for c in cuts if c < i] + [0])
        next_cut = min([c for c in cuts if c > i] + [N])
        if (order[i] - order[prev_cut]).days >= MIN_SEG and (order[min(next_cut, N - 1)] - order[i]).days >= MIN_SEG:
            cuts[i] = f"scene labels shift (similarity {s:.2f})"

bounds = [0] + sorted(cuts) + [N]
segs = []
for k in range(len(bounds) - 1):
    ds = order[bounds[k]:bounds[k + 1]]
    v = vec(ds)
    best = sorted((b for d in ds for b in days[d]["best"]), reverse=True)
    # spread picks across the segment: take top-scored per evenly spaced day bucket
    picks, step = [], max(1, len(ds) // 12)
    for j in range(0, len(ds), step):
        bucket = sorted((b for d in ds[j:j + step] for b in days[d]["best"]), reverse=True)
        if bucket:
            picks.append(bucket[0][1])
    segs.append({
        "id": k + 1,
        "start": str(ds[0]), "end": str(ds[-1]),
        "days": (ds[-1] - ds[0]).days + 1,
        "photo_days": len(ds),
        "photos": sum(days[d]["n"] for d in ds),
        "country": Counter(days[d]["country"] for d in ds).most_common(1)[0][0],
        "starts_because": cuts.get(bounds[k], "first photos"),
        "labels": [l for l, _ in v.most_common(8)],
        "sheet": picks[:12],
    })
# kind by photo density; merge neighbouring "everyday" stretches in the same country
EVERYDAY = 12  # photos per calendar day below this → everyday life, not travel
for s in segs:
    s["kind"] = "everyday" if s["photos"] / s["days"] < EVERYDAY else "travel"
merged = []
for s in segs:
    p = merged[-1] if merged else None
    if p and p["kind"] == s["kind"] == "everyday" and p["country"] == s["country"]:
        p["end"] = s["end"]
        p["days"] = (date.fromisoformat(p["end"]) - date.fromisoformat(p["start"])).days + 1
        p["photo_days"] += s["photo_days"]
        p["photos"] += s["photos"]
        p["labels"] = (p["labels"] + s["labels"])[:8]
        p["sheet"] = (p["sheet"] + s["sheet"])[::2][:12] if len(p["sheet"]) + len(s["sheet"]) > 12 else p["sheet"] + s["sheet"]
    else:
        merged.append(dict(s))
for i, s in enumerate(merged, 1):
    s["id"] = i
segs = merged
import os
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(segs, open(OUT, "w"), indent=1)
for s in segs:
    print(f"{s['id']:>2} {s['start']} → {s['end']} {s['days']:>4}d {s['photos']:>5}p {s['country']:<6} {s['kind']:<8} "
          f"[{s['starts_because']}] {', '.join(s['labels'][:5])}")
