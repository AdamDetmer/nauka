// Ładowanie treści przedmiotów (statyczne pliki w /data).
const cache = {};

async function getText(url) {
  if (cache[url]) return cache[url];
  const r = await fetch(url, { cache: 'no-cache' });
  if (!r.ok) throw new Error(`Nie udało się wczytać ${url} (${r.status})`);
  return (cache[url] = await r.text());
}
async function getJSON(url) { return JSON.parse(await getText(url)); }

export async function loadSubjects() {
  return (await getJSON('data/subjects.json')).subjects;
}

export async function loadSubject(id) {
  const key = 'subj:' + id;
  if (cache[key]) return cache[key];
  const base = `data/subjects/${id}/`;
  const meta = await getJSON(base + 'subject.json');
  const [notesParts, questions, focus] = await Promise.all([
    Promise.all((meta.notesFiles || ['notes.md']).map(f => getText(base + f))),
    getJSON(base + 'questions.json').then(j => j.questions).catch(() => []),
    meta.focusFile ? getText(base + meta.focusFile).catch(() => '') : Promise.resolve(''),
  ]);
  const sections = splitSections(notesParts.join('\n\n'));
  const focusMap = splitFocus(focus);
  const subj = { ...meta, base, sections, questions, focus: focusMap };
  // uzupełnij tytuły sekcji z notatek, jeśli brak w subject.json
  subj.sectionList = meta.sections.map(s => ({ ...s, title: s.title || sections[s.id]?.title || s.id }))
    .filter(s => sections[s.id]);
  return (cache[key] = subj);
}

// Notatki dzielone po nagłówkach "## Tytuł <a id="xyz"></a>"
function splitSections(md) {
  const out = {};
  const re = /^## (.+?)\s*<a id="([^"]+)"><\/a>\s*$/gm;
  const hits = [...md.matchAll(re)];
  hits.forEach((m, i) => {
    const start = m.index + m[0].length;
    const end = i + 1 < hits.length ? hits[i + 1].index : md.length;
    out[m[2]] = { id: m[2], title: m[1].trim(), body: md.slice(start, end).replace(/\n---\s*$/, '').trim() };
  });
  return out;
}

// fokus.md: sekcje "## @wyklad-01"
function splitFocus(md) {
  const out = {};
  if (!md) return out;
  const parts = md.split(/^## @/m).slice(1);
  for (const p of parts) {
    const nl = p.indexOf('\n');
    out[p.slice(0, nl).trim()] = p.slice(nl + 1).trim();
  }
  return out;
}
