# Your 2026, unwrapped

A provocative prototype for a design thinking course. Visitors scan a QR code, answer a few questions on their phone, and watch an ironic "year on the phone" story play on a big screen. All numbers are made up from their answers.

## Files

- `index.html` is the big screen. It shows the QR code, the queue and the leaderboard, then plays each person's story by itself and loops.
- `join.html` is the phone page the QR code opens. Visitors enter their name, daily screen time (with help for iPhone and Android), top app, books read and an optional feeling.
- `config.js` holds the Supabase address and publishable key. Both pages use it.
- `qrcode.js` is the QR code generator (MIT licence, Kazuhiko Arase).

## Database (Supabase)

The queue and leaderboard live in one table, `entries`. To set it up in a new Supabase project, run this in **SQL Editor**:

```sql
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
grant usage on schema public to anon;
grant select, insert, update on public.entries to anon;
```

The two `grant` lines matter: newer Supabase projects don't give the public key access to tables made with SQL, and without them the screen shows "Can't reach the queue".

Each row goes `waiting` → `playing` → `played`. To get the results as a spreadsheet, open **Table Editor → entries** and choose **Export → CSV**.

To clear the board before an event, run `delete from entries;` in the SQL Editor.

## Hosting (GitHub Pages)

1. On GitHub, open the repo's **Settings → Pages**.
2. Under "Build and deployment", choose **Deploy from a branch**, then branch **main** and folder **/ (root)**, and save.
3. After a minute, the site is at `https://unwrapped2026.github.io/unwrapped/`.

The QR code's target is set in `config.js` (`joinUrl`). Change it there if the site ever moves.

GitHub Pages works on public repos with a free account. A private repo needs GitHub Pro, which students get free through GitHub Education.

## Running the screen

Open `https://unwrapped2026.github.io/unwrapped/` on the computer connected to the monitor and make it full screen (F11 on Windows, Ctrl+Cmd+F on Mac).

- **Sound:** browsers only play sound after one click. Click anywhere once with a mouse after opening the page. To skip that, start Chrome with `--autoplay-policy=no-user-gesture-required`. For a full kiosk, also add `--kiosk`.
- **No keyboard needed:** the screen polls the queue every 3 seconds, calls up the next person by name with a 5 second countdown, plays their story, saves them to the leaderboard and moves on.
- **Testing on one computer:** add `?manual` to the address (`.../unwrapped/?manual`) to get the old form on the screen itself. Test runs are saved in that browser only.
