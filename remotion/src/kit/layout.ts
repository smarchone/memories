// Composition helpers: where each photo goes. Pure maths, no rendering.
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

// split a list into k consecutive, near-equal groups
const split = <T,>(xs: T[], k: number): T[][] => {
  const out: T[][] = [];
  for (let i = 0; i < k; i++) out.push(xs.slice(Math.round((i * xs.length) / k), Math.round(((i + 1) * xs.length) / k)));
  return out.filter((r) => r.length);
};

// Justified rows grouped by orientation: rows hold 4–7 portraits or 2–4 landscapes, every row spans the
// full width, rows fill the height exactly (each photo trimmed by the small leftover factor).
export const justifiedRows = (tiles: Tile[], {width, height, gutter: g}: Box): Cell[] => {
  const W = width - 2 * g;
  const H = height - 2 * g;
  const portraits = tiles.filter((t) => t.a < 1);
  const landscapes = tiles.filter((t) => t.a >= 1);
  const rowH = (r: Tile[]) => (W - g * (r.length - 1)) / r.reduce((s, t) => s + t.a, 0);
  const counts = (n: number, lo: number, hi: number) =>
    n === 0 ? [0] : Array.from({length: n}, (_, i) => i + 1).filter((k) => n / k >= Math.min(lo, n) && n / k <= hi);
  let best: {rows: Tile[][]; f: number} | null = null;
  for (const rp of counts(portraits.length, 4, 7)) {
    for (const rl of counts(landscapes.length, 2, 4)) {
      const rows = [...(rp ? split(portraits, rp) : []), ...(rl ? split(landscapes, rl) : [])].sort((p, q) => p[0].nn - q[0].nn);
      const f = (H - g * (rows.length - 1)) / rows.reduce((s, r) => s + rowH(r), 0);
      if (!best || Math.abs(f - 1) < Math.abs(best.f - 1)) best = {rows, f};
    }
  }
  const cells: Cell[] = [];
  let y = g;
  for (const r of best!.rows) {
    const w0 = rowH(r);
    const h = w0 * best!.f;
    let x = g;
    for (const t of r) {
      cells.push({nn: t.nn, x, y, w: w0 * t.a, h});
      x += w0 * t.a + g;
    }
    y += h + g;
  }
  return cells;
};
