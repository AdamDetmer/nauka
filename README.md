# 📚 Nauka – aplikacja do nauki przedmiotów

Statyczna aplikacja webowa (HTML + JS, bez builda), gotowa pod **GitHub Pages**.

- **Konta bez hasła** – wpisujesz nazwę; postęp zapisuje się w przeglądarce i (opcjonalnie) w bazie Supabase, więc działa na wielu urządzeniach.
- **Przedmioty** → każdy ma **notatki** (markdown + wzory LaTeX) i **testy** (tryb nauki / symulacja kolokwium).
- Zadania oznaczone **📝 z kolokwium** (z podaniem którego) i **🧪 wariant**, każde przypisane do wykładu.

## Uruchomienie lokalne

```powershell
python tools/serve.py
```

i otwórz http://localhost:5173 (serwer wyłącza cache, więc zmiany widać od razu).

## Struktura

```
app/
  index.html
  assets/css/style.css
  assets/js/            main.js (router), store.js (konta/postęp), data.js, md.js, views/*
  data/subjects.json    lista przedmiotów
  data/subjects/<id>/
    subject.json        metadane + kolejność sekcji (wykładów)
    notes.md            notatki – sekcje "## Tytuł <a id="wyklad-01"></a>"
    uzupelnienia.md     dodatkowe sekcje (ten sam format)
    fokus.md            „Na kolokwium musisz umieć” – sekcje "## @wyklad-01"
    questions.json      bank pytań (generowany)
  tools/build_<id>.py   generator pytań – liczy odpowiedzi z danych
```

## Dodanie nowego przedmiotu

1. `data/subjects.json` – dopisz `{ "id": "...", "title": "...", "available": true }`.
2. Utwórz `data/subjects/<id>/` z `subject.json`, `notes.md`, `questions.json` (wzór: `prognozowanie`).
3. Pytania: typ `single` / `multi` (opcje + indeksy `correct`) albo `numeric` (`answers: [{label, value, tol?, alts?}]`).

## Pytania – Prognozowanie

```powershell
python tools/build_prognozowanie.py
```

Skrypt przelicza wszystkie odpowiedzi z danych i sprawdza (assert) zgodność z kluczami z kolokwiów.

## Publikacja i baza danych

Pełna instrukcja krok po kroku: **[DEPLOY.md](DEPLOY.md)** (GitHub Pages + Supabase).
- Bez konfiguracji (`assets/js/config.js` puste) postęp zapisuje się tylko w przeglądarce.
- Po wpisaniu adresu i klucza Supabase postęp synchronizuje się między urządzeniami (`assets/js/sync.js`, tabela z `supabase/schema.sql`).
