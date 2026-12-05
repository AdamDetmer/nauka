import * as store from '../store.js';
import { escapeHtml as esc } from '../md.js';

export function lectureStats(subj, sectionId) {
  const p = store.subjectProgress(subj.id);
  const qs = subj.questions.filter(q => q.lecture === sectionId);
  const exam = qs.filter(q => q.source?.type === 'exam').length;
  const tried = qs.filter(q => p.answers[q.id]);
  const mastered = qs.filter(q => (p.answers[q.id]?.last ?? 0) >= 0.99).length;
  return { total: qs.length, exam, variants: qs.length - exam, tried: tried.length, mastered, read: !!p.read[sectionId] };
}

function bar(v, total, cls = '') {
  const pct = total ? Math.round(100 * v / total) : 0;
  return `<div class="bar ${cls}" title="${v}/${total}"><span style="width:${pct}%"></span></div>`;
}

export function renderSubject(ctx, subj) {
  ctx.setCrumbs([{ label: 'Przedmioty', href: '#/' }, { label: subj.title }]);
  const p = store.subjectProgress(subj.id);
  const all = subj.questions;
  const examQ = all.filter(q => q.source?.type === 'exam');
  const mastered = all.filter(q => (p.answers[q.id]?.last ?? 0) >= 0.99).length;
  const wrong = all.filter(q => p.answers[q.id] && p.answers[q.id].last < 0.99).length;
  const lectures = subj.sectionList.filter(s => s.kind === 'lecture');
  const readCount = lectures.filter(s => p.read[s.id]).length;

  const cards = subj.sectionList.map(s => {
    const st = lectureStats(subj, s.id);
    return `<div class="lecture card ${st.read ? 'is-read' : ''}">
      <div class="lecture-head">
        <span class="tag">${esc(s.short || '')}</span>
        ${st.read ? '<span class="pill ok">przeczytane</span>' : ''}
        ${s.examWeight ? `<span class="pill hot" title="Jak często temat pojawiał się na kolokwiach">${'🔥'.repeat(s.examWeight)}</span>` : ''}
      </div>
      <h3><a href="#/s/${subj.id}/notes/${s.id}">${esc(s.title)}</a></h3>
      ${s.blurb ? `<p class="muted small">${esc(s.blurb)}</p>` : ''}
      ${st.total ? `<div class="small muted">Zadania: <b>${st.exam}</b> egzaminacyjnych · <b>${st.variants}</b> wariantów · opanowane ${st.mastered}/${st.total}</div>
        ${bar(st.mastered, st.total)}` : ''}
      <div class="row gap">
        <a class="btn sm" href="#/s/${subj.id}/notes/${s.id}">📖 Notatki</a>
        ${st.total ? `<a class="btn sm primary" href="#/s/${subj.id}/quiz?lecture=${s.id}">✍️ Ćwicz (${st.total})</a>` : ''}
      </div>
    </div>`;
  }).join('');

  ctx.app.innerHTML = `
  <div class="subject-hero card">
    <div>
      <h1>${subj.emoji || ''} ${esc(subj.title)}</h1>
      <p class="muted">${esc(subj.description || '')}</p>
      ${subj.examInfo ? `<div class="exam-info">${subj.examInfo}</div>` : ''}
    </div>
    <div class="hero-stats">
      <div class="stat"><b>${readCount}/${lectures.length}</b><span>wykładów przeczytanych</span></div>
      <div class="stat"><b>${mastered}/${all.length}</b><span>zadań opanowanych</span></div>
      <div class="stat"><b>${examQ.length}</b><span>zadań z egzaminów</span></div>
    </div>
  </div>
  <div class="actions row gap wrap">
    <a class="btn primary lg" href="#/s/${subj.id}/quiz?mode=exam&source=exam">🎓 Symulacja kolokwium</a>
    <a class="btn lg" href="#/s/${subj.id}/quiz?mode=learn">🧠 Tryb nauki</a>
    ${wrong ? `<a class="btn lg warn" href="#/s/${subj.id}/quiz?mode=learn&only=wrong">🔁 Powtórz błędne (${wrong})</a>` : ''}
    <a class="btn lg ghost" href="#/s/${subj.id}/stats">📊 Statystyki</a>
  </div>
  <h2 class="section-title">Wykłady</h2>
  <div class="grid lectures">${cards}</div>`;
}

export function renderStats(ctx, subj) {
  ctx.setCrumbs([{ label: 'Przedmioty', href: '#/' }, { label: subj.title, href: `#/s/${subj.id}` }, { label: 'Statystyki' }]);
  const p = store.subjectProgress(subj.id);
  const rows = subj.sectionList.map(s => {
    const st = lectureStats(subj, s.id);
    if (!st.total) return '';
    return `<tr><td>${esc(s.short || s.title)}</td><td>${st.read ? '✅' : '–'}</td>
      <td>${st.tried}/${st.total}</td><td>${st.mastered}/${st.total}</td><td style="min-width:120px">${bar(st.mastered, st.total)}</td></tr>`;
  }).join('');
  const sessions = [...p.sessions].reverse().slice(0, 20).map(s => `
    <tr><td>${new Date(s.at).toLocaleString('pl-PL')}</td><td>${s.mode === 'exam' ? 'Kolokwium' : 'Nauka'}</td>
    <td>${s.score.toFixed(2).replace('.', ',')} / ${s.max}</td><td>${Math.round(100 * s.score / s.max)}%</td></tr>`).join('');
  ctx.app.innerHTML = `
  <h1 class="page-title">📊 Statystyki – ${esc(subj.title)}</h1>
  <div class="card"><h3>Postęp per wykład</h3>
    <table class="tbl"><thead><tr><th>Wykład</th><th>Notatki</th><th>Próbowane</th><th>Opanowane</th><th></th></tr></thead><tbody>${rows}</tbody></table>
  </div>
  <div class="card"><h3>Ostatnie sesje</h3>
    ${sessions ? `<table class="tbl"><thead><tr><th>Data</th><th>Tryb</th><th>Wynik</th><th>%</th></tr></thead><tbody>${sessions}</tbody></table>` : '<p class="muted">Brak sesji.</p>'}
  </div>
  <div class="card"><h3>Twoje dane</h3>
    <p class="muted small">Konto bez hasła trzyma postęp w tej przeglądarce. Możesz go wyeksportować i zaimportować na innym urządzeniu (ekran logowania).</p>
    <div class="row gap wrap">
      <button class="btn" id="exp">⬇️ Eksportuj postęp</button>
      <button class="btn danger" id="reset">Wyzeruj postęp w tym przedmiocie</button>
    </div>
  </div>`;
  document.getElementById('exp').onclick = () => {
    const blob = new Blob([store.exportUser()], { type: 'application/json' });
    const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(blob), download: `postep-${store.currentUser().name}.json` });
    a.click();
  };
  document.getElementById('reset').onclick = () => {
    if (confirm('Na pewno wyzerować postęp w tym przedmiocie?')) { store.resetSubject(subj.id); ctx.toast('Wyzerowano'); renderStats(ctx, subj); }
  };
}
