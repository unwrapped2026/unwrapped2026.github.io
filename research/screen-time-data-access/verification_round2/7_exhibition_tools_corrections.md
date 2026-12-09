# Verification round 2, part 7: exhibition changes, tools, corrections table, conclusion

Scope: `reports/Screen time collection methods compared.md`, lines 272 to 328. Checked on 9 December 2026 by an independent fact-checker. Nothing in the report, the notes, `tools/` or the prototype repo was changed. The prototype repo (`~/Developer/university_related/unwrapped2026.github.io`, HEAD `2d894b7`, clean) was only read. The tools were copied to `/private/tmp/claude-501/s/328473737053/scratchpad/verify2/v7/` and run from that copy.

## Counts

| Section | Items | CONFIRMED | PARTLY | NOT SUPPORTED | CONTRADICTED | UNVERIFIABLE |
| --- | --- | --- | --- | --- | --- | --- |
| A. What "Your 2026, unwrapped" should change (274 to 300) | 27 | 18 | 8 | 0 | 1 | 0 |
| B. Two tools (304 to 306) | 27 | 23 | 4 | 0 | 0 | 0 |
| C. Corrections table (310 to 322) | 11 | 9 | 2 | 0 | 0 | 0 |
| D. Conclusion (326 to 328) | 8 | 3 | 4 | 1 | 0 | 0 |
| **Total** | **73** | **53** | **18** | **1** | **1** | **0** |

Most serious problems, in order:

1. **Line 282, the input-range advice breaks the database.** "Accept 0.25 to 18 h" is impossible with the current schema: `check (daily between 0 and 16)` (README.md:23) rejects anything above 16 h, the insert fails, and the visitor sees "Couldn't join right now" (join.html:192). The big screen also clamps to 16 h (index.html:929). The thresholds ("query above 14 h") also contradict the report's own mistakes table (line 218: ask between 20 and 24 h).
2. **Line 278, the second fix for public reads would break the queue.** If the read policy is limited to played entries, a phone can no longer read its own waiting entry, and join.html:199 to 200 then resets the phone to the empty form. The big screen also needs waiting rows (index.html:883, 917). Only the first option, a column revoke plus a screen-key function, is safe. The diagnosis itself holds: the big screen reads `books` and `feel` with the public key (index.html:917), which contradicts README.md:75.
3. **Line 280, the privacy-text fix is incomplete.** TU Wien's consent guide marks further items as GDPR-mandatory (purposes, data collected, storage, who has access, transfers, rights, complaint to the DSB, pseudonymity), and Art. 13 requires recipients. Two processors go unmentioned: GitHub Pages logs every visitor's IP address, and Supabase is a US company working under an SCC-based DPA. The current text also calls the tally an "anonymous count", but it is a table of per-person rows that can be linked to `entries` while those still exist.
4. **Line 326, the conclusion's "most detailed records" claim contradicts the body.** For the iPhone, the body (lines 21, 39, 80) presents the Mac's Biome session stream as the most detailed source, finer than the sysdiagnose's daily and hourly buckets.
5. **Tool disclosure (line 304).** The parser also drops a screen-on period that ends in `DEVICE_SHUTDOWN`. That is why on 8 December the "hand-computed" 20.17 screen-on minutes are lower than that day's own app minutes (22.08) and lower than the dump's own event aggregate (1,325,000 ms = 22.08 min). This is not disclosed.

---

## A. "What 'Your 2026, unwrapped' should change" (lines 272 to 300)

Evidence uses the repo at commit 2d894b7 (`git log`: 2026-12-08 18:35:57 +0100).

