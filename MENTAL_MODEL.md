# Mental model · memories

**pick → edit → compose.** Pick the photos (the storyboard you approve), edit each one inside its frame, then compose them in space (poster) or time (video). The style decides how to edit and compose. Rendering just turns it into a file.

Photos in, memories out. A **memory** is one set of **picks** from your Photos library, made into a **video**, a **poster** or both, in a **style**.

```
Photos library (read-only)
   │  build_index.py (once)
   ▼
index ──▶ trips.md (when / where: trips and chapters)
   │
   │  "/memory <prompt>"
   ▼
candidates ─▶ picks ─▶ STORYBOARD ──"go"──▶ facts ─▶ image edits ─▶ composition ─▶ preview ─▶ final
 (~200)       (one set)  (you approve)       (measured   (per photo,     (space or      (thumbnails, (originals
                                              once)       from style)     time)          0 MB)        if needed)
```

## The four ideas

**1 · The library is read-only.** Nothing is ever deleted, moved or edited in Photos or iCloud. We read metadata, copy thumbnails, and (only for a final) ask Photos to download originals, which adds files and never removes any.

**2 · One memory = one set of picks.** The storyboard *is* the picks. The poster uses all of them; the video uses all of them or skips some for length, never others. An edit changes the picks once, and both outputs follow.

**3 · Every output is image edits + composition.**

| | image edits (inside one photo's frame) | composition (placing photos) |
|---|---|---|
| poster | straighten, focal crop, grade, deliberate tilt | **space**: grid, rows, scatter, header |
| video | the same, plus animated zoom / pan | **time**: order, duration, holds, transitions, titles |

Edits use **facts**: properties of a photo measured once per memory (tilt now; subject and light later). A style decides what to do with them. Collage straightens; table ignores tilt and adds its own.

**4 · Taste in the skill, mechanisms in the kit, each memory written fresh.**

| layer | where | holds |
|---|---|---|
| **what** (taste) | `.agents/skills/memory/styles/{video,poster}/*.md` | each style's composition + edits, in words and numbers |
| **how** (mechanism) | `remotion/src/kit/` | `layout.ts` (uniformGrid, justifiedRows) · `Photo.tsx` (clip, rotate + cover-zoom, focus, grade, zoom, pan) |
| **this memory** | `remotion/memories/<slug>/` | `picks.md` + `Video.tsx` / `Poster.tsx`, written fresh from the style, built from the kit |

## The steps you see

| step | you get | downloads |
|---|---|---|
| `/memory "<prompt>"` | storyboard: picks in order, numbered | none |
| "go" or changes | ("swap 10", "drop 02", "no people") | none |
| `/memory preview <slug> video\|poster` | low-res video or poster from thumbnails | none |
| `/memory final <slug> video\|poster` | full size; `mixed` fetches only soft shots, `full` all | asks if > 200MB |

## Styles

| video | poster |
|---|---|
| **journal** (default), polaroid, montage | **diary** (default), table, mosaic, collage (no words, uniform grid) |

## Where things live

```
.cache/                        local, never committed
  index.jsonl                  one row per photo in the library
  trips/                       trip proposal + one contact sheet per stretch (→ trips.md)
  runs/<slug>/                 candidates, numbered sheets, storyboard, close-ups, staged.json, tilt.json, stills
remotion/
  src/  (committed)            index.ts · Root.tsx · kit/
  memories/<slug>/  (local)      picks.md · Video.tsx · Poster.tsx · v1/ v2/ (earlier versions)
  public/<slug>/  (local)      preview/ (thumbnail copies) · final/ (originals, only after a final)
  out/  (local)                <slug>-preview.mp4 · <slug>-poster-preview.jpg · finals
tools/                         build_index · propose_trips · contact_sheets · candidates · sheet · storyboard · closeup · stage · tilt
.signals/                      decisions (CEO / PM / Architect) and vocab
```

## Checks that protect you
- **Storyboard first:** nothing renders until you say "go".
- **Close-up check** for "no people": the storyboard and Apple's labels miss small figures.
- **Tilt review:** each suggested rotation is seen before and after; perspective and hillsides fool the detector.
- **Test frames** before every render: black edges, cut faces, text over the subject.
- **Download approval** over ~200MB.

More detail: `COMMANDS.md` (commands and options), `.agents/skills/memory/SKILL.md` (the steps), `.signals/` (why each decision was made).
