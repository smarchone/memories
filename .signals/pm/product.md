# PM · product
## Brief
- core loop: prompt → Picks → Storyboard → "go" → Preview (video | poster) → "go" → Final; notes after the Preview are applied in place (pm/product#storyboard-preview-final · pm/product#natural-prompts-editor-notes)
- director: Claude makes every call (picks, Style, format, edits, composition); a taste you name wins (pm/product#claude-directs)
- outputs: Stories as video (silent MP4) or Poster; Moments later (pm/product#moments-and-stories · pm/product#mp4-only · pm/product#poster-output)
- the moment: seeing the storyboard of "my Lisbon months" before anything renders or downloads (pm/product#storyboard-preview-final)
- quality: final `local` · `mixed` (video default) · `full`; originals only when needed (pm/product#storyboard-preview-final)
- formats: video wide (default) or reel · poster portrait (default), square or print (pm/product#story-formats · pm/product#poster-output)
- edits keep the previous version (pm/product#edits-keep-versions) · one set of Picks per memory; the video may skip some (pm/product#shared-picks) · Claude matches poster Style to the Picks (pm/product#poster-style-fits-picks)
- organisation: Claude proposes Trips and Chapters, the user edits `trips.md` (pm/product#chapters-and-trips)
- taste: video Styles journal (default), polaroid, montage · poster Styles diary (default), table, mosaic, collage (pm/product#three-styles)
- non-goals: GIF (pm/product#mp4-only) · typing dates or album names (pm/product#natural-prompts-editor-notes)

## Decisions

## moments-and-stories
Two outputs: Moments (`/moment`, 4–8s loops, first frame = last frame) and Stories (`/memories`, with an arc; length and photo count are Claude's call per story, paced by the Style). Story = Variant 3 Story Director; Moment = Variant 2.
- why: user picked "moments + story director"; user: "i dont care about fitting the length... let claude take the decision"
- not: Album→MP4 only (no picking) · Growing Studio (premature) · Borrowed Director (taste not ours) · fixed ~60s Stories (replaced 2026-12-01: user leaves length to Claude)
- serves: ceo/business#personal-memories-own-taste · code: .agents/skills/** · by: dev · 2026-12-01

## mp4-only
Every output is a silent H.264 MP4 (30fps). No GIF.
- why: GIF has 256 colors and is ~10× larger for Ken Burns motion; ceo/business#no-music-v1
- not: GIF (size, banding)
- serves: ceo/business#no-music-v1 · code: remotion/** · by: dev · 2026-11-30

## three-styles
3 video Styles: journal (default; travel diary, 3–3.5s/shot, city title cards), polaroid (prints landing on a table, 2.5s/shot), montage (punch-zooms, 1–1.5s cuts, bold place names). 4 poster Styles: diary (default; paper page, calm grid), table (scattered polaroid prints), mosaic (edge-to-edge tiles, one huge place name), collage (no words; 20–40 photos in a uniform grid, cols × rows = photo count, tile shape matched to the median photo; `--grid rows` optional). Chosen separately with `--style`.
- why: user: "styles limited to 3 for now"; user: keep poster and video styles different, with a default for each; user: a no-words poster that maximises photos and minimises empty space, for blog posts; user: "let collage be uniform"
- not: posters always in the video's Style (replaced 2026-11-30: user wants them separate) · paired defaults (user chose one default per output) · exactly 3 poster Styles (replaced 2026-11-30: user added collage) · collage rows by default (uneven with few landscapes)
- revisit: prompts keep fitting none of the styles
- serves: pm/product#moments-and-stories · code: .agents/skills/memories/styles/** · by: dev+agent · 2026-11-30

## chapters-and-trips
Claude proposes Trips and Chapters with start and end dates in `trips.md`; the user reviews and edits them, and those edits are kept on every later run. Boundaries come from time-zone changes (exact country crossings), photo-density shifts, scene-label shifts and Claude skimming contact sheets of local previews; no GPS needed. Prompts can name a trip, chapter, person or feeling.
- why: travel was continuous (no gaps to split on); only 0.3% of photos have GPS; user: "you suggest start and end, I review and edit"
- not: base = 3+ weeks in one GPS city (replaced 2026-11-30: GPS off on 99.7% of photos) · user writes every chapter by hand (slow) · albums (user doesn't keep them)
- revisit: proposed boundaries need heavy edits on most trips
- serves: pm/product#moments-and-stories · code: .agents/skills/memories/** · by: dev+agent · 2026-11-30

## storyboard-preview-final
Every memory goes storyboard → preview → final, for a `video` or a `poster`. Two stops: Storyboard (one plain, numbered image of the Picks in order; always made) waits for "go" or notes; Preview (from thumbnails, no download; video 540p, poster 1080px wide) waits for "go" → Final, or notes: every note, including adding, dropping or swapping photos, is applied in place and redoes the Preview (Claude says what it changed, e.g. a photo added to keep the grid); the Storyboard is redrawn as a record, not a stop. Final `--quality`: `local` (thumbnails; video 720p) · `mixed` (originals only for picks whose thumbnail is too soft) · `full` (originals for all). Defaults: video final `mixed`; poster final `local` for square/portrait, `full` for print. Same composition code at every step; only the image source changes.
- why: user: "storyboard -> preview -> poster | video"; user: "storyboard -> go? -> preview -> go? or drop or edit storyboard"; user picked "edit in place" (variants/pipeline); options, with originals only when needed; 88% of thumbnails are ~1024px, 12% only 360×480
- not: optional storyboard (replaced 2026-11-30: user made it the first step) · "draft" as the name (renamed preview) · final always from originals (replaced 2026-11-30) · Final only by `/memories final` command (replaced 2026-12-01: "go" at the Preview starts it) · photo changes at the Preview go back to the Storyboard (replaced 2026-12-01: edit in place, one stop per change)
- serves: pm/product#moments-and-stories · code: .agents/skills/memories/** · by: dev+agent · 2026-12-01

## approve-large-downloads
Ask before fetching originals only when a fetch is over ~200MB; smaller fetches just run.
- why: user: "keep approval for large downloads"; 16GB local disk
- not: approve every Story (friction)
- serves: arch/architecture#fetch-only-picks · code: .agents/skills/** · by: dev · 2026-11-30

## natural-prompts-editor-notes
Users prompt with chapters, trips, people and feelings, never dates or album names. Edits are notes ("drop Porto, slower ending"); changing the Style reuses the Picks.
- why: the feel should be like directing an editor
- not: flags for dates/albums
- serves: pm/product#moments-and-stories · code: .agents/skills/** · by: agent · 2026-11-30

## story-formats
Video `--format`: `wide` 16:9 (default; 1920×1080, chapters with title cards) · `reel` 9:16 (1080×1920, ~30s, ~2.3s/shot, no chapter cards, text kept in the middle band clear of Instagram's top bar and caption). Poster `--format`: `portrait` 4:5 (default; 2160×2700) · `square` 1:1 (2160×2160) · `print` A3 (from originals).
- why: 16:9 for screens, 9:16 and 4:5 for a phone feed; most of the library is portrait
- serves: pm/product#moments-and-stories · code: remotion/** · by: agent · 2026-11-30

## poster-output
A Poster is a still made from the approved Picks in a poster Style, rendered with Remotion (`remotion still`). It follows the same storyboard → preview → final steps as a video.
- why: user: "storyboards are also an interesting way to share memories"
- not: styled storyboards (slows review) · poster from PIL (would duplicate style code)
- serves: pm/product#storyboard-preview-final · pm/product#three-styles · code: remotion/** · by: agent · 2026-11-30

## edits-keep-versions
An edit that replaces the picks or format keeps the previous version (`memories/<slug>/v<n>/` + `out/<slug>-v<n>-preview.mp4`).
- why: v1 (16:9 with you) was worth keeping when v2 went scenic-only
- serves: arch/architecture#per-memory-folder · code: remotion/memories/** · by: agent · 2026-11-30

## shared-picks
One memory has one Storyboard = one set of Picks, in one folder (`public/<slug>/preview/`, `final/`). The poster uses all Picks; the video uses all of them or drops some for length (marked `video: skip` in picks.md) but never adds a photo outside the Picks. An edit changes the Picks once and both outputs follow. Picks are checked as whole frames (the poster barely crops), e.g. for "no people".
- why: user: separate picks per output "makes editing confusing"; user: "video can drop some pics for length issues, but shares the same picked ones"
- not: separate pick sets per output (confusing edits, two folders) · video forced to use every pick (lengths blow up)
- serves: pm/product#storyboard-preview-final · pm/product#poster-output · code: .agents/skills/memories/**, tools/stage.py · by: dev · 2026-11-30

## facts-then-edits
After "go", photo Facts are measured once per memory and reviewed once (tilt and people via `tools/facts.py`, see arch/architecture#vision-facts; subject and light later), stored per memory in `.cache/runs/<slug>/`. Each Style's markdown has a Composition part (layout) and an Edits part (which Image edits it applies to each photo, using the Facts, e.g. collage straightens; table ignores tilt and adds seeded ±7°). Switching Style reuses the Facts without re-review.
- why: user: tilt is good, but some styles should drop it and others need different image edits; user: "layout is poster composition, photo is image editing"
- not: one global edit pipeline for every style (wrong for table/polaroid) · re-measuring per style (repeat reviews)
- serves: pm/product#three-styles · pm/product#shared-picks · code: .agents/skills/memories/styles/**, tools/tilt.py · by: dev+agent · 2026-11-30

## poster-style-fits-picks
The poster always uses all Picks. Claude judges which poster Style suits them: when no `--style` is given and the count doesn't fit the default (diary 9–16), Claude uses a Style whose range fits and says so, or asks for more Picks on a new storyboard. It never leaves Picks out of a poster to fit a Style.
- why: 24 Picks vs diary’s 16; user: "claude can take decisions … to make the best judgement over styles", narrowed to keep pm/product#shared-picks
- not: poster drops Picks to fit a Style (would break pm/product#shared-picks) · always stop and ask (friction on a cheap preview)
- serves: pm/product#shared-picks · pm/product#three-styles · code: .agents/skills/memories/SKILL.md, COMMANDS.md · by: dev+agent · 2026-12-01

## claude-directs
The user prompts; Claude makes every call: Picks, Style, format, edits and composition, for video and poster. When the user names a taste ("polaroid", "warmer", "slow ending", "more of me"), Claude follows it and decides the rest. The user's only gates are the two stops in pm/product#storyboard-preview-final.
- why: user: "i'll just prompt and claude can make the judgement about pick, edit, compose across styles"; "some times i might ask specific taste"
- not: asking the user to choose options (friction) · no stops at all (user kept storyboard and preview "go")
- serves: pm/product#natural-prompts-editor-notes · pm/product#storyboard-preview-final · ceo/business#personal-memories-own-taste · code: .agents/skills/memories/** · by: dev · 2026-12-01
