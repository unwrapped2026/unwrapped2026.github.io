# Round 2 fact-check 4: Android (report lines 137 to 189, plus Android statements in lines 1 to 28, the comparison table, the corrections table and the conclusion)

Checked 9 December 2026 against `reports/Screen time collection methods compared.md` (328 lines). Every source was re-opened in this pass; the research notes and `verification/3_android.md` were used only to find URLs. AOSP code was downloaded at the tag (`?format=TEXT`, base64) into `/private/tmp/claude-501/s/328473737053/scratchpad/verify2/v4/src/` and read there; GitHub repos were read with `gh` or a shallow clone in the same scratch folder. No device was attached, nothing destructive was run, and the report, notes and tools were not edited.

## Verdict counts

| Verdict | Count |
| --- | --- |
| CONFIRMED | 72 |
| PARTLY (wording fix) | 19 |
| NOT SUPPORTED | 1 |
| CONTRADICTED | 1 |
| UNVERIFIABLE | 1 |
| **Total** | **94** |

The most serious problems: (1) the report names the thedjchi Shizuku fork 13.7.0 as a reported fix for the Android 17 start loop, but that fork has the same loop in its own issue tracker; (2) the yearly-bucket and `END_OF_DAY` statements in line 11 oversimplify the r2 code: on a build with the flag on, partial buckets can be labelled 1 January 2026, and `END_OF_DAY` events are injected only when buckets are rebuilt; (3) "Wi-Fi required on Android 17" suggests Wi-Fi was optional before, whereas Wireless debugging always needed Wi-Fi and Android 17 only closed a hotspot workaround; (4) "the public app API hides" `totalTimeUsed` and `totalTimeVisible` is wrong, because only `appLaunchCount` is system-only; (5) the Pixel "since last full charge" claim is not on the cited Google page.

## Claims table

Verdicts: C = CONFIRMED, P = PARTLY, NS = NOT SUPPORTED, X = CONTRADICTED, U = UNVERIFIABLE. Code paths are relative to the AOSP repo at `refs/tags/android-17.0.0_r2` unless noted.

