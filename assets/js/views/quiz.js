import * as store from '../store.js';
import { addExcelButtons } from '../excel.js';
import { renderMarkdown, escapeHtml as esc } from '../md.js';

let session = null; // bieżąca sesja testu (w pamięci)

const TYPE_LABEL = { single: 'jednokrotny wybór', multi: 'wielokrotny wybór', numeric: 'obliczeniowe' };

// ---------- ocena odpowiedzi ----------
function parseNum(s) {
  if (s == null) return NaN;
  s = String(s).trim().replace(/\s/g, '').replace(',', '.');
  if (s.endsWith('%')) s = s.slice(0, -1);
  return s === '' ? NaN : Number(s);
}

// Odpowiedź liczbowa jest zaliczana, jeśli zgadza się z wynikiem do 2 cyfr znaczących
// (np. 0,098883 → wystarczy 0,099; 14,05474 → wystarczy 14; 446,63 → wystarczy 450).
const SIG_DIGITS = 2;
function sigTol(x) {
  if (!x) return 0.0015;
  const unit = Math.pow(10, Math.floor(Math.log10(Math.abs(x))) - (SIG_DIGITS - 1));
  return unit / 2 * 1.0001; // pół jednostki ostatniej cyfry znaczącej (+ zapas na błąd zaokrągleń)
}

function numOk(a, raw) {
  const v = parseNum(raw);
  if (isNaN(v)) return false;
  return [a.value, ...(a.alts || [])].some(x => Math.abs(v - x) <= Math.max(a.tol ?? 0, sigTol(x)));
}

export function scoreQuestion(q, resp) {
  if (!resp) return 0;
  if (q.type === 'single') return resp.sel?.[0] === q.correct[0] ? 1 : 0;
  if (q.type === 'multi') {
    // jak w Moodle: każda dobra opcja +1/k, każda zła −1/k, minimum 0
    const k = q.correct.length;
    const sel = resp.sel || [];
    const good = sel.filter(i => q.correct.includes(i)).length;
    const bad = sel.length - good;
    return Math.max(0, (good - bad) / k);
  }
  if (q.type === 'numeric') {
    const ok = q.answers.filter((a, i) => numOk(a, resp.vals?.[i])).length;
    return ok / q.answers.length;
  }
  return 0;
}

function fmt(n) {
  return String(Number(Number(n).toFixed(4))).replace('.', ',');
}

