import * as store from './store.js';
import { loadSubjects, loadSubject } from './data.js';
import { escapeHtml as esc } from './md.js';
import { renderNotes } from './views/notes.js';
import { renderQuizSetup, renderQuizRun } from './views/quiz.js';
import { renderSubject, renderStats } from './views/subject.js';

const app = document.getElementById('app');
const crumbs = document.getElementById('crumbs');
const userbox = document.getElementById('userbox');

export const ctx = { app, setCrumbs, go, toast };

function go(hash) { if (location.hash === hash) route(); else location.hash = hash; }

function setCrumbs(items) {
  crumbs.innerHTML = items.map((it, i) =>
    (i ? '<span class="sep">›</span>' : '') +
    (it.href ? `<a href="${it.href}">${esc(it.label)}</a>` : `<span>${esc(it.label)}</span>`)).join('');
}

function toast(msg) {
  const t = document.createElement('div');
  t.className = 'toast'; t.textContent = msg;
  document.body.appendChild(t);
  setTimeout(() => t.classList.add('show'), 10);
  setTimeout(() => { t.classList.remove('show'); setTimeout(() => t.remove(), 300); }, 2200);
}

const SYNC_ICON = {
  off: ['💾', 'Postęp zapisany tylko w tej przeglądarce'],
  idle: ['☁️', 'Synchronizacja z chmurą'],
  syncing: ['🔄', 'Zapisywanie w chmurze…'],
  ok: ['☁️', 'Postęp zapisany w chmurze'],
  error: ['⚠️', 'Brak połączenia z bazą – postęp zapisany lokalnie, wyślę go przy następnej zmianie'],
};
let syncState = 'off';
store.sync.onStatus(s => {
  syncState = s;
  const el = document.getElementById('syncIcon');
  if (el) { el.textContent = SYNC_ICON[s][0]; el.title = SYNC_ICON[s][1]; el.className = 'sync ' + s; }
});

function renderUserbox() {
  const u = store.currentUser();
  userbox.innerHTML = u
    ? `<span id="syncIcon" class="sync ${syncState}" title="${SYNC_ICON[syncState][1]}">${SYNC_ICON[syncState][0]}</span>
       <span class="avatar">${esc(u.name[0].toUpperCase())}</span><span class="uname">${esc(u.name)}</span>
       <button class="btn ghost sm" id="logout">Wyloguj</button>`
    : '';
  const b = document.getElementById('logout');
  if (b) b.onclick = () => { store.logout(); go('#/login'); };
}

// ---------- widok: logowanie (bez hasła) ----------
function renderLogin() {
  setCrumbs([{ label: 'Logowanie' }]);
  const users = store.listUsers();
  app.innerHTML = `
  <section class="login card">
    <h1>Witaj 👋</h1>
    <p class="muted">Wpisz swoją nazwę – bez hasła. ${store.sync.enabled
      ? 'Postęp (przeczytane wykłady, wyniki testów) zapisuje się w chmurze – na telefonie zaloguj się <b>tą samą nazwą</b>.'
      : 'Postęp (przeczytane wykłady, wyniki testów) zapisuje się w tej przeglądarce.'}</p>
    ${store.sync.enabled ? '<p class="small muted">💡 Wybierz unikalną nazwę (np. <i>ola.kowalska</i>) – dwie osoby z tą samą nazwą współdzieliłyby postęp.</p>' : ''}
    <form id="loginForm" class="row">
      <input id="uname" class="input" placeholder="np. Adam" autocomplete="username" maxlength="40" required>
      <button class="btn primary">Wejdź</button>
    </form>
    ${users.length ? `<h3>Profile na tym urządzeniu</h3>
    <div class="profiles">${users.map(u => `
      <button class="profile" data-name="${esc(u.name)}">
        <span class="avatar">${esc(u.name[0].toUpperCase())}</span>${esc(u.name)}
      </button>`).join('')}</div>` : ''}
    <details class="import"><summary>Masz plik z postępem z innego urządzenia?</summary>
      <input type="file" id="importFile" accept="application/json">
    </details>
  </section>`;
  const enter = async name => {
    store.login(name);
    app.querySelector('.login').classList.add('busy');
    await store.syncCurrent();
    go('#/');
  };
  document.getElementById('loginForm').onsubmit = e => {
    e.preventDefault();
    enter(document.getElementById('uname').value);
  };
  app.querySelectorAll('.profile').forEach(b => b.onclick = () => enter(b.dataset.name));
  document.getElementById('importFile').onchange = async e => {
    try { store.importUser(await e.target.files[0].text()); toast('Zaimportowano postęp'); go('#/'); }
    catch (err) { toast(err.message); }
  };
  document.getElementById('uname').focus();
}

