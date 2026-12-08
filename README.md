# Your 2026, unwrapped

A provocative prototype for a design thinking course. Visitors scan a QR code, answer a few questions on their phone, and watch an ironic "year on the phone" story play on a big screen. All numbers are made up from their answers.

## Files

- `index.html` is the big screen. It shows the QR code, the queue and the leaderboard, then plays each person's story by itself and loops.
- `join.html` is the phone page the QR code opens. Visitors enter their name, daily screen time (with help for iPhone and Android), top app, books read and an optional feeling.
- `config.js` holds the Supabase address and publishable key. Both pages use it.
- `qrcode.js` is the QR code generator (MIT licence, Kazuhiko Arase).
- `fonts.css` and `fonts/` hold the typefaces (Archivo and IBM Plex Mono, SIL Open Font License), so visitors' browsers don't contact Google.

## Database (Supabase)

Use a project in an EU region (for example Central EU, Frankfurt). In the project's **SQL Editor**, run this once:

```sql
-- visitors in the queue and on the leaderboard
create table entries (
  id bigint generated always as identity primary key,
  created_at timestamptz default now(),
  name text not null check (char_length(name) <= 24),
  daily numeric not null check (daily between 0 and 16),
  app text not null,
  books int check (books between 0 and 500),
  feel text,
  status text not null default 'waiting'
);
alter table entries enable row level security;
create policy "read"   on entries for select using (true);
create policy "join"   on entries for insert with check (status = 'waiting');
create policy "played" on entries for update using (true) with check (status in ('playing','played'));

-- anonymous research tally: no names, not readable with the public key
create table tally (
  id bigint generated always as identity primary key,
  day date default current_date,
  app text, daily numeric, books int, feel text
);
alter table tally enable row level security;

-- what the public key may do: only the columns the pages need
grant usage on schema public to anon;
grant select (id, name, daily, app, books, feel, status) on entries to anon;
grant insert (name, daily, app, books, feel) on entries to anon;
grant update (status) on entries to anon;

-- after a story: copy books and feeling into the tally, then remove them from the entry
create or replace function finish_entry(eid bigint) returns void
language plpgsql security definer set search_path = public as $$
begin
  insert into tally (app, daily, books, feel)
    select app, daily, books, feel from entries where id = eid and status <> 'played';
  update entries set status = 'played', books = null, feel = null where id = eid;
end $$;
revoke all on function finish_entry(bigint) from public;
grant execute on function finish_entry(bigint) to anon;
```

What this means:
- The public key in `config.js` can read only name, hours, app and queue status of finished visitors. Books and feeling exist only while someone waits in line.
- The `tally` table holds books and feeling without names. Only you can see it, in **Table Editor → tally**.
- To export results, open a table in **Table Editor** and choose **Export → CSV**.
- After the exhibition, delete everything with `delete from entries; delete from tally;`.

## Hosting (GitHub Pages)

1. On GitHub, open the repo's **Settings → Pages**.
2. Under "Build and deployment", choose **Deploy from a branch**, then branch **main** and folder **/ (root)**, and save.
3. After a minute, the site is at `https://unwrapped2026.github.io/`.

The QR code's target is set in `config.js` (`joinUrl`). Change it there if the site ever moves.

GitHub Pages works on public repos with a free account. A private repo needs GitHub Pro, which students get free through GitHub Education.

## Running the screen

Open `https://unwrapped2026.github.io/` on the computer connected to the monitor and make it full screen (F11 on Windows, Ctrl+Cmd+F on Mac).

- **Sound:** browsers only play sound after one click. Click anywhere once with a mouse after opening the page. To skip that, start Chrome with `--autoplay-policy=no-user-gesture-required`. For a full kiosk, also add `--kiosk`.
- **No keyboard needed:** the screen polls the queue every 3 seconds, calls up the next person by name with a 5 second countdown, plays their story, saves them to the leaderboard and moves on.
- **Testing on one computer:** add `?manual` to the address (`.../unwrapped/?manual`) to get the old form on the screen itself. Test runs are saved in that browser only.
