-- Pocket Office — Schema Supabase
-- Esegui questo script nel SQL Editor di Supabase

-- Appuntamenti
create table appointments (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users on delete cascade not null,
  titolo text not null,
  descrizione text,
  inizio timestamptz not null,
  fine timestamptz,
  luogo text,
  contatto_id uuid,
  created_at timestamptz default now()
);

-- Task
create table tasks (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users on delete cascade not null,
  titolo text not null,
  note text,
  priorita text check (priorita in ('alta', 'media', 'bassa')) default 'media',
  scadenza date,
  completato boolean default false,
  completato_il timestamptz,
  created_at timestamptz default now()
);

-- Contatti / Rubrica
create table contacts (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users on delete cascade not null,
  nome text not null,
  azienda text,
  email text,
  telefono text,
  note text,
  created_at timestamptz default now()
);

-- File metadata (i file veri vanno in Supabase Storage bucket "vault")
create table files (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users on delete cascade not null,
  nome text not null,
  dimensione bigint default 0,
  tipo_mime text default 'application/octet-stream',
  percorso text not null,
  cartella text default '/',
  created_at timestamptz default now()
);

-- Row Level Security (ogni utente vede solo i suoi dati)
alter table appointments enable row level security;
alter table tasks enable row level security;
alter table contacts enable row level security;
alter table files enable row level security;

create policy "utente vede suoi appuntamenti" on appointments for all using (auth.uid() = user_id);
create policy "utente vede suoi task" on tasks for all using (auth.uid() = user_id);
create policy "utente vede suoi contatti" on contacts for all using (auth.uid() = user_id);
create policy "utente vede suoi file" on files for all using (auth.uid() = user_id);

-- Storage bucket (esegui separatamente nella sezione Storage di Supabase)
-- 1. Crea bucket chiamato "vault" (private)
-- 2. Aggiungi questa policy al bucket:
--    allow read/write/delete when auth.uid() = (storage.foldername(name))[1]::uuid
