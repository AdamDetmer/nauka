import * as store from '../store.js';
import { renderMarkdown, slugify, escapeHtml as esc } from '../md.js';
import { lectureStats } from './subject.js';

export function renderNotes(ctx, subj, sectionId) {
  const list = subj.sectionList;
  if (!sectionId || !subj.sections[sectionId]) sectionId = list[0].id;
  const sec = subj.sections[sectionId];
  const meta = list.find(s => s.id === sectionId) || {};
  const idx = list.findIndex(s => s.id === sectionId);
  const prev = list[idx - 1], next = list[idx + 1];
  const p = store.subjectProgress(subj.id);
  const st = lectureStats(subj, sectionId);

  ctx.setCrumbs([{ label: 'Przedmioty', href: '#/' }, { label: subj.title, href: `#/s/${subj.id}` }, { label: meta.short || sec.title }]);

  const focus = subj.focus[sectionId];
  const examQs = subj.questions.filter(q => q.lecture === sectionId && q.source?.type === 'exam');

  ctx.app.innerHTML = `
  <div class="notes-layout">
    <aside class="notes-side">
      <div class="side-title">Spis</div>
      ${list.map(s => `<a class="side-link ${s.id === sectionId ? 'active' : ''}" href="#/s/${subj.id}/notes/${s.id}">
        <span class="chk">${p.read[s.id] ? '✅' : '○'}</span>${esc(s.short || s.title)}</a>`).join('')}
      <div class="side-title">Na tej stronie</div>
      <div id="toc" class="toc"></div>
    </aside>
    <article class="notes-main">
      <h1>${esc(sec.title)}</h1>
      ${focus ? `<div class="focus card">
        <div class="focus-head">🎯 Na kolokwium musisz umieć</div>
        <div class="md">${renderMarkdown(focus)}</div>
      </div>` : ''}
      ${examQs.length ? `<div class="exam-strip">
        <span>📝 Z tego wykładu było <b>${examQs.length}</b> zadań na kolokwiach</span>
        <a class="btn sm primary" href="#/s/${subj.id}/quiz?lecture=${sectionId}">Przećwicz (${st.total})</a>
      </div>` : ''}
      <div class="md notes-body" id="notesBody">${renderMarkdown(sec.body)}</div>
      <div class="notes-footer card">
        <label class="check"><input type="checkbox" id="readChk" ${p.read[sectionId] ? 'checked' : ''}> Przeczytane / opanowane</label>
        <div class="row gap wrap">
          ${prev ? `<a class="btn" href="#/s/${subj.id}/notes/${prev.id}">← ${esc(prev.short || prev.title)}</a>` : ''}
          ${st.total ? `<a class="btn primary" href="#/s/${subj.id}/quiz?lecture=${sectionId}">✍️ Zadania z tego wykładu (${st.total})</a>` : ''}
          ${next ? `<a class="btn" href="#/s/${subj.id}/notes/${next.id}">${esc(next.short || next.title)} →</a>` : ''}
        </div>
      </div>
    </article>
  </div>`;

  const body = document.getElementById('notesBody');
  // nagłówki: id + spis treści
  const toc = [];
  body.querySelectorAll('h3, h4').forEach(h => {
    const anchor = h.querySelector('a[id]');
    if (anchor) h.id = anchor.id;
    if (!h.id) h.id = slugify(h.textContent);
    if (h.tagName === 'H3') toc.push(`<a href="#${h.id}" data-anchor="${h.id}">${esc(h.textContent)}</a>`);
  });
  document.getElementById('toc').innerHTML = toc.join('');
  // tabele przewijane poziomo
  body.querySelectorAll('table').forEach(t => {
    const w = document.createElement('div'); w.className = 'table-wrap';
    t.parentNode.insertBefore(w, t); w.appendChild(t);
  });

  // kotwice (#wyklad-03-wzory) – w tej sekcji przewiń, w innej przejdź do sekcji
  ctx.app.querySelectorAll('a[href^="#"]:not([href^="#/"])').forEach(a => {
    a.onclick = e => {
      e.preventDefault();
      const id = a.getAttribute('href').slice(1);
      const el = document.getElementById(id);
      if (el) return el.scrollIntoView({ behavior: 'smooth', block: 'start' });
      const owner = Object.keys(subj.sections).find(k => id === k || id.startsWith(k + '-'))
        || Object.values(subj.sections).find(s => s.body.includes(`id="${id}"`))?.id;
      if (owner) {
        sessionStorage.setItem('scrollTo', id);
        ctx.go(`#/s/${subj.id}/notes/${owner}`);
      }
    };
  });
  const pending = sessionStorage.getItem('scrollTo');
  if (pending) {
    sessionStorage.removeItem('scrollTo');
    setTimeout(() => document.getElementById(pending)?.scrollIntoView({ block: 'start' }), 50);
  }

  document.getElementById('readChk').onchange = e => {
    store.markRead(subj.id, sectionId, e.target.checked);
    ctx.toast(e.target.checked ? 'Oznaczono jako przeczytane' : 'Odznaczono');
    renderNotes(ctx, subj, sectionId);
  };
}
