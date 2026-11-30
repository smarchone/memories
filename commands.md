# Commands · memories

How Moments + Story Director should feel. Mock output: the trips, places and numbers are invented.

## Styles (3)
```
journal   travel diary: slow push-ins, title card per city ("Kyoto · Oct 2025"), place + date captions, 3.5s/shot
polaroid  nostalgic: white frames dropped onto a table, slight tilt, handwritten captions, 2.5s/shot
montage   energetic: punch-zooms, 1–1.5s cuts, big bold country names; for "2 years in 60s"
```

## Commands
| command | does |
|---|---|
| `/memory chapters` | group the library into chapters (stays) and trips |
| `/memory "<prompt>" [--style s]` | story: candidates → arc → **draft** → final |
| `/memory edit <slug> "<note>"` | change picks, order or timing; re-draft |
| `/memory edit <slug> --style s` | same picks, new style |
| `/memory final <slug> [--quality local\|mixed\|full]` | `local`: previews, 720p, no download · `mixed`: originals only for soft picks, 1080p · `full`: all originals, 1080p · asks if > 200MB |
| `/moment [--on-this-day] [--trip t] [--count n] ["<prompt>"]` | 6s loop(s) |

## Rules
- You talk about chapters, trips, people and feelings. You never type dates or album names.
- Every story is **drafted from local previews first** (540p, nothing downloaded). Edits on a draft are free.
- Downloads ask first only when over **~200MB**.
- Changing the style reuses the same picks, with no new downloads.

## 1 · Chapters and trips
```
> /memory chapters

Scanning library… 18,412 photos (Dec 2023 → Nov 2025) · 92% have GPS
Bases = 3+ weeks in one city · trips = time away from a base

  chapter                       months        photos   trips inside
  A  Lisbon                     Mar–Aug 2024   3,904   Porto (4d), Morocco (9d)
  B  Hanoi                      Sep–Dec 2024   2,610   Hoi An (5d), Ha Giang loop (6d)
  C  Mexico City                Feb–Jun 2025   3,120   Oaxaca (7d)
  —  short trips                               …       Iceland (12d), Kyoto (8d), Patagonia (11d)

Saved chapters.md
```

## 2 · A story, with a draft first
```
> /memory "my Lisbon months, slow and a bit nostalgic" --style journal

3,904 candidates → 600 best by score → looked at the previews (local)

Proposed arc · 75s · 40 shots
  arrive   01 Alfama rooftops, first evening        title: "Lisboa · 2024"
  routine  08 the same café, 4 different mornings   ← a month-by-month thread
  away     19 Porto, Dom Luís bridge                 (trip inside the chapter)
  summer   28 Santo António street party
  leave    40 empty flat, keys on the table

drafting from previews (0 MB) … 22s
→ out/lisbon-2024-draft.mp4  (540p)   [watch, or `npx remotion studio`]
```

## 3 · Edit on the draft, then final
```
> /memory edit lisbon-2024 "more of the café thread, drop Porto, slower ending"
+2 café mornings · −3 Porto · ending held 6s, fade to white
→ out/lisbon-2024-draft2.mp4   (0 MB)

> /memory final lisbon-2024
40 originals, 33 only in iCloud · ~480MB  — over 200MB, download? [y/n]
> y
downloading… rendering 1080p…
→ out/lisbon-2024.mp4  (75s, 21MB)
```

## 4 · Prompts that span both years
```
> /memory "two years on the road, one shot per city" --style montage
> /memory "every sunset I chased"                      # label:Sunset across all chapters
> /memory "Hanoi to Mexico City: the places I called home"   # chapters only, no trips
> /memory "food across Southeast Asia" --style polaroid
> /memory "Arun and me, Iceland to Patagonia"           # person:Arun across trips
```

## 5 · Moments
```
> /moment --on-this-day
Dec 1, 2024 · Hoi An lanterns (Live Photo) → out/moments/2024-12-01-hoi-an.mp4 (6s loop)

> /moment "Iceland, the waterfall one"
3 matches → Skógafoss, Live Photo, score .93 → 6s loop  (12MB, no prompt)

> /moment --trip patagonia --count 5
5 loops, one per day of the trip
```

## Flow
```
prompt ─▶ query (local metadata) ─▶ previews ─▶ arc ─▶ DRAFT 540p (0 MB)
                                                  ▲        │ edit
                                                  └────────┘
                                            final --quality local ─▶ 720p, 0 MB
                                                            mixed ─▶ fetch soft picks only ─▶ 1080p
                                                            full  ─▶ fetch all picks (ask if >200MB) ─▶ 1080p
```
