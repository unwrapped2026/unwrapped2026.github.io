# Changelog: second fact-check round applied to "Screen time collection methods compared.md"

Applied on 9 December 2026 to `reports/Screen time collection methods compared.md` (pre-edit copy: `reports_BACKUPS/2026-12-09_0516_merged_before_reverification/`). Each line gives the section, what was wrong, and what the report says now. A fix that several verifiers asked for is listed once, under the file that found it first, with the others named in brackets. Word count (`wc -w`): 12,137 before, 14,543 after; without table pipes and separator rows, 11,615 before and 13,995 after.

## 1_summary_and_iphone.md

1. Title: "Every route to screen time ends within weeks" overstated the body (Android keeps 6 monthly and 2 yearly totals). Now "Every route to detailed screen time ends within weeks". [also 8 C1]
2. Summary: "about four weeks of detail on the iPhone" was a floor stated as typical. Now "at least about four weeks (a median of about five weeks in one forensic study)". Same fix in the Save section, retention paragraph, route table (Settings row), corrections table and conclusion; the Mac-side store keeps its confirmed single-source "about four weeks", now labelled as the Mac-side figure.
3. Summary: the Shortcut's output was stated as fact. Now "read from Apple's metadata, untested on an iPhone"; body says per-app and per-website durations. [also 8 C3, 9 R1]
4. Summary: "fits the one to three minutes a walk-up visitor gives an exhibit" had no source. Now "one value fits the one to two minutes this report budgets per visitor, an estimate", consistent with the stand table and the Shortcut paragraph. [also 6 C63, 8 C2]
5. Heading "Phones keep 10 to 28 days of detail" contradicted the measured iPhone retention. Now "Phones keep ten days to about five weeks of detail, then delete it".
6. Retention, iOS store history: "Up to iOS 17 RMAdminStore; on the iOS 18 and 26 images DeviceActivity instead" was contradicted by iLEAPP's own sample data. Now RMAdminStore documented for iOS 12 (Magnet) with iLEAPP rows up to 17.6.1, DeviceActivity rows on iOS 17.5 to 17.6 and 26.3 to 26.5 images, none on iOS 18; iLEAPP screenTimeStore.py added. [also 8 #1, #2, E1]
7. Retention: "Third parties converge on about four weeks" hid their inconsistency and ignored the one measurement. Now "about four weeks, inconsistently" plus Addai et al. (at least 29.3 days on all 22 iPhones, median 36.8).
8. Retention: "reaches back to roughly 11 November". Now "at least to about 10 November"; how far Settings shows is undocumented.
9. Preconditions: "Setup Assistant has a skippable Screen Time pane". Now a pane that device management can skip.
10. Preconditions: Screen Time toggling "erases" usage (single source). Now most answers say so, one 2025 poster says it no longer did; thread 256053528 added.
11. Preconditions: BGR "inconsistent iOS 27 usage reports that Apple has acknowledged". Now BGR relays one user's report; Apple acknowledged broader problems according to The Verge.
12. Preconditions: "since 2019 every certified phone" overstated the rule. Now phones with Google services launching on or upgrading to Android 9 or 10 after 3 September 2019; current wording not public. [also 4 row 18]
13. Preconditions: vivo users 666/999 named in reverse and "naive sums tripled". Now 666 private space, 999 second space, real app time; only mirrored screen and keyguard events triple screen-on and unlock counts. [also 4 row 21, 8 C24]
14. Route table, iPhone built-in screens: "about 4 weeks". Now "about 4 weeks or more (third-party estimates)".
15. Route table, Android built-in screens: "typically 7 to 10 days" had no source. Now "one week required, one to over two weeks observed, up to four reported on Samsung"; Samsung Community link re-added in the Digital Wellbeing paragraph. [also 4 rows 22 and 83, 8 C11]
16. Route table, root: "the only public jailbreak". Now "the first public iOS 26 jailbreak (Dopamine 3.0)".
17. Settings: the analytics quote was attached to the end-to-end encryption claim. Now CloudKit end-to-end encryption, and the quote attributed to Apple's Screen Time analytics.
18. Mac: "Timing's paid editions import the same data". Now Expert and Connect plans only.
19. Mac: "blocked by macOS privacy controls" was not re-tested. Now the stores were found present and freshly modified, and both exporters document the Full Disk Access requirement.
20. Backups: "Forensic sources from 2018 to 2022" cited only 2018, and "very probably show nothing" ignored iLEAPP's backup-snapshot index. Now a 2018 test plus the Roots vendor statement, the iLEAPP index, and "probably, but not certainly".
21. Backups: privacy.apple.com omits Screen Time "because" of encryption (inferred). Now it lists no Screen Time and omits end-to-end encrypted data, which includes Screen Time sync; scheduled downloads in the EU, UK and Japan.
22. Mac (omission 1): added that an iOS 27 iPhone needs a Mac on macOS 27 and where the iOS 27 switch sits (also Save section).
23. Mac (omission 2): added aw-import-screentime's warning that stitched intervals can be shorter than Screen Time's.
24. Preconditions (omission 4): added that iOS 26 still has a Devices picker while iOS 27 combines devices.
25. Retention (omission 5): the supervision flag is new in r2 (absent from 16.0.0_r1 to _r4 and 17.0.0_r1), so only QPR2 builds can have it.
26. Preconditions (omission 6): Digital Wellbeing's own database kept a little over two weeks on a 2020 Pixel and is flushed within 24 hours of switching it off.
27. Shortcut (omission 7): added the three names in circulation, the feature flag and the German action name.

