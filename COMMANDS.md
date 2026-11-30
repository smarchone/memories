# Commands · memories

Every memory goes **storyboard → preview → final**, as a **video** or a **poster**. You prompt; Claude makes every call (picks, style, format, edits, composition) and follows any taste you name. You only say "go" or send notes, twice.
```
"<prompt>" ─▶ storyboard ──"go"──▶ preview  video|poster ──"go"──▶ final  video|poster
              (picks, always)       (from thumbnails, 0 MB)           (asks if > 200MB)
                  ▲ notes ↺             ▲ notes ↺ (all notes applied in place, photo changes too)
```

## Commands
| command | does | downloads |
|---|---|---|
| `/memories "<prompt>"` | picks the photos → storyboard; stops until you say "go" | none |
| `/memories edit <slug> "<note>"` | changes picks, order, timing or text; redoes the step you're on | none |
| `/memories preview <slug> video\|poster [--style] [--format]` | low-res version from thumbnails | none |
| `/memories final <slug> video\|poster [--quality]` | the finished version | asks if > 200MB |
| `/memories chapters` | proposes trips and chapters in `trips.md` | none |

## Options (bold = default)
| | video | poster |
|---|---|---|
| `--style` | **journal** · polaroid · montage | **diary** · table · mosaic · collage |
| `--format` | **wide** 16:9 · reel 9:16 | **portrait** 4:5 · square 1:1 · print A3 |
| `--quality` (final) | **mixed** · local · full | **local** (square/portrait) · **full** (print) |

- `local`: thumbnails only, no download (video 720p).
- `mixed`: originals only for shots whose thumbnail is too small.
- `full`: originals for every shot.

## Video vs poster
| | **video** | **poster** |
|---|---|---|
| **what it is** | a silent MP4 | a single JPG |
| **`--style`** | **journal** · polaroid · montage | **diary** · table · mosaic · collage |
| style is about | time: pacing, motion, cuts, title cards | space: layout, density, type |
| **`--format`** | **wide** 16:9 (1920×1080) · reel 9:16 (1080×1920) | **portrait** 4:5 (2160×2700) · square 1:1 (2160×2160) · print A3 (4961×7016) |
| **photos used** | Claude's call per story, paced by the style (often 16–24) | diary 9–16 · table 7–12 · mosaic 16–30 · collage 20–40 |
| **preview** | 540p MP4 from thumbnails · ~1 min to render | ~1080px JPG from thumbnails · seconds |
| **`--quality`** (final) | **mixed** · local · full | **local** for square/portrait · **full** for print |
| what local gives | 720p, soft on big screens | sharp enough, since each tile is only ~500–700px |
| **downloads at final** | mixed: only shots with 360px thumbnails (e.g. 2 ≈ 8MB) · full: all (≈4MB each) | none for square/portrait · all for print |
| **text** | title cards, captions, opening and ending | one title, date range, optional sign-off |
| **typical use** | watching on a screen (wide), Instagram Reels (reel) | Instagram feed (portrait), grid/WhatsApp (square), wall (print) |

**Shared:** the prompt, picks, storyboard, `edit`, the read-only library, and asking before downloading over 200MB.
**Mixing them:** one "go" can make both from the same picks. The poster uses all of them; the video uses all or skips some for length. The storyboard says which counts fit which style (e.g. "24: collage 6×4 ✓ · diary takes 16"), so if a poster style's range doesn't fit, change the style or edit the picks on the storyboard; it never quietly drops or adds photos.

## Styles
Video (`styles/video/`):
```
journal   travel diary: slow push-ins, paper title cards, 3–3.5s per shot
polaroid  prints landing on a table, handwritten captions, 2.5s per shot
montage   punch-zooms, 1–1.5s cuts, big bold place names
```
Poster (`styles/poster/`):
```
diary     a diary page: cream paper, serif title, calm grid, month stamps
table     polaroid prints scattered on linen, handwritten dates
mosaic    edge-to-edge tiles, one huge place name across them
collage   no words: 20–40 photos in a uniform grid, thin gutters, for blog posts (`--grid rows` optional)
```

## Rules
- Prompts talk about trips, chapters, people and feelings, never dates or album names.
- One storyboard per memory: the poster uses all the picks, the video uses all of them or skips some for length, never others.
- The storyboard always comes first: plain, numbered, in order. Say "go" or send changes ("swap 10", "drop 02").
- Previews cost nothing; only finals may download, and anything over ~200MB asks first.
- A style change keeps the picks. An edit that replaces the picks or the format keeps the old version (`v1/`).
- The Photos library is read-only. Nothing is ever deleted.

## Example
```
> /memories "Nepal hiking, scenery only"
→ storyboard (16 picks) · "go" or changes
> swap 10, it has people
→ storyboard v2
> go
> /memories preview nepal-hiking video --format reel        → 540×960 mp4, 0 MB
> /memories preview nepal-hiking poster --style mosaic      → 1080×1350 jpg, 0 MB
> /memories final nepal-hiking video                        → 2 originals ≈ 8MB → 1080×1920 mp4
> /memories final nepal-hiking poster                       → 2160×2700 jpg, 0 MB
```

Later: `/memories moment …` (6s loops) will follow the same steps.