// ---------- konfiguracja ----------
export function renderQuizSetup(ctx, subj, params) {
  ctx.setCrumbs([{ label: 'Przedmioty', href: '#/' }, { label: subj.title, href: `#/s/${subj.id}` }, { label: 'Test' }]);
  const lectures = subj.sectionList.filter(s => subj.questions.some(q => q.lecture === s.id));
  const pre = params.get('lecture');
  const mode = params.get('mode') || 'learn';
  const source = params.get('source') || 'all';
  const only = params.get('only') || 'all';

  ctx.app.innerHTML = `
  <h1 class="page-title">✍️ Test – ${esc(subj.title)}</h1>
  <form id="setup" class="card setup">
    <div class="field"><label>Tryb</label>
      <div class="seg">
        <label><input type="radio" name="mode" value="learn" ${mode === 'learn' ? 'checked' : ''}><span>🧠 Nauka<small>odpowiedź i wyjaśnienie od razu</small></span></label>
        <label><input type="radio" name="mode" value="exam" ${mode === 'exam' ? 'checked' : ''}><span>🎓 Kolokwium<small>wynik dopiero na końcu</small></span></label>
      </div>
    </div>
    <div class="field"><label>Wykłady</label>
      <div class="chips">
        ${lectures.map(s => {
          const n = subj.questions.filter(q => q.lecture === s.id).length;
          return `<label class="chip"><input type="checkbox" name="lec" value="${s.id}" ${!pre || pre === s.id ? 'checked' : ''}><span>${esc(s.short || s.title)} <small>${n}</small></span></label>`;
        }).join('')}
      </div>
      <div class="small"><a href="#" id="all">zaznacz wszystkie</a> · <a href="#" id="none">odznacz</a></div>
    </div>
    <div class="field"><label>Źródło zadań</label>
      <select name="source" class="input">
        <option value="all" ${source === 'all' ? 'selected' : ''}>Wszystkie</option>
        <option value="exam" ${source === 'exam' ? 'selected' : ''}>Tylko z kolokwiów/egzaminów</option>
        <option value="variant" ${source === 'variant' ? 'selected' : ''}>Tylko dodatkowe warianty</option>
      </select>
    </div>
    <div class="field"><label>Które pytania</label>
      <select name="only" class="input">
        <option value="all" ${only === 'all' ? 'selected' : ''}>Wszystkie</option>
        <option value="new" ${only === 'new' ? 'selected' : ''}>Jeszcze nie rozwiązywane</option>
        <option value="wrong" ${only === 'wrong' ? 'selected' : ''}>Ostatnio źle / częściowo</option>
      </select>
    </div>
    <div class="field"><label>Typ</label>
      <select name="qtype" class="input">
        <option value="all">Wszystkie</option>
        <option value="closed">Tylko zamknięte (teoria)</option>
        <option value="numeric">Tylko obliczeniowe</option>
      </select>
    </div>
    <div class="field"><label>Liczba pytań</label>
      <input type="number" name="count" class="input" min="1" value="${mode === 'exam' ? 15 : 20}">
      <label class="check"><input type="checkbox" name="shuffle" checked> losowa kolejność</label>
    </div>
    <div class="row gap"><button class="btn primary lg">Start →</button><span id="avail" class="muted"></span></div>
  </form>`;

  const form = document.getElementById('setup');
  const pick = () => {
    const fd = new FormData(form);
    const lecs = fd.getAll('lec');
    const p = store.subjectProgress(subj.id);
    return subj.questions.filter(q =>
      lecs.includes(q.lecture) &&
      (fd.get('source') === 'all' || (fd.get('source') === 'exam') === (q.source?.type === 'exam')) &&
      (fd.get('qtype') === 'all' || (fd.get('qtype') === 'numeric') === (q.type === 'numeric')) &&
      (fd.get('only') === 'all' ||
        (fd.get('only') === 'new' && !p.answers[q.id]) ||
        (fd.get('only') === 'wrong' && p.answers[q.id] && p.answers[q.id].last < 0.99)));
  };
  const upd = () => { document.getElementById('avail').textContent = `Dostępnych pytań: ${pick().length}`; };
  form.onchange = upd; upd();
  document.getElementById('all').onclick = e => { e.preventDefault(); form.querySelectorAll('[name=lec]').forEach(c => c.checked = true); upd(); };
  document.getElementById('none').onclick = e => { e.preventDefault(); form.querySelectorAll('[name=lec]').forEach(c => c.checked = false); upd(); };
  form.onsubmit = e => {
    e.preventDefault();
    const fd = new FormData(form);
    let qs = pick();
    if (!qs.length) return ctx.toast('Brak pytań dla tych filtrów');
    if (fd.get('shuffle')) qs = qs.map(q => [Math.random(), q]).sort((a, b) => a[0] - b[0]).map(x => x[1]);
    qs = qs.slice(0, Math.max(1, +fd.get('count') || qs.length));
    session = {
      mode: fd.get('mode'), qs, i: 0, resp: {}, checked: {}, startedAt: Date.now(),
      order: Object.fromEntries(qs.map(q => [q.id, q.options ? shuffleIdx(q.options.length, q.keepOrder) : null])),
    };
    ctx.go(`#/s/${subj.id}/quiz/run`);
  };
}

