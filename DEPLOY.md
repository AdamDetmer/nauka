# 🚀 Publikacja: GitHub Pages + baza Supabase (za darmo)

Efekt końcowy: aplikacja pod adresem `https://<twój-login>.github.io/nauka/`, a postęp każdej osoby jest zapisany w bazie, więc działa na laptopie i telefonie.

Czas: ok. 20–30 minut. Kolejność: **A → B → C** (bazę można też dodać później, bo bez niej aplikacja działa lokalnie).

---

## A. GitHub – repozytorium i strona

### A1. Konto
Jeśli nie masz konta, załóż je na https://github.com/signup. Twój **login** będzie częścią adresu strony.

### A2. Prywatny e-mail do commitów (zalecane)
GitHub → zdjęcie profilowe → **Settings → Emails**:
- zaznacz **Keep my email addresses private**,
- skopiuj adres w stylu `12345678+login@users.noreply.github.com`.

### A3. Nowe repozytorium
GitHub → **+** (prawy górny róg) → **New repository**:
- *Repository name:* `nauka` (to będzie końcówka adresu),
- **Public** (GitHub Pages za darmo wymaga publicznego repozytorium),
- **nie** zaznaczaj „Add a README” ani .gitignore (mamy je już lokalnie),
- **Create repository**.

### A4. Wysłanie kodu (PowerShell, w folderze `app`)
Repozytorium lokalne jest już utworzone (`git init`), a pliki są dodane. Wykonaj po kolei:

```powershell
cd "C:\Users\adam1\Desktop\Studia magisterka\Semestr 1\Aplikacja_do_nauki\app"
```
```powershell
git config user.name "Twoje Imię"
```
```powershell
git config user.email "12345678+login@users.noreply.github.com"
```
```powershell
git commit -m "Pierwsza wersja aplikacji do nauki"
```
```powershell
git remote add origin https://github.com/<twój-login>/nauka.git
```
```powershell
git push -u origin main
```
Przy pierwszym `push` otworzy się okno logowania do GitHuba (Git Credential Manager). Zaloguj się w przeglądarce.

### A5. Włączenie GitHub Pages
Repozytorium → **Settings → Pages**:
- *Source:* **Deploy from a branch**,
- *Branch:* `main`, folder `/ (root)` → **Save**.

Po 1–2 minutach na górze tej strony pojawi się link `https://<twój-login>.github.io/nauka/`. Działa od razu, bez bazy (postęp tylko w przeglądarce).

---

## B. Supabase – darmowa baza danych

### B1. Konto i projekt
1. https://supabase.com → **Start your project** → zaloguj się **przez GitHub** (najszybciej).
2. **New project**:
   - *Name:* `nauka`,
   - *Database Password:* wygeneruj i zapisz w menedżerze haseł (aplikacja go **nie** używa),
   - *Region:* **Central EU (Frankfurt)** (najbliżej Polski),
   - plan **Free** → **Create new project** (ok. 1–2 min).

### B2. Utworzenie tabeli
Lewe menu → **SQL Editor** → **New query** → wklej całą zawartość pliku [`supabase/schema.sql`](supabase/schema.sql) → **Run**.
Powinno pojawić się *Success. No rows returned*. Tabela jest w **Table Editor → progress**.

### B3. Klucze
Lewe menu → **Project Settings** (ikona zębatki) → **API** / **Data API** / **API Keys** (nazwa zależy od wersji panelu):
- **Project URL**, np. `https://abcdefghijkl.supabase.co`,
- klucz **anon public** (`eyJ…`) **albo** **publishable** (`sb_publishable_…`).

⚠️ **Nie** kopiuj klucza `service_role` / `secret`, bo daje pełną władzę nad bazą.

### B4. Wpisanie kluczy do aplikacji
Plik `assets/js/config.js`:
```js
export const SUPABASE_URL = 'https://abcdefghijkl.supabase.co';
export const SUPABASE_ANON_KEY = 'eyJ...';
```
Klucz anon/publishable jest **publiczny z założenia** (widzi go każda przeglądarka), więc może być w repozytorium.

Sprawdź lokalnie: `python tools/serve.py` → http://localhost:5173. Po zalogowaniu przy nazwie powinna pojawić się ikonka ☁️, a w Supabase w **Table Editor → progress** wiersz z Twoją nazwą.

### B5. Publikacja zmiany
```powershell
git add -A
```
```powershell
git commit -m "Podłączenie bazy Supabase"
```
```powershell
git push
```
Strona zaktualizuje się po ok. minucie. Jeśli widzisz starą wersję, odśwież z Ctrl+F5.

---

## C. Udostępnienie koleżankom
Wyślij link `https://<twój-login>.github.io/nauka/` i krótką instrukcję:
- „Wpisz swoją nazwę (np. *ola.kowalska*), bez hasła. Na telefonie wpisz **tę samą** nazwę, a postęp się zsynchronizuje.”
- Dwie osoby z tą samą nazwą miałyby wspólny postęp, więc nazwy powinny być unikalne.
- Ikonki przy nazwie: ☁️ zapisane w chmurze, 🔄 zapisywanie, ⚠️ brak połączenia (postęp zostaje lokalnie i wyśle się później), 💾 tryb bez bazy.

---

## Aktualizacje aplikacji (nowe pytania, przedmioty)
Po każdej zmianie w folderze `app`:
```powershell
git add -A
```
```powershell
git commit -m "Opis zmiany"
```
```powershell
git push
```

---

## Ważne ograniczenia (świadomie przyjęte)
- **Logowanie bez hasła:** każdy, kto zna czyjąś nazwę, może zobaczyć lub nadpisać jej postęp. Do wspólnej nauki to wystarcza. W bazie są **tylko wyniki nauki**, nie wpisujcie danych osobowych. Jeśli zajdzie potrzeba, można dodać prosty PIN.
- **Darmowy Supabase usypia projekt po ok. 7 dniach bez ruchu.** Dane nie giną. W panelu Supabase kliknij **Restore project**; do tego czasu aplikacja działa lokalnie (⚠️).
- **Publiczne repozytorium:** notatki i zadania z kolokwiów są widoczne dla każdego, kto trafi na repozytorium lub stronę.
- Limity planu darmowego (500 MB bazy, 5 GB transferu) są z ogromnym zapasem: jedna osoba to kilkadziesiąt KB.
