# PM · product
## Brief
- core loop: prompt → Picks → Draft from previews → editor notes → Final MP4 (pm/product#draft-before-final · pm/product#natural-prompts-editor-notes)
- outputs: Moments and Stories, silent MP4 only (pm/product#moments-and-stories · pm/product#mp4-only)
- the moment: watching a Draft of "my Lisbon months" before anything downloads (pm/product#draft-before-final)
- quality: draft · local · mixed · full; originals only when needed (pm/product#draft-before-final)
- organisation: Claude proposes Trips and Chapters, the user edits `trips.md` (pm/product#chapters-and-trips)
- taste: 3 Styles — journal, polaroid, montage (pm/product#three-styles)
- non-goals: GIF (pm/product#mp4-only) · typing dates or album names (pm/product#natural-prompts-editor-notes)

## Decisions

## moments-and-stories
Two outputs: Moments (`/moment`, 4–8s loops, first frame = last frame) and Stories (`/memory`, ~60s with an arc). Story = Variant 3 Story Director; Moment = Variant 2.
- why: user picked "moments + story director"
- not: Album→MP4 only (no picking) · Growing Studio (premature) · Borrowed Director (taste not ours)
- serves: ceo/business#personal-memories-own-taste · code: .claude/skills/** · by: dev · 2026-11-30

## mp4-only
Every output is a silent H.264 MP4 (30fps). No GIF.
- why: GIF has 256 colors and is ~10× larger for Ken Burns motion; ceo/business#no-music-v1
- not: GIF (size, banding)
- serves: ceo/business#no-music-v1 · code: remotion/** · by: dev · 2026-11-30

## three-styles
Exactly 3 Styles for now: journal (travel diary, 3.5s/shot, city title cards, place + date captions), polaroid (white frames, slight tilt, handwritten captions, 2.5s/shot), montage (punch-zooms, 1–1.5s cuts, bold country names).
- why: user: "styles limited to 3 for now", tuned for photo memories
- revisit: prompts keep fitting none of the three
- serves: pm/product#moments-and-stories · code: .claude/skills/memory/styles/* · by: dev+agent · 2026-11-30

## chapters-and-trips
Claude proposes Trips and Chapters with start and end dates in `trips.md`; the user reviews and edits them, and those edits are kept on every later run. Boundaries come from time-zone changes (exact country crossings), photo-density shifts, scene-label shifts and Claude skimming contact sheets of local previews; no GPS needed. Prompts can name a trip, chapter, person or feeling.
- why: travel was continuous (no gaps to split on); only 0.3% of photos have GPS; user: "you suggest start and end, I review and edit"
- not: base = 3+ weeks in one GPS city (replaced 2026-11-30: GPS off on 99.7% of photos) · user writes every chapter by hand (slow) · albums (user doesn't keep them)
- revisit: proposed boundaries need heavy edits on most trips
- serves: pm/product#moments-and-stories · code: .claude/skills/memory/** · by: dev+agent · 2026-11-30

## draft-before-final
Every Story renders a Draft first. Renders take `--quality`: `draft` (default; local previews, 540p, no download) · `local` (local previews, 720p; photos with only 360×480 previews shown small or skipped; no download) · `mixed` (1080p; originals only for picks whose preview is too soft) · `full` (1080p; originals for all picks). Same composition code for every tier; only the image source changes.
- why: user asked for a thumbnail review before the final, and for options, with originals only when needed; 88% of photos have ~1024px previews, 12% only 360×480
- not: Final always from originals at 1080p (replaced 2026-11-30: user wants local-only and mixed options) · final-only (every edit costs downloads)
- serves: pm/product#moments-and-stories · code: .claude/skills/memory/** · by: dev+agent · 2026-11-30

## approve-large-downloads
Ask before fetching originals only when a fetch is over ~200MB; smaller fetches just run.
- why: user: "keep approval for large downloads"; 16GB local disk
- not: approve every Story (friction)
- serves: arch/architecture#fetch-only-picks · code: .claude/skills/** · by: dev · 2026-11-30

## natural-prompts-editor-notes
Users prompt with chapters, trips, people and feelings, never dates or album names. Edits are notes ("drop Porto, slower ending"); changing the Style reuses the Picks.
- why: the feel should be like directing an editor
- not: flags for dates/albums
- serves: pm/product#moments-and-stories · code: .claude/skills/** · by: agent · 2026-11-30