function shuffleIdx(n, keep) {
  const a = [...Array(n).keys()];
  if (keep) return a;
  for (let i = n - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  return a;
}

// ---------- przebieg ----------
export function renderQuizRun(ctx, subj) {
  if (!session) return ctx.go(`#/s/${subj.id}/quiz`);
  ctx.setCrumbs([{ label: 'Przedmioty', href: '#/' }, { label: subj.title, href: `#/s/${subj.id}` },
    { label: 'Test', href: `#/s/${subj.id}/quiz` }, { label: session.mode === 'exam' ? 'Kolokwium' : 'Nauka' }]);
  if (session.finished) return renderResults(ctx, subj);
  const s = session;
  const q = s.qs[s.i];
  const resp = s.resp[q.id] || {};
  const checked = s.mode === 'learn' && s.checked[q.id];
  const lec = subj.sectionList.find(x => x.id === q.lecture);
  const L = 'ABCDEFGH';

  let body = '';
  if (q.type === 'numeric') {
    body = `<div class="num-answers">${q.answers.map((a, i) => {
      const v = resp.vals?.[i] ?? '';
      let state = '';
      if (checked) {
        state = numOk(a, v) ? 'ok' : 'bad';
      }
      return `<label class="num ${state}"><span>${renderMarkdown(a.label || 'Odpowiedź', { inline: true })}</span>
        <input class="input" data-i="${i}" inputmode="decimal" value="${esc(v)}" ${checked ? 'disabled' : ''} placeholder="np. 12,345">
        ${a.unit ? `<em>${esc(a.unit)}</em>` : ''}
        ${checked ? `<span class="sol">✔ ${fmt(a.value)}${a.alts ? ` <small>(też: ${a.alts.map(fmt).join('; ')})</small>` : ''}</span>` : ''}</label>`;
    }).join('')}<p class="muted num-hint">Wynik sprawdzany do 2 cyfr znaczących.</p></div>`;
  } else {
    const order = s.order[q.id];
    body = `<div class="options">${order.map((oi, k) => {
      const sel = (resp.sel || []).includes(oi);
      let state = '';
      if (checked) state = q.correct.includes(oi) ? (sel ? 'ok' : 'missed') : (sel ? 'bad' : '');
      return `<label class="opt ${sel ? 'sel' : ''} ${state}">
        <input type="${q.type === 'single' ? 'radio' : 'checkbox'}" name="opt" value="${oi}" ${sel ? 'checked' : ''} ${checked ? 'disabled' : ''}>
        <span class="letter">${L[k]}</span><span class="otext">${renderMarkdown(q.options[oi], { inline: true })}</span></label>`;
    }).join('')}</div>`;
  }

  const score = checked ? scoreQuestion(q, resp) : null;
  const srcBadge = q.source?.type === 'exam'
    ? `<span class="pill exam">📝 ${esc(q.source.label || 'egzamin')}</span>`
    : `<span class="pill var">🧪 wariant</span>`;

  ctx.app.innerHTML = `
  <div class="quiz">
    <div class="quiz-top">
      <div class="progress"><span style="width:${100 * (s.i + 1) / s.qs.length}%"></span></div>
      <div class="dots">${s.qs.map((x, k) => {
        let c = k === s.i ? 'cur' : '';
        if (s.mode === 'learn' && s.checked[x.id]) c += scoreQuestion(x, s.resp[x.id]) >= 0.99 ? ' ok' : ' bad';
        else if (s.resp[x.id]) c += ' done';
        return `<button class="dot ${c}" data-k="${k}">${k + 1}</button>`;
      }).join('')}</div>
    </div>
    <div class="qcard card">
      <div class="qmeta">
        <span class="qnum">Pytanie ${s.i + 1}/${s.qs.length}</span>
        ${srcBadge}
        <a class="pill lec" href="#/s/${subj.id}/notes/${q.lecture}" target="_blank" title="Otwórz notatki w nowej karcie">📖 ${esc(lec?.short || q.lecture)}</a>
        ${q.topic ? `<span class="pill">${esc(q.topic)}</span>` : ''}
        <span class="pill ghost">${TYPE_LABEL[q.type]}${q.type === 'multi' ? ' – można kilka' : ''}</span>
        ${q.points ? `<span class="pill ghost">${q.points} pkt</span>` : ''}
      </div>
      <div class="qtext md">${renderMarkdown(q.text)}</div>
      ${body}
      ${checked ? `
        <div class="feedback ${score >= 0.99 ? 'ok' : score > 0 ? 'part' : 'bad'}">
          <b>${score >= 0.99 ? '✔ Dobrze!' : score > 0 ? `≈ Częściowo (${score.toFixed(2).replace('.', ',')} pkt)` : '✘ Źle'}</b>
          ${q.type !== 'numeric' ? `<span>Poprawne: ${s.order[q.id].map((oi, k) => q.correct.includes(oi) ? L[k] : null).filter(Boolean).join(', ')}</span>` : ''}
        </div>
        ${q.explanation ? `<div class="explain md"><div class="explain-head">💡 Wyjaśnienie</div>${renderMarkdown(q.explanation)}</div>` : ''}
        ${q.note ? `<div class="note small">⚠️ ${renderMarkdown(q.note, { inline: true })}</div>` : ''}` : ''}
      <div class="qnav row gap wrap">
        <button class="btn" id="prev" ${s.i === 0 ? 'disabled' : ''}>← Poprzednie</button>
        <span class="grow"></span>
        ${s.mode === 'learn' && !checked ? `<button class="btn primary" id="check">Sprawdź</button>` : ''}
        ${s.i < s.qs.length - 1
          ? `<button class="btn ${s.mode === 'learn' && !checked ? '' : 'primary'}" id="next">Dalej →</button>`
          : `<button class="btn primary" id="finish">Zakończ i pokaż wynik</button>`}
      </div>
    </div>
  </div>`;

  enhanceTables(ctx.app.querySelector('.qtext'), ctx);

  const save = () => {
    if (checked) return;
    if (q.type === 'numeric') {
      s.resp[q.id] = { vals: [...ctx.app.querySelectorAll('.num-answers input')].map(i => i.value) };
    } else {
      s.resp[q.id] = { sel: [...ctx.app.querySelectorAll('input[name=opt]:checked')].map(i => +i.value) };
    }
  };
  ctx.app.querySelectorAll('input[name=opt]').forEach(i => i.onchange = () => {
    save();
    ctx.app.querySelectorAll('.opt').forEach(l => l.classList.toggle('sel', l.querySelector('input').checked));
  });
  ctx.app.querySelectorAll('.num-answers input').forEach(i => {
    i.oninput = save;
    i.onkeydown = e => {
      if (e.key !== 'Enter') return;
      e.preventDefault(); save();
      (document.getElementById('check') || document.getElementById('next') || document.getElementById('finish'))?.click();
    };
  });
  const goTo = k => { save(); s.i = k; renderQuizRun(ctx, subj); window.scrollTo(0, 0); };
  ctx.app.querySelectorAll('.dot').forEach(d => d.onclick = () => goTo(+d.dataset.k));
  document.getElementById('prev').onclick = () => goTo(s.i - 1);
  const nx = document.getElementById('next'); if (nx) nx.onclick = () => goTo(s.i + 1);
  const ck = document.getElementById('check');
  if (ck) ck.onclick = () => {
    save();
    s.checked[q.id] = true;
    store.recordAnswer(subj.id, q.id, scoreQuestion(q, s.resp[q.id]));
    renderQuizRun(ctx, subj);
  };
  const fin = document.getElementById('finish');
  if (fin) fin.onclick = () => {
    save();
    const unanswered = s.qs.filter(x => !s.resp[x.id]).length;
    if (s.mode === 'exam' && unanswered && !confirm(`Bez odpowiedzi: ${unanswered}. Zakończyć?`)) return;
    finish(subj);
    renderQuizRun(ctx, subj);
  };
}

function finish(subj) {
  const s = session;
  let total = 0, max = 0;
  for (const q of s.qs) {
    const sc = scoreQuestion(q, s.resp[q.id]);
    // w trybie nauki zapisujemy tylko sprawdzone, w trybie kolokwium wszystkie
    if (s.mode === 'exam') store.recordAnswer(subj.id, q.id, sc);
    const pts = q.points || 1;
    total += sc * pts; max += pts;
  }
  s.finished = true; s.total = total; s.max = max;
  store.recordSession(subj.id, { at: Date.now(), mode: s.mode, score: total, max, n: s.qs.length, ms: Date.now() - s.startedAt });
}

function renderResults(ctx, subj) {
  const s = session;
  const pct = Math.round(100 * s.total / s.max);
  const grade = pct >= 90 ? '5,0' : pct >= 80 ? '4,5' : pct >= 70 ? '4,0' : pct >= 60 ? '3,5' : pct >= 50 ? '3,0' : '2,0';
  const L = 'ABCDEFGH';
  const rows = s.qs.map((q, k) => {
    const sc = scoreQuestion(q, s.resp[q.id]);
    const r = s.resp[q.id];
    let your = '—', good = '';
    if (q.type === 'numeric') {
      your = (r?.vals || []).map(v => v || '—').join(' / ');
      good = q.answers.map(a => fmt(a.value)).join(' / ');
    } else {
      const ord = s.order[q.id];
      your = (r?.sel || []).map(oi => L[ord.indexOf(oi)]).sort().join(', ') || '—';
      good = ord.map((oi, i) => q.correct.includes(oi) ? L[i] : null).filter(Boolean).join(', ');
    }
    return `<details class="res ${sc >= 0.99 ? 'ok' : sc > 0 ? 'part' : 'bad'}">
      <summary><span class="rnum">${k + 1}</span><span class="rtext">${renderMarkdown(q.text.split('\n')[0].slice(0, 140), { inline: true })}</span>
        <span class="rscore">${(sc * (q.points || 1)).toFixed(2).replace('.', ',')}/${q.points || 1}</span></summary>
      <div class="res-body">
        <p><b>Twoja odpowiedź:</b> ${esc(your)} &nbsp; <b>Poprawna:</b> ${esc(good)}</p>
        ${q.type !== 'numeric' ? `<ol type="A" class="small">${s.order[q.id].map(oi => `<li class="${q.correct.includes(oi) ? 'okc' : ''}">${renderMarkdown(q.options[oi], { inline: true })}</li>`).join('')}</ol>` : ''}
        ${q.explanation ? `<div class="explain md">${renderMarkdown(q.explanation)}</div>` : ''}
        <a class="small" href="#/s/${subj.id}/notes/${q.lecture}">📖 Notatki do tego wykładu</a>
      </div></details>`;
  }).join('');
  ctx.app.innerHTML = `
  <div class="card result-hero ${pct >= 50 ? 'pass' : 'fail'}">
    <div class="big">${pct}%</div>
    <div><h2>${s.total.toFixed(2).replace('.', ',')} / ${s.max} pkt</h2>
      <p class="muted">Orientacyjna ocena: <b>${grade}</b> (zaliczenie od 50%, 5,0 od 90%)</p></div>
  </div>
  <div class="row gap wrap actions">
    <a class="btn primary" href="#/s/${subj.id}/quiz?mode=${s.mode}">Nowy test</a>
    <a class="btn" href="#/s/${subj.id}/quiz?mode=learn&only=wrong">🔁 Powtórz błędne</a>
    <a class="btn ghost" href="#/s/${subj.id}">Wróć do przedmiotu</a>
  </div>
  <h2 class="section-title">Przegląd odpowiedzi</h2>
  <div class="results">${rows}</div>`;
}

// tabele w treści zadania: przycisk „kopiuj do Excela” (TSV)
function enhanceTables(root, ctx) {
  addExcelButtons(root, ctx.toast);
}
