# memories

Photo memories (videos and posters) made from the Mac Photos library with osxphotos, Apple Vision and agent-written Remotion code.
Instructions for every coding agent, Claude Code included. Skills live in `.agents/skills/` (`memories` plus the official Remotion skills); `.claude/skills/` holds symlinks to them.
Decisions live in `.signals/` (run `/signals ctx <task>` before building). Background: `RESEARCH.md`, `COMMANDS.md`, `library-check.md`, `trips.md`.

## The Photos library is read-only. No exceptions.

Source = `~/Pictures/Photos Library.photoslibrary` and everything in iCloud Photos.

**Never delete, move, edit or re-import anything in the source.** That covers photos, videos, Live Photo clips, albums, keywords, people, places, dates, favorites and the database.

Allowed (read-only):
- `osxphotos` Python API: `PhotosDB()`, `photos()`, reading `PhotoInfo` fields.
- `osxphotos query`, `info`, `list`, `dump`, `inspect`, `places`, `labels`, `persons`, `albums`, `keywords`.
- `osxphotos export <dest>` where `<dest>` is inside this project (e.g. `remotion/public/<slug>/`, `.cache/`). Reading derivatives directly from `resources/derivatives/` is fine.
- `sqlite3` only as `"file:<path>/Photos.sqlite?mode=ro&immutable=1"`.

Allowed with a guard:
- `osxphotos export --download-missing [--use-photokit]`. This makes Photos download originals from iCloud into the library: it adds data and changes nothing else. Use it only for Picks, and ask first when the fetch is over ~200MB.

Forbidden (they write to the library or iCloud):
- osxphotos: `import`, `batch-edit`, `timewarp`, `push-exif`, `add-locations`, `sync`, `orphans --delete`, `uuid --set`, `compare --sync`, `exiftool` writing back, and any option that adds to albums or sets keywords/favorites/titles in Photos (`--add-to-album`, `--add-exported-to-album`, `--post-command` that touches the library).
- `export --cleanup` anywhere except an export folder that we created inside this project.
- Any `rm`, `mv`, `cp` onto, `sqlite3` write, or `touch` inside `~/Pictures/Photos Library.photoslibrary`.
- PhotoKit change requests (`PHAssetChangeRequest`, `PHAssetCollectionChangeRequest`, delete/edit APIs) and AppleScript/Shortcuts that modify Photos.
- Opening the library with any tool that "repairs" or migrates it.

If a task seems to need a write to the source, stop and ask. Don't look for a workaround.

## Local-first
- Drafts and contact sheets use local previews only (no download).
- Photos never leave the Mac to any outside hosting or editing service.
- `.cache/` (index, contact sheets) and render outputs hold personal photos and metadata. They are gitignored and must never be committed or published.

## Layout
- `tools/` — `build_index.py` (osxphotos venv python), `propose_trips.py`, `contact_sheets.py` (`uv run --with pillow`)
- `.cache/index.jsonl` — one row per photo: uuid, date, tz, labels, score, live, movie, screenshot, missing, preview
- osxphotos ≥ 0.78 (needed for macOS 26), installed any way; `python3 tools/build_index.py` finds it