| # | Report line | Claim | Source opened | Verdict | Evidence (paraphrase or quote under 15 words) |
| --- | --- | --- | --- | --- | --- |
| 1 | 3 | Android 17 has no screen-time export; Digital Wellbeing keeps data on the phone | [Google Android Help 9346420](https://support.google.com/android/answer/9346420?hl=en); [Android Headlines](https://www.androidheadlines.com/2026/11/google-digital-wellbeing-weekly-insights-gemini.html) | C | Help page shows a "today" chart and no export; beta recap has no export |
| 2 | 3, 9 | r2 keeps 10 days of raw events plus 4 weekly, 6 monthly, 2 yearly totals | `services/usage/.../UsageStatsDatabase.java` L116, L1013 to 1031 | C | `DEFAULT_DAILY_STAT_RETENTION_DAYS = 10`; `addYears(-2)`, `addMonths(-6)`, `addWeeks(-4)` |
| 3 | 3 | `dumpsys usagestats file` prints the whole store over ADB or on the phone via Wireless debugging and Shizuku | `UsageStatsService.java` L2405 to 2430; `DumpUtils.java` | C | Shell UID passes the dump check; untested on hardware, fragile on Android 17 |
| 4 | 9 | `refs/heads/main` has had no commits since 26 March 2025 | [gitiles log JSON](https://android.googlesource.com/platform/frameworks/base/+log/refs/heads/main?format=JSON) | C | Newest commit 1cdfff55, committed Wed 26 Mar 2025 20:38 -0700 |
| 5 | 9 | Current code is published only as release tags; newest is r2, manifest dated 1 Dec 2026 | `git ls-remote` heads and tags; [manifest r2 JSON](https://android.googlesource.com/platform/manifest/+/refs/tags/android-17.0.0_r2?format=JSON) | P | Manifest "Release 2" dated 1 Dec 2026, but release branches `android17-release` and `android17-qpr2-release` also exist |
| 6 | 9, 174 | r2 is the first tag with `queryAppUsageDuration`, i.e. QPR2 | `core/java/android/app/usage/UsageStatsManager.java` at 16.0.0_r4, 17.0.0_r1, r2; [QPR2 blog](https://developer.android.com/blog/posts/android-17-qpr-2-is-live-in-aosp) | C | 0 hits in 16.0.0_r4 and r1, 3 in r2; r2 commit = head of `android17-qpr2-release` |
| 7 | 9 | `prune()` keeps daily 10 days, weekly 4 weeks, monthly 6 months, yearly 2 years | `UsageStatsDatabase.java` L1013 to 1031 | C | Same constants as row 2; month and year are 30 and 365 days (`UnixCalendar`) |
| 8 | 9 | Raw events live only in the daily files, so about ten days back (to about 29 Nov) | `UserUsageStatsService.java` `reportEvent()` ~L907 | C | Events are added only to `currentDailyStats` |
| 9 | 9 | Under `enable_supervision_package_usage_apis` supervised users keep 30 days, pruned to 10 when supervision ends | `UserUsageStatsService.java` L98, L139 to 149, L209 to 220 | C | `SUPERVISED_DAILY_STAT_RETENTION_DAYS = 30`; prune "to respect the new, shorter retention" ("Family Link" is an inference) |
| 10 | 9 | 13 phones (9 on Android 16, 11 Samsung): daily stats "never exceeded 10.2 days"; median 331 days | [arXiv:2611.10309 PDF](https://arxiv.org/abs/2611.10309) | C | "never exceeded 10.2 days"; "median of 331 days"; marked not peer reviewed |
| 11 | 11 | Without the flag a bucket opens at the first event after expiry and rolls over 24 h later; month 30 d, year 365 d | `UserUsageStatsService.java` L1644, L1690, L1711 to 1725; `UnixCalendar.java` (r2 identical to main) | C | `beginTime = currentTimeMillis`; deadline `beginTime + 1 day`; `MONTH = 30 * DAY` |
| 12 | 11 | r2 keeps that behaviour when the flag is off | `UserUsageStatsService.java` L1644, L1690 | C | `else` branches unchanged |
| 13 | 11 | Comment says change "affects all users, not just supervised ones"; midnight, ISO Monday, 1st, 1 January | `UserUsageStatsService.java` L1603 to 1690 | C | Quote present; `WeekFields.ISO`, `withDayOfMonth(1)`, `withDayOfYear(1)` |
| 14 | 11 | "an injected `END_OF_DAY` event closes each day" | `UserUsageStatsService.java` L285 to 330, L488 to 553, L752 ff., L1507 to 1586; `IntervalStats.java` L318 | P | Event injected only in `rebuildIntervalIfNeeded()` (boot, clock, zone change); normal rollover adds none |
| 15 | 11 | Retail flag status unknown; `database-info 0` reveals it through midnight-named daily files | `UserUsageStatsService.java` `dumpDatabaseInfo`; L1690 | C | File name = bucket `beginTime`, which is local midnight with the flag (inference from code) |
| 16 | 11 | "the yearly bucket running in December 2026 began before the change, so no phone holds a true January-to-December 2026 total" | `UserUsageStatsService.java` `loadActiveStats()` L1613 to 1690 | P | Conclusion holds; but a 2025-started bucket is replaced by one labelled 1 Jan 2026 |
| 17 | 11 | Per-day figures must be computed from raw events | code as above | C | Follows from rolling or partly filled buckets |
| 18 | 13 | Since 2019 every certified phone must ship a dashboard (screen time, unlocks, notifications by app, day, hour) with at least one week of history | [9to5Google 2019](https://9to5google.com/2019/10/07/google-now-requires-all-android-devices-to-have-a-digital-wellbeing-app/) | P | Rule covers phones launching on or upgrading to Android 9/10 after 3 Sep 2019 |
| 19 | 13 | The system store records whether or not Digital Wellbeing is on | `UsageStatsService.java` (no user switch found) | C | Recording is done by the system service; no user-facing off switch in code |
| 20 | 13 | Store is per Android user; work profile, private space, clone are separate stores | `UsageStatsService.java` `mUserState`, `file` loop L2405 to 2420 | C | One `UserUsageStatsService` per user; `file` prints `user=<id>` blocks |
| 21 | 13 | vivo clone and private spaces are users 666 and 999, mirror system events, about threefold | [ScreenTrace requirements doc](https://github.com/Sunbeam-5/ScreenTrace/blob/main/docs/%E9%9C%80%E6%B1%82%E6%96%87%E6%A1%A3-%E5%B1%8F%E5%B9%95%E4%BD%BF%E7%94%A8%E6%97%B6%E9%97%B4App.md) | P | 666 = private space, 999 = second space; only SCREEN_*/KEYGUARD_* mirrored, ≈2.98× |
| 22 | 19 | Dashboard: one week guaranteed, "typically 7 to 10 days" | 9to5Google; [thebinaryhick 2020](https://thebinaryhick.blog/2020/02/22/walking-the-android-timeline-using-androids-digital-wellbeing-to-timeline-android-activity/) | P | "Typically 7 to 10" is unsourced; Pixel test saw "a little over two weeks" |
| 23 | 20 | Pixel battery screen covers "since last full charge" | [Pixel Help 6090612](https://support.google.com/pixelphone/answer/6090612?hl=en-GB) (fetched with curl) | NS | Page says "Tap Battery > Battery usage", "View by apps"; no period stated |
| 24 | 20 | Samsung battery screen: per-app usage plus screen-on and screen-off time | [Samsung ANS10002534](https://www.samsung.com/us/support/answer/ANS10002534/) | C | "app usage, along with Screen on time and Screen off time" |
| 25 | 21 | ADB `file` dump: raw events about 10 days plus weekly, monthly, yearly totals | rows 2, 33 | C | `dumpFile()` prints every stored file per interval |
| 26 | 22 | Wireless debugging plus Shizuku plus terminal gives the same dump, no computer | [Shizuku guide](https://shizuku.rikka.app/guide/setup/); Shell manifest | C | Shizuku runs as shell; Android 17 caveats in rows 49 and 50 |
| 27 | 23 | Bug report: 24 h of events, in-memory totals, battery history since last charge | `frameworks/native/cmds/dumpstate/dumpstate.cpp` L1478, L1675 to 1684 | C | DUMPSYS section plus `CHECKIN USAGESTATS` and `CHECKIN BATTERYSTATS` |
| 28 | 25 | Takeout and Data Portability: no Digital Wellbeing; Pixel Data Act data: battery only | [Data Portability scopes](https://developers.google.com/data-portability/user-guide/scopes); [Pixel Help 14116441](https://support.google.com/pixelphone/answer/14116441?hl=en) | P | EUDA "may include" battery data and device temperature, not battery only |
| 29 | 26 | UsageStatsManager after a Settings toggle; free; any region | [UsageStatsManager](https://developer.android.com/reference/android/app/usage/UsageStatsManager); `core/api/current.txt` | C | `PACKAGE_USAGE_STATS` public API; no regional gate in code |
| 30 | 27 | Root copies the same files plus Digital Wellbeing's databases | [ALEAPP artifacts](https://github.com/abrignoni/ALEAPP/tree/main/scripts/artifacts) | C | ALEAPP has `usagestats.py`, `wellbeing.py`, `swellbeing.py` parsers for full-file extractions |
| 31 | 141 | Dump guarded only by DUMP plus usage-stats check; shell passes without app-op | `core/java/com/android/internal/util/DumpUtils.java` L120 to 126, L176; `UsageStatsService.java` L3394 | C | `SHELL_UID` case returns true before the app-op check |
| 32 | 141 | Shell holds DUMP, PACKAGE_USAGE_STATS, MANAGE_NOTIFICATIONS, INTERACT_ACROSS_USERS | `packages/Shell/AndroidManifest.xml` | C | All four declared (plus INTERACT_ACROSS_USERS_FULL); no QUERY_APP_USAGE |
| 33 | 141 | `file <user> [interval]` prints every file with raw events and epoch-ms times | `UserUsageStatsService.java` L1774 to 1840 | C | `printIntervalStats(ipw, stats, false, false, null)`: no pretty dates, events kept |
| 34 | 141 | Per-app `totalTimeUsed`, `totalTimeVisible`, FG-service time and `appLaunchCount` "which the public app API hides" | `core/api/current.txt` L11374 to 11376; `system-current.txt` L4862 | P | Three durations are public getters; only `getAppLaunchCount()` is system API |
| 35 | 141 | Each event line carries time, type, package, class, instanceId, taskRootPackage, channelId | `UserUsageStatsService.java` `printEvent()` L1855 to 1894 | P | Optional fields printed only when set; `instanceId` only for activity events |
| 36 | 141 | Argument list, print code and 32 event types byte-identical to Android 16-era code | diff of main vs r2 (scratch) | C | `dumpFile`..`printEvent` identical; arg parsing differs only in whitespace |
| 37 | 141 | `file` alone dumps every unlocked user; `file 0` only the main user | `UsageStatsService.java` L2405 to 2430 (r2 itself) | C | "dump everything for all users", skipping users not unlocked |
| 38 | 141 | dumpsys stops a service dump after 10 s unless `-t` | `frameworks/native/cmds/dumpsys/dumpsys.cpp` L74, L139 | C | "TIMEOUT to use in seconds instead of default 10 seconds" |
| 39 | 143 | `--checkin` renames the daily files it prints, so the next consumer gets fewer days | `UsageStatsDatabase.java` L243 to 296, L1109 | P | Renamed `-c` files still indexed for `file`; only next `--checkin` reader loses days |
| 40 | 143 | `dumpsys batterystats --checkin` deletes a stored snapshot after printing | `services/core/.../am/BatteryStatsService.java` L3147 to 3149, L3377 to 3440 | C | Real check-in reads `mCheckinFile`, then `mCheckinFile.delete()` |
| 41 | 143 | `cmd usagestats delete-package-data` "Deletes all the usage stats for the given package" | `UsageStatsShellCommand.java` | C | Help text quoted exactly |
| 42 | 143 | No published test of `file` on retail Android 16/17 or One UI 8 exists | web search; ScreenTrace docs | U | Absence claim; only real `--checkin`/plain dumps (vivo, Redmi) found |
| 43 | 143 | PowerShell 5.1 `>` writes UTF-16, which the parser accepts | parser run in scratch | C | UTF-16 fixture gives identical CSVs (PowerShell default not re-opened) |
| 44 | 146 to 155 | Command block syntax (`-t 120` before service, `daily/monthly/yearly`, `database-info 0`, `-c`) | `dumpsys.cpp` usage; `UserUsageStatsService.stringToInterval()` L2091 | C | Interval names accepted; `dumpsys [-t TIMEOUT] ... SERVICE ARGS` |
| 45 | 158 | Check no file ends in "DUMP TIMEOUT" | `dumpsys.cpp` L300, L559 | C | Prints "DUMP TIMEOUT (…ms) EXPIRED" on timeout |
| 46 | 162 | Since Android 11 Wireless debugging lets the phone ADB to itself; Shizuku helper runs as shell | [Shizuku guide](https://shizuku.rikka.app/guide/setup/) | C | "works on Android 11 or above" |
| 47 | 162 | aShell You on F-Droid, v8.1.1 of 3 December 2026 | `gh api repos/DP-Hridayan/aShellYou/releases`; [F-Droid API](https://f-droid.org/api/v1/packages/in.hridayan.ashell) | C | v8.1.1 published 2026-12-03; F-Droid lists v8.1.1 |
| 48 | 162 | Official Shizuku 13.6.0 (May 2025) not updated since June 2025 | `gh api repos/RikkaApps/Shizuku` | C | Release 25 May 2025; last commit and push 18 Jun 2025 |
| 49 | 162 | Official build loops on Android 17, "with the thedjchi fork (13.7.0) and Shizuku-Next as the reported fixes" | [RikkaApps #2599](https://github.com/RikkaApps/Shizuku/issues/2599); [thedjchi #301](https://github.com/thedjchi/Shizuku/issues/301) | X | #301: thedjchi 13.7.0 shows same loop; fixes named are Shizuku-Next, RazGame beta |
| 50 | 162 | Android 17's code stops ADB over Wi-Fi whenever the phone loses Wi-Fi | `services/core/.../adb/AdbWifiNetworkMonitor.java` (r2, 16.0.0_r4); 15.0.0_r36 `AdbDebuggingManager.java` L663 to 690; [Shizuku-Next #209](https://github.com/rushiranpise/Shizuku-Next/issues/209) | P | True, but Android 15 already disabled adbwifi on disconnect; Android 17 closed a hotspot workaround |
| 51 | 162 | Apps targeting API 37 need a local-network permission | [Android 17 behavior changes](https://developer.android.com/about/versions/17/behavior-changes-17) | C | `ACCESS_LOCAL_NETWORK` runtime permission, NEARBY_DEVICES group |
| 52 | 162 | QPR2 blocks enabling Developer options during calls with unknown numbers | [QPR2 blog, 3 Dec 2026](https://developer.android.com/blog/posts/android-17-qpr-2-is-live-in-aosp) | C | "blocks enabling Developer options during calls with unknown numbers" |
| 53 | 162 | Shizuku must be restarted after every reboot | [Shizuku guide](https://shizuku.rikka.app/guide/setup/) | C | "startup steps need to be performed again after each reboot" |
| 54 | 162 | ScreenTrace: Apache-2.0, v1.0.0 of 8 Dec 2026, Chinese UI, Shizuku, JSON/CSV/HTML, uses `--checkin` | `gh api repos/Sunbeam-5/ScreenTrace`; `ShizukuShell.kt` L50, L53 | C | `CHECKIN_CMD = "dumpsys usagestats --checkin"`; release 2026-12-08 |
| 55 | 162 | Apps authorised in Shizuku get shell power; shell lacks `QUERY_APP_USAGE` | Shell manifest; Shizuku README | C | No `QUERY_APP_USAGE` in Shell manifest |
| 56 | 166 | Bug report has no file dump; DUMPSYS = plain `dumpsys usagestats`; check-in adds `usagestats -c`, `batterystats -c`; battery history; logs | `dumpstate.cpp` L1393 to 1406, L1478 to 1479, L1622 to 1628, L1675 to 1684; `dumpsys.cpp` `setServiceArgs` L330 to 342 | C | Default-priority services get only "-a", which usagestats ignores |
| 57 | 166 | `-c` prints the last 24 h of events with epoch-ms times | `UserUsageStatsService.java` L1749 to 1760, L1896 ff. | C | `printLast24HrEvents(pw, !compact, pkgs)` always runs |
| 58 | 166 | Seven bug reports: event log at most 2.9 h, system log body at most 3.1 h | arXiv:2611.10309 PDF | C | "never covered more than 0.121 days (2.9 h)" |
| 59 | 166 | On-phone "Take bug report"; Perfetto opens the zip directly | [Perfetto other-formats.md](https://github.com/google/perfetto/blob/main/docs/getting-started/other-formats.md) | C | "can directly open and process Android bugreport .zip files" |
| 60 | 166 | Battery Historian "archived since 2019" | `gh api repos/google/battery-historian` | P | Archived; last push 15 Jul 2019; archive date not shown |
| 61 | 166 | Bug report bundles logs, package lists, notification and account metadata | `dumpstate.cpp` (all services, logcat, package check-in) | C | Inference from what dumpstate runs |
| 62 | 170 | UsageDirectPlus: F-Droid, GPL-3.0, `usageDirectPlus-YYYY-MM-DD_HHmmss.sqlite3`, tables, screen events 15 to 18, no internet permission | clone of [UsageDirectPlus](https://github.com/aahmozart/UsageDirectPlus): `Export.kt` L61 to 63, `ScreenEvent.kt`, manifests; [F-Droid API](https://f-droid.org/api/v1/packages/aah.mozart.usagedirectplus) | C | Room schema v9; F-Droid v0.9.3; only PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, BOOT |
| 63 | 170 | App Usage History: CSV and JSON in free tier, undocumented columns, keeps every day | [superevilrobots.com](https://superevilrobots.com/apps/app-usage-history/) | C | "Nothing expires"; CSV columns not documented |
| 64 | 170 | Metron: open source, CI-built APK only; CSV with `duration_ms` and `open_count` | `gh api repos/ay-mich/metron` (`csvFormat.ts`, README, releases) | C | v1.0.0 (8 Dec 2026) has no APK asset; Apache-2.0 |
| 65 | 170 | All back-fill about ten days; none reads monthly or yearly buckets | UsageDirectPlus `EventLogRunnable.kt`; Metron docs; App Usage History page | P | True for open-source apps; App Usage History's paid "yearly views" unknown |
| 66 | 170 | Android 15+ greys out Usage Access for sideloaded APKs until "Allow restricted settings" | [Android Authority](https://www.androidauthority.com/android-15-restricted-settings-sideloading-3481098/); [Google Help 12623953](https://support.google.com/android/answer/12623953?hl=en) (curl) | C | Usage access added in Android 15; steps: App info > More > Allow restricted settings |
| 67 | 174 | Own logger free, any region; Play costs one-time 25 USD | [Play Console Help 6112435](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) | C | "US$25 one-time registration fee" |
| 68 | 174 | `queryEvents(long, long)` deprecated behind a flag for `queryEvents(UsageEventsQuery)` | `UsageStatsManager.java` L622 to 630; `current.txt` L11389 | C | `@Deprecated @FlaggedApi(...deprecate_old_query_events_api)` |
| 69 | 174 | `queryAppUsageDuration` "returns calendar-aligned daily totals for 30 days" | `UsageStatsManager.java` L1660 to 1702 | P | Totals per requested interval (daily to yearly), past 30 days only, empty if flag off |
| 70 | 174 | `QUERY_APP_USAGE` is `internal\|role`, granted only by two system-only invisible supervision roles | `core/res/AndroidManifest.xml` L8100; `packages/modules/Permission/.../roles.xml` | C | SYSTEM_SUPERVISION and SUPERVISION: `systemOnly="true"`, `visible="false"` |
| 71 | 174 | Looks like plumbing for Google's parental controls | rows 9, 70 | C | Labelled as appearance (inference); consistent with code |
| 72 | 174 | Developer verification from January 2027; ADB installs exempt; free limited accounts up to 50 devices | [verification FAQ](https://developer.android.com/developer-verification/guides/faq); [blog, 19 Nov 2026](https://developer.android.com/blog/posts/android-developer-verification-2027) | C | "Apps installed using ADB won't require verification"; 50 devices, no cost |
| 73 | 174 | Play app needs Prominent Disclosure immediately before the permission request | [Play User Data policy](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en) | C | "must be immediately preceded by an in-app disclosure" |
| 74 | 174 | Health Connect has no screen-time type | [Health Connect data types](https://developer.android.com/health-and-fitness/guides/health-connect/plan/data-types) | C | Categories: Activity, Body, Cycle, Nutrition, Sleep, Vitals, Wellness |
| 75 | 174 | Android 18 Beta 1 (4 Dec 2026) mentions no usage-stats change | [Android 18 Beta 1 blog](https://developer.android.com/blog/posts/the-first-beta-of-android-18) | C | Memory limits, MessageQueue, Photo Picker; nothing on usage stats |
| 76 | 178 | Google documents only a "today" chart with screen time, times opened, notifications | [Google Android Help 9346420](https://support.google.com/android/answer/9346420?hl=en) | C | "The chart shows your device use today." |
| 77 | 178 | Redesigned dashboard and Weekly Insights (1.50 beta) unreleased, no export | Android Headlines (10 Nov 2026); [How-To Geek, 5 Dec 2026](https://www.howtogeek.com/google-wants-you-to-use-your-phone-less-at-the-cost-of-hyper-intrusive-ai/) | C | "has not announced an official public release date"; no export mentioned |
| 78 | 178 | Samsung Weekly report shows daily average and most-used apps | [Samsung ANS00085547](https://www.samsung.com/us/support/answer/ANS00085547) | C | "daily average screen time" and most-used apps of the week |
| 79 | 178 | DW retention undocumented; 2020 test: a little over two weeks on Pixel, one week on Samsung | thebinaryhick 2020 | C | "no documentation about how long Digital Wellbeing keeps its data" |
| 80 | 178 | Root copies the databases; unlocking the bootloader wipes the phone | ALEAPP parsers (row 30) | C | Standard Android behaviour; not re-sourced beyond ALEAPP |
| 81 | 178 | Data Portability API has no Android or app-usage scope | Data Portability scopes page | C | myactivity scopes: maps, myadcenter, play, search, shopping, youtube |
| 82 | 178 | Takeout My Activity once recorded "Used <app>" opens without durations | [r-bloggers 2019](https://www.r-bloggers.com/2019/02/data-driven-introspection-of-my-android-mobile-usage-in-r/) | C | `title` "Used …" plus `time`; no duration field |
| 83 | 182 | Settings screens: 7 to 10 days (Samsung users up to 4 weeks) | as row 22 | P | Same unsourced "7 to 10"; 2020 Pixel test exceeded two weeks |
| 84 | 183 | Exporter row: ~10 days back-fill, then unlimited; restricted settings; verification from 2027 | rows 62 to 66, 72 | C | Consistent with sources |
| 85 | 184 | ADB row: raw events with instance, task-root, channel IDs; retention per interval; locked users skipped | rows 2, 9, 33, 37 | C | Consistent with code |
| 86 | 185 | Shizuku row: "a fork on some Android 17 phones"; "Wi-Fi required on Android 17" | rows 49, 50 | P | Fork advice and Wi-Fi framing need the fixes in rows 49 and 50 |
| 87 | 186 to 188 | Bug report, root and Google account rows | rows 27, 30, 81, 82 | C | Consistent |
| 88 | 263 | "Sysdiagnose, ADB, Shizuku dump … 10 min plus a computer" | rows 26, 46 | P | Shizuku route needs no computer |
| 89 | 312 | Correction row: main frozen; code claims against r2 | rows 4 to 6 | P | Add that r2 = head of `android17-qpr2-release`; branches exist |
| 90 | 313 to 316 | Correction rows: retention unchanged plus 30-day supervised; buckets; `-c` events; `file` vs `file 0` | rows 2, 9, 11 to 13, 37, 57 | C | All match r2 code |
| 91 | 326 | Flag "could make 2027 the first year whose phone-side yearly bucket starts on 1 January" | `loadActiveStats()` | P | A partial bucket labelled 1 Jan 2026 is possible; 2027 would be first full one |
| 92 | 326 | Start a collector now (periodic ADB dump or UsageDirectPlus); 2026 cannot be rebuilt | rows 2, 16, 62 | C | Consistent; ADB dumps need to run at least every 9 days |
| 93 | 304 | Parser runs, reproduces the hand-computed synthetic values, same output from multi-user, `-c` and UTF-16 copies | scratch copy `/private/tmp/claude-501/s/328473737053/scratchpad/verify2/v4/tool/` | C | 7 Dec: 40.12 min, 2, 2; WhatsApp 10.0, Instagram 20.0, YouTube 9.9 |
| 94 | 304 | Parser rejects pretty dumps with a message and accepts the `--checkin` layout | scratch runs | C | Pretty input exits 1 with a message; checkin-like input gives identical CSVs |

Checked from the notes but not stated in the report (not counted): apps without `MANAGE_NOTIFICATIONS` get notification events with the channel ID masked as `unknown_channel_id` (`UsageEvents.java` L54, L715; `UsageStatsService.java` L1020 to 1026, L2842 to 2848), confirmed; and `NOTIFICATION_INTERRUPTION` is a system API constant (`system-current.txt` L4854).

## Parser check (step 3)

`tools/android_usagestats/` was copied to `/private/tmp/claude-501/s/328473737053/scratchpad/verify2/v4/tool/` and run only from there. `usagestats_to_csv.py` and `from_notes.py` are byte-identical. `python3 -I usagestats_to_csv.py --help` prints the documented usage. On `testdata/synthetic_file_0_daily.txt` with `--tz Europe/Vienna` the outputs match the report's figures (7 Dec: 40.12 screen-on minutes, 2 screen-ons, 2 unlocks, WhatsApp 10.0, Instagram 20.0, YouTube 9.9; 8 Dec: 20.17 minutes; one session open at shutdown dropped). The multi-user, `-c` and UTF-16 fixtures give identical CSVs. `crlf.txt` is a separate two-event fixture (16.67 minutes, parsed correctly). A checkin-like input I built (no `file=` lines, `user=0` header) also gives identical output.

One quirk the report does not mention: on 8 Dec `app_fg_minutes_excl_launcher` (22.08) is larger than `screen_on_minutes` (20.17). The 12:00 to 12:05 screen session ends at `DEVICE_SHUTDOWN` and is dropped from screen-on minutes, but it still counts in `screen_on_count` and its WhatsApp minutes still count. The numbers are internally inconsistent; they are not a report error, but they are worth one sentence in the tool description.

## Exact replacements for every non-CONFIRMED claim

**Row 5 (line 9), PARTLY.** Replace "current code is published only as release tags, the newest being `android-17.0.0_r2`, whose manifest is dated 1 December 2026 ([AOSP manifest r2](…))" with:
> current code is published only as release tags and matching release branches such as `android17-qpr2-release`; the newest tag, `android-17.0.0_r2`, has a manifest dated 1 December 2026 and points at the head of that QPR2 branch, the Android 17 QPR2 (SDK 37.2) source Google announced on 3 December 2026 ([AOSP manifest r2](https://android.googlesource.com/platform/manifest/+/refs/tags/android-17.0.0_r2); [Android 17 QPR2 blog](https://developer.android.com/blog/posts/android-17-qpr-2-is-live-in-aosp))

**Row 14 (line 11), PARTLY.** Replace "and an injected `END_OF_DAY` event closes each day" with:
> and when the service rebuilds misaligned buckets (at start-up and after clock or time-zone changes) it injects an `END_OF_DAY` event at 23:59:59.999 into the closing day; ordinary midnight rollovers close the per-app totals without adding an event

**Row 16 (line 11), PARTLY.** Replace "Either way, the yearly bucket running in December 2026 began before the change, so **no phone holds a true January-to-December 2026 total**, and per-day figures must be computed from raw events." with:
> Either way **no phone holds a true January-to-December 2026 total**. Without the flag the running yearly bucket began on an arbitrary date. With it, the code keeps a yearly bucket begun in 2026 running until 1 January 2027, but replaces one begun in 2025 with a new bucket labelled 1 January 2026 that holds only data from the day the flag took effect (a reading of `loadActiveStats()`, untested on a phone). Monthly and weekly buckets can be mislabelled the same way, so per-day figures must be computed from raw events.

**Row 18 (line 13), PARTLY.** Replace "Google's device agreement has since 2019 required every certified phone to ship a wellbeing dashboard showing screen time, unlocks and notifications by app, day and hour, with **at least one week of stored history**" with:
> a Google Mobile Services rule reported in 2019 requires phones that launch on or upgrade to Android 9 or 10 after 3 September 2019 to ship a wellbeing dashboard showing screen-on time, unlocks and notifications by app, day and hour, with **at least one week of stored history**; no public source confirms the rule's current wording

**Row 21 (line 13), PARTLY.** Replace "On vivo phones the clone and private spaces are real users (666 and 999) that mirror system events, inflating naive sums about threefold" with:
> On vivo phones the private space (user 666) and the second space (user 999) are real Android users whose screen and keyguard events repeat the main user's, inflating naive sums of screen-on and unlock events about threefold

**Row 22 (line 19, Android cell), PARTLY.** Replace "one week guaranteed, typically 7 to 10 days; **no export**" with:
> one week required by Google's 2019 rule; a 2020 test saw one week on Samsung and over two weeks on a Pixel, and Samsung users report up to four weeks; **no export**

**Row 23 (line 20, Android cell), NOT SUPPORTED.** Replace "Pixel: since last full charge;" with:
> Pixel: per-app battery use (Google's help page states no period);

Line 240 should change the same way: "show usage since the last full charge on Pixel" becomes "show per-app battery use on Pixel".

**Row 28 (line 25), PARTLY.** Replace "Pixel Data Act data: battery only" with:
> Pixel Data Act data: battery health and device temperature only

**Row 34 (line 141), PARTLY.** Replace "and each per-app record carries `totalTimeUsed`, `totalTimeVisible`, foreground-service time and `appLaunchCount`, which the public app API hides." with:
> and each per-app record carries `totalTimeUsed`, `totalTimeVisible`, foreground-service time and `appLaunchCount`; the launch count, like the events' instance, task-root and channel IDs, is a system-only API that ordinary apps cannot read.

**Row 35 (line 141), PARTLY.** Replace "Each event line carries `time`, `type`, `package`, `class`, `instanceId`, `taskRootPackage` and `channelId`." with:
> Each event line carries `time`, `type` and `package`, plus `class`, `instanceId` (activity events only), `taskRootPackage`, `taskRootClass`, `channelId`, `shortcutId` and `config` where set, and `flags`.

**Row 39 (line 143), PARTLY.** Replace "`dumpsys usagestats --checkin` renames the daily files it prints, so the next consumer gets fewer days" with:
> `dumpsys usagestats --checkin` renames the completed daily files it prints, so the next `--checkin` reader (another app or a bug-report pipeline) gets only newer days; `file` dumps still see them

**Row 42 (line 143), UNVERIFIABLE.** What I tried: a web search and the ScreenTrace docs. ScreenTrace reports real `--checkin` and plain dumps from vivo and Redmi phones, but no `file` output. Replace "No published test of `dumpsys usagestats file` on a retail Android 16 or 17 phone or on Samsung One UI 8 exists" with:
> No published test of `dumpsys usagestats file` on a retail Android 16 or 17 phone or on Samsung One UI 8 was found (one open-source app reports real `--checkin` and plain dumps from vivo and Redmi phones)

**Row 49 (line 162), CONTRADICTED.** Replace "and users report it looping on "USB debugging is not enabled" on Android 17, with the thedjchi fork (13.7.0) and Shizuku-Next as the reported fixes (single reports: [RikkaApps issue 2599]; [thedjchi/Shizuku]; [Shizuku-Next])" with:
> and users report it looping on "USB debugging is not enabled" on Android 17. The thedjchi fork 13.7.0 shows the same loop on Pixels since the September 2026 update. Users name Shizuku-Next and a patched RazGame 13.7.0 beta as working, and one user says the Play Store build works (single reports: [RikkaApps issue 2599](https://github.com/RikkaApps/Shizuku/issues/2599); [thedjchi issue 301](https://github.com/thedjchi/Shizuku/issues/301); [Shizuku-Next](https://github.com/rushiranpise/Shizuku-Next)). A likely cause is documented: Android's `ADB_ENABLED` setting "will always return 0 for all third-party apps" ([Settings.Global](https://developer.android.com/reference/android/provider/Settings.Global#ADB_ENABLED)).

**Row 50 (line 162), PARTLY.** Replace "Android 17's code stops ADB over Wi-Fi whenever the phone loses its Wi-Fi network ([AOSP r2 AdbWifiNetworkMonitor.java](…))" with:
> Wireless debugging has always needed a Wi-Fi connection (Android 15's code already switched it off on disconnect), and Android 17's `AdbWifiNetworkMonitor` also closes the local-hotspot workaround some Shizuku forks used to start without Wi-Fi on Android 11 to 16 ([AOSP r2 AdbWifiNetworkMonitor.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/services/core/java/com/android/server/adb/AdbWifiNetworkMonitor.java); [Shizuku-Next issue 209](https://github.com/rushiranpise/Shizuku-Next/issues/209))

**Row 60 (line 166), PARTLY.** Replace "Google's Battery Historian has been archived since 2019 ([GitHub](…))" with:
> Google's Battery Historian is archived (last updated July 2019) ([GitHub](https://github.com/google/battery-historian))

**Row 65 (line 170), PARTLY.** Replace "All of them back-fill about ten days of events and record longer only from installation; none reads the monthly or yearly buckets for a long-range view." with:
> The open-source ones back-fill about ten days of events, record longer only from installation and read none of the monthly or yearly buckets; App Usage History is closed source, so whether its paid "yearly views" use those buckets is unknown.

**Row 69 (line 174), PARTLY.** Replace "Android 17 QPR2's `queryAppUsageDuration` returns calendar-aligned daily totals for 30 days, but it requires" with:
> Android 17 QPR2's `queryAppUsageDuration` returns per-app totals in calendar-aligned daily, weekly, monthly or yearly buckets, only for the past 30 days and only while the feature flag is on, but it requires

**Row 83 (line 182), PARTLY.** Replace "7 to 10 days (Samsung users report up to 4 weeks)" with:
> one week required; one to two-plus weeks observed in 2020 (Samsung users report up to 4 weeks)

**Row 86 (line 185), PARTLY.** Replace "Wi-Fi network, Developer options, Shizuku (a fork on some Android 17 phones), terminal" with "Wi-Fi network, Developer options, Shizuku (on Android 17 often a fork such as Shizuku-Next), terminal". Replace "Wi-Fi required on Android 17; redo after reboot" with:
> Wi-Fi always required, no-Wi-Fi workarounds blocked on Android 17; official Shizuku fails on many Android 17 phones; redo after reboot

**Row 88 (line 263), PARTLY.** Replace "10 min plus a computer" with:
> 10 min plus a computer (Shizuku: no computer, but Developer options and Wi-Fi)

**Row 89 (line 312), PARTLY.** Replace "Main has no commits since 26 March 2025; code claims now stated against `android-17.0.0_r2`" with:
> Main has no commits since 26 March 2025; code claims now stated against `android-17.0.0_r2` (the head of `android17-qpr2-release`, i.e. QPR2)

**Row 91 (line 326), PARTLY.** Replace "and an Android flag that could make 2027 the first year whose phone-side yearly bucket starts on 1 January" with:
> and an Android flag that could make 2027 the first full calendar year with a phone-side yearly bucket starting on 1 January, on builds that switch it on

## Crucial omissions

1. **How to get Shizuku running on Android 17 today.** The report names a fork that does not work (row 49). What users report working: Shizuku-Next (latest release v14.0.43-next, 5 Dec 2026), a patched RazGame build, or the Play Store build on some Pixels ([thedjchi #301](https://github.com/thedjchi/Shizuku/issues/301); [RikkaApps #2599](https://github.com/RikkaApps/Shizuku/issues/2599)). The documented cause is that `ADB_ENABLED` and `DEVELOPMENT_SETTINGS_ENABLED` "always return 0 for all third-party apps" ([Settings.Global](https://developer.android.com/reference/android/provider/Settings.Global#ADB_ENABLED)). On Android 17 the robust route for Aaron's own phone is a computer with USB ADB, which needs neither Wi-Fi nor Shizuku.
2. **Pull interval for a gapless log.** The conclusion says to "start a collector now" but gives no frequency. Daily files are pruned after 10 days, so an ADB or Shizuku dump must run at least every 9 days ([AOSP r2 UsageStatsDatabase.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/services/usage/java/com/android/server/usage/UsageStatsDatabase.java) L1031; ScreenTrace's requirements doc says the same from real dumps).
3. **Mislabelled partial buckets on builds with the flag on** (rows 16 and 91). Anyone reading `database-info` or `file … yearly|monthly` on such a build must check the first `lastTimeUsed` or event inside a bucket before treating it as a calendar total. Source: `loadActiveStats()` in [AOSP r2 UserUsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/services/usage/java/com/android/server/usage/UserUsageStatsService.java) (code reading, untested).
4. **A no-ADB route to the long-range buckets.** Any app with Usage Access can call `queryUsageStats(INTERVAL_MONTHLY or INTERVAL_YEARLY, …)` and read the 6 monthly and 2 yearly per-app totals. None of the listed exporters does this, but a small own app (free, any region) would, which is the only way to a "year" view without Developer options ([UsageStatsManager](https://developer.android.com/reference/android/app/usage/UsageStatsManager); `current.txt` lists the public `queryUsageStats`).
5. **Installing through the F-Droid client avoids the restricted-settings step.** Android 15 exempts apps installed through the session-based installer that app stores use ([Android Authority](https://www.androidauthority.com/android-15-restricted-settings-sideloading-3481098/)), so UsageDirectPlus installed from the F-Droid app, unlike an APK from a browser, should not need "Allow restricted settings". This is inferred from the article, not tested.
6. **Clock changes move or delete stored files.** `onTimeChanged()` shifts weekly, monthly and yearly files unconditionally ([AOSP r2 UserUsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/services/usage/java/com/android/server/usage/UserUsageStatsService.java) ~L645 to 650). `gap_hunt.md` already noted that files whose shifted start would be negative are deleted. The report's command section should say "do not change the phone's clock or time zone between dumps".
7. **Side finding outside this report.** The other report, `reports/Screen time data access iOS Android.md` line 9, and `android_state_deep_dive.md` line 84 both say Android 5 to 9 kept daily files seven days. `android-9.0.0_r1` already prunes after 10 days (`addDays(-10)`); 7 days applies to Android 5.0 through 8.1. Yearly files were kept 3 years still in `android-14.0.0_r21` and 2 years by `android-14.0.0_r75` and `android-15.0.0_r1`.
