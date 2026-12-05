// Synchronizacja postępu z Supabase (REST API, bez dodatkowych bibliotek).
// Tabela: public.progress (username PK, display_name, data jsonb, updated_at) – patrz supabase/schema.sql
import { SUPABASE_URL, SUPABASE_ANON_KEY } from './config.js';

export const enabled = !!(SUPABASE_URL && SUPABASE_ANON_KEY);
const base = SUPABASE_URL.replace(/\/$/, '') + '/rest/v1/progress';
const headers = {
  apikey: SUPABASE_ANON_KEY,
  Authorization: `Bearer ${SUPABASE_ANON_KEY}`,
  'Content-Type': 'application/json',
};

let status = enabled ? 'idle' : 'off';   // off | idle | syncing | ok | error
const listeners = new Set();
export function onStatus(fn) { listeners.add(fn); fn(status); return () => listeners.delete(fn); }
function setStatus(s) { status = s; listeners.forEach(fn => fn(s)); }

export async function pull(username) {
  if (!enabled) return null;
  setStatus('syncing');
  try {
    const r = await fetch(`${base}?username=eq.${encodeURIComponent(username)}&select=display_name,data,updated_at`, { headers });
    if (!r.ok) throw new Error(`${r.status} ${await r.text()}`);
    const rows = await r.json();
    setStatus('ok');
    return rows[0] || null;
  } catch (e) {
    console.warn('Supabase pull:', e); setStatus('error'); return null;
  }
}

export async function push(username, displayName, data) {
  if (!enabled) return false;
  setStatus('syncing');
  try {
    const r = await fetch(`${base}?on_conflict=username`, {
      method: 'POST',
      headers: { ...headers, Prefer: 'resolution=merge-duplicates,return=minimal' },
      body: JSON.stringify({ username, display_name: displayName, data, updated_at: new Date().toISOString() }),
    });
    if (!r.ok) throw new Error(`${r.status} ${await r.text()}`);
    setStatus('ok'); return true;
  } catch (e) {
    console.warn('Supabase push:', e); setStatus('error'); return false;
  }
}

// zapis z opóźnieniem – wiele zmian w krótkim czasie = jedno zapytanie
let timer = null, pending = null;
export function schedulePush(username, displayName, data) {
  if (!enabled) return;
  pending = [username, displayName, data];
  clearTimeout(timer);
  timer = setTimeout(() => { const p = pending; pending = null; push(...p); }, 1200);
}
// przy zamykaniu karty wyślij zaległy zapis
window.addEventListener('pagehide', () => {
  if (!pending || !enabled) return;
  const [username, display_name, data] = pending;
  fetch(`${base}?on_conflict=username`, {
    method: 'POST', keepalive: true,
    headers: { ...headers, Prefer: 'resolution=merge-duplicates,return=minimal' },
    body: JSON.stringify({ username, display_name, data, updated_at: new Date().toISOString() }),
  });
});