// ---------- widok: lista przedmiotów ----------
async function renderHome() {
  setCrumbs([{ label: 'Przedmioty' }]);
  const subjects = await loadSubjects();
  const cards = await Promise.all(subjects.map(async s => {
    let stat = '';
    if (s.available) {
      const subj = await loadSubject(s.id);
      const p = store.subjectProgress(s.id);
      const read = subj.sectionList.filter(x => x.kind === 'lecture' && p.read[x.id]).length;
      const lectures = subj.sectionList.filter(x => x.kind === 'lecture').length;
      const mastered = subj.questions.filter(q => (p.answers[q.id]?.last ?? 0) >= 0.99).length;
      stat = `<div class="mini-stats">
        <span>📖 ${read}/${lectures} wykładów</span>
        <span>✅ ${mastered}/${subj.questions.length} zadań</span></div>`;
    }
    return `<a class="subject-card card ${s.available ? '' : 'disabled'}" ${s.available ? `href="#/s/${s.id}"` : ''}>
      <div class="emoji">${s.emoji || '📘'}</div>
      <h2>${esc(s.title)}</h2>
      <p class="muted">${esc(s.description || '')}</p>
      ${s.available ? stat : '<span class="badge">wkrótce</span>'}
    </a>`;
  }));
  app.innerHTML = `<h1 class="page-title">Twoje przedmioty</h1><div class="grid">${cards.join('')}</div>`;
}

// ---------- router ----------
async function route() {
  const hash = location.hash || '#/';
  const user = store.currentUser();
  renderUserbox();
  if (!user && hash !== '#/login') return go('#/login');
  const [path, qs = ''] = hash.split('?');
  const parts = path.replace(/^#\//, '').split('/').map(decodeURIComponent);
  window.scrollTo(0, 0);
  try {
    if (parts[0] === 'login') return renderLogin();
    if (parts[0] === '' ) return await renderHome();
    if (parts[0] === 's') {
      const subj = await loadSubject(parts[1]);
      const view = parts[2];
      if (!view) return renderSubject(ctx, subj);
      if (view === 'notes') return renderNotes(ctx, subj, parts[3]);
      if (view === 'quiz' && parts[3] === 'run') return renderQuizRun(ctx, subj);
      if (view === 'quiz') return renderQuizSetup(ctx, subj, new URLSearchParams(qs));
      if (view === 'stats') return renderStats(ctx, subj);
    }
    app.innerHTML = `<div class="card"><h2>Nie znaleziono strony</h2><a href="#/">Wróć</a></div>`;
  } catch (err) {
    console.error(err);
    app.innerHTML = `<div class="card error"><h2>Błąd</h2><p>${esc(err.message)}</p>
      <p class="muted">Jeśli otwierasz plik bezpośrednio z dysku (file://), uruchom lokalny serwer – patrz README.</p></div>`;
  }
}

window.addEventListener('hashchange', () => {
  // linki-kotwice wewnątrz notatek (#wyklad-01-wzory) obsługuje widok notatek
  if (!location.hash.startsWith('#/')) return;
  route();
});
if (!location.hash.startsWith('#/')) location.hash = '#/';
route();
// po starcie: dociągnij postęp z chmury (np. z telefonu) i odśwież widok, jeśli coś doszło
if (store.currentUser()) store.syncCurrent().then(changed => { if (changed && !location.hash.includes('/quiz/run')) route(); });