## 2_sysdiagnose.md

1. Trigger: "since the capture starts on release both work". Now the two Apple documents conflict, neither hold time is tested on iOS 27, and a short press is probably enough because the 2023 PDF says capture starts on release (inference).
2. Trigger: "a screenshot lands in Photos". Now a stray screenshot may appear because one is taken at the same moment.
3. Location: `pymobiledevice3 crash sysdiagnose` was described as fetching existing archives. Now it waits for one triggered while connected; `crash pull` fetches older ones and `crash clear` deletes finished ones.
4. Location and visitor verdict: "not automatically removed" and "left indefinitely" rested on Elcomsoft alone. Now attributed to Elcomsoft, Apple documents no retention, and the visitor file stays "for an undocumented time, removable only from a computer".
5. Location: "users report no way to delete them in Settings" was unverifiable. Now "forum users report no delete option in Settings (search results only)".
6. Contents: the graph section was called per-day totals. Now ten running totals up to the snapshot, one day being the difference between neighbours, measured on test data only.
7. Contents: "about 15 days with an upgrade file" generalised one fixture. Now an upgrade file keeps the ten days before the last update and extends the range only by how long ago that was (15 days on the fixture), and ten days need ten days of use. Same fix in Direct answers, own-phone verdict and corrections table.
8. Contents: "only 2 of 39 hourly per-app values matched within 5%". Now PowerLog had no value for 34 of 39, and 2 of the 5 shared ones matched within 5 seconds or 5%; conclusion now says PowerLog "only partly confirms" the ledger. [also 8 #45, C6]
9. iLEAPP: the two report names were cited only to the release page. Now powerlog.py and batteryUISysdiagnose.py are cited too.
10. iLEAPP: `ileapp.py` was given as the command for the DMG. Now the DMG binary path, `python3 ileapp.py` for source installs, and the existing-output-folder rule.
11. iLEAPP: Battery Life profile "adds PowerLog detail only from installation onward". Now "very probably" (inference) with Mahalik 2019.
12. Privacy contents: Wi-Fi coordinates, phone numbers and "app install history going back years" (contradicted). Now serial numbers (also on iOS 26), nearby networks, shutdown and Wi-Fi logs back years, app install logs about ten days; coordinates only in older archives (empty on both iOS 26 sysdiagnoses); dialled numbers shown on a full file system image, not yet on a sysdiagnose.
13. Comparison table: "Sysdiagnose, ADB, Shizuku dump: raw logs, richest". Now battery-accounting runtime for the iPhone, raw events for Android, and an iPhone metric PowerLog only partly confirms.
14. Sysdiagnose table: removed to save length; its one unique detail (stored hourly widths unreliable on iOS 27.0) moved into the text.
15. How-to (omissions 1 to 6): added the trigger time and `IN_PROGRESS_` name, `~/Downloads` and the hidden `~/Library` path, `-tz Europe/Vienna`, summing only Hour rows, the `unifiedlog_iterator` binary, Python 3.11 to 3.15 for source installs, and deleting the phone copy.
16. Contents (omission 7): added the iOS 16 PowerLog per-app notification table, unknown for iOS 26/27.
17. Battery screen (omission 8): added that its relation to the ten daily buckets needs a phone check (body and test list).
18. Own-phone verdict: "five minutes of iLEAPP" had no source. Now "a few minutes of iLEAPP at most", with the measured four and six seconds stated. [8 C21]

## 3_apple_developer.md

1. Developer heading and first sentence: a flat "yes, and a paid one". Now no account is needed for one's own data; only an own Screen Time API app needs the paid program. Same in Direct answer 4. [9 C3, R6]
2. Membership: "the only free option is an invitation to an existing institutional team". Now also a new TU Wien membership under Apple's fee waiver; the institution's Account Holder files distribution requests.
3. Membership (omissions 1, 4, 5): added what the fee buys for certain, that approval criteria and timeline are unpublished, that the fee recurs, and the enrolment conditions.
4. What an app gets: "Apple's support engineers called this ..." could not be checked by part 3 (part 8 read it via WebFetch). Now "a June 2026 forum reply attributed to Apple's developer support", with the note that only one of two checks could read it.
5. What an app gets: activityData quote completed ("another app or platform"); "Austrian account qualifies" now adds iOS 26.4 and that "located" is undocumented.
6. What an app gets: "an unanswered 2023 forum post". Now two replies, none accepted.
7. What an app gets: SensorKit pseudonyms were cited to a page that does not say so. Now cited to Apple's SensorKit bundleIdentifier documentation.
8. Step 5: now cited (thread 862067).
9. Step 7: Developer Mode now cited to Apple; "Screen Time on" marked as presumed, no source; Simulator claim marked single source.
10. Step 8: "for other people's phones only". Now any TestFlight, Ad Hoc or App Store build, for the app and each extension; App and Website Usage approval undocumented.
11. Step 9: TestFlight internal testers must be team members; TestFlight is licensed only for testing (DPLA 7.4).
12. Sketch caveats (omission 7, 9 M4, M5): added that the function writes no file, bundle IDs may be nil, rows from several devices mix, the window starts at "now minus 28 days", and data access moves away from Opal or one sec.
13. screentime.md: "open-source" and "file export behind a subscription". Now public source without a licence file, everything beyond a first Markdown note behind a paid Pro tier.
14. Licence: the 3.3.3(P) paraphrase dropped the exclusions. Now adds "for focus and productivity", other purposes, "in organizational settings" and another adult's device, version of 29 October 2026.
15. Licence: 5.1.2 "explicit prior permission". Now prior permission, explicit for third parties, plus 5.1.1(ii) easy withdrawal.
16. Exhibit paragraph: TestFlight was presented only as slow. Now licensed only for testing, continuous demo distribution prohibited (DPLA 7.4, Guideline 2.2), Ad Hoc only for one's own organisation (DPLA 7.3).
17. Exhibit paragraph: "Two uses remain legitimate" overstated. Now one use clearly within the licence (development build on Aaron's own iPhone as a personal viewer), a self-management app only via the App Store, and a team-phone display as a licence grey zone.
18. Route table, Developer API: "EU customers". Now customer installs on EU devices with EU accounts, own development builds anywhere, licence limits use and sharing.
19. Comparison table, native app: "exhibit on a team phone only". Now iPhone: only a personal app keeping data on its owner's phone, team-phone display a grey zone; Android: team phone.
20. Summary, Direct answer 6, conclusion: licence verdict now carries "on this report's reading (not legal advice)". [8 C5, 9 R11]
21. Corrections table: new TestFlight row.

## 4_android.md

1. Retention: "current code is published only as release tags". Now tags and release branches; r2 is the head of `android17-qpr2-release` (QPR2, announced 3 December); corrections row likewise. [row 89]
2. Buckets: "an injected `END_OF_DAY` event closes each day". Now only when misaligned buckets are rebuilt (start-up, clock or time-zone change); ordinary rollovers add none.
3. Buckets: "the yearly bucket running in December 2026 began before the change". Now with the flag a 2025 bucket is replaced by one labelled 1 January 2026 holding only data from the switch-over; monthly and weekly likewise (omission 3).
4. Route table and in-app paragraph: "Pixel: since last full charge" was not on the cited page. Now per-app battery use with no period stated and a battery-level chart since the last full charge (Pixel Help 2819525). [also 5 claim 44, 8 #168, C16]
5. Route table: "Pixel Data Act data: battery only". Now battery and temperature.
6. dumpsys: "which the public app API hides" was wrong for the durations. Now only the launch count and the event IDs are system-only.
7. dumpsys: event line fields listed as always present. Now required fields plus optional ones where set.
8. Commands to avoid: `--checkin` "so the next consumer gets fewer days". Now only the next `--checkin` reader loses days; `file` still sees them.
9. Commands: "No published test exists" (unverifiable). Now "was found", noting ScreenTrace's real `--checkin` and plain dumps.
10. Shizuku: the thedjchi fork 13.7.0 was named as an Android 17 fix (contradicted). Now it shows the same loop; users name Shizuku-Next and a patched RazGame beta, one the Play Store build; the `ADB_ENABLED` cause is cited.
11. Shizuku: "Android 17 stops ADB over Wi-Fi when Wi-Fi is lost" implied Wi-Fi was optional before. Now Wireless debugging always needed Wi-Fi (Android 15 already stopped it on disconnect), and Android 17 closes the hotspot workaround.
12. Shizuku (omission 1): USB ADB named as the robust route on Android 17; Shizuku-Next version added.
13. Bug report: "Battery Historian archived since 2019". Now archived, last updated July 2019; link text made specific.
14. Exporters: "All of them ... none reads the monthly or yearly buckets". Now the open-source ones; App Usage History's paid "yearly views" unknown.
15. Exporters (omission 4): any Usage Access app can read the six monthly and two yearly buckets (also Save section).
16. Exporters (omission 5): installs through the F-Droid app should avoid the restricted-settings step (inference); Samsung Auto Blocker can block such installs.
17. Google API: `queryAppUsageDuration` "returns calendar-aligned daily totals for 30 days". Now daily to yearly buckets, past 30 days only, flag on.
18. Commands (omission 6): clock and time-zone changes shift or delete stored files; added to the do-not list.
19. Commands and conclusion (omission 2, 9 R10): a gapless log needs a dump at least every nine days.
20. Android route table: removed as a duplicate of the main route table after its corrections were carried into the main table and body. [rows 83, 86; 8 C11, C20]
21. Comparison table: the dump row said Shizuku needs a computer. Now "a computer except for Shizuku". [row 88; 8 C12]
22. Conclusion: "could make 2027 the first year". Now "the first full calendar year ... on builds that enable it".
23. Digital Wellbeing: Android Headlines describes redesigned app-activity screens, not a redesigned dashboard. [8 #113, C24]
24. Health Connect and Samsung US links updated to their redirect targets. [8 #110, #114]

## 5_eu_law_and_alt_sources.md

1. Data Act: "usage data ... is product data" and "usage patterns in scope". Now product data only if designed to be retrievable (Art. 2(15)); "usage patterns" from the FAQ's camera example (Q6); smartphones named in Q7.
2. Data Act: Art. 4 "in force since". Now "applicable since".
3. Data Act: Screen Time placed on the wrong side of Recital 20 (not supported). Now Screen Time syncs end to end and on by default, FAQ Q5a and Q13a cut against Apple, Q21 for it, and no authority has decided; heading now "whether it reaches Screen Time is unsettled". Same in Direct answer 5 and conclusion.
4. Data Act: "an iPhone or Pixel bought this autumn is probably such a unit". Now only if that unit was first placed on the EU market after 12 September 2026, which the purchase date does not show. Same in the request paragraph and conclusion. [claims 35, 84]
5. Data Act (omission 2): FAQ Q22 on products already on the market.
6. Data Act (omission 5): pending Digital Omnibus amendment, marked as seen only in a search summary.
7. Vendors: Samsung Customization Service "records the app's usage" and "the one vendor-held app-usage dataset". Now third-party apps the service connects to, collected "mithilfe von Online-Datenbanken oder Verzeichnissen", notice in force since 20 April 2023, only vendor dataset found that mentions duration, untested.
8. Vendors (omission 6): Samsung keeps operation data two years (German retailer copy).
9. GDPR: "a decision Google can still appeal". Now Google could appeal; whether it did is not public.
10. Request paragraph (omissions 4, 7): Google EUDA retention caps a request at about eight weeks; Austria had no separate Data Act authority by May 2026.
11. In-app: "No time dashboard for Snapchat". Now no self-view dashboard; Snapchat Family Center shows parents a teen's average since January 2026.
12. In-app: "the app counters see only one app on one device" (contradicted). Now each sees only its own app; TikTok's 2023 help counted all devices; YouTube includes computer viewing.
13. In-app: TikTok's three previous weeks upgraded from "single report" to the archived TikTok help page.
14. Downloads: "Only two common downloads contain real durations" (contradicted). Now three, with Apple Music Play Activity.csv; also in the comparison table, priority row and Direct answer 5.
15. Downloads: "both can take up to 30 days". Now Netflix up to 30 days; Spotify states none, a third-party guide about 5 and up to 30.
16. Downloads: TikTok 180 days. Now per Yang et al., with a third-party claim of more.
17. Downloads: "All of these are ZIPs of JSON or CSV". Now if the user chooses JSON or CSV; HTML and TXT options noted.
18. Downloads: piebro quote corrected ("never leaves your computer").
19. Downloads: "only a Takeout of YouTube history is realistic within one visit". Now YouTube usually same day but can take days; Netflix's per-profile CSV is instant but lacks durations.
20. Sensors: "no validated watch-only detector exists". Now none "was found"; texting-while-driving detectors exist.
21. Sensors: "a quarter of phone use happens while moving". Now a median quarter fell in non-sedentary periods, about half of them active; DOI link.
22. Comparison table: in-app row "one app, 7 days" now 1 to 4 weeks; battery row now battery % (iPhone, Pixel), Samsung screen-on and per-app time, bytes; download row now months to lifetime, Apple Music, YouTube counts, same day to 30 days.
23. Comparison table: camera "89.5% to 96%" used an uncited driver-camera figure. Now 89.5% classification and 92.4% AP@50 (FPI-Det). [also 6 table, 8 C10]
24. Route table, Android legal exports: Samsung "Customization Service records only". Now a diagnostic dataset, app timing only in Customization Service records if enabled. [8 C17]
25. Conclusion: "the user the only holder". Now the only one who can read it.
26. Priority row "Only route to a real year": now durations from Spotify, Netflix or Apple Music; YouTube Takeout gives counts.
27. Citations (omission 9): Data Act and DMA now EUR-Lex ELI links, the FAQ the Commission's page. [8 link-form issues]

## 6_typing_screenshots_comparison.md

1. Typing: "The only randomized comparison" and "assigned 872 members". Now "the only ... found", 872 invited, starters randomised, 539 excluding 30 Huawei users.
2. Typing (omissions 1 to 3): added 28.6% valid totals and 37.8% invalid uploads among screenshot starters, that times are for finishers and screenshot time went on instructions, and 44.9% against 25.7% finding the task hard.
3. Typing: 20 to 25 seconds per value now labelled as this report's arithmetic, instructions included.
4. Sliders: Maineri now includes less rounding on smartphones and "inconclusive" anchoring results.
5. Sliders: "exactly the configuration these studies warn about". Now combines their risk features; no study tested a 47-step time slider.
6. Sliders: "logged medians of 6.1 to 6.7 h". Now median 6.7 h (Zhang, SSRN preprint) and mean 6.1 h (Chen); priority row says "logged averages". [8 C9]
7. Sliders (omission 4): Liu & Conrad's finding that removing the default raised missing answers (body and priority row).
8. Sliders (omission 5): Zhang's r = 0.20 for phone time (body and comparison table guess row). [8 E5]
9. OCR: citation to `headline_table.txt` for all figures. Now headlines from that file, shares and timings from `score.py` with the strict parser; tools section notes `errors.json` is the tolerant run.
10. OCR: "Tesseract's one failure was silent" and "depending on preprocessing". Now every Tesseract headline failure was the same silent misreading, Vision's returned no value, "depending on configuration".
11. OCR: "No phone benchmark ... exists". Now "was found".
12. OCR: "no published study validates any LLM". Now none found, with the 2026 preprint's 99.0% for an unspecified algorithm.
13. OCR: "the image carries the visitor's whole app list". Now the most-used apps and minutes.
14. OCR: "the two public parsers carry no licence" linked one. Now both named parsers linked, plus at least four more public parsers, none licensed. [8 C23]
15. OCR (omission 7): Claude EU-region processing only via partner clouds.
16. OCR (omission 8): Tesseract.js download about 5.4 MB with Brotli, 4.1 to 4.4 MB English only. [8 C19]
17. OCR: SmolVLM sizes now 180 to 260 MB quantised, over 500 MB at full precision (part 6 confirmed 180 to 360 with Florence-2; part 8 measured SmolVLM alone). [8 #151]
18. Booth: "most Android phones cannot AirDrop". Now Quick Share interoperability since June 2026 on named models, to Apple devices receiving from everyone.
19. Booth: Quick Share to Windows "needs Google's x64 app" (contradicted). Now 64-bit Windows 10 or later, Windows 11 on ARM.
20. Booth: "in every booth variant". Now every file-transfer variant; the webcam claim framed as a synthetic-test result.
21. Shortcut: "On the phone side the booth must decode". Now the booth decodes QR codes.
22. Shortcut: Web Share Target "only in Chromium on Android". Now Chromium browsers, on phones only Android, never Safari or iOS.
23. Shortcut: Tasker and Automate "need Usage Access" (not on their pages). Now cited to Android's UsageStatsManager documentation.
24. Priority row: "Asensio shows many prefer typing". Now typing was completed far more often; untested on real screenshots.
25. Comparison table: browser, booth-computer and cloud rows now mark time figures as estimates, the test as native Tesseract and one pipeline, "top apps" instead of the full list; human tally row now "unvalidated; visible checks only" instead of the unsourced "observation beats self-report".

## 7_exhibition_tools_corrections.md

1. Exhibition intro: page description lacked the optional feeling question and cited lines 87 to 136. Now includes it, "in English only", lines 84 to 136.
2. Exhibition intro: "select on every column including books and feeling". Now every column except `created_at`, key in `config.js`, books and feeling of waiting or playing entries, fetched and shown by the big screen. [8 C14]
3. Exhibition intro: Ma et al. "about 45 to 55 seconds". Now 43 and 54 seconds, linked to arXiv. [6 C64, 8 #197, C15]
4. Exhibition intro: "leaves the typed, checked number as the core, which the prototype already has". Now a number looked up and entered, which the prototype approximates with a pre-set slider.
5. Priority 1, public reads: the second option (played-only read policy) would break the queue. Now only the revoke plus screen-key function option, with the lines the queue depends on.
6. Priority 1, age: DSG § 4(4) applied without its scope. Now information society services offered directly to a child, GDPR Art. 8's "reasonable efforts", doubtful applicability, 14 as safest line, and a way to note parental consent.
7. Priority 1, privacy text: incomplete list. Now controller, data and purposes, consent, what the screen shows, recipients (Supabase under SCCs, EU region to confirm; GitHub Pages logging IP addresses), deletion, withdrawal by email, rights, complaint to the Datenschutzbehörde, TU Wien's data protection officer (Mag.a Christina Thirsfeld, datenschutz@tuwien.ac.at), nicknames, "kept without your name" because tally rows link to entries. [9 U4, R5]
8. Priority 2, hour and minute fields: "accept 0.25 to 18 h, query above 14 h, reject above 24 h" broke the 16 h database check (contradicted). Now accept 0.25 to 16 h, ask above 14 h, reject higher; raising the limit needs the README SQL check, the live database and the `index.html` clamp changed. Mistakes table aligned. [8 C8, 9 R3]
9. Priority 2 (omissions 4, 5, 8): new row to export only `tally`, delete `entries` and exports after the event, add a staff hide control, and type the screen key instead of `?key=`.
10. Ethics paragraph: "venues usually require a formal ethics vote" generalised the FAQ. Now journals and conferences for studies with students as participants; timing marked as inference.
11. Stand table: header now "Target time (estimate)"; Android row adds the two-or-three-day path.
12. Tools: CSV columns now include the launcher flag and exclusion of System UI.
13. Tools: "exact AOSP 17 print layout". Now key lines checked against r2.
14. Tools: undisclosed parser quirk. Now a screen-on period ending in `DEVICE_SHUTDOWN` is dropped from screen-on minutes but still counted, so app minutes (22.08) can exceed screen-on minutes (20.17). [4 parser check]
15. Tools: `--checkin` layout acceptance now "checked only with a hand-built sample"; sessions open at the end of the data closed at the last event.
16. Tools: "the 20 synthetic screenshots and their degraded copies". Now 20 images: six screens, four scrolled pages, four compressed and six webcam-style copies. [8 C13]
17. Corrections table, row 7 (Battery screen): overstated the earlier error. Now "mentioned the old 10-day average only when reporting Hodes & Thomas (2020)"; body sentence changed the same way.
18. Corrections table, row 8 (help path): now notes the earlier main path was correct for iOS 26 and that iOS 27 was mentioned with a caveat.
19. Conclusion: "most detailed records ... a battery ledger inside a sysdiagnose" ignored the Mac stream. Now a sync stream a Mac can read or, without a Mac, the sysdiagnose ledger.
20. Conclusion: Shortcut "hands out per-app durations". Now available since iOS 26, metadata promises durations, not yet run on a phone. [8 C3]
21. Conclusion: "worth having only for about four weeks". Now a week or more on Android, at least about four weeks on the iPhone.
22. Conclusion: requirements now a database closed to public reads, an age check and a complete notice naming who is responsible, how to withdraw and where to complain.

## 8_links_and_consistency.md

1. 13 consensus.app links removed: DOI links for Liu & Conrad, Maineri, Bhat, Liu et al. 2024, Culverhouse 2026b, Verbeij, Andrews; arXiv for Ma; Brucks, Zhang, Chen, Muench and Kwon now cited by venue without a link (no DOI in the verification files).
2. Mirror links replaced: five eu-data-act.com links and the eu-digital-markets-act.com link by EUR-Lex ELI links; the law-firm CDN copy of the Commission FAQ by the Commission's page; the Amazon-hosted Samsung notice kept but labelled, plus a German retailer copy, because Samsung's own portal needs a login.
3. Machine endpoints replaced: Europe PMC REST JSON by doi.org/10.2196/82846; the signed OSF download by doi.org/10.31235/osf.io/q8v35.
4. The `file://` link replaced by a plain-text citation of `extract.actionsdata` and `Localizable.loctable` (the error string sits in the latter), macOS 27.2.1 build 26B131.
5. Reused link texts made specific: Timing help vs Timing blog (canonical URL); one versioned URL for the iOS 27 user guide; MacRumors, Aug 2026 / May 2024 / June 2026; Culverhouse 2026a (JMIR mHealth) vs 2026b; Apple Shortcuts User Guide: API requests vs privacy settings; one link text per URL within each paragraph.
6. Redirecting links updated: Apple 102262 to the Personal Safety User Guide; Profiles and Logs to the Feedback Assistant page; fee waivers to the Account Help page; noyb to its resolved article URL; Commission gatekeepers to the portal page; Pixel help 14116441 to the Pixel phone copy; Parry et al. to its DOI.
7. Vague link texts: "GitHub" now "Battery Historian on GitHub, archived"; "Hugging Face" now "PaddleOCR PP-OCRv5 mobile models, Hugging Face"; "jsDelivr" now "jsDelivr, English model".
8. Shortcut handover: "exceeds the budget of a first-time visitor". Now "would use the whole stand time planned below" (C2).
9. Summary: the `dumpsys` route now carries "untested on a retail phone" (C4).
10. Corrections table: new rows for the iOS store history (an error carried over from the earlier report into the first version of this one), iPhone retention and Digital Wellbeing history; Android retention row extended (E1, E3, E4).
11. Header ranges unified to "Android 15 to 17 (18 beta)" (C20).
12. Unverifiable links kept with hedges: Apple Community 256197228 ("seen as search summaries") and Developer Forums 857037 ("as far as could be checked").

## 9_completeness_and_omissions.md

1. New "Direct answers" block after the summary, answering all ten questions in one to three sentences each.
2. New "Save your own data now" checklist (C1): retention figures, do-not list (toggling, Share Across Devices, deleting apps with Apple's quote, resets, clock changes, `--checkin`), ordered iPhone and Android steps.
3. Shortcut (C2): the specified-day and Start/End Date options as a probable, untested way to save past days (body and checklist).
4. Exhibition (C4): Android 55% and iOS 45% in Austria (StatCounter, November 2026), no daily average on Pixels, the last two or three days averaged by the page; added to the mistakes table, a priority-2 row and the stand table.
5. Mac route (U1): exporter commands, Full Disk Access tied to the Python path, removing the grant, and the Mac's Device pop-up.
6. Android prerequisites (U2): Build number seven times, Samsung Auto Blocker, the USB debugging prompt.
7. Data loss (U3): deleting an app removes its usage on all synced devices; sync on by default; mistakes table notes iOS 27 combines devices by default.
8. Exhibition (U5): German/English switch, screen-reader labels and a no-smartphone fallback (Statistik Austria).
9. Files (U6): the files one can end up with, in Direct answer 2.
10. Testing (U7): list of hands-on device tests in the verification section.
11. Shortcut handover (U8): privacy dialog, possible settings change, outside Apple's Family Controls licence (this report's reading), GDPR still applies; also in the priority and comparison tables.
12. Android status and Pause Point (U9, M2): Direct answers 9 and 5.
13. Sysdiagnose series (M3): one archive every ten days or less builds a continuous series.
14. iCloud Drive (M6): dumps and exporter files to be kept outside iCloud Drive.
15. Summary (R2): in-browser OCR now "promising", untested on real screenshots and phones; 3.5 person-days marked as an estimate.
16. Help text (R7): check on German and English iOS 27 phones, a Samsung and a Pixel before printing.
17. Year projection (R8): wording for an exhibit in January 2027.
18. Human tally (R9): cited to Andrews et al. 2015 and announced with a small sign.
19. New "How this report was verified" section: round 1 and round 2 figures, link results, gaps closed, remaining device tests, pointer to this folder.
20. Not added: M1 (Digital Fairness Act and KIDS Act proposals, optional and from notes only) and M7 (Monday or Tuesday averages, which the verifier said needs a phone check first).

## Editorial changes without a verification finding

1. Length: repetition tightened throughout to keep the report readable after the additions (see the word counts above).
2. The duplicate Android route table and the sysdiagnose table were removed (see 2.14 and 4.20).

## Edits to the earlier report, `reports/Screen time data access iOS Android.md`

1. Top: added a one-line note that it is superseded by "Screen time collection methods compared.md" in the same folder.
2. Line 7 (iOS store history): "Up to iOS 17 RMAdminStore ... on the iOS 18 and 26 images ... DeviceActivity instead" was contradicted. Now RMAdminStore documented for iOS 12 (Magnet), iLEAPP rows up to iOS 17.6.1 and none on iOS 18 and 26, DeviceActivity segments on iOS 17.5 to 17.6 and iOS 26 images and none on iOS 18; iLEAPP screenTimeStore.py link added. [1 #16, #17; 8 E1]
3. Line 9 (Android retention): "Android 5 to 9 kept daily files seven days". Now Android 5.0 to 8.1; Android 9 already kept ten days. [4 omission 7]
4. Line 9: the blog figure of seven days "matches only Android 9 and earlier". Now "Android 8.1 and earlier" (same error).
