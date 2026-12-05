// Kopiowanie tabel do Excela (polskie ustawienia regionalne).
// - komórki ze wzorami KaTeX → czytelny tekst ze źródła TeX (Y_t, Y*_t …)
// - liczby → przecinek dziesiętny, bez spacji tysięcy
// - ułamki „1/11” → formuła „=1/11” (inaczej Excel zrobi z nich daty)
// - do schowka idzie jednocześnie text/plain (TSV) i text/html (tabela), więc Excel trafia w komórki

function texToText(tex) {
  return tex
    .replace(/\\(mathbf|mathrm|text|textbf|operatorname)\{([^}]*)\}/g, '$2')
    .replace(/\{,\}/g, ',')
    .replace(/\\sim/g, '~').replace(/\\cdot/g, '·').replace(/\\(left|right)/g, '')
    .replace(/\\([a-zA-Z]+)/g, '$1')      // \chi → chi, \sigma → sigma
    .replace(/[{}]/g, '').replace(/\^\*/g, '*')
    .replace(/\s+/g, ' ').trim();
}

function cellText(cell) {
  const c = cell.cloneNode(true);
  c.querySelectorAll('.katex').forEach(k => {
    const tex = k.querySelector('annotation[encoding="application/x-tex"]')?.textContent || k.textContent;
    k.replaceWith(document.createTextNode(texToText(tex)));
  });
  return c.textContent.replace(/\s+/g, ' ').trim();
}

export function normalizeValue(s) {
  if (s === '' || s === '–' || s === '-' || s === '—') return '';
  const compact = s.replace(/[\s ]/g, '');
  // liczba: 12 | -3,5 | 0.095 | 2E-07 | 1.5e3
  if (/^[-+]?\d+([.,]\d+)?([eE][-+]?\d+)?%?$/.test(compact)) return compact.replace('.', ',');
  // ułamek 1/11 → formuła
  if (/^[-+]?\d+\/\d+$/.test(compact)) return '=' + compact;
  // rok skrócony '09 zostaw jako tekst
  return s;
}

export function tableMatrix(table) {
  return [...table.rows].map(r => [...r.cells].map(c => normalizeValue(cellText(c))));
}

const transpose = m => m[0].map((_, j) => m.map(r => r[j] ?? ''));

function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;'); }

export async function copyMatrix(m) {
  const tsv = m.map(r => r.join('\t')).join('\r\n');
  const html = '<table>' + m.map(r => '<tr>' + r.map(v => `<td>${esc(v)}</td>`).join('') + '</tr>').join('') + '</table>';
  try {
    if (window.ClipboardItem && navigator.clipboard?.write) {
      await navigator.clipboard.write([new ClipboardItem({
        'text/plain': new Blob([tsv], { type: 'text/plain' }),
        'text/html': new Blob([html], { type: 'text/html' }),
      })]);
      return true;
    }
    await navigator.clipboard.writeText(tsv);
    return true;
  } catch {
    // awaryjnie (np. brak uprawnień do schowka): zaznacz ukryte pole i execCommand
    const ta = Object.assign(document.createElement('textarea'), { value: tsv });
    ta.style.cssText = 'position:fixed;left:-9999px';
    document.body.appendChild(ta); ta.select();
    const ok = document.execCommand('copy'); ta.remove();
    return ok;
  }
}

// dodaje przyciski pod każdą tabelą w root
export function addExcelButtons(root, toast) {
  root.querySelectorAll('table').forEach(t => {
    let wrap = t.parentElement;
    if (!wrap.classList.contains('table-wrap')) {
      wrap = document.createElement('div'); wrap.className = 'table-wrap';
      t.parentNode.insertBefore(wrap, t); wrap.appendChild(t);
    }
    const m = tableMatrix(t);
    const wide = m[0] && m[0].length > m.length; // dane ułożone wierszami (np. lata w poziomie)
    const bar = document.createElement('div'); bar.className = 'copy-bar';
    const mk = (label, title, fn) => {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'btn sm ghost'; b.textContent = label; b.title = title;
      b.onclick = async () => {
        const ok = await copyMatrix(fn());
        toast(ok ? 'Skopiowano – wklej w Excelu (Ctrl+V)' : 'Nie udało się skopiować – zaznacz tabelę ręcznie');
      };
      bar.appendChild(b);
    };
    mk('📋 Kopiuj do Excela', 'Kopiuje tabelę tak, jak jest wyświetlona', () => m);
    if (wide) mk('↕️ Kopiuj jako kolumny', 'Zamienia wiersze z kolumnami – wygodne do REGLINP i wykresów', () => transpose(m));
    wrap.after(bar);
  });
}
