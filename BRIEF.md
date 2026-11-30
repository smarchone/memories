# Brief · memories

source: intuition-panel conversation · 2026-11-30

pain:
- "programmatically access my photos on mac air and build cool videos, memories out of it"
- 76GB library: 16GB on the Mac, 60GB only in iCloud (Optimize Mac Storage)
- Apple Memories exists, but you can't script it or set your own taste
- "avoid reinventing the wheel": reuse existing tools and skills

ideas:
- a Claude Code skill that combines **osxphotos** (select + fetch) with **Remotion** (render)
- Claude **writes the Remotion React code fresh** for each video ("the rendering will be brittle" with a fixed template)
- the skill supports **different directions/tastes**: style briefs live inside it
- output is **MP4 only** (no GIF)
- choose from metadata first (people, places, labels, dates, Apple's scores), then fetch only the originals you'll use
- borrow craft from director skills that already exist online

main components:
- osxphotos query → JSON candidates (uuid, date, persons, labels, place, score, live_photo, ismissing)
- osxphotos export `--download-missing --convert-to-jpeg` → `public/<video>/NNN.jpg`
- style brief (`styles/<name>.md`) → pacing, motion, type, how to open and end
- Claude → `src/Memory.tsx` (follows remotion-best-practices: `useCurrentFrame`, `interpolate`, `<Img src={staticFile()}>`)
- check: `npx remotion still` on 3 frames → full `npx remotion render` → `out/<video>.mp4`

directions:
- pilot / first cut: one real album → one silent MP4, made with one style, from one command
- next steps (open): 6s loops ("moments") vs 60s stories; rules for picking which photos tell the story; which external director skills to read and borrow from
- later: music and beat sync

constraints:
- MP4 (H.264, 30fps, crf 18–23), silent
- local disk is only 16GB: never bulk-download the library, fetch only what's picked
- macOS Air (Apple Silicon); osxphotos needs Full Disk Access for the terminal
- Remotion's rules for frame-by-frame rendering: no CSS animation, no `Math.random()`, images only via `staticFile`
- read third-party SKILL.md files before installing them
- photos stay on the Mac; nothing gets uploaded to a hosting or editing service

axes:
- unit: moment loop (1–5 photos / Live Photo, ~6s) | story (30–40 photos, ~60s)
- picking: user names an album | metadata query (people/place/date/score) | Claude also looks at local previews
- taste: one baked-in style | style library `styles/*.md` | borrowed external director skill
- code reuse: fresh TSX every run | fresh TSX + component kit that grows across runs
- memory: stateless | per-video folder (picks + TSX kept, so you can edit) | library index (used photos, liked styles)
