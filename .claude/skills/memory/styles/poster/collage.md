# Style · collage (poster)

As many photos as possible, as little empty space as possible, no words. For blog posts and articles.

- **No text at all:** no title, labels, dates or sign-off. The blog post around it carries the words.
- **Photos:** 20–40 Picks (more is better, as long as each tile stays ≥ ~250px on its short side at the final size). Story order, left to right, top to bottom.
- **Layout: uniform grid.** Every photo is cropped to one tile shape in a regular grid with no empty cells:
  1. Use only grids where cols × rows = the number of photos (e.g. 25 = 5×5, 30 = 6×5).
  2. Of those, pick the one whose tile shape is closest to the typical (median) photo shape, so most photos are barely cropped.
  3. Crop each photo to its tile (cover, centred; never through a face). Landscapes in a portrait grid lose their sides, so prefer portraits and drop the weakest wide shots.
  If the count has no good grid (e.g. 29), adjust the photo count on the storyboard before rendering.
  `--grid rows` (optional): rows grouped by orientation, 4–7 portraits or 2–4 landscapes per row, each row full width, rows filling the height. Better when there are many landscapes.
- **Gutters:** 0.4% of the width (≈8px at 2160), white `#ffffff` on light pages, or `#111` with `--dark`. No outer margin beyond one gutter.
- **No borders, shadows, grain or rotation.** The photos are the whole design.
- **Formats:** any poster format. Square and portrait work inline in a post; print needs originals. For a full-width blog header, ask for a wide canvas.

## Composition & edits (kit)
- **Composition:** `uniformGrid(tiles, box)` (`--grid rows` → `justifiedRows`), gutter 0.4% of the width, white background.
- **Edits:** straighten with the reviewed tilt Facts (`<Photo edits={{rotate}}/>`) · crop around the subject when known · no grade.
