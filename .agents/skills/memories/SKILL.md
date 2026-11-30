---
name: memories
description: Make photo memories (a silent MP4 video or a poster) from the user's Photos library. Every memory goes storyboard → preview → final. Use for /memories "<prompt>", /memories edit <slug> "<note>", /memories preview <slug> video|poster [--style] [--format], /memories final <slug> video|poster [--quality], /memories chapters. Reads the library read-only via the local index and thumbnails.
---

# memory

Works with any agent that loads Agent Skills (Claude Code, Codex, Cursor, Gemini CLI, …). `/memories …` below means: run this skill with those arguments; agents without slash commands can just be asked, e.g. "use the memories skill: preview nepal-hiking poster".

Read `AGENTS.md` first: **the Photos library is read-only**; never delete or modify anything in it.
**You direct.** The user prompts; you make every call (picks, style, format, edits, composition) and follow any taste they name (pm/product#claude-directs). Their only gates: "go" at the storyboard and "go" at the preview.

Decisions: `.signals/` (with the signals skill: `/signals ctx memory`; otherwise read `.signals/map.md`). Terms: Story, Picks, Storyboard, Preview, Final, Poster, Thumbnail, Style, Trip, Chapter.

## Commands

| command | does | downloads |
|---|---|---|
| `/memories "<prompt>"` | pick photos → **storyboard** → stop until "go" | none |
| `/memories edit <slug> "<note>"` | change picks/order/timing/text; redo the step the memory is at | none |
| `/memories preview <slug> video\|poster [--style] [--format]` | low-res version from thumbnails | none |
| `/memories final <slug> video\|poster [--quality]` | full version | asks if >200MB |
| `/memories chapters` | propose trips/chapters into `trips.md` | none |

| option | video | poster |
|---|---|---|
| `--style` | **journal** · polaroid · montage (`styles/video/`) | **diary** · table · mosaic · collage (`styles/poster/`) |
| `--format` | **wide** 16:9 1920×1080 · reel 9:16 1080×1920 | **portrait** 4:5 2160×2700 · square 2160×2160 · print A3 |
| `--quality` (final) | **mixed** · local · full | **local** (square/portrait) · **full** (print) |

Bold = default when nothing points elsewhere; you choose options from the prompt and the picks ("for instagram" → video reel), and a taste the user names wins.

```
"<prompt>" ─▶ 1 candidates ─▶ 2 pick ─▶ 3 storyboard ─"go"─▶ 4 stage ─▶ 5 code ─▶ 6 stills ✓ ─▶ 7 preview
                                           ▲ edit ↺                                            ▲ edit ↺
                                                                       final ─▶ 8 originals per --quality ─▶ render
```

## One set of picks
A memory has **one storyboard = one set of Picks** (`picks.md`, `public/<slug>/preview/`). The poster uses all of them; the video uses all of them or drops some for length (mark them `video: skip` in picks.md), never a photo outside the Picks. Check picks as whole frames (the poster barely crops). At the storyboard, say how the count suits each output (e.g. "30: collage 6×5 ✓ · reel ~35s using 15") so the user settles counts once.

## Steps

### 0 · Index
If `.cache/index.jsonl` is missing or older than the last import, rebuild it (read-only):
`python3 tools/build_index.py`

### 1 · Candidates
Turn the prompt into filters (`trips.md` for dates and names; time zone = country):
```
python3 -I tools/candidates.py <slug> --tz Nepal --from … --to … --any "<labels>" [--none "<labels>"] [--me "Glasses,Sunglasses,People,Headgear,Hat,Jacket" --min-me 60] --limit 200
uv run -q --with pillow python tools/sheet.py .cache/runs/<slug>/candidates.json
```
Labels are Apple's (`Trail`, `Ridge`, `Summit`, `Glacier`, `Snow`, `Lake`, `Sunset`, …): check the index for the vocabulary. "No people" → `--none "People,Glasses,Sunglasses,Selfie,Headgear,Hat,Baseball Hat,Jacket,Clothing,Face,Portrait,Hiking,Backpack,Luggage,Crowd"`.

### 2 · Pick
Read every sheet in `.cache/runs/<slug>/sheets/`. Pick by number following `story-rules.md` and the style's pacing; the video's length and shot count are your call (pm/product#moments-and-stories). A poster uses all Picks: if no `--style` is given and the count doesn't fit the default, use a poster Style whose range fits and say so, or ask for more Picks on a new storyboard; never leave Picks out of a poster (pm/product#poster-style-fits-picks). Write `remotion/memories/<slug>/picks.md`: prompt, output, style, format, arc, then one line per shot `NN · #cand · date · what · why`. Place names you're not sure of go in picks.md with `?` and never on screen.

### 3 · Storyboard (always)
`uv run -q --with pillow python tools/storyboard.py <slug> <#,#,…>` → `.cache/runs/<slug>/storyboard.jpg`.
Check it yourself against the prompt and fix it first. For "no people" (or any rule about small details) also run the close-up check, because the storyboard and Apple's labels miss small figures: `uv run -q --with pillow python tools/closeup.py <slug> <#,#,…>` → `.cache/runs/<slug>/closeup/c*.jpg`, read every sheet, look for tiny hikers, headlamps, people on roofs or by rocks, shadows, boats with people. Then `open` it, give the path, and **stop** until the user says "go" or sends changes.

### 4 · Stage
`python3 -I tools/stage.py <slug> <#,#,…>` copies thumbnails to `remotion/public/<slug>/preview/NN.jpg` (read-only copy) and flags ones under 1000px as soft.

### 5 · Code
- **video:** write `remotion/memories/<slug>/Video.tsx` fresh from `styles/video/<style>.md`; register a `<Composition>` in `remotion/src/Root.tsx` (id `<slug>`, the format's size, 30fps, prop `quality`).
- **poster:** write `remotion/memories/<slug>/Poster.tsx` fresh from `styles/poster/<style>.md`; register a `<Still>` (id `<slug>-poster`, the format's size, prop `quality`).
- **Root.tsx is local** (gitignored: it names every memory). If it is missing (fresh clone), generate it: export `RemotionRoot` with one `<Composition>` per `remotion/memories/*/Video.tsx` and one `<Still>` per `remotion/memories/*/Poster.tsx`, using each file's exported size/duration constants. `Video.tsx` is the video composition, `Poster.tsx` the poster.
- **kit:** build from `remotion/src/kit/` instead of re-writing mechanisms. Composition helpers live in `kit/layout.ts` (`tilesFromSizes`, `uniformGrid`, `justifiedRows`, which wraps Flickr's `justified-layout`; prefer a proven library over new layout maths), and image edits in `kit/Photo.tsx` (`<Photo src x y w h edits={{rotate, focus, grade, zoom, pan, origin}}/>`, a clip box with cover-zoom so rotated photos never show corners; for video, compute `zoom`/`pan` per frame with `interpolate()` and pass them in). Each style's **Composition & edits** section says which to use. A new reusable mechanism goes into the kit, never copied into a memory.
- **facts → edits:** after staging, run `uv run -q --with opencv-python-headless --with numpy --with pillow python tools/facts.py <slug>`. It uses Apple Vision on-device (`tools/vision_facts.swift`, compiled to `.cache/bin/`) for the horizon and for people/face boxes, falls back to line-finding (`tools/tilt.py`) for buildings, and writes `.cache/runs/<slug>/facts.json` + `tilt-check.jpg` + `people-check.jpg`. **Review both sheets.** Reject tilts that look worse: upward or receding perspective, ridges, wires (in the first run about half were rejected). Mark each `reviewed` in facts.json. Vision finds clear people and faces but **misses tiny figures**, so for "no people" the close-up check is still required. Put the accepted angles in the composition as `TILT` and pass them to `<Photo edits>` only if the style's Edits say to straighten (table and polaroid ignore them).
Follow `.agents/skills/remotion-best-practices`: animation only via `useCurrentFrame()` + `interpolate()`, no CSS animation or `Math.random()` (seed any scatter by index), images via `staticFile()`, `TransitionSeries` for video cuts. Image folder = `preview/` for preview and `local`, `final/` for `mixed`/`full`; that is the only difference between steps.

### 6 · Stills
`cd remotion && npx remotion still src/index.ts <id> ../.cache/runs/<slug>/still-<f>.png --frame=<f> --scale=0.5` — video: first, middle, last frame (frames must be < duration); poster: frame 0. Look; fix black edges, cut faces, text over the subject, people when the prompt says none.

### 7 · Preview
- video: `npx remotion render src/index.ts <slug> out/<slug>-preview.mp4 --scale=0.5 --crf=23`
- poster: `npx remotion still src/index.ts <slug>-poster out/<slug>-poster-preview.jpg --scale=0.5`
No download. Give the path and what to look at, then **stop** until the user says "go" (→ step 8 with the default `--quality`), or sends notes. Apply every note in place, photo changes included: update picks.md, re-stage only new picks, redraw the storyboard as a record (don't stop on it), redo the preview, and say in one line what you changed beyond the note (e.g. "added #63 to keep 6×4").

### 8 · Final
Originals (for `mixed`: only picks flagged soft; for `full`: all):
`osxphotos export remotion/public/<slug>/final --uuid <uuid> … --download-missing --use-photokit --convert-to-jpeg --filename "{…}"`; copy thumbnails for the rest so `final/` is complete. Estimate first (picks × ~4MB) and **ask if over ~200MB**. Never `--cleanup`, never write to the library.
- video: `npx remotion render src/index.ts <slug> out/<slug>.mp4 --props='{"quality":"<q>"}'` (`local`: `--scale=0.6667`)
- poster: `npx remotion still src/index.ts <slug>-poster out/<slug>-poster.jpg --props='{"quality":"<q>"}'`

## Edits
`/memories edit <slug> "<note>"`: change `picks.md` and the TSX in place; re-stage only new picks; redo the current step (storyboard, preview or final). An edit that replaces the picks or the format first saves the old version to `memories/<slug>/v<n>/` and `out/<slug>-v<n>-preview.mp4`. A style change keeps the picks.

## Output
`remotion/out/<slug>-preview.mp4`, `<slug>.mp4`, `<slug>-poster-preview.jpg`, `<slug>-poster.jpg`. Personal; gitignored; never committed or published.
