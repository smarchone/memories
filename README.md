# memories

**Turn 100 GB of iCloud photos into videos and posters worth sharing, without downloading the library.**

## The problem

Years of trips sit in iCloud: tens of thousands of photos, 100+ GB, almost none of it on your laptop. Sharing them means scrolling, downloading, picking, editing and arranging by hand. So nobody sees them.

## The idea

You don't need the photos to plan a memory. Your Mac already has everything else.

Photos keeps a **local database** of every picture, with a thumbnail, the date, the time zone, and Apple's own scene labels and quality scores. That's enough to find the trip, pick the best shots and preview the result **with zero downloads**. Only the final render fetches originals, and only the handful it uses.

```
"Nepal hiking, scenery only"
        │
        ▼
   pick  ──▶  edit  ──▶  compose  ──▶  preview (thumbnails, 0 MB)  ──▶  final (originals, if needed)
 storyboard    straighten,   grid or       you watch / look,
 you approve   crop, grade   timeline      say "go" or "swap 10"
```

Two outputs from one set of picks:
- **video**: a 16:9 story or a 9:16 Reel
- **poster**: a diary page, a scattered table of prints, a mosaic, or a no-words collage for blog posts

## How it works

| piece | job |
|---|---|
| **Claude Code skill** (`/memory`) | the director: reads your prompt, picks the story, writes the composition |
| **[osxphotos](https://github.com/RhetTbull/osxphotos)** | reads the Photos database (read-only) and fetches originals from iCloud when a final needs them |
| **Apple Vision** | on-device facts: horizon tilt to straighten photos, people detection |
| **[Remotion](https://remotion.dev)** | renders the video or poster from React; layouts use Flickr's [justified-layout](https://github.com/flickr/justified-layout) |

**Styles** are plain markdown in `.claude/skills/memory/styles/`. Each one decides how photos are edited (straighten, crop, grade, tilt) and composed (grid, scatter, timeline). Add a style by writing a page, not code.

**Your library is never modified.** Nothing in Photos or iCloud is deleted, moved or edited, and nothing is uploaded anywhere. See `CLAUDE.md`.

## Use it

**Needs:** macOS with iCloud Photos · [Claude Code](https://claude.com/claude-code) · Node · [uv](https://docs.astral.sh/uv/) · `pipx install osxphotos` (≥ 0.78) · Xcode command-line tools · Full Disk Access for your terminal.

```bash
cd remotion && npm install && cd ..
~/.local/pipx/venvs/osxphotos/bin/python tools/build_index.py   # one-time scan, a few minutes
claude
```

Then talk to it:

```
/memory "Rajasthan forts, no people"                   → storyboard of picks · say "go" or "swap 08"
/memory preview rajasthan-forts poster --style collage → poster from thumbnails, 0 MB
/memory preview rajasthan-forts video --format reel    → 30s Reel, 0 MB
/memory final rajasthan-forts video                    → 1080p, downloads only what it needs
```

| more | |
|---|---|
| `COMMANDS.md` | every command, option and style |
| `MENTAL_MODEL.md` | pick → edit → compose in one page |
| `RESEARCH.md` | what exists and why we built on it |
