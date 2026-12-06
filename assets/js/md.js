// Markdown + LaTeX ($...$, $$...$$) → HTML.
// Matematykę wycinamy przed markdownem (żeby _ * | \ nie były psute) i wstawiamy z powrotem jako KaTeX.

import { renderChart } from './charts.js';

const PH = (i) => `⟦M${i}⟧`;

export function renderMarkdown(src, { inline = false } = {}) {
  if (!src) return '';
  // ```chart … ``` → SVG (wycinamy przed matematyką i markdownem)
  const charts = [];
  src = src.replace(/^```chart[^\n]*\n([\s\S]*?)^```[ \t\r]*$/gm, (_, body) => {
    charts.push(renderChart(body)); return `\n\n⟦C${charts.length - 1}⟧\n\n`;
  });
  const maths = [];
  // $$ ... $$ (również wieloliniowe)
  src = src.replace(/\$\$([\s\S]+?)\$\$/g, (_, t) => { maths.push({ t, d: true }); return PH(maths.length - 1); });
  // $ ... $ (w jednej linii)
  src = src.replace(/(^|[^\\])\$(?!\s)((?:\\\$|[^$\n])+?)\$/g, (_, pre, t) => {
    maths.push({ t, d: false }); return pre + PH(maths.length - 1);
  });
  let html = inline ? marked.parseInline(src) : marked.parse(src, { gfm: true, breaks: false });
  html = html.replace(/⟦M(\d+)⟧/g, (_, i) => {
    const m = maths[+i];
    try { return katex.renderToString(m.t, { displayMode: m.d, throwOnError: false, strict: 'ignore' }); }
    catch { return `<code>${m.t}</code>`; }
  });
  html = html.replace(/(?:<p>)?⟦C(\d+)⟧(?:<\/p>)?/g, (_, i) => charts[+i]);
  return html;
}

export function slugify(s) {
  return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ł/g, 'l')
    .replace(/<[^>]+>/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60);
}

export function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}
