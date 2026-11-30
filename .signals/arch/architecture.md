# Architect · architecture
## Brief
- shape: osxphotos (read + fetch) → Claude-written Remotion composition built from a shared kit (layout + Photo edits) → MP4/JPG, orchestrated by a Claude Code skill (arch/architecture#fetch-only-picks · arch/architecture#claude-writes-remotion)
- taste lives in markdown, not code (arch/architecture#styles-in-skill)
- facts: Apple Vision on-device, every tilt reviewed, close-up check for people (arch/architecture#vision-facts)
- state: one folder per video; Preview and Final share one TSX (arch/architecture#per-video-folder) · commands read the local index, not the Photos DB (arch/architecture#local-index)
- hard lines: personal photos, travel data and per-memory files never committed; private repo (arch/architecture#personal-data-never-committed) · Photos library is read-only, nothing is ever deleted (arch/architecture#library-read-only) · no bulk iCloud download (arch/architecture#fetch-only-picks) · photos stay local (ceo/business#photos-stay-local) · read third-party skills before installing (arch/architecture#read-third-party-skills)

## Decisions

## fetch-only-picks
osxphotos reads local Photos metadata (people, labels, place, date, score, live_photo, ismissing) to choose; originals are downloaded from iCloud only for Picks (`export --download-missing --convert-to-jpeg`); Previews use the local thumbnails. No bulk download.
- why: 60GB in iCloud vs 16GB local; metadata is all local; ceo/business#borrow-dont-reinvent
- not: PhotoKit Swift CLI (flaky callbacks) · bulk download (disk)
- revisit: osxphotos fails to fetch from iCloud reliably
- serves: ceo/business#borrow-dont-reinvent · code: .agents/skills/** · by: dev+agent · 2026-11-30

## claude-writes-remotion
Remotion renders. Each memory's composition (`videos/<slug>/Memory.tsx`, `Poster.tsx`) is written fresh by Claude from the Style, following the official remotion-best-practices skill (`useCurrentFrame`/`interpolate`, `staticFile`, no CSS animation or `Math.random`), and checked with `remotion still` before every render. Reusable mechanisms live in a shared kit and are imported, not copied: `remotion/src/kit/layout.ts` (Composition helpers: uniformGrid, justifiedRows, …) and `remotion/src/kit/Photo.tsx` (Image edits: clip, rotate + cover-zoom, focal crop, grade).
- why: user: a fixed template "will be brittle"; Styles need freedom; user: "reusing code is good" (layout and tilt code were copy-pasted across memories; a fix had to be made twice)
- not: fixed template + shots.json (rejected by user) · ffmpeg Ken Burns scripts (too limited) · copying mechanisms into every memory (replaced 2026-11-30: fixes didn't propagate)
- serves: pm/product#three-styles · pm/product#facts-then-edits · code: remotion/** · by: dev+agent · 2026-11-30

## styles-in-skill
Taste lives in the skill as markdown Style briefs (`styles/<name>.md`) and story rules; no Style is hard-coded in code.
- why: user: "support different directions/tastes inside the skill"
- serves: pm/product#three-styles · code: .agents/skills/memory/** · by: dev · 2026-11-30

## per-video-folder
Each Story keeps `videos/<slug>/` with picks.md + its TSX, so edits are small diffs and re-renders need no re-export unless Picks change. Preview and Final share one TSX; only the image source switches (previews ↔ originals).
- why: cheap edits (pm/product#natural-prompts-editor-notes); Preview fidelity
- not: regenerate everything per edit (drifts, re-downloads)
- serves: pm/product#storyboard-preview-final · code: remotion/videos/** · by: agent · 2026-11-30

## read-third-party-skills
Third-party skills are read in full before installing; their ideas are copied into our Styles, not run as dependencies. Exception: remotion-dev/skills.
- why: installed skills run instructions in the session; ceo/business#borrow-dont-reinvent
- serves: ceo/business#borrow-dont-reinvent · code: .agents/skills/** · by: agent · 2026-11-30

## library-read-only
The Photos library and iCloud Photos are read-only: never delete, move, edit or re-import any photo, video or metadata. Allowed: osxphotos read API/commands, `export` into project folders, sqlite3 with `mode=ro&immutable=1`. `export --download-missing` only for Picks (adds originals, changes nothing). Forbidden list lives in AGENTS.md.
- why: user: "no videos/photos should be deleted from the sources"; DB operations must be read-only
- not: osxphotos write commands (import, batch-edit, timewarp, push-exif, add-locations, sync) · PhotoKit change requests
- serves: ceo/business#photos-stay-local · code: all · by: dev · 2026-11-30

## local-index
Commands read a local index (`.cache/index.jsonl`: uuid, date, tz, labels, score, live, movie, screenshot, missing, preview path), built read-only from Photos by `tools/build_index.py`. The Photos database is never loaded per command; the index is rebuilt after new imports.
- why: loading the 1GB database took ~7 min; the index loads in seconds
- not: osxphotos query per command (minutes each)
- serves: arch/architecture#fetch-only-picks · code: tools/**, .cache/** · by: agent · 2026-11-30


## personal-data-never-committed
`.cache/` (index, contact sheets, storyboards, facts), `remotion/public/`, `remotion/out/`, `remotion/videos/` (per-memory picks and compositions), `trips.md`, `library-check.md` and all image/video files are gitignored and never committed or published. Code lives in the private GitHub repo `smarchone/memories`.
- why: they're personal photos, travel dates and places; ceo/business#photos-stay-local; user: "leave out the video/, node_modules and out"; user had trips.md and library-check.md removed from history and force-pushed
- serves: ceo/business#photos-stay-local · code: .gitignore · by: dev+agent · 2026-12-01

## vision-facts
Facts come from Apple Vision on-device (`tools/vision_facts.swift` → `.cache/bin/`, run by `tools/facts.py`): horizon angle for tilt, people and face boxes. Where Vision finds no horizon (buildings), line-finding (`tools/tilt.py`) is the fallback. Every suggested tilt is reviewed on `tilt-check.jpg` and marked accept/reject in `facts.json` (perspective, ridges and wires fool both). Vision misses tiny figures in ~1024px thumbnails, so for "no people" the close-up check (`tools/closeup.py`, by eye) stays required; `people-check.jpg` is a pre-filter.
- why: user: "add apple vision support - tilt and people check"; ceo/business#borrow-dont-reinvent; in tests Vision found 3/3 clear people but 0/6 tiny figures, and ~half of horizon suggestions were wrong
- not: line-finding alone (fooled by perspective) · Vision as the only people gate (misses small figures) · pyobjc (extra install; Swift ships with the command-line tools)
- serves: pm/product#facts-then-edits · ceo/business#borrow-dont-reinvent · ceo/business#photos-stay-local · code: tools/facts.py, tools/vision_facts.swift, tools/tilt.py, tools/closeup.py · by: dev+agent · 2026-12-01

