# Vocab
| Term | What it is | Why it must exist |
|---|---|---|
| **Memory** | everything made for one slug: Picks, Storyboard, and its video and/or Poster (`/memories`, `remotion/memories/<slug>/` with `picks.md`, `Video.tsx`, `Poster.tsx`) | the unit the user asks for and edits |
| **Moment** | 4–8s silent looping MP4 from 1–5 photos or one Live Photo; first frame = last frame | the glanceable unit |
| **Story** | silent MP4 with an arc; Claude sets its length and photo count per story, paced by the Style | the watched unit |
| **Chapter** | a long stay in one place, months at a time; dates proposed by Claude, edited by the user | the user lived months in one place |
| **Trip** | a stretch of travel with start and end dates, proposed by Claude and edited by the user in `trips.md` | the unit prompts name |
| **Style** | a markdown brief inside the skill; video Styles (pacing, motion, type) and poster Styles (layout, type) are separate | where taste lives |
| **Picks** | the chosen photos + order + reasons for one Memory; its video and Poster share them | what an edit changes |
| **Preview** | the low-res Story or Poster made from Thumbnails, zero download (video 540p) | review before any fetch |
| **Thumbnail** | the small local copy Photos keeps of every photo (~1024px for 88%, 360×480 for 12%) | what Storyboards and Previews are built from |
| **Final** | the deliverable video or poster, at quality `local` (Thumbnails), `mixed` or `full` (originals) | the deliverable |
| **Reel** | a 9:16 Story (1080×1920, ~30s) made for Instagram | the second Story format |
| **Storyboard** | one plain, numbered image of the Picks in order, from Thumbnails; always the first step | the review checkpoint before any render |
| **Poster** | a still made from the approved Picks in a poster Style | a shareable memory without video |
| **Index** | `.cache/index.jsonl`, one row per photo, built read-only from Photos | every command reads it instead of the database |
| **Composition** | where photos go, how big, in what order, plus background and text (poster: grid/rows/scatter; video: the timeline) | half of every Style; helpers in `kit/layout.ts` |
| **Image edit** | what happens inside one photo's frame: straighten, focal crop, grade, deliberate tilt, motion | the other half of every Style; `kit/Photo.tsx` |
| **Facts** | measured properties of a photo (tilt now; subject, light later), reviewed once per memory | edits use them; switching Style doesn't re-measure |


## Names
- `Video.tsx` is a Memory's video composition, `Poster.tsx` its poster; both live in `remotion/memories/<slug>/`.
- Renamed 2026-12-01: `Memory.tsx` → `Video.tsx` and `remotion/videos/` → `remotion/memories/` (the old names dated from when a Memory was only a video). Old commits and notes may still use them.
- **Story** still means a video Memory; Moments are not built yet.
