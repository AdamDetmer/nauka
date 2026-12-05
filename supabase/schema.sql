-- Baza dla aplikacji "Nauka" – wklej całość w Supabase → SQL Editor → Run.
-- Jedna tabela: postęp każdego użytkownika (logowanie samą nazwą, bez hasła).

create table if not exists public.progress (
  username     text primary key check (char_length(username) between 1 and 40),
  display_name text not null check (char_length(display_name) between 1 and 40),
  data         jsonb not null default '{}'::jsonb
               check (pg_column_size(data) < 500000),   -- limit ~0,5 MB na osobę (ochrona przed zaśmiecaniem)
  created_at   timestamptz not null default now(),
  updated_at   timestamptz not null default now()
);

-- Row Level Security: włączone, z jawnie opisanymi uprawnieniami dla publicznego klucza (anon).
alter table public.progress enable row level security;

drop policy if exists "progress: odczyt" on public.progress;
drop policy if exists "progress: dodanie" on public.progress;
drop policy if exists "progress: zmiana" on public.progress;

create policy "progress: odczyt"  on public.progress for select to anon using (true);
create policy "progress: dodanie" on public.progress for insert to anon with check (true);
create policy "progress: zmiana"  on public.progress for update to anon using (true) with check (true);
-- Brak polityki DELETE → z aplikacji nie da się usuwać wierszy.

grant select, insert, update on public.progress to anon;
