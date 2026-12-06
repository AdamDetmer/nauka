// Proste wykresy wpisane w notatki jako blok ```chart z JSON-em → SVG (bez obrazków i bibliotek).
//
// ```chart
// {
//   "title": "Koszty operacyjne",
//   "type": "line",                       // "line" (domyślnie) albo "bar"
//   "x": { "label": "okres", "values": [1, 2, 3, 4] },
//   "y": { "label": "tys. zł", "min": 0, "max": 450 },   // min/max opcjonalne
//   "split": { "after": 3, "left": "dane", "right": "prognozy" },  // opcjonalny podział osi X
//   "series": [
//     { "name": "dane", "values": [220.1, 252.1, 265.4, null], "color": "text" },
//     { "name": "prognoza", "values": [null, null, 265.4, 278.7], "color": "orange", "dash": true }
//   ]
// }
// ```
// Kolory: blue, orange, gray, yellow, green, red, purple, teal, text albo dowolny #hex.
// null w "values" = brak punktu (przerwa w linii).

const COLORS = {
  blue: '#3b82f6', orange: '#f97316', gray: '#8b93a5', yellow: '#eab308', green: '#16a34a',
  red: '#dc2626', purple: '#8b5cf6', teal: '#0d9488', text: 'var(--text)',
};
const AUTO = ['blue', 'orange', 'gray', 'yellow', 'green', 'purple', 'teal', 'red'];

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const num = v => (Math.round(v * 1000) / 1000).toString().replace('.', ',');

function niceStep(range, target = 6) {
  const raw = range / target, p = Math.pow(10, Math.floor(Math.log10(raw)));
  const f = raw / p;
  return (f <= 1 ? 1 : f <= 2 ? 2 : f <= 2.5 ? 2.5 : f <= 5 ? 5 : 10) * p;
}

export function renderChart(src) {
  let c;
  try { c = JSON.parse(src); }
  catch (e) { return `<pre class="chart-error">Błąd w definicji wykresu: ${esc(e.message)}</pre>`; }

  const xs = c.x?.values || [];
  const series = (c.series || []).map((s, i) => ({
    ...s, color: COLORS[s.color] || s.color || COLORS[AUTO[i % AUTO.length]],
  }));
  const all = series.flatMap(s => s.values.filter(v => v != null));
  if (!xs.length || !all.length) return `<pre class="chart-error">Wykres bez danych.</pre>`;
  const isBar = c.type === 'bar';

  let lo = c.y?.min ?? Math.min(...all, isBar ? 0 : Infinity);
  let hi = c.y?.max ?? Math.max(...all);
  if (lo === hi) { lo -= 1; hi += 1; }
  const step = c.y?.step ?? niceStep(hi - lo);
  if (c.y?.min == null) lo = Math.floor(lo / step) * step;
  if (c.y?.max == null) hi = Math.ceil(hi / step) * step;

  const W = 640, H = 320, L = 56, R = 16, T = c.title ? 34 : 14, B = c.x?.label ? 50 : 34;
  const pw = W - L - R, ph = H - T - B, n = xs.length;
  const band = pw / n;                                   // każda kategoria X ma swój „pas”
  const X = i => L + band * (i + 0.5);
  const Y = v => T + ph - (v - lo) / (hi - lo) * ph;

  const g = [];
  // siatka + oś Y
  for (let v = lo; v <= hi + step / 1e6; v += step) {
    g.push(`<line x1="${L}" x2="${W - R}" y1="${Y(v)}" y2="${Y(v)}" class="ch-grid"/>`,
      `<text x="${L - 8}" y="${Y(v) + 4}" text-anchor="end" class="ch-tick">${num(v)}</text>`);
  }
  // podział dane | prognozy
  if (c.split?.after != null) {
    const k = xs.indexOf(c.split.after);
    if (k >= 0 && k < n - 1) {
      const sx = L + band * (k + 1);
      g.push(`<rect x="${sx}" y="${T}" width="${W - R - sx}" height="${ph}" class="ch-band"/>`,
        `<line x1="${sx}" x2="${sx}" y1="${T}" y2="${T + ph}" class="ch-split"/>`);
      if (c.split.left) g.push(`<text x="${sx - 6}" y="${T + 14}" text-anchor="end" class="ch-note">${esc(c.split.left)}</text>`);
      if (c.split.right) g.push(`<text x="${sx + 6}" y="${T + 14}" class="ch-note">${esc(c.split.right)}</text>`);
    }
  }
  // oś X
  g.push(`<line x1="${L}" x2="${W - R}" y1="${T + ph}" y2="${T + ph}" class="ch-axis"/>`);
  xs.forEach((x, i) => g.push(`<text x="${X(i)}" y="${T + ph + 18}" text-anchor="middle" class="ch-tick">${esc(x)}</text>`));
  if (c.x?.label) g.push(`<text x="${L + pw / 2}" y="${H - 8}" text-anchor="middle" class="ch-label">${esc(c.x.label)}</text>`);
  if (c.y?.label) g.push(`<text transform="translate(14 ${T + ph / 2}) rotate(-90)" text-anchor="middle" class="ch-label">${esc(c.y.label)}</text>`);
  if (c.title) g.push(`<text x="${L}" y="20" class="ch-title">${esc(c.title)}</text>`);

  // dane
  const tip = (s, i, v) => `<title>${esc(s.name ? s.name + ' – ' : '')}${esc(xs[i])}: ${num(v)}</title>`;
  if (isBar) {
    const k = series.length, bw = band * 0.8 / k;
    series.forEach((s, si) => s.values.forEach((v, i) => {
      if (v == null) return;
      const x = L + band * i + band * 0.1 + bw * si, y0 = Y(Math.max(lo, Math.min(0, hi))), y = Y(v);
      g.push(`<rect x="${x}" y="${Math.min(y, y0)}" width="${bw - 2}" height="${Math.abs(y0 - y)}" fill="${s.color}" rx="2">${tip(s, i, v)}</rect>`);
    }));
  } else {
    series.forEach(s => {
      let d = '', pen = false;
      s.values.forEach((v, i) => {
        if (v == null) { pen = false; return; }
        d += `${pen ? 'L' : 'M'}${X(i).toFixed(1)} ${Y(v).toFixed(1)} `; pen = true;
      });
      g.push(`<path d="${d}" fill="none" stroke="${s.color}" stroke-width="2.5" stroke-linejoin="round"${s.dash ? ' stroke-dasharray="7 5"' : ''}/>`);
      s.values.forEach((v, i) => {
        if (v == null) return;
        g.push(`<circle cx="${X(i)}" cy="${Y(v)}" r="${s.points === false ? 0 : 4}" fill="${s.color}" class="ch-pt">${tip(s, i, v)}</circle>`);
        if (s.labels) g.push(`<text x="${X(i)}" y="${Y(v) - 9}" text-anchor="middle" class="ch-val" fill="${s.color}">${num(v)}</text>`);
      });
    });
  }

  const legend = series.filter(s => s.name).map(s =>
    `<span><i style="background:${s.color}"${s.dash ? ' class="dash"' : ''}></i>${esc(s.name)}</span>`).join('');
  return `<figure class="chart"><svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(c.title || 'wykres')}">${g.join('')}</svg>` +
    (legend ? `<figcaption class="ch-legend">${legend}</figcaption>` : '') + `</figure>`;
}
