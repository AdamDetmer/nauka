// Warstwa danych użytkownika.
// localStorage = pamięć podręczna (działa też offline i bez bazy).
// Jeśli w config.js jest Supabase – każda zmiana jest wysyłana do bazy,
// a przy logowaniu postęp z bazy jest pobierany i scalany z lokalnym.
import * as sync from './sync.js';

const KEY = 'nauka.v1';
const CUR = 'nauka.v1.current';

function load() {
  try { return JSON.parse(localStorage.getItem(KEY)) || { users: {} }; }
  catch { return { users: {} }; }
}
function save(db) { localStorage.setItem(KEY, JSON.stringify(db)); }

export function normalizeName(name) {
  return name.trim().replace(/\s+/g, ' ').slice(0, 40);
}

export function listUsers() {
  const db = load();
  return Object.values(db.users).sort((a, b) => (b.lastLogin || 0) - (a.lastLogin || 0));
}

export function login(name) {
  name = normalizeName(name);
  if (!name) throw new Error('Podaj nazwę użytkownika');
  const db = load();
  const key = name.toLowerCase();
  if (!db.users[key]) db.users[key] = { name, created: Date.now(), subjects: {} };
  db.users[key].lastLogin = Date.now();
  save(db);
  localStorage.setItem(CUR, key);
  return db.users[key];
}

export function logout() { localStorage.removeItem(CUR); }

export function currentUser() {
  const key = localStorage.getItem(CUR);
  if (!key) return null;
  return load().users[key] || null;
}

export function deleteUser(name) {
  const db = load();
  delete db.users[name.toLowerCase()];
  save(db);
  if (localStorage.getItem(CUR) === name.toLowerCase()) logout();
}

// --- postęp w przedmiocie ---
function withSubject(subjectId, fn) {
  const key = localStorage.getItem(CUR);
  const db = load();
  const u = db.users[key];
  if (!u) return null;
  u.subjects[subjectId] ||= { read: {}, answers: {}, sessions: [] };
  const res = fn(u.subjects[subjectId]);
  save(db);
  sync.schedulePush(key, u.name, { subjects: u.subjects, created: u.created });
  return res;
}

export function subjectProgress(subjectId) {
  const u = currentUser();
  return (u && u.subjects[subjectId]) || { read: {}, answers: {}, sessions: [] };
}

export function markRead(subjectId, sectionId, value = true) {
  withSubject(subjectId, s => { if (value) s.read[sectionId] = Date.now(); else delete s.read[sectionId]; });
}

export function recordAnswer(subjectId, qid, score) {
  withSubject(subjectId, s => {
    const a = s.answers[qid] ||= { n: 0, sum: 0, last: 0, history: [] };
    a.n++; a.sum += score; a.last = score; a.at = Date.now();
    a.history = [...a.history.slice(-9), score];
  });
}

export function recordSession(subjectId, session) {
  withSubject(subjectId, s => { s.sessions = [...s.sessions.slice(-49), session]; });
}

export function resetSubject(subjectId) {
  withSubject(subjectId, s => { s.read = {}; s.answers = {}; s.sessions = []; });
}

// eksport / import – przeniesienie postępu na inne urządzenie
export function exportUser() {
  const u = currentUser();
  return u ? JSON.stringify(u, null, 2) : null;
}
export function importUser(json) {
  const u = JSON.parse(json);
  if (!u || !u.name || !u.subjects) throw new Error('Niepoprawny plik');
  const db = load();
  db.users[u.name.toLowerCase()] = u;
  save(db);
  localStorage.setItem(CUR, u.name.toLowerCase());
  return u;
}

// ---------- synchronizacja z bazą ----------
function mergeSubject(a = {}, b = {}) {
  const out = { read: { ...(a.read || {}) }, answers: { ...(a.answers || {}) }, sessions: [] };
  for (const [k, v] of Object.entries(b.read || {})) out.read[k] = Math.min(out.read[k] ?? v, v);
  for (const [k, v] of Object.entries(b.answers || {})) {
    const cur = out.answers[k];
    if (!cur || (v.at || 0) > (cur.at || 0)) out.answers[k] = v;
  }
  const seen = new Map();
  [...(a.sessions || []), ...(b.sessions || [])].forEach(x => seen.set(x.at, x));
  out.sessions = [...seen.values()].sort((x, y) => x.at - y.at).slice(-50);
  return out;
}

// Pobiera postęp zalogowanego użytkownika z bazy i scala z lokalnym.
// Zwraca true, jeśli coś się zmieniło lokalnie.
export async function syncCurrent() {
  const key = localStorage.getItem(CUR);
  if (!key || !sync.enabled) return false;
  const remote = await sync.pull(key);
  const db = load();
  const u = db.users[key];
  if (!u) return false;
  const before = JSON.stringify(u.subjects);
  if (remote?.data?.subjects) {
    const ids = new Set([...Object.keys(u.subjects), ...Object.keys(remote.data.subjects)]);
    for (const id of ids) u.subjects[id] = mergeSubject(u.subjects[id], remote.data.subjects[id]);
    if (remote.data.created) u.created = Math.min(u.created, remote.data.created);
  }
  save(db);
  const changed = JSON.stringify(u.subjects) !== before;
  // wyślij scalony stan (np. lokalne postępy sprzed podłączenia bazy)
  if (!remote || JSON.stringify(remote.data?.subjects || {}) !== JSON.stringify(u.subjects)) {
    await sync.push(key, u.name, { subjects: u.subjects, created: u.created });
  }
  return changed;
}

export { sync };
