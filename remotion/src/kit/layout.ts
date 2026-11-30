// Composition helpers: where each photo goes. Pure maths, no rendering.
import justifiedLayout from 'justified-layout';
// Shared by every memory's composition; fix bugs here, not in copies.

export type Tile = {nn: number; a: number}; // a = width / height
export type Cell = {nn: number; x: number; y: number; w: number; h: number};
export type Box = {width: number; height: number; gutter: number};

export const tilesFromSizes = (sizes: [number, number][]): Tile[] => sizes.map(([w, h], i) => ({nn: i + 1, a: w / h}));

// Uniform grid: cols × rows = tile count exactly (no empty cells); picks the grid whose cell shape
// is closest to the median photo shape. Outer margin = one gutter.
export const uniformGrid = (tiles: Tile[], {width, height, gutter: g}: Box, cols?: number): Cell[] => {
  const n = tiles.length;
  const median = [...tiles].sort((p, q) => p.a - q.a)[Math.floor(n / 2)].a;
  let best = {cols: cols ?? 1, rows: Math.ceil(n / (cols ?? 1)), err: Infinity};
  if (!cols) {
    for (let c = 2; c <= 12; c++) {
      if (n % c) continue;
      const r = n / c;
      const a = (width - g * (c + 1)) / c / ((height - g * (r + 1)) / r);
      const err = Math.abs(Math.log(a / median));
      if (err < best.err) best = {cols: c, rows: r, err};
    }
  }
  const w = (width - g * (best.cols + 1)) / best.cols;
  const h = (height - g * (best.rows + 1)) / best.rows;
  return tiles.map((t, i) => ({nn: t.nn, x: g + (i % best.cols) * (w + g), y: g + Math.floor(i / best.cols) * (h + g), w, h}));
};

// Justified rows grouped by orientation (portrait rows and landscape rows), using Flickr's justified-layout
// for the row breaking. Every row spans the full width; the shared target row height is searched so the
// rows fill the height, then a small leftover factor trims each photo so the fit is exact.
type Row = {tiles: Tile[]; widths: number[]; xs: number[]; h: number; top: number};

const flickrRows = (tiles: Tile[], width: number, g: number, target: number): Row[] => {
  if (!tiles.length) return [];
  const {boxes} = justifiedLayout(
    tiles.map((t) => t.a),
    {containerWidth: width, containerPadding: g, boxSpacing: g, targetRowHeight: target, targetRowHeightTolerance: 0.25, widowLayoutStyle: 'justify'},
  );
  const rows: Row[] = [];
  boxes.forEach((b, i) => {
    const last = rows[rows.length - 1];
    if (last && Math.abs(last.top - b.top) < 0.5) {
      last.tiles.push(tiles[i]); last.widths.push(b.width); last.xs.push(b.left);
    } else rows.push({tiles: [tiles[i]], widths: [b.width], xs: [b.left], h: b.height, top: b.top});
  });
  return rows;
};

export const justifiedRows = (tiles: Tile[], {width, height, gutter: g}: Box): Cell[] => {
  const portraits = tiles.filter((t) => t.a < 1);
  const landscapes = tiles.filter((t) => t.a >= 1);
  const build = (target: number) => {
    const rows = [...flickrRows(portraits, width, g, target), ...flickrRows(landscapes, width, g, target)].sort(
      (p, q) => p.tiles[0].nn - q.tiles[0].nn, // story order by each row's first photo
    );
    const f = (height - g * (rows.length + 1)) / rows.reduce((s, r) => s + r.h, 0);
    return {rows, f};
  };
  let best = build(height / 4);
  for (let target = 120; target <= height / 2; target += 10) {
    const b = build(target);
    if (Math.abs(b.f - 1) < Math.abs(best.f - 1)) best = b;
  }
  const cells: Cell[] = [];
  let y = g;
  for (const r of best.rows) {
    const h = r.h * best.f;
    r.tiles.forEach((t, i) => cells.push({nn: t.nn, x: r.xs[i], y, w: r.widths[i], h}));
    y += h + g;
  }
  return cells;
};