| # | Line | Claim | Evidence | Verdict | Fix |
| --- | --- | --- | --- | --- | --- |
| A1 | 274 | Commit 2d894b7, 8 December 2026 | `git log -1`: 2d894b76…, 2026-12-08 18:35 +0100 | CONFIRMED | |
| A2 | 274 | Page asks for first name, slider 0.5 to 12 h, step 0.25, starts at 4 h with "4 h" label, top app, books; lines 87 to 136 | join.html:84 (name), :87 `<b id="hrv">4 h</b>`, :88 `min="0.5" max="12" step="0.25" value="4"`, :111 app, :113 to 116 books. The list leaves out the optional feeling question (:118 to 124), and the name field sits at line 84, outside the cited range | PARTLY | see R-A2 |
| A3 | 274 | A single consent checkbox with the quoted text; no age question | join.html:136 (exact text), enforced at :186; no age or birth-year field anywhere in join.html or index.html (grep) | CONFIRMED | |
| A4 | 274 | iPhone help names "See All App & Website Activity"; Android help says "Apps or Battery" and "Estimate a typical day" | join.html:98, :103, :105 | CONFIRMED | |
| A5 | 274 | Read policy `using (true)`; public role may select "every column including books and feeling" (README 30, 43) | README.md:30 `create policy "read" on entries for select using (true);`. README.md:43 grants `select (id, name, daily, app, books, feel, status)`, so every column except `created_at` | PARTLY | see R-A5 |
| A6 | 274 | Anyone with the published key can read every row | The policy has no row filter (README:30). The key is in the public `config.js:5`, and the page's own comment calls it "meant to be public" (config.js:2). The big screen itself reads `books,feel` of waiting and playing rows with that key (index.html:917). After a story, `finish_entry` nulls books and feeling (README:66), so they are exposed while a visitor waits or plays | CONFIRMED | |
| A7 | 274 | Serrell 2010: about 20 min per exhibition, about a quarter stop at more than half the elements | [informalscience.org](https://informalscience.org/paying-more-attention-paying-attention/): "an average of 20 minutes"; average %DV (share of visitors stopping at more than half the elements) set at 26% | CONFIRMED | |
| A8 | 274 | Ma et al. 2019: understanding a complex visualization takes about 45 to 55 s | [arXiv 1907.13193](https://arxiv.org/abs/1907.13193) abstract: 43 s to decode enough of it to see patterns, 54 s to a first correct interpretation. The consensus.app link returned HTTP 403 | PARTLY | see R-A8 |
| A9 | 274 | "That budget rules out every extraction route and leaves the typed, checked number as the core, which the prototype already has" | The prototype has a slider pre-set to 4 h plus a help panel (join.html:87 to 108), not a typed field. The table also keeps a Shortcut, which is an extraction route, as an optional extra (line 288) | PARTLY | see R-A9 |
| A10 | 278 | Priority 1: close public reads, either by a security-definer function plus revoking `anon` select on books and feeling, **or** by limiting the read policy to played entries and leaderboard columns; "Contradicts the page's own privacy text and README" | The diagnosis is right. README.md:75 says the public key "can read only name, hours, app and queue status of finished visitors", which is contradicted by README:30 and :43 and by index.html:917. Privacy text join.html:130: books and feeling are "only used for your story". Option 1 is sound. Option 2 breaks the app: join.html:199 reads its own waiting row and :200 resets the phone if the row is unreadable, :202 counts waiting and playing rows, and index.html:883 and :917 read waiting rows for the queue and the call-up | PARTLY | see R-A10 |
| A11 | 279 | Required 14+ checkbox; "DSG § 4(4) sets 14 as the age of own consent"; Apple treats Austrians under 14 as children | [RIS NOR40212006](https://www.ris.bka.gv.at/Dokumente/Bundesnormen/NOR40212006/NOR40212006.html) is DSG § 4, in force since 01.01.2020. Abs. 4 covers consent "bei einem Angebot von Diensten der Informationsgesellschaft, das einem Kind direkt gemacht wird" and sets 14. GDPR Art. 8(1) has the same information-society-service scope (default 16, national floor 13), and Art. 8(2) asks for "reasonable efforts" to verify parental consent (text checked on the gdpr-info.eu mirror; EUR-Lex returned an empty page). Whether a free student exhibit page is an "information society service" is doubtful, so the statute applies only arguably. [Apple 125666](https://support.apple.com/en-us/125666): "Under 14 in Austria …" for a Child Account. How a parent's consent would be recorded at the stand is not said | PARTLY | see R-A11 |
| A12 | 280 | Complete the privacy text with the responsible party (team, email), legal basis (consent), withdrawal and TU Wien's DPO; "Required by TU Wien's consent guide" | [Leitfaden Einverständnis](https://www.tuwien.at/fileadmin/Assets/forschung/Forschungsethik/Leitfaden_Einverstaendnis.pdf) (Rauhala, Dolovai; final version 15/12/2021; 9 pp.), p. 6: name the "Verantwortlicher" ("Falls Sie und Ihr Team über die Zwecke und Mittel … entscheiden, sind Sie 'Verantwortlicher'"), "Geben Sie die Kontaktdaten der Datenschutzbeauftragten an", withdrawal "jederzeit", legal basis, all marked * = mandatory under the GDPR. The guide also marks as mandatory: purposes and data collected, anonymity or pseudonymity, storage period and deletion, who has access and any transfer outside the EU, future uses, the rights of access, rectification, erasure, restriction and portability, and the right to complain to the DSB (Barichgasse 40-42, 1030 Wien) (pp. 6 to 7). GDPR Art. 13(1)(e) also requires recipients. The DPO is **Mag.a Christina Thirsfeld, Karlsplatz 13/018, 1040 Wien, datenschutz@tuwien.ac.at** ([TU Wien data protection organisation](https://www.tuwien.at/tu-wien/organisation/zentrale-bereiche/datenschutz-und-dokumentenmanagement/datenschutz/datenschutzorganisation); email from TU Wien's own website privacy notice, [PDF 2026](https://wsstl2027.fvv.tuwien.ac.at/wp-content/uploads/2026/04/Data-Protection-Declaration-Websites.pdf), section 2) | PARTLY | see R-A12 |
| A13 | 281 | Guess first on a slider with no pre-set value; store both; "half a day plus a column" | Consistent with body line 212 (Liu & Conrad, Maineri, Brucks on slider defaults). Implementation note: an HTML range input always shows a thumb, so the thumb must be hidden until the first touch. Storing the guess also needs a column, an insert grant (README:44), a tally column and a change to `finish_entry` (README:64 to 65) | CONFIRMED | |
| A14 | 282 | Hour and minute fields; "accept 0.25 to 18 h, query above 14 h, reject above 24 h" | README.md:23 `check (daily between 0 and 16)` rejects anything above 16, so the insert fails (join.html:189, error message at :192), and index.html:929 clamps to 16. The body's mistakes table (line 218) says "Reject above 24 h; between 20 and 24 h ask 'per day or per week?'". The range 18 to 24 h is left undefined | **CONTRADICTED** | see R-A14 |
| A15 | 283 | Raise the slider ceiling to 16 h; the database already allows 16; change the fill formula at line 162 from 11.5 to 15.5 | join.html:88 `max="12"`; :162 `((st.h-.5)/11.5*100)`; README:23 allows 16; (16 − 0.5) = 15.5 | CONFIRMED | |
| A16 | 283 | "Logged medians of 6 to 7 h" | Body line 212: 6.1 to 6.7 h (Zhang 2026, Chen 2026); not re-checked against the papers in this part | CONFIRMED (against the body) | |
| A17 | 284 | iOS 27 path "Settings > Screen Time > Daily Average > Week", German "Einstellungen > Bildschirmzeit > Durchschnitt/Tag > Woche"; iOS 26 fallback; Samsung "Weekly report"; Google guarantees one week | [Apple iPhone User Guide iOS 27](https://support.apple.com/en-us/guide/iphone/iphbfa595995/ios/27): "Tap Screen Time, then tap Daily Average", then Week or Day. [German iOS 27 guide](https://support.apple.com/de-de/guide/iphone/iphbfa595995/ios/27): "Bildschirmzeit", "Durchschnitt/Tag", "Woche". The EN guide mentions no Devices picker but does mention "combined Screen Time activity across devices", so the conditional "if you see Devices" is appropriately hedged. Samsung and the one-week rule: body lines 13 and 178 | CONFIRMED | |
| A18 | 285 | "Screen Time is off" button; never suggest toggling, because toggling may erase history | Body line 13 (single community reports); "may" is hedged | CONFIRMED | |
| A19 | 286 | Yearly figure as "at this week's pace", marked as a projection; weekly framing | Body line 212 (Culverhouse caveat, Kwon 2026). Today the big screen shows `daily*365` hours unlabelled (index.html:850, :909) | CONFIRMED | |
| A20 | 287 | Optional Tesseract.js 7 scan; "Asensio shows many prefer typing"; about 3.5 person-days | Synthetic headline 5 of 6 (res/headline_table.txt). Asensio et al. (published article, PDF page 16 of the LSE copy): "respondents still prefer a more traditional and rudimentary approach", which supports the claim, although the body (line 210) reports only completion rates. "3.5 person-days" is an estimate from research_notes/…/screenshot_ocr_methods.md:271 | CONFIRMED | |
| A21 | 288 | Optional Shortcut, test on iOS 26 and 27 first | Body line 236; action metadata checked locally (see C, row 6) | CONFIRMED | |
| A22 | 289 | Per-app look-up for Instagram, TikTok, YouTube; "at home" year track | Body lines 240, 244; the app list in join.html:157 includes all three | CONFIRMED | |
| A23 | 290 | Human tally of phone checks and a Pokey Case demo; "pickup guesses are the least accurate self-report; no personal data" | Body line 248 (Andrews 2015: estimates "did not correlate"). "No personal data" holds only if the tally records totals and the demo phone stores nothing | CONFIRMED | |
| A24 | 292 | Five things should stay out | Consistent with the body table, lines 257, 258, 263, 264, 267, 268 | CONFIRMED | |
| A25 | 292 | HCI group's Quick Self Check | [hci.tuwien.ac.at/ethics](https://hci.tuwien.ac.at/ethics/) links a "Quick Self Check", titled "Quick Research Ethics Self-Check" | CONFIRMED | |
| A26 | 292 | "TU Wien notes that venues usually require a formal ethics vote, which should be planned before collecting data" | [TU Wien RRP FAQ](https://www.tuwien.at/en/research/rti-support/responsible-research-practices/faq): journals and conferences are "likely to require proof of formal ethical review (ethics vote)", under the question about senior researchers involving their own students as participants. The FAQ says nothing about timing. On scope, PhD students can submit to the committee, and for master's theses the supervisor contacts the Service Unit; course projects are not mentioned. The consent guide (p. 5) sends students to their supervisor | PARTLY | see R-A26 |
| A27 | 294 to 300 | Stand time targets | Targets only; they add up to about 60 to 110 s plus the reveal, consistent with body lines 210 and 255 | CONFIRMED | |

## B. "Two tools come with this report" (lines 302 to 306)

| # | Claim | Evidence (scratch copy) | Verdict | Fix |
| --- | --- | --- | --- | --- |
| B1 | Standard library only, Python 3.9+ | Imports: argparse, csv, os, re, sys, collections, datetime, zoneinfo (usagestats_to_csv.py:24 to 30). Ran under 3.13.12 and 3.10 with identical output (`diff -r`). 3.9 is not installed; no 3.10+ syntax found | CONFIRMED | |
| B2 | `from_notes.py` is an identical copy | `cmp usagestats_to_csv.py from_notes.py` gives no difference | CONFIRMED | |
| B3 | Accepts `file` output for one user or all users | synthetic_file_0_daily: events=29; synthetic_file_all: users_seen=[0, 10], kept_user=0, same daily tables | CONFIRMED | |
| B4 | Accepts the `-c` compact layout | synthetic_c: same tables. The layout matches r2 `printLast24HrEvents` (`beginTime`/`endTime` when compact, UserUsageStatsService.java:1926 to 1932) | CONFIRMED | |
| B5 | Accepts the `--checkin` layout | No sample in testdata. By code reading: r2 `checkin()` calls `printIntervalStats(pw, stats, false, false, null)` (UserUsageStatsService.java:1735 to 1743), the same layout the parser reads | CONFIRMED (by code reading, untested) | |
| B6 | Rejects the pretty-printed dump with a message | pretty.txt: "Event times are not epoch ms: use `dumpsys usagestats file ...` or `-c`.", exit 1 (code :78 to 79) | CONFIRMED | |
| B7 | Writes the five CSVs; daily_apps has (date, package, fg minutes, opens, notifications); daily_device has "app minutes without the launcher" | Five files written (:208 to 224). daily_apps also has a `launcher_or_systemui` column, and the device total excludes both launchers and `com.android.systemui` (:38 to 41, :223) | PARTLY | see R-B7 |
| B8 | Computed per local calendar day from raw events | `split_by_day` (:101 to 108) with `--tz` | CONFIRMED | |
| B9 | Foreground = union of resumed-to-paused intervals, force-closed at screen-off or END_OF_DAY; sessions open at shutdown dropped | :143 to 170, `union_ms` :111 to 118. Not mentioned: sessions still open at the end of the data are closed at the last event time (:175 to 178) | CONFIRMED | |
| B10 | Opens follow AOSP's launch-count rule | Parser :144 to 147 matches r2 UserUsageStatsService.java:531 to 538 (`ACTIVITY_RESUMED` whose package differs from `lastBackgroundedPackage`) | CONFIRMED | |
| B11 | Unlocks = keyguard-hidden events, approximate | :171 to 172 | CONFIRMED | |
| B12 | Invocation `python3 -I usagestats_to_csv.py us_daily.txt out --tz Europe/Vienna --user 0` | `--help` shows `input outdir [--tz TZ] [--user USER]` | CONFIRMED | |
| B13 | `make_synthetic_dump.py` builds dumps "in the exact AOSP 17 print layout" | It regenerates testdata byte for byte (`cmp`, daily and all modes). Key lines (`user=`, `interval=`, `file=`, `beginTime=… endTime=`, `Last 24 hour events (…)`) match r2. A full line-by-line check of every block (ChooserCounts, configurations, aggregations) was not done, and the synthetic `-c` window spans 45 h, not 24 | PARTLY | see R-B13 |
| B14 | `testdata/` holds six synthetic inputs | crlf.txt (ASCII, CRLF), pretty.txt, synthetic_c.txt, synthetic_file_0_daily.txt, synthetic_file_all.txt, synthetic_utf16.txt (UTF-16 LE with BOM, CRLF) | CONFIRMED | |
| B15 | 7 Dec: 40.12 screen-on minutes, 2 screen-ons, 2 unlocks, WhatsApp 10.0, Instagram 20.0, YouTube 9.9 closed by END_OF_DAY | Reproduced exactly (daily_device and daily_apps below) | CONFIRMED | |
| B16 | 8 Dec: 20.17 minutes including a session across midnight; one Instagram session open at shutdown dropped | The output is 20.17, dropped_open_at_shutdown=1. Undisclosed: the 12:00:00 to 12:05:00 screen-on period ending in `DEVICE_SHUTDOWN` is also dropped (:168 to 170 set `screen_start=None` without recording the interval), while its count and unlock still appear. So 8 Dec reports app minutes 22.08 > screen-on 20.17, and the dump's own aggregate says `screen-interactive: 2x for 1325000` (22.08 min) | PARTLY | see R-B16 |
| B17 | Same numbers from the multi-user, compact and UTF-16 copies | Identical daily_device and daily_apps for all four inputs | CONFIRMED | |
| B18 | A re-run gave identical output | My re-run: `diff -r` empty | CONFIRMED | |
| B19 | Limits: no real dump, keeps one user, no de-duplication across users, totals will not match Digital Wellbeing | `--user` default 0 (:200); the de-duplication key includes the user (:94). Minor: in `-c` input the in-memory package block is still written to package_totals.csv (package_rows=1) | CONFIRMED | |
| B20 | `gen.py` renders "the 20 synthetic screenshots and their degraded copies" into `img/` (not stored) | 20 images in total, including the degraded ones: 6 screens, 4 scrolled iOS pages, 4 JPEG and 6 webcam-style copies (gen.py:204 to 216; 20 keys in res/tesseract.json). There is no `img/` folder | PARTLY | see R-B20 |
| B21 | `run_tess.py` runs four Tesseract configurations | raw_psm3, raw_psm11, pre_psm11, pre2_psm11 (run_tess.py:45 to 49; the docstring still says "3 configs") | CONFIRMED | |
| B22 | `vision_ocr.swift` runs Apple Vision at accurate and fast | `level` accurate or fast, plus language correction on or off; res/ has vision_acc_corr, vision_acc_nocorr and vision_fast | CONFIRMED | |
| B23 | `fmt.swift` prints Apple's German and English duration formats | en_US, en_GB, de_DE, de_AT in four unitsStyles plus Duration formats (not run) | CONFIRMED | |
| B24 | `score.py` applies a label-anchored, OCR-tolerant EN/DE parser and scores it | Docstring and code: label regexes plus `norm()` tolerant mode via `PARSER=tolerant` | CONFIRMED | |
| B25 | `res/` keeps the per-engine JSON, the error list, headline_table.txt and preprocessed images | tesseract.json, three Vision JSONs, errors.json, headline_table.txt, pre/ (36 PNG) | CONFIRMED | |
| B26 | Caveats: approximated fonts and layouts, guessed German labels, post-hoc tolerant rules, the CLI stands in for Tesseract.js | gen.py docstring: layouts "drawn from memory"; run_tess uses `/opt/homebrew/bin/tesseract`; `norm()` rules mirror the logged errors (for example "A" read for "4") | CONFIRMED | |
| B27 | Both tested only on synthetic data; next step is 20 to 40 real screenshots or one real dump, with consent | Consistent with the files | CONFIRMED | |

### Tool run results (from the scratch copy only)

Commands, run in `/private/tmp/claude-501/s/328473737053/scratchpad/verify2/v7/android_usagestats`:

- `python3 -I usagestats_to_csv.py --help`: exit 0. The help text lists the accepted inputs (`file`, `--checkin`, `-c`), says pretty output is not supported, and documents the CSVs and rules.
- `python3 -I usagestats_to_csv.py testdata/<f>.txt out/<f> --tz Europe/Vienna --user 0` for each file:

| Input | Console summary | Exit |
| --- | --- | --- |
| synthetic_file_0_daily | events=29 package_rows=5 aggregation_rows=3 users_seen=['(none listed)'] dropped_open_at_shutdown=1 | 0 |
| synthetic_file_all | events=29 package_rows=7 aggregation_rows=3 users_seen=[0, 10] kept_user=0 dropped=1 | 0 |
| synthetic_c | events=29 package_rows=1 aggregation_rows=0 users_seen=[0] dropped=1 | 0 |
| synthetic_utf16 | events=29 package_rows=5 aggregation_rows=3 dropped=1 | 0 |
| crlf | events=2, screen-on 16.67 min (1,000,000 ms, correct) | 0 |
| pretty | "Event times are not epoch ms: …" | 1 |

daily_device.csv, identical for the daily, all, `-c` and UTF-16 inputs:

```
date,screen_on_minutes,screen_on_count,unlocks,notifications,app_fg_minutes_excl_launcher
2026-12-07,40.12,2,2,1,39.9
2026-12-08,20.17,1,1,2,22.08
```

daily_apps.csv (same four inputs): 7 Dec launcher 0.03, YouTube 9.9, Instagram 20.0, WhatsApp 10.0 (1 notification). 8 Dec YouTube 20.08 with 0 opens (END_OF_DAY continuation), Instagram 0.0 with 1 open (session dropped at shutdown), WhatsApp 2.0.

Extra checks: `--user 10` on synthetic_file_all keeps only `com.work.app`, 10.0 min. `make_synthetic_dump.py daily` and `all` reproduce the two testdata files byte for byte. Decoding the UTF-16 file and normalising CRLF gives exactly synthetic_file_0_daily.txt. The Python 3.10 run matches the 3.13 run.

AOSP cross-checks (fetched `android-17.0.0_r2` sources by `?format=TEXT`): the launch rule is at UserUsageStatsService.java:531 to 538; checkin layout at :1735 to 1743; compact `Last 24 hour events` at :1896 to 1932; `file` for all users prints `user=N` (UsageStatsService.java:2405 to 2420); the bug report runs `usagestats -c` (dumpstate.cpp:1683).

## C. Corrections table (lines 310 to 322)

Earlier report = `reports/Screen time data access iOS Android.md` (now identical to the 05:16 backup); "pre-verification" = `reports_BACKUPS/2026-12-09_0411_before_verification/`.

| Row | (a) What the earlier report or notes said | (b) Support for the new statement | Verdict |
| --- | --- | --- | --- |
| 1 AOSP source | Earlier report lines 9, 188 and 200 cite `+/refs/heads/main/…` for present-tense behaviour (it never says "current" in words, but uses main as the source of present behaviour) | gitiles log of `refs/heads/main`: newest commit 1cdfff555f, Wed 26 Mar 2025. r2 manifest commit 8946a827ca, 1 Dec 2026, "Manifest for Android 17.0.0 Release 2" | CONFIRMED |
| 2 Retention | Line 9: "deletes daily files after 10 days, weekly files after 4 weeks, monthly files after 6 months and yearly files after 2 years" | r2 UsageStatsDatabase.java:116 `DEFAULT_DAILY_STAT_RETENTION_DAYS = 10`, `prune()` :1009 to 1033 (2 y, 6 m, 4 w, `mDailyRetentionDays`); r2 UserUsageStatsService.java:98 `SUPERVISED_DAILY_STAT_RETENTION_DAYS = 30`, gated by `enableSupervisionPackageUsageApis()` (:209 to 219) | CONFIRMED |
| 3 Buckets | Pre-verification line 184: "the classic buckets probably drift from local midnight" | r2 `loadActiveStats` :1612 to 1644: with the flag, the next daily bucket starts at midnight, weekly on ISO Monday, monthly on the 1st, yearly on 1 January, with the comment "affects all users, not just supervised ones"; without it, `beginTime + INTERVAL_LENGTH` | CONFIRMED |
| 4 Compact dump | Notes, `research_notes/Screen time data access iOS Android/android_technical_access.md:153`: last-24-h events "printed only when not compact" | r2 `dump(…, compact)` calls `printLast24HrEvents(pw, !compact, …)` (:1749 to 1750), which prints events with epoch ms when compact; dumpstate.cpp:1683 `RunDumpsys("CHECKIN USAGESTATS", {"usagestats", "-c"})` | CONFIRMED |
| 5 ADB commands | Earlier lines 193 to 196 and pre-verification lines 163 to 166: only `dumpsys usagestats file 0 daily/weekly/monthly/yearly` | r2 UsageStatsService.java:2405 to 2430: without further arguments `file` loops over every unlocked user; with a user id, only that user | CONFIRMED |
| 6 Shortcuts action | Earlier line 19: "Shortcuts action 'Get App & Website Data' (iOS 26, output undocumented)"; line 46 the same name | Local `/System/Library/ExtensionKit/Extensions/IntelligencePlatformDataActionsAppIntentsExtension.appex/…/extract.actionsdata` on macOS 27.2.1: `CalculateAppUsageIntent`, title "Get App & Website Activity", iOS and macOS introduced 26.0; output is an array of `AppUsageResultEntity` ("Activity") with `app`, `url`, `totalDuration`, `description`; no total, pickup or notification field | CONFIRMED |
| 7 iOS Battery screen | The earlier report mentions a 10-day Battery figure only once, reporting a 2020 study (line 280: "the Battery screen's 10-day average suggested underestimation", Hodes & Thomas 2020). It never offers the Battery screen as a current iOS route; the pre-verification version has no such mention | [Apple 102432](https://support.apple.com/en-us/102432): "the battery usage percentage over the last eight days"; per-app minutes not documented. The new statement is supported, but "Cited the 10-day battery view" overstates the earlier error | PARTLY |
| 8 iOS help path | Earlier line 28: "On iOS 26 the path is Settings > Screen Time > See All App & Website Activity", correct for iOS 26. The same paragraph already says an adult's report sits "now under Settings > Screen Time > Daily Average" on iOS 27, with a "check … on a real iOS 27 phone" caveat | Apple iOS 27 guides (EN and DE) fetched: "Tap Screen Time, then tap Daily Average"; "Durchschnitt/Tag" | PARTLY |
| 9 Sysdiagnose | Earlier line 60: "for about 250 ms"; line 346 open question "how many days a sysdiagnose's PowerLog covers" | [Apple Platform Support](https://support.apple.com/guide/platform-support/supd3f43814e/web) (published 21 Oct 2026): "for 1 to 1.5 seconds, then release them". Battery UI 10 days (about 15 with the upgrade file): body line 55 (iLEAPP); not re-run here | CONFIRMED |
| 10 Typed look-ups | Earlier line 250: "type the values (daily values for five days, not a weekly average)" | Asensio et al., published article (LSE PDF, page 8): "This resulted in a total of 30 questions". SocArXiv preprint (OSF download): Enhanced Recall "10.0 minutes", "7.0 minutes for Screenshot", relation "seems to be linear" | CONFIRMED |
| 11 Apple Data Act page | Earlier line 284: "an EU Data Act page … could not be read during verification" | Apple EU Data Act notice, English V3 PDF (3 pp.): no "Screen Time"; points to "Analytics & Improvements > Analytics Data" and "Export All Health Data"; contact eudataact@apple.com | CONFIRMED |

## D. Conclusion (lines 324 to 328)

| # | Claim | Body support | Verdict | Fix |
| --- | --- | --- | --- | --- |
| D1 | The most detailed records are a dumpsys argument on Android and, on the iPhone, "a battery ledger inside a sysdiagnose that disagrees even with PowerLog" | The body names the Mac's Biome stream as the per-session source (lines 21, 39) and calls the API data "coarser than the Mac's session log" (line 80). The sysdiagnose holds 10 daily and 24 hourly buckets (lines 55 to 63). Its disagreement with PowerLog is supported (line 55) | NOT SUPPORTED | see R-D1 |
| D2 | EU access rights attach to whoever holds data; on-device design leaves the user as the only holder | Lines 194 to 202 | CONFIRMED | |
| D3 | The Data Act design duty applies "only to phones sold since September 2026"; a plausible compliance question for 2027 | Line 194: units "placed on the EU market after 12 September 2026", "where relevant and technically feasible". "Sold" is not the legal trigger | PARTLY | see R-D3 |
| D4 | "useful changes of the past months": a Shortcuts action that "hands out per-app durations without a developer account"; an Android flag that could make 2027 the first 1 January yearly bucket | The action exists since iOS 26.0 (metadata `introducedVersion 26.0`, about September 2025), and its output is known from metadata plus one blogger; line 43 says it "has still not been run on an iPhone". The flag part matches line 11 and r2 code | PARTLY | see R-D4 |
| D5 | A real year next December needs a collector now; 2026 cannot be rebuilt from any phone | Lines 11, 39, 43, 162, 170 | CONFIRMED | |
| D6 | "The phone's own figure is worth having only for about four weeks" | iPhone about 4 weeks (line 7); Android built-in screens one week guaranteed, typically 7 to 10 days (lines 13, 19, 182) | PARTLY | see R-D6 |
| D7 | Ask for a belief, let the phone contradict it, add a room measurement | Recommendations at lines 281, 290; body lines 212, 248 | CONFIRMED | |
| D8 | The design needs "a closed database, an age check and a privacy notice that names who is responsible" | Line 280 requires more (legal basis, withdrawal, DPO); TU Wien guide and GDPR Art. 13 require still more (A12) | PARTLY | see R-D8 |

---

## Exact replacements for every non-CONFIRMED item

**R-A2 (line 274, first sentence, replace the opening up to the closing parenthesis):**
> The prototype's phone page (commit 2d894b7, 8 December 2026) asks for a first name, "Average screen time per day" on a slider from 0.5 to 12 h in quarter-hour steps that starts at 4 h with a visible "4 h" label, a top app, books read and an optional feeling about one's screen time, behind a single "I'm fine with my first name and answers being used as described above" checkbox and with no age question; the iPhone help still names "See All App & Website Activity", and the Android help says "On some phones it's under Apps or Battery" and "Estimate a typical day from the last few days" (read-only: `~/Developer/university_related/unwrapped2026.github.io/join.html`, lines 84 to 136).

**R-A5 (line 274, second sentence):**
> Its database setup gives `entries` the read policy `using (true)` and grants the public role select on every column except `created_at`, including books and feeling (`README.md`, lines 30 and 43), so anyone with the published key in `config.js` can read every row, including the books and feeling of everyone still waiting or playing; the big screen itself fetches them that way (`index.html`, line 917).

**R-A8 (line 274, the Ma et al. clause):**
> while science-museum visitors took on average 43 seconds to decode a complex visualization and 54 seconds to reach a first correct interpretation ([Ma et al. 2019](https://arxiv.org/abs/1907.13193)).

**R-A9 (line 274, last two sentences):**
> That budget rules out every log-extraction route as the core and leaves a number the visitor looks up on the phone and enters, which the prototype approximates with a pre-set slider and a help panel. The changes below sharpen it.

**R-A10 (line 278, whole row):**
> | 1 | Close public reads of books and feeling: revoke `anon` select on `books` and `feel` (`README.md` line 43) and let the big screen fetch them through a security-definer function that checks the screen key, for example a `start_entry` that returns them; keep `id`, `name`, `daily`, `app` and `status` readable, because phones poll their own waiting entry (`join.html` lines 199 to 202) and the big screen polls the queue (`index.html` lines 883 and 917) | Today anyone with the public key can read the books and feeling of everyone waiting or playing, which contradicts `README.md` line 75 and the page's privacy text (`join.html` line 130) | under a day |

**R-A11 (line 279, whole row):**
> | 1 | Add a required "I am 14 or older" checkbox, with "Under 14? Come to the stand with a parent", and decide how a parent's consent is noted | DSG § 4(4) sets 14 as the age of own consent for information society services offered directly to a child ([RIS](https://www.ris.bka.gv.at/Dokumente/Bundesnormen/NOR40212006/NOR40212006.html); GDPR Art. 8); whether a free exhibit page is such a service is doubtful, but 14 is still the safest threshold (inference), and Apple treats Austrians under 14 as children ([Apple Support 125666](https://support.apple.com/en-us/125666)) | minutes |

**R-A12 (line 280, whole row):**
> | 1 | Complete the privacy text: who is responsible (the team as students in 187.B09, with an email), what is collected and why, legal basis (consent), what the big screen shows (name, hours, app, books and feeling during the story; name, hours and app on the leaderboard), who receives data (Supabase as processor in an EU region; GitHub Pages, which logs visitors' IP addresses), deletion after the exhibition, withdrawal at any time by email, the rights of access, rectification, erasure, restriction and portability, the right to complain to the Datenschutzbehörde, and TU Wien's data protection officer (Mag.a Christina Thirsfeld, datenschutz@tuwien.ac.at); replace "anonymous count" with "kept without your name" | TU Wien's consent guide marks these points as mandatory under the GDPR ([Leitfaden Einverständnis](https://www.tuwien.at/fileadmin/Assets/forschung/Forschungsethik/Leitfaden_Einverstaendnis.pdf), pp. 6 to 7); GDPR Art. 13 | an hour |

**R-A14 (line 282, whole row):**
> | 2 | Enter the checked value as hour and minute fields labelled "Daily average (Week view)"; accept up to 24 h after raising the database check from 16 to 24 (`README.md` line 23) and the big screen's clamp (`index.html` line 929), ask "per day or per week?" between 20 and 24 h, reject above 24 h | Matches the screen, avoids rounding and unit errors; today any value above 16 h makes the insert fail | half a day |

**R-A26 (line 292, last sentence):**
> If the team might publish results later, TU Wien's research-practice FAQ notes that journals and conferences are "likely to require proof of formal ethical review" for studies with students as participants ([TU Wien RRP FAQ](https://www.tuwien.at/en/research/rti-support/responsible-research-practices/faq)); because such a review is normally sought before data collection (inference, the FAQ does not address timing), it should be planned first, through the lecturers.

**R-B7 (line 304, the CSV list):**
> and writes `events.csv`, `package_totals.csv`, `event_aggregations.csv`, `daily_apps.csv` (date, package, foreground minutes, opens, notifications, a launcher flag) and `daily_device.csv` (screen-on minutes and count, unlocks, notifications, app minutes without launchers and System UI),

**R-B13 (line 304):**
> Next to it, `make_synthetic_dump.py` builds dumps in the AOSP 17 print layout (key lines checked against `android-17.0.0_r2`), and `testdata/` holds six synthetic inputs.

**R-B16 (line 304, the 8 December clause):**
> 8 December: 20.17 screen-on minutes from the session across midnight; a five-minute screen-on period that ended in `DEVICE_SHUTDOWN` is dropped like the Instagram session left open at shutdown, so that day's app minutes (22.08) exceed its screen-on minutes

**R-B20 (line 306, first clause):**
> `gen.py` renders the 20 synthetic images (six screens, four scrolled iOS pages, four compressed and six webcam-style copies) into `img/` (regenerate them, they are not stored),

**R-C7 (line 318, row 7):**
> | iOS Battery screen | Mentioned the old Battery screen's 10-day average only when reporting Hodes & Thomas (2020); said nothing about what iOS 26 shows | iOS 26 shows 8 days of per-app battery percentages only, no minutes documented |

(The same overstatement appears in the body at line 35, "which still cited the Battery screen's 10-day average"; that line lies outside this part's scope.)

**R-C8 (line 319, row 8):**
> | iOS help path | Main path Settings > Screen Time > See All App & Website Activity (correct for iOS 26); iOS 27's Daily Average mentioned only with a "check on a real phone" caveat | iOS 27: Settings > Screen Time > Daily Average ("Durchschnitt/Tag"), confirmed in Apple's English and German iOS 27 guides |

**R-D1 (line 326, first sentence):**
> The most detailed usage records on both platforms are not framed as the user's data at all: on Android a `dumpsys` argument prints them, and on the iPhone they surface only as a sync stream that a Mac can read and, without a Mac, as a battery ledger inside a sysdiagnose that disagrees even with PowerLog.

**R-D3 (line 326):**
> the Data Act's design duty applies only to phones placed on the EU market after 12 September 2026, which turns the missing export button from a product gap into a plausible compliance question for 2027.

**R-D4 (line 326):**
> Meanwhile the useful changes are small and technical: an iPhone Shortcuts action, available since iOS 26, whose shipped metadata shows per-app durations without a developer account (not yet run on a phone here), and an Android flag that could make 2027 the first year whose phone-side yearly bucket starts on 1 January.

**R-D6 (line 328):**
> The phone's own figure is worth having only for one to four weeks (about four on the iPhone, a week to ten days on Android) and only through the visitor's eyes,

**R-D8 (line 328, last sentence):**
> That design needs no developer account and no screenshots leaving the phone; it needs a database closed to public reads, an age check and a complete privacy notice that names who is responsible, how to withdraw and where to complain.

---

## Crucial omissions (for running the exhibit lawfully and safely)

1. **Processors and recipients are missing.** Visitors' browsers send their IP address to GitHub Pages, which logs it: "the visitor's IP address is logged and stored for security purposes" ([GitHub Docs](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages)). Entries go to Supabase, whose DPA "supplements and forms part of" its Terms and uses the EU SCCs for transfers ([Supabase DPA](https://supabase.com/legal/dpa)). Both belong in the notice (GDPR Art. 13(1)(e), (f)). Choosing the EU region (README.md:15) should be confirmed in the project settings.
2. **The "anonymous count" is neither a count nor anonymous.** `tally` stores one row per visitor (`day`, `app`, `daily`, `books`, `feel`; README.md:34 to 38, :64 to 65). While `entries` still hold `name`, `daily` and `app` in the same order, each tally row can be linked back to a name. The privacy text (join.html:130) should say "kept without your name", and `entries` should be deleted as soon as the exhibition ends (README.md:79).
3. **Books and feeling are shown publicly.** The story greets the visitor by name (index.html:480, :689, :713), shows books (:598 to 610) and quotes the feeling answer, "On your phone, you told us …" (:702 to 708), on the big screen. The privacy text says only that these answers are "used for your story", not that the story is public.
4. **Anyone can put names on the public screen.** The insert policy and grant (README.md:31, :44) let anyone holding the public key add entries, with no moderation, rate limit or name filter. Someone could enter offensive text or another person's name with a high number. A staff "skip or hide" function behind the screen key, and a short rule at the stand, would cover this.
5. **CSV exports escape the deletion promise.** README.md:78 suggests exporting tables to CSV. An export of `entries` copies first names outside the "deleted after the exhibition" promise (join.html:132). Export only `tally`, or drop names first, and delete the exports with the database.
6. **Withdrawal and complaint routes after the event.** Today withdrawal is possible only "at the stand" (join.html:132). An email address, the rights list and the DSB complaint route (Barichgasse 40-42, 1030 Wien, per the TU Wien guide p. 6) are needed (GDPR Art. 13(2)(b) to (d)).
7. **The age check needs a parent path.** GDPR Art. 8(2) asks for "reasonable efforts" to verify parental consent where Art. 8 applies; the report does not say how a parent's consent at the stand would be noted.
8. **Minor: the screen key travels once in a URL** (`?key=`, README.md:76; index.html:853 to 854). It is removed from the address bar, but the request still reaches GitHub Pages and possibly the browser history. The report itself warns against query strings at line 236. Typing the key into a prompt on the exhibition computer avoids this.

## Notes on method

- Web pages were fetched with WebFetch until a usage limit; after that, public pages (GitHub Docs, Supabase DPA, AOSP gitiles, Apple's Data Act PDF, the Asensio preprint) were fetched with `curl` into `/private/tmp/claude-501/s/328473737053/scratchpad/verify2/v7/web/`. EUR-Lex returned an empty page, so the GDPR Art. 8 and 13 wording was checked on the gdpr-info.eu mirror. The consensus.app link for Ma et al. returned HTTP 403, so the arXiv abstract was used.
- The Supabase key in `config.js` was not copied into any output.
