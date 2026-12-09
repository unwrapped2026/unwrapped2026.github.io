# Changelog: applying the 9 December 2026 fact-check to the report

Report: `reports/Screen time data access iOS Android.md`. Pre-verification copy: `reports_BACKUPS/2026-12-09_0411_before_verification/`. Edited on 9 December 2026.

Format: **report section**: what was wrong → what it says now. A change that several verification files flagged is listed once, under the first file that flagged it, with the other files named in brackets. Row and item numbers refer to the claim tables in each verification file.

## From 1_iphone_no_developer.md (32 changes)

1. **Summary** (row 2; also V5 C-11): "Finder/iTunes backups don't contain the data" was stated flatly → "not known to contain the data (the forensic evidence dates from 2018 to 2022)".
2. **Summary** (row 17; also V4 C2, V5 C-10): "Google does not hold Digital Wellbeing data" was stronger than the body → "Digital Wellbeing data appears to stay on the phone".
3. **Summary** (row 18; also V4 C1, V5 C-1): "a guided lookup of the weekly average … completed about twice as often" (60% vs 36% is 1.7x; the typed task was daily values, not a weekly average) → "typing the values shown in Screen Time was completed about 1.7 times as often as uploading screenshots (60% against 36%), though typed values cannot be checked".
4. **Retention, iPhone paragraph** (row 20): "These sit in the RMAdminStore databases" (present tense) was contradicted by iLEAPP 2026 → RMAdminStore up to iOS 17; empty on tested iOS 18/26 images; segments now in a `Library/com.apple.DeviceActivity` store (iLEAPP link added).
5. **Retention, iPhone paragraph** (row 21): uncited "Since iOS 16 and 17 … Biome … SEGB" → Biome since iOS 16 (Belkasoft link added), SEGBv2 format since iOS 17.
6. **Retention, iPhone paragraph** (row 25): "third parties agree on about four weeks" → "mostly name about four weeks"; Timing also says "the last couple of weeks".
7. **Retention, Android paragraph** (row 29): Samsung users report "only about one week" → thread from about 2022 in which users report one to about four weeks.
8. **Retention, dates paragraph** (row 31): "roughly mid-November" → "about 11 November".
9. **Overview table, Android built-in screens** (row 33): "about 7 to 10 days" → "history undocumented, typically 7 to 10 days (some Samsung users report four weeks)".
10. **Overview table, backups iPhone cell** (rows 2, 81): "not in backups"; sysdiagnose "unverified on iOS 26/27" → not in backups in 2018 to 2022 tests, current store untested; sysdiagnose holds per-app screen-on and foreground seconds (iOS 26.5.2 and 26.6; days covered unverified).
11. **Overview table, backups Android cell** (row 34): "`adb bugreport` covers everything" → every service's default dump (for usage stats only the last 24 hours of events).
12. **Overview table, developer iPhone cell** (row 37; also V2 consistency table, V5 C-8): "export only in the EU since iOS 26.4" → export for EU customers, or in your own development build anywhere (plus licence note, see Brief).
13. **Overview table, root iPhone cell** (row 39): "law-enforcement tools only" → "mostly"; the only public jailbreak covers iOS 26.0 to 26.0.1 on A12/A13.
14. **Overview table, root Android cell** (row 40; also V3 consistency 1, V5 C-12): "no longer history" → usage-stats files have the same retention; Digital Wellbeing databases' retention undocumented.
15. **Settings report** (row 47): only Family Sharing devices need the 27 releases → Share Across Devices also needs the 27 releases on all of a person's devices (Apple iOS 27 guide link added).
16. **Settings report** (row 49): iOS 27 Pickups and Notifications called "unverified" → confirmed by Apple's iOS 27 guide; new path Settings > Screen Time > Daily Average; check layout before printing.
17. **Exhibition, help-text bullets** (row 49 follow-up): iPhone help used only the iOS 26 path → added the iOS 27 path (Daily Average, "Durchschnitt/Tag" in German).
18. **Exhibition, closing test sentence** (consistency 7; also V5 A-38, C-16): "Two tests should come before any of this is built" → only the Shortcuts test remains, before the Shortcut option is built; pickups question settled.
19. **Biome, first paragraph** (row 52): "On macOS 26 and 27 working open-source tools" → one tool states macOS 27; a forum report shows the stream on macOS 26.6.
20. **Biome, exporter paragraph** (row 60; also V5 #4, C-21): "7 commits, no releases" → created February 2026, 7 commits, one release (v2.0.0).
21. **Biome, exporter paragraph** (row 61; also V5 #3): Timing "Expert tier" not on the cited page → "Expert or Connect edition" per Timing's 2023 blog (link added); "can keep" data permanently.
22. **Biome, older stores** (row 62): knowledgeC finding stated as current → scoped "On macOS 14.5".
23. **Biome, older stores** (row 64): ScreenTime2CSV "(2023) probably … no breakage report" → "(2024) now return only Mac rows", confirmed by PR #6 (link added).
24. **Biome, older stores** (row 65): RMAdminStore holds "Settings-equivalent hourly totals" → per-app notification and pickup counts per hourly block, first pickup, longest session; per-app usage may have left RMAdminStore.
25. **Biome, local check** (row 68): "the App.InFocus folder … modified that day" → the `App.InFocus/remote/` folder was modified the day before; TCC blocked listings and reads.
26. **Biome, local check** (row 69): Full Disk Access for Terminal only → also for the Python interpreter; with iOS 27 on the phone the Mac must run macOS 27.
27. **Shortcuts, first bullet** (row 70): finit's description presented as the same action without noting its different name → notes that finit calls it "Get App & Website Activity".
28. **Shortcuts, evaluation paragraph** (row 73, confirmed; evidence added): added the third, undated description that uses yet another action name (Peter Clark link).
29. **Backups section** (rows 2, 77): "no newer source shows otherwise … will not produce" and knowledgeC/Biome attributed to Magnet → knowledgeC via Belkasoft; Biome via the 2022 GMU study, marked "not re-checked"; segments moved to DeviceActivity store; "very probably, but not certainly, produce no Screen Time usage".
30. **Backups section** (row 39): "this research found no public jailbreak" → Dopamine 3.0 (August 2026) for iOS 26.0 to 26.0.1 on A12/A13 (MacRumors link added).
31. **Backups, sysdiagnose** (rows 80, 81): Plaso cited as showing sysdiagnose content, and "whether current iOS still includes it … unverified" → Plaso shows the PowerLog table; iLEAPP reads it from iOS 26.5.2 and 26.6 sysdiagnoses, plus Battery UI files up to iOS 27.0 (link added); days covered still unverified.
32. **Backups, privacy portal** (row 82; also V5 #29): non-verbatim quote and "EU users" → verbatim "as it relates to use of iCloud, …"; "Users in the EU, the UK and Japan".

## From 2_apple_developer.md (27 changes)

1. **Developer section heading** (#1; also V5 C-8): "exports data only for EU accounts" → "customer installs can export data only on EU devices with an EU Apple Account".
2. **Paid membership** (#9): "the only free option" stated as fact → "the only free option this research found", with the reasoning (University Program gone, waivers only for organisations).
3. **Sandbox, DTS quotes** (#13, UNVERIFIABLE in V2): June 2026 quote from thread 834794 → kept unchanged, because V5 (#37) read the thread directly and confirmed the quote from an Apple DTS reply.
4. **Sandbox, Opal** (#14 note; also V5 minor list): Opal statement undated → dated January 2023, before iOS 26.4.
5. **Sandbox, development-builds bullet** (#19): "on devices in all regions" without Apple's condition → adds "when signed with an Apple-provided provisioning profile"; forum reports 844541 and 856132 show ordinary development builds work.
6. **Sandbox, one-app bullet** (#21): "silently resets the first" → "the first app's status reverts to `.notDetermined`".
7. **Sandbox, forum paragraph** (#23; also V5 #43): non-EU App Store fallback sourced to thread 844541, which does not show it → attributed to Apple's documentation (status never returns data access outside the EU); thread link dropped there.
8. **Sandbox, forum paragraph** (#22): thread 820283 presented as "forum reports" → "one unanswered forum report".
9. **Sandbox, DMA sentence** (#24): added thread 857037, which asks the DMA question and has no Apple answer.
10. **Sandbox, screentime.md** (#26): "The first app built on this path" → "An early open-source app … (repository created 28 November 2026)".
11. **Sandbox, screentime.md** (#28): "App Review devices sit outside the EU" → "App Review usually runs outside the EU".
12. **Sandbox, screentime.md** (#29): "file export without writing any code" omitted the price → adds the hard paywall (JSON, CSV, endpoint, scheduled exports need Pro).
13. **Hourly data, SDK sentence** (line-86 citation; also V5 #46): single file:// link, unlabelled → labelled as local files that work only on Aaron's Mac; added `_DeviceActivity_SwiftUI.swiftinterface`, where the sequences are declared.
14. **Hourly data, table** (#31): device models omitted iPod → "iPhone, iPod, iPad or Mac".
15. **Hourly data, table** (#33): "real bundle ID under data access" → expected but documented only for FamilyActivityData; test it.
16. **Hourly data, paragraph** (#35): "no per-session timestamps" → no per-session log; each segment has its longest activity (start, end) and first pickup.
17. **Hourly data, monitor bullet** (#40, UNVERIFIABLE in V2): iOS 26.6/27 threshold-bug report → kept unchanged, because V5 (#49) read thread 808470 directly and confirmed it.
18. **Hourly data, macOS bullet** (#44, #45): uncited → "(both checked in the macOS 27.2 and iOS 27.2 SDKs)".
19. **Step table, step 3** (#52): forum report stated as fact → "According to one unanswered forum report".
20. **Step table, step 5** (#54): 6 MB limit uncited → thread 735454 link added.
21. **Step table, step 7** (#56, #58): Developer Mode uncited; "Screen Time turned on" stated as fact → Apple Developer Mode link; "presumably, Screen Time turned on".
22. **Step table, step 8** (#60): "file on day one" attributed to Apple → attributed to the DEV blog; Apple states no waiting time.
23. **Step table, step 8** (#61): omitted the second entitlement → whether the App and Website Usage entitlement needs its own approval is undocumented; screentime.md lists both as awaiting Apple.
24. **Swift sketch** (sketch section): did not typecheck (`DateInterval` not in scope; `activitySegments` not found) and asked whether inner loops need `try` → replaced with V2's corrected version (`import SwiftUI`, function returning rows, inner sequences never throw); text says it typechecks against the iOS 27.2 SDK but has not been run on a device. Re-typechecked by the editor on 9 Dec 2026 (Swift 5 and Swift 6 with MainActor default isolation, target iOS 26.4): no errors.
25. **After the sketch** (#65): "Uploading is an intended use under Apple's … wording" → removed; rows can be shared "within the licence limits below".
26. **After the sketch / new licence subsection** (#66): "One rule still applies: App Review guideline 4.10" (contradicted by DPLA §3.3.3(P)) → "4.10 also forbids monetizing"; new subsection on the licence (see Brief, item 3).
27. **Exhibition, native-app paragraph** (V2 consistency, line 284): showing a dev build's data to visitors without a licence caveat → adds the licence check (showing a phone's usage to others may fall outside §3.3.3(P)).

## From 3_android.md (22 changes)

1. **Android settings screens** (#1): path "Settings > Digital Wellbeing & parental controls" → "Settings > Digital Wellbeing; on Pixels the entry reads 'Digital Wellbeing & parental controls'".
2. **Android settings screens** (#7; also V5 #65): Weekly report credited with notifications and unlocks → Weekly report shows daily average and most-used apps; notifications and unlocks come from the Digital Wellbeing screens.
3. **Android settings screens** (#8; also V5 #66, A-13): Huawei "Today and Last seven days" not on the cited page → "usage for the day and the past week".
4. **Android settings screens** (#9): "Xiaomi calls it 'Screen time'" (contradicted by Xiaomi's FAQ) → Xiaomi's FAQ for the European Xiaomi 14T uses "Digital Wellbeing & parental controls" (link added); some HyperOS guides say "Screen time".
5. **Android settings screens** (#10): "all read the same AOSP store, so a 7 to 10 day ceiling" → fed by the same service, dashboards typically 7 to 10 days; Digital Wellbeing's own databases have undocumented retention.
6. **Retention, Android paragraph** (consistency 5): Fortuna's seven days "contradicts the code" → matches only Android 9 and earlier; added version history (yearly three years until early Android 14; daily seven days in Android 5 to 9).
7. **dumpsys paragraph** (#12; also V5 #9): AOSP comment attributed to "a user ID and an interval" → the comment covers the no-interval case; an interval name limits it.
8. **dumpsys paragraph, summary and table** (#16, consistency 2): "In practice this is the full ten-day event log" → "According to the source code"; no debuggable-build check; no published retail Android 15 to 17 or Samsung test; makers can restrict dumpsys.
9. **dumpsys code block and cautions** (#21): `dumpsys batterystats --checkin` recommended → command now `-c`; caution added that `--checkin` prints the previous-cycle snapshot and deletes it (BatteryStatsService link).
10. **dumpsys cautions** (#22): usagestats `--checkin` warning uncited → UsageStatsDatabase.java (`checkinDailyFiles`) cited.
11. **dumpsys cautions** (#24): "the only maintained open-source parser" → "the only open-source one found (published January 2026, no commits since)".
12. **dumpsys cautions** (#25): dump "probably contains event types hidden from apps, such as notification interruptions" (contradicted by AOSP) → lists what apps really do not get (channel IDs, task-root/instance IDs, shortcut and locus events); notification-interruption events do reach Usage Access apps.
13. **Usage Access apps** (#26): path missing "Apps" → "on Pixels: Settings > Apps > Special app access > Usage access".
14. **Usage Access apps** (#31; also V5 #72): StayFree CSV/Excel and accounts not on the cited site → official site mentions no export; store listings describe CSV (Excel in older versions); APKMirror link added.
15. **Usage Access apps and table** (#32; consistency 4): "All of them backfill about ten days" → none can backfill more than about ten days; only UsageDirectPlus states a figure.
16. **Developer API and table** (#33; consistency 4): "no fee and no region" → no developer-program fee; Google Play publishing costs a one-time US$25 (Play Console Help link).
17. **Developer API, duration call** (#41): cited pages did not show the QPR2 addition or midnight alignment → API 37.2 diff and UsageStatsManager cited for these.
18. **Developer API, buckets** (#43, confirmed; hedge removed): "probably drift from local midnight" → "do drift", because AOSP starts a daily bucket at the first event after expiry (`loadActiveStats`).
19. **Developer API, Kotlin sketch** (sketch note): no mention of deprecation → comment that `queryEvents(long, long)` still works but `queryEvents(UsageEventsQuery)` is forward-compatible.
20. **Developer API, verification bullet** (#45): verification "for all install sources will begin in January 2027" → begins with seven distributors and expands to all sources over several months; ADB installs need no verification (FAQ link).
21. **Developer API, loggers paragraph** (#50): "both are closing"; listener freeze implied an end to logging → "Google keeps tightening both"; freezing cuts background work without stopping delivery; Android 18 Beta 1 memory limits.
22. **Exhibition, native-app paragraph** (consistency 8): sideloading warnings only → an ADB-installed demo build needs no developer verification.

## From 4_data_donation_research_gdpr.md (27 changes)

1. **Section heading** (row 1): "run into the same retention limits" (not argued in the section) → "Screenshots, research loggers, self-reports and GDPR requests compared".
2. **Typing vs screenshots** (row 2): "The only randomized comparison" → "The only randomized comparison … found", whose authors knew of no earlier one.
3. **Typing vs screenshots** (row 3; also V5 #89): base and year unclear → panel description, percentages refer to the 539 who reached the donation section, fieldwork late 2022; "online 2025, print 2026".
4. **Asensio table** (row 5; also V5 C-2): header "Break-off after instructions" → "Break-off after the task introduction".
5. **Asensio table** (C1; also V5 C-1): typed arm described as a lookup → "daily values for five days, not a weekly average".
6. **Asensio table** (rows 9, 10): 37.8% shown next to 36% as if one base; 28.6% omitted → "Of those who started the task, 37.8% …"; fewer than four apps added as a failure reason; 6.6% with four apps required, 28.6% for the total alone.
7. **Typing vs screenshots** (row 14): Ohme "11% … as cited by Asensio" → "about 12% (47 of 404)", cited directly.
8. **Extraction bullets** (row 16, context): Zhang sample undescribed → "(airline employees)".
9. **Extraction bullets** (row 17, C3): Culverhouse without sample or caveat → US caregivers of preschool children; the study warns against extending estimates to long-term habits.
10. **Extractors paragraph** (row 19): "no tool for Android screenshots was found" (contradicted) → Gabryxx7/screenshot-ocr, an early prototype (link added).
11. **Extractors paragraph** (row 20): "works on Safari through WebAssembly" (not in README) → README names no browsers; Safari needs a test.
12. **Extractors paragraph** (row 21): Display-P3 failure, issue 783 (contradicted: orientation metadata, fixed in 2023) → clause and link deleted.
13. **Extractors paragraph** (row 22): German label "Tagesdurchschnitt" → "Durchschnitt/Tag" per Apple's German guide (link added).
14. **Extractors paragraph** (row 23, UNVERIFIABLE): in-browser accuracy drop stated as fact → "will probably fall … (an inference; untested)".
15. **Extractors paragraph** (row 24): "No published validation … exists" → "This research found no published validation".
16. **Continuous logging, Murmuras** (row 27; also V5 #97): "spin-off" and "Android" not on the cited page → University of Bonn press release added; "Android (Google Play only)".
17. **Continuous logging, EARS** (row 29): "three weeks of use for 1,415 youth" → about 1,400 youth, app-use time only on Android (about 500); iPhones logged only keystrokes.
18. **Continuous logging, AWARE** (row 30): "archived since 2023" (contradicted) → original repository archived June 2023; client continues at awareframework/aware-client (last commit May 2025; link added).
19. **Self-reports** (row 40): Hodes & Thomas shown as "reference numbers wobble" → the two screens used different reference periods (10-day vs 7-day averages).
20. **Self-reports** (V5 preprint note): Zhang not labelled → "Zhang et al.'s preprint".
21. **GDPR** (row 44): "Google's Takeout-only answer to a noyb complaint … Article 15" → YouTube's answer to a 2018 access request, 2019 noyb complaint, Articles 12 and 15, appealable (noyb link added).
22. **GDPR** (row 46): EU Data Act pointer omitted → noted; its page could not be read during verification.
23. **GDPR** (row 47): "appears to stay on the device" without counter-evidence → adds the Play data-safety label's optional analytics on app interactions and installed apps (link added).
24. **GDPR, Samsung** (row 49): US notice only; "customer service" → UK/European notice covering frequency, time and duration of app usage (link added); requests via Privacy Support Page; "opted in".
25. **App lists** (row 50): "Liu et al. 2016" (wrong author) → "Malmi & Weber 2016"; "at least once"; 3,760 Android users.
26. **App lists** (row 51): Privacy International "four apps can uniquely identify a user" → Sekara et al. 2021 (91.2% of 3.5 million; DOI link added) plus the PI-reported study (95% for four installed apps).
27. **App lists** (V5 preprint note): Schmitt not labelled → "in a 2026 preprint".

## From 5_exhibition_sources_consistency.md (37 changes)

1. **Summary** (C-9): "Only since iOS 26.4 can an app read and export the numbers at all" → "take the numbers out of Apple's sandbox".
2. **Exhibition, first paragraph** (A-2, brief): default not stated → slider "starting at 4 h (`join.html:88`)".
3. **Exhibition, first paragraph** (A-4): books and feeling fields omitted → "books read and an optional feeling".
4. **Exhibition, first paragraph** (A-7): "First name, hours and app appear publicly" → "a yearly total (daily hours times 365)".
5. **Exhibition, first change** (A-9): storing both had no implementation note → "one more database column and grant".
6. **Exhibition, first change** (A-10): CHI 2026 study size missing → "A small CHI 2026 study (N = 25)".
7. **Exhibition, second change** (A-11, C-14): "medians 6 to 7 h … upper quartile above 8 h" (not in the body) → Zhang's median 6.7 h and upper quartile 8.3 h.
8. **Exhibition, second change** (A-12, brief): raising the max was presented as enough → fill formula at `join.html:162` must change too (15.5 instead of 11.5).
9. **Exhibition, help-text bullets** (A-13): "Huawei's Last seven days" → "Huawei's past-week view".
10. **Exhibition, help-text bullets** (A-14; also V3 consistency 7): Samsung "Digital Wellbeing and parental controls" and Xiaomi "Screen time" asserted → check on real phones before printing; Pixels and European Xiaomi "Digital Wellbeing & parental controls"; Samsung "Digital Wellbeing" per its help page (longer label unverified); Huawei "Digital balance".
11. **Exhibition, Culverhouse sentence** (A-16, C-15; also V4 C3): "statistically sound for the story's yearly extrapolation" (contradicted by Culverhouse) → reliable seven-day average, but Culverhouse et al. warn against reading it as a long-term habit; yearly figure stays a story device.
12. **Exhibition, fourth change** (A-17): flagging had no implementation note → "(another column)".
13. **Exhibition, fifth change** (A-18, C-1; also V1 row 18, V4 C4): "roughly halves completion" → "about 40% less often (36% vs 60%)", noting the study used five uploaded daily screenshots.
14. **Exhibition, fifth change** (A-19): failure modes "cropping, a hidden menu" not in the paper → "wrong screen, wrong day, missing information".
15. **Exhibition table, typed guess** (A-20, C-14): "r ≈ 0.2 to 0.5" (0.5 from an uncited source) → "r = 0.20 with logs in the largest recent sample".
16. **Exhibition table, screenshot** (A-22, C-2; also V4 C5): "38% invalid without checks" → "complete and valid: 6.6% with four apps required, 28.6% for the total alone".
17. **Exhibition table, Takeout/GDPR** (A-25, C-13): Android "partial" → "unconfirmed (app opens, no durations)".
18. **Exhibition, native-app paragraph** (A-26, C-18): "including hourly pickups and notifications" for both builds → only the iPhone build; it needs the paid membership and the phone registered to the developer account.
19. **Exhibition, scroll sentence** (A-30, C-17): "only through an accessibility service, now heavily restricted" → "Without root"; needs a Play declaration; revoked under Android 17's opt-in Advanced Protection Mode.
20. **Android loggers paragraph** (A-30, #81): Advanced Protection Mode not marked opt-in; The Hacker News unverifiable → "opt-in"; notes the page blocked automated checks and other outlets report the same.
21. **Exhibition, privacy choices** (A-31): "a fixed app list" → enforced only on the phone page; the database accepts any text.
22. **Exhibition, privacy choices** (A-33): "EU hosting" → "an EU-region database (the pages are on GitHub Pages)".
23. **Exhibition, privacy choices** (A-34, A-35): no qualifiers → "no cookies (only a local queue marker)"; deletion "a manual SQL step".
24. **Exhibition, database paragraph** (A-36; brief item 5): "the remaining risk" was a first name next to a daily figure → new paragraph: `using (true)` read policy plus `anon` select on all columns incl. `books`/`feel` (README lines 30, 43) and the public key in `config.js` let anyone read every row, contradicting README line 75 and the consent text; fix directions given.
25. **Exhibition, database paragraph** (A-37): "a nickname, rounding or a 'hide my number' option would close it" → these would not close the API gap; they help only against the public ranking by exact yearly total.
26. **Conclusion** (A-41, C-6; also V2 consistency): "Regulation has opened the iPhone's door" (no source ties it to the DMA) → "probably a response to EU rules, though neither Apple nor the Commission says so".
27. **Conclusion** (A-42, C-7; also V2 consistency): "for EU accounts … only after Apple approves the entitlement" → EU accounts on EU devices; approval only for apps given to others; plus the licence limit.
28. **Conclusion** (A-43, C-3; also V3 consistency 6): "Every route ends at a window of ten days to four weeks" (contradicts 6-month and 2-year Android totals) → detailed data ends at one to four weeks; beyond that Android's monthly and yearly totals, plus possibly a year of My Activity app opens.
29. **Conclusion** (A-44, C-5): "a genuine '2026 unwrapped' a year from now has to start a collector today" (logic slip) → "a genuine year unwrapped next December needs a collector started now; 2026 itself can no longer be rebuilt".
30. **Conclusion** (A-46, C-4): "forgets its owner's year within a month" → "forgets the details of its owner's year within weeks".
31. **Conclusion** (A-47, C-16, C-20): next steps dropped the second test and the currency caveat → Shortcuts test, database fix, and whether the fee (99 USD or local-currency price) is worth a development build on Aaron's own iPhone.
32. **Paid membership** (C-20): "99 USD per membership year" only → adds the local-currency price; check at enrolment.
33. **Android root heading** (C-12): "Root adds system-only fields, not more history" → "but no documented extra history".
34. **Links, ambiguous texts** (section B): 10 links named "[Apple]", 2 "[Google]", 2 "[Samsung]", 2 "[GitHub]" → specific texts (for example "Apple: fee waivers", "Google Android Help", "Samsung: Weekly report", "Arcascope/screen-scrape"); "Timing" split into "Timing help" and "Timing blog, 2023"; "iLEAPP" split into README, screenTimeActivitySegments.py and powerlog.py.
35. **Links, duplicates** (#29/#112, #10/#108): two URL forms of Apple 102208 → one (`en-us`); unversioned Apple guide link at the Share Across Devices sentence → the versioned iOS 27 guide.
36. **Links, wrong or moved targets** (#74, #80, #57): ALEAPP directory link → `wellbeing.py`, which holds the quote; Play policy 9888170 → its redirect target 16558241 (checked with curl); Apple's form marked "Apple ID sign-in required".
37. **Step table, step 9** (brief item 4c, prompted by V5's TestFlight checks): added that whether a TestFlight install counts as a customer install is undocumented.

## From the brief (coordinator additions and editorial changes, 12)

1. **Summary**: added the licence finding (data limited to parental controls or one's own device; very probably rules out sending visitors' usage to a shared screen).
2. **Summary**: added the urgent prototype fix (anyone with the published key can read every entry).
3. **New subsection "Apple's licence restricts the data to family controls and managing your own device"**: DPLA §3.3.3(P) as verified by the coordinator on 9 Dec 2026, paraphrased with one short quote; no EU exception; tension with the `activityData` documentation and unanswered thread 857037; labelled as the report's reading, not legal advice.
4. **New subsection "Could the exhibit collect iPhone visitors' usage with a developer account?"**: EU-only customer installs, TestFlight status unknown, five obstacles (licence, friction with the report's own completion figures, per-bundle approval, undocumented history depth, one app per device), recommended path (development build on Aaron's own iPhone; any app framed as personal screen-time management in line with Pokey Case, story stays on the visitor's phone; big screen stays typed input); App Clip use marked "not checked".
5. **Overview table, developer iPhone cell**: added "licence limits use to family controls or self-management".
6. **Exhibition table, native companion app row**: added the licence limit; verdict now "iPhone: only a personal app whose story stays on the phone. Android: demo phone or pre-exhibition study".
7. **New section "How this report was verified"** (before the Conclusion): methods, verdict table (314 claims: 210 / 82 / 4 / 15 / 3), link results, conflict rule, six open device tests, pointer to `verification/`.
8. **Conclusion**: added the licence limit and "in a database closed to public reads".
9. **Link check of new links**: the 29 links added in this version were each requested once with curl on 9 Dec 2026; all responded (200). Five old link targets were removed on purpose (two duplicates, the ALEAPP directory, the Play redirect source, tesseract.js issue 783).
10. **Length**: to stay near the 9,000-word target, some confirmed but minor details were cut: "They can only be reached through side doors" (summary), "so some intervals come out shorter than in Screen Time" (aw-import), "(bundle ID mapped to a name)" (nichtlegacy), "The tool tested on macOS 27 uses knowledgeC only for the Mac's own usage", "The core of the main app is short", and the separate summary clause on the free Personal Team (still in the body).
11. **Wording**: several sentences were merged or shortened without changing their claims (for example the iOS 27 paragraph, the screentime.md paragraph, the dumpsys paragraph, the native-app paragraph).
12. **Not changed, by decision**: Cult of Mac `?p=` link kept (it redirects correctly; the canonical URL was not fully recorded in V5); the 11 consensus.app links were not replaced with DOIs (V5 suggests this for sharing; DOIs for 8 of them are listed in V4 and V5; Zhang, Schmitt and Burnell have none there); the Wikipedia link for "Takeout has no Digital Wellbeing product" was kept although it supports the claim only by absence, because dsgreen.io is cited next to it and states it directly (V5 #63); the optional `-t 60` dumpsys flag (V3, unverified inference) was not added.
