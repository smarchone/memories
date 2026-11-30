# Research · memories

Programmatic photo memories from the Mac Photos library → silent MP4s.
Session: intuition panel + variants, 2026-11-30. Nothing has been run against the real library yet.

## Situation
- MacBook Air (Apple Silicon), Photos with iCloud: **16GB local, 60GB in iCloud** → Optimize Mac Storage is on; most originals live only in iCloud.
- ~2 years of travel, including **months-long stays in one place**.
- Places were never tagged manually (GPS is probably still recorded automatically — needs checking).

## Decisions
| # | decision | why / note |
|---|---|---|
| 1 | Use **osxphotos** to query and fetch | metadata for the whole library is stored locally; download only the picks |
| 2 | Use **Remotion** to render | combine it with osxphotos in one Claude Code skill |
| 3 | **Claude writes the Remotion TSX fresh** each video (no fixed template, no `shots.json`) | user: "the rendering will be brittle" |
| 4 | **Styles live inside the skill**, limited to **3** for now: journal, polaroid, montage | tuned for photo memories / travel |
| 5 | Build **Moments** (6s loops) + **Story Director** (60s stories) | variants 2 + 3 |
| 6 | **MP4 only** (H.264, 30fps, crf 18–23) | GIF: 256 colors, ~10× larger |
| 7 | **No music** for now | deferred |
| 8 | **Borrow, don't reinvent** | reuse osxphotos, official Remotion skills, ideas from existing director skills |
| 9 | Group the library into **chapters** (stays at a base) with **trips** inside them | user lived months in one place |
| 10 | **Approval only for large downloads** (> ~200MB) | small fetches just run |
| 11 | **Draft from previews before the final render** | the local preview images render a 540p draft; same TSX, then originals for the final |
| 12 | Apple Intelligence is a **benchmark, not a building block** | no public API for memory movies or Photos search |

## Findings

### Accessing the library
- **osxphotos** (Python) reads Photos.sqlite: people, scene labels, places, dates, Apple's quality scores, Live Photo flag, and `ismissing` (only in iCloud).
  - `osxphotos query … --json` to find candidates; `export --download-missing [--use-photokit] --convert-to-jpeg` fetches from iCloud.
  - `export --preview` exports the local preview images (no iCloud download), which is the basis of the draft review.
  - Live Photos: filter with `query --live`; export saves the paired .mov next to the photo by default (there is **no** `export --live`).
  - Downloading from iCloud can be slow ([#1504](https://github-redirect.dependabot.com/RhetTbull/osxphotos/issues/1504)); missing files explained in [discussion #1607](https://github.com/RhetTbull/osxphotos/discussions/1607); `--cleanup` deletes files it didn't export; labels need `--keyword-template "{label}"`.
  - Requires Full Disk Access for the terminal.
- **PhotoKit** (Swift, native): `isNetworkAccessAllowed` on [PHAssetResourceRequestOptions](https://developer.apple.com/documentation/photos/phassetresourcerequestoptions.md) fetches from iCloud; developers report [callbacks that never fire](https://developer.apple.com/forums/thread/813350). Not needed unless osxphotos falls short.
- **Places without tagging**: iPhone photos record GPS automatically when Location Services is on for Camera. Check with `osxphotos query --location --count` vs `--no-location --count`. Fallbacks: date gaps, borrowing GPS from other photos taken the same day, Claude reading landmarks and signs in previews.

### Rendering
- **Remotion** (React → MP4). Rules for frame-by-frame rendering: animation only via `useCurrentFrame()`/`interpolate`, no CSS animation or `Math.random()`, images via `<Img src={staticFile()}>` from `public/`.
  - Check cheaply with `npx remotion still` on 3 frames, then `npx remotion render … --crf 20`.
  - Roughly 1–3 min of render time per 60s of 1080p on an M-series Air (estimate).
  - Official agent skills: [remotion.dev/docs/ai/skills](https://www.remotion.dev/docs/ai/skills) (`npx skills add remotion-dev/skills`, includes remotion-best-practices).
- ffmpeg Ken Burns tools (simpler alternative): [kburns](https://github.com/remko/kburns), [kburns-slideshow](https://github.com/Trekky12/kburns-slideshow), [still-motion](https://pypi.org/project/still-motion/), [explanation](https://el-tramo.be/blog/ken-burns-ffmpeg/).

### Why MP4, not GIF
- GIF stores each frame as a full image (lossless LZW, 256-color palette), and reuses only pixels that are exactly the same between frames.
- H.264 uses keyframes plus motion vectors between frames, lossy DCT compression and 4:2:0 color.
- A Ken Burns zoom moves every pixel on every frame → worst case for GIF. 6s at 720p ≈ 15–30MB as GIF vs 1–2MB as MP4.
- Loops must end on the same frame they start on.

### Existing director / editing skills (unread — read SKILL.md before installing)
| skill | what it offers | fit |
|---|---|---|
| [remotion-video-director](https://skills.sh/bayramannakov/video-director-skill/remotion-video-director) | creative layer above the official Remotion skills | built for product demos |
| [SallyRS/video-director](https://raw.githubusercontent.com/SallyRS/video-director/HEAD/README.md) | 57-style library, storyboard review page | HyperFrames, not Remotion — steal the styles |
| [Qwen video-edit](https://qwenlm.github.io/qwen-mm-plugins-hub/plugins/video-edit/) | editing-director persona, pacing reference | for existing footage |
| [cutting-rhythm](https://www.skills.sh/agamm/video-agent/cutting-rhythm) | cut timing | pacing ideas |
| [Premiere agent](https://skillsmp.com/creators/kemerd/premiere-agent/skill) | pacing presets from Calm to Jumpy | preset idea |
| [photo-video-maker](https://skills.sh/site/skills.volces.com/photo-video-maker) | photo folder → video | unknown quality |
| [video-storyboarding](https://skills.sh/yonatangross/orchestkit/video-storyboarding) | scenes / assets / render stages | tech demos |
- Gap: no existing skill picks a *story* out of a personal photo library. That's the part to build.

### Apple Intelligence
- What it does in Photos: search in plain language, **memory movies** from a text prompt (Photos picks photos, builds a story, adds Apple Music), Clean Up.
- Developers: **Foundation Models** framework (on-device model) — accepts [image input since WWDC26](https://developer.apple.com/documentation/foundationmodels/analyzing-images-with-multimodal-prompting.md) ([session](https://developer.apple.com/videos/play/wwdc2026/237)); reportedly downsamples to [~896px](https://developer.apple.com/forums/thread/838613). The **Vision** framework does classification and quality scoring.
- Limits: as far as known, no public API for memory movies or Photos search → can't be scripted or styled. The on-device model is small, weaker than Claude at judging a story, but free and private.
- Possible later use: score thousands of previews locally before Claude chooses.

## Open
- Run a read-only check of the library: location coverage, preview sizes, Live Photo count, number of photos only in iCloud.
- Detecting chapters: what counts as a "base" (e.g. ≥ 3 weeks in one city) vs a trip (time away from the base).
- The rules for picking which photos tell a story.
- Write the 3 style briefs.

## Related files
- `BRIEF.md` — the brief that fed the variants (predates decisions 9–11)
- `variants/` — 5 variants; chosen: 2 Moments + 3 Story Director
- `commands.md` — how the commands and prompting feel
