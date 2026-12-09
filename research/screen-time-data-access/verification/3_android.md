# Verification 3: Android section (report lines 148 to 211)

Report checked: `reports/Screen time data access iOS Android.md`, section "Android gives up its raw event log to a single ADB command" (lines 148 to 211), plus consistency with the summary (lines 1 to 23) and the conclusion (lines 290 to 294).
Checked on 9 December 2026. The report has no numbered source list; citations are inline links, and each was opened (or fetched as source code) where possible.

How AOSP claims were checked: the files were downloaded from `android.googlesource.com` (`?format=TEXT`, base64) at `refs/heads/main`, and `UsageStatsDatabase.java` was also compared across release tags (android-5.0.0_r1, 8.0.0_r1, 10.0.0_r1, 11.0.0_r1, 14.0.0_r1/r10/r20/r29/r30/r50/r75, 15.0.0_r1, 16.0.0_r1/r3, 17.0.0_r1). GitHub repos were read with `gh api`.

## Verdict counts

| Verdict | Count |
|---|---|
| CONFIRMED | 47 |
| PARTLY | 13 |
| NOT SUPPORTED | 1 |
| CONTRADICTED | 2 |
| UNVERIFIABLE | 0 |
| **Total claims** | **63** |

Most serious problems:

1. **Line 170, notification events (CONTRADICTED by AOSP).** The report says `dumpsys` probably shows event types hidden from apps, "such as notification interruptions". In AOSP main, `NOTIFICATION_INTERRUPTION` events *are* returned to any app with Usage Access. Only the channel ID is replaced with `"unknown_channel_id"` (`UserUsageStatsService.queryEvents`, `UsageEvents.Event.getObfuscatedNotificationEvent`). What apps really do not get are `SHORTCUT_INVOCATION` and `LOCUS_ID_SET` events, plus hidden fields. The report's own research notes (android_technical_access.md, inference on notifications) say the same as AOSP, so the report contradicts its notes here.
2. **Line 154, Xiaomi menu name (CONTRADICTED).** Xiaomi's own FAQ for the global Xiaomi 14T (mi.com/uk) uses "Digital Wellbeing & parental controls", not "Screen time". This matters for the exhibition help text at line 268, because Austrian visitors have global/EEA Xiaomi phones.
3. **Line 167, `dumpsys batterystats --checkin` (PARTLY, new finding).** The report warns about `usagestats --checkin` but recommends `batterystats --checkin`. In AOSP, a real `--checkin` first prints the saved snapshot of the *previous* charge cycle if one exists (`batterystats-checkin.bin`), then deletes it (`BatteryStatsService.dump`, `isRealCheckin`). So the output may not cover "since last full charge", and the run changes state on the phone. `dumpsys batterystats -c` gives the same CSV format without that side effect.
4. **Lines 158 and 3, "in practice" (PARTLY).** The `file` dump is fully supported by the source code: the shell UID passes `DumpUtils.checkDumpAndUsageStatsPermission`, and there is no debuggable-build check. But no published test on a retail Android 15 to 17 phone or a Samsung build was found. The research notes list this as a gap. "In practice" should become "according to the source code", plus one hedge sentence.
5. **Line 174, StayFree (NOT SUPPORTED).** The cited official site mentions neither a CSV/Excel export nor accounts, only "cross-device stats". The CSV export is only supported by third-party store listings, and Excel only for older builds.
6. **Retention values depend on the Android version** (context for lines 9 and 163 to 166; not an error in the Android 15 to 17 framing). 10 days / 4 weeks / 6 months / 2 years holds from an Android 14 QPR build (tag android-14.0.0_r29, 2024) through android-17.0.0_r1 and main. Android 10 to early Android 14 kept yearly files for **3 years**. Android 5 to 9 kept daily files for **7 days**. That explains the Andrea Fortuna "about seven days" figure that line 9 calls a contradiction of the code: the blog matches older code, not current code.

## Claim table

Verdict key: C = CONFIRMED, P = PARTLY, NS = NOT SUPPORTED, X = CONTRADICTED.

| # | Line | Claim | Cited source | Verdict | Evidence |
|---|---|---|---|---|---|
| 1 | 152 | Digital Wellbeing path is "Settings > Digital Wellbeing & parental controls"; shows per-app screen time, times opened, notifications | Google Android Help 9346420 | P | The page says "Tap Digital Wellbeing" (no "& parental controls"). The three metrics are listed. https://support.google.com/android/answer/9346420?hl=en |
| 2 | 152 | Google quote "The chart shows your device use today" | same | C | Exact sentence on the page. |
| 3 | 152 | Help page mentions no history length and no export, backup or sync | same | C | No history length or export. Only an unexplained "Manage your data" item. |
| 4 | 152 | App is still essentially its 2018 design with a "Beta" label | 9to5Google, 20 Feb 2026 | C | "Even its 'Beta' branding still sits untouched"; layout little changed since 2018. |
| 5 | 152 | Sept 2026 teardown: redesigned dashboard with weekly graph, no export, no release date | Android Authority, 3 Sep 2026 | C | "the weekly graph being bundled together"; "no telling if and when". Build 1.47 beta; no export mentioned. |
| 6 | 152 | Takeout has no Digital Wellbeing product | Wikipedia; dsgreen.io | C | Wikipedia product list has no Wellbeing entry. dsgreen.io (26 Jan 2026): "Google Takeout doesn't include Digital Wellbeing data". |
| 7 | 154 | Samsung Weekly report icon shows daily average, most-used apps, notifications and unlocks | Samsung US ANS00085547 | P | The Weekly report text names only "daily average screen time" and most-used apps. Notifications and unlocks are described for Digital Wellbeing in general, in a different paragraph. |
| 8 | 154 | Huawei "Digital balance" offers "Today" and "Last seven days" | Huawei HK EMUI tips | P | The page says "usage stats for the day and past week". The labels "Today"/"Last seven days" are not on the cited page. |
| 9 | 154 | Xiaomi calls the screen "Screen time" | none | X | Xiaomi FAQ (Xiaomi 14T, UK site): "Swipe down to find and tap [Digital Wellbeing & parental controls]". https://www.mi.com/uk/support/faq/details/KA-508096/ |
| 10 | 154 | All brands read the same AOSP store, so a 7 to 10 day ceiling is typical | none (inference) | P | Inference. Google's and Samsung's Digital Wellbeing apps keep their own databases (`app_usage`, `dwbCommon.db`, per ALEAPP), and line 208 itself says these might hold more history. |
| 11 | 158 | Default `dumpsys usagestats` prints the last 24 h of events plus in-memory totals | AOSP UserUsageStatsService.java | C | `dump()` calls `printLast24HrEvents` (`yesterday.addDays(-1)`), then prints "In-memory ... stats" with events skipped. |
| 12 | 158 | `file` with a user ID **and an interval** "dump[s] all files for every interval for specified user" | AOSP UserUsageStatsService.java; UsageStatsService.java | P | That code comment covers the no-interval case. With an interval the comment is "dump all files in the specified interval". |
| 13 | 158 | Each file printed with events included and raw epoch timestamps | AOSP UserUsageStatsService.java | C | `dumpFileDetails` calls `printIntervalStats(ipw, stats, false, false, null)`: prettyDates=false, skipEvents=false. |
| 14 | 158 | Per-package fields `totalTimeUsed`, `totalTimeVisible`, FS time, `appLaunchCount`; launch count hidden from public API | AOSP UserUsageStatsService.java; UsageStats.java | C | `printPair("appLaunchCount", ...)`. `UsageStats.getAppLaunchCount()` is `@SystemApi` and `@hide`. |
| 15 | 156, 158 | `file` works without root (shell privilege) | AOSP UsageStatsService.java | C | `dump()` is guarded only by `DumpUtils.checkDumpAndUsageStatsPermission`, which allows `SHELL_UID`. No `IS_DEBUGGABLE` check in these files. |
| 16 | 158 | "In practice this is the full ten-day event log plus every retained weekly, monthly and yearly total" | AOSP | P | Correct per source code (events only in daily files; `prune()` values). But no device test was found (notes: "I did not verify a real device's ... output"). The parser README warns some makers restrict dumpsys. |
| 17 | 158 | Needs Developer options, USB debugging, platform tools and an unlocked phone | AOSP UsageStatsService.java | C | `parseUserIdFromArgs` rejects users "currently in a locked state". |
| 18 | 161 | `dumpsys usagestats flush` writes in-memory stats to disk | AOSP UsageStatsService.java | C | `"flush"` calls `flushToDiskLocked()` and prints "Flushed stats to disk". |
| 19 | 162 | `database-info 0` lists the daily/weekly/monthly/yearly files | AOSP UsageStatsDatabase.java | C | `dump()` prints "<interval> stats files: N, sorted list of files" (plus the mappings summary). |
| 20 | 163-166 | Retention ~10 days daily, ~4 weeks weekly, ~6 months monthly, ~2 years yearly | AOSP UsageStatsDatabase.java (line 9 citation) | C | `prune()`: `addYears(-2)`, `addMonths(-6)`, `addWeeks(-4)`, `addDays(-10)` in main and android-17.0.0_r1. Yearly was `addYears(-3)` up to android-14.0.0_r20. Daily was `addDays(-7)` in Android 5 to 9. |
| 21 | 167 | `dumpsys batterystats --checkin` gives screen-on time since last full charge | none (dumpsys docs in notes) | P | AOSP BatteryStatsService: a real `--checkin` prefers the saved previous-cycle snapshot, then calls `mCheckinFile.delete()`. `-c` gives the same format for the current period. Docs: section `m` has "screen on time". |
| 22 | 170 | `dumpsys usagestats --checkin` renames daily files; a second run returns nothing for those days | none | C | `checkinDailyFiles()` starts after the last file with `CHECKED_IN_SUFFIX` and renames the processed files. The data stays readable. Add a citation. |
| 23 | 170 | `cmd usagestats delete-package-data` "Deletes all the usage stats for the given package" | AOSP UsageStatsShellCommand.java | C | Exact help text. The only other command is `clear-last-used-timestamps`. |
| 24 | 170 | "the only maintained open-source" parser targets the default dump | dgreen85/Android-Usagestats-Parser | P | It does parse `adb shell dumpsys usagestats` output. But it has 3 commits, all on 27 Jan 2026, and 16 stars, so "maintained" overstates it. |
| 25 | 170 | Dump probably contains event types hidden from apps "such as notification interruptions"; nobody has checked | none | X | AOSP: for Usage Access apps, `NOTIFICATION_INTERRUPTION` is only obfuscated (channel ID set to "unknown_channel_id"). Hidden from apps: `SHORTCUT_INVOCATION`, `LOCUS_ID_SET`. |
| 26 | 174 | Any app with Usage Access (Settings > Special app access > Usage access) reads the same store | none | C | `PACKAGE_USAGE_STATS` is granted as an app-op. On Pixel the path is Settings > Apps > Special app access > Usage access. Minor: "Apps" is missing from the path. |
| 27 | 174 | UsageDirectPlus: F-Droid, GPL-3.0, v0.9.3 from November 2026 | F-Droid | C | "Version 0.9.3 (14) ... Added on Nov 09, 2026"; license GPL-3.0-or-later. Note: the upstream GitHub tag v0.9.3 is from 15 Oct 2026. |
| 28 | 174 | Logs "start and end time of every app session", screen on/off and lock/unlock history | F-Droid | C | Exact phrases on the page. |
| 29 | 174 | Exports its database "to a folder of your choice, on demand or on a schedule"; no internet permission; data from "up to ten days before the app was installed" | F-Droid | C | All three on the page. The README says the export is SQLite (`.sqlite3`, optional `.gz`). |
| 30 | 174 | App Usage History & Timeline: free CSV and JSON export; keeps every day "until you delete it"; no cloud sync | superevilrobots.com | C | "Export to a spreadsheet file (CSV) and a backup file (JSON)" is in the Free tier. "every day is kept until you delete it". "does not sync to a cloud by itself". Optional unlock US$14.99. |
| 31 | 174 | StayFree exports CSV or Excel but is built around accounts and cross-device sync | stayfreeapps.com | NS | The official homepage mentions only "clear, cross-device stats": no export, no account. CSV export appears only in third-party store listings. APKMirror v6.5.1 (Apr 2021): "export your usage history to CSV or Microsoft Excel file". A search snippet of Cafe Bazaar's 2026 listing mentions CSV only (not opened). |
| 32 | 174 | "All of them backfill about ten days of detail" | (F-Droid for UsageDirectPlus) | P | Only UsageDirectPlus states it. The App Usage History page gives no backfill depth. For the others it is an inference from AOSP retention. |
| 33 | 178 | "Building your own logger needs no fee and no region" | UsageStatsManager | P | True for the API, sideloading and limited-distribution accounts. Publishing on Play needs a "US$25 one-time registration fee" (Play Console Help 6112435). |
| 34 | 178 | Declaring `PACKAGE_USAGE_STATS` "implies intention to use the API"; the user grants access in Settings | UsageStatsManager | C | "declaring the permission implies intention to use the API". |
| 35 | 178 | `queryUsageStats` daily/weekly/monthly/yearly; range "may be expanded to the nearest whole interval period" | UsageStatsManager | C | Exact text. |
| 36 | 178 | `queryEventStats` counts screen-interactive and keyguard events | UsageStatsManager | C | It aggregates SCREEN_INTERACTIVE, SCREEN_NON_INTERACTIVE, KEYGUARD_SHOWN and KEYGUARD_HIDDEN. |
| 37 | 178 | Public event types (resumed, paused, stopped, screen, keyguard, FGS start/stop, shutdown/startup), each with ms timestamp and package | UsageEvents.Event | C | All are public constants. `getTimeStamp()`: "measured in milliseconds since the epoch". |
| 38 | 181 | ALEAPP: "KEYGUARD_HIDDEN does not by itself establish a user action" | ALEAPP scripts/artifacts | C | The sentence is in the notes of `wellbeing.py` (last_update 2026-11-26). |
| 39 | 182 | Discard sessions open across a shutdown, as the documentation instructs | (UsageEvents.Event) | C | "should be ignored because the closing time is unknown". |
| 40 | 184 | Parry and Toth 2025 give R code for sessions, glances, app episodes | VU research portal | C | CCR 7(1), 1-32; sample data and R code "available in the supplementary materials". |
| 41 | 184 | Android 17 QPR2 adds `queryAppUsageDuration`, with calendar days from midnight to midnight | AppUsageDurationQuery; Manifest.permission | P | True, but the cited pages say neither. The API 37.2 diff lists AppUsageDuration classes as added. UsageStatsManager: "midnight to midnight local time". |
| 42 | 184 | 30 days only; requires `QUERY_APP_USAGE` with protection level `internal\|role`; closed to ordinary apps | AppUsageDurationQuery; Manifest.permission | C | "only supports queries for the past 30 days"; "Protection level: internal\|role". |
| 43 | 184 | Classic buckets "probably drift from local midnight" | (inference) | C | Confirmed by code: `loadActiveStats()` sets `beginTime = currentTimeMillis` at rollover, and expiry is begin + 1 day. The hedge can be removed. |
| 44 | 199 | Since Android 15, usage access is a restricted setting for sideloaded apps; needs "Allow restricted settings" in App info | Android Authority, 12 Sep 2024 | C | "Usage access" is listed. Browser and file-manager installs are restricted. Second source: Google help 12623953 gives the App info > More > allow restricted settings steps. |
| 45 | 200 | Verification for all install sources "will begin in January 2027" worldwide, rolling out "over several months" | Android Developers Blog, 19 Nov 2026 | P | January 2027 starts with seven distributors (Play, Galaxy Store, ...). Coverage of all countries and all install sources expands "over several months". |
| 46 | 200 | Free limited-distribution accounts for students cover up to 50 devices | same | C | "from 20 to 50 authorized devices"; "without registration fees". |
| 47 | 202 | Play's sensitive-permissions policy has no specific declaration for usage access | Play policy 9888170 | C | The page has no mention of PACKAGE_USAGE_STATS or usage access. "App usage tracking" appears only as a VpnService exception. |
| 48 | 204 | Accessibility service requires a Play declaration with a demo video | (Play policy 9888170) | C | "Provide a clear Play Console declaration and demo video". |
| 49 | 204 | In Android 17, Advanced Protection Mode revokes accessibility access from non-accessibility-tool apps | The Hacker News, Mar 2026 | C | The cited page returned 403. Its search snippet, Security Affairs, heise and Android Authority (Beta 2) all report the revocation and the `isAccessibilityTool` exemption. |
| 50 | 204 | "both are closing"; Android 17 QPR2 freezes idle notification listeners between notifications | Android 18 Beta 1 blog | P | The fact is in the blog: "idle NotificationListenerService freezing between notification events". Freezing between events does not stop logging, so "closing" overstates it. |
| 51 | 204 | Health Connect has no screen-time data type | Health Connect data types | C | Categories: Activity, Body Measurement, Cycle Tracking, Nutrition, Sleep, Vitals, Wellness. No usage record type. |
| 52 | 208 | Root reaches `/data/system_ce/<user>/usagestats/` daily/weekly/monthly/yearly files | AOSP UsageStatsDatabase.java | C | `Environment.getDataSystemCeDirectory(userId)` + "usagestats"; subdirectories "daily", "weekly", "monthly", "yearly". |
| 53 | 208 | Protobuf, format version 5, package names as tokens resolved by `mappings` | same | C | `DEFAULT_CURRENT_VERSION = 5`; `UsageStatsProtoV2`; `new File(dir, "mappings")`; `obfuscateData`. |
| 54 | 208 | Google DW `app_usage` database stores event types including notification interruptions | ALEAPP wellbeing.py | C | Stored types include 12 (NOTIFICATION_INTERRUPTION). ALEAPP notes Google documents none of this. |
| 55 | 208 | Samsung `dwbCommon.db`; ALEAPP parses all of them | ALEAPP swellbeing.py | C | Path `*/com.samsung.android.forest/databases/dwbCommon.db*`. `usagestats.py` reads `*/system_ce/*/usagestats*` (updated 8 Dec 2026). |
| 56 | 208 | System store has the same retention with or without root | (AOSP) | C | `prune()` runs at every rollover regardless of who reads the files. |
| 57 | 208 | Digital Wellbeing databases might hold more history; no source gives a figure | none | C | No retention figure in ALEAPP or elsewhere. Consistent with the notes. |
| 58 | 208 | Unlocking the bootloader wipes the phone | none | C | source.android.com: "the device should perform a factory data reset" on unlock. |
| 59 | 210 | 2019 analysis: Takeout My Activity JSON with `header` = app, `title` "Used ...", Play link, timestamp; includes apps seen via notifications | r-bloggers, 14 Feb 2019 | C | Fields header/title/titleUrl/time confirmed. The author says notification apps are included. |
| 60 | 210 | Data Portability My Activity schema has no Android group | Google Data Portability | C | Groups: maps, myadcenter, play, search, shopping, youtube. |
| 61 | 210 | Web & App Activity help does not mention app opens | Google 54068 | C | Only "Android usage & diagnostics, like battery level and system errors". |
| 62 | 184, 204 | Version facts: Android 17 = API 37; QPR2 = SDK 37.2 pushed 3 Dec 2026; Android 18 Beta 1 = API 38 on 4 Dec 2026 | Android Developers Blog posts | C | "Android 17 QPR2 (SDK 37.2)" dated 03 Dec 2026. "Android 18 (API level 38)" dated 04 Dec 2026. Tag android-17.0.0_r1 exists. |
| 63 | 204 | An accessibility service sees every screen change and scroll, the only no-root route to real scrolling metrics | none | C | The API exists (window-state and view-scrolled events). "Only route" is the report's inference; screenshot "screenome" tools can approximate it. |

## Proposed replacements for non-CONFIRMED claims

**#1 (line 152).** Replace the first sentence with:
> Google's Digital Wellbeing (Settings > Digital Wellbeing; on Pixels the entry reads "Digital Wellbeing & parental controls") shows screen time per app, times opened and notifications received.

**#7 (line 154).** Replace with:
> Samsung has a **Weekly report** icon showing the daily average screen time and the most-used apps of the week, and its Digital Wellbeing screens also count notifications received and unlocks ([Samsung](https://www.samsung.com/us/support/answer/ANS00085547)).

**#8 (line 154).** Replace with:
> Huawei's "Digital balance" shows usage statistics for the day and the past week ([Huawei](https://consumer.huawei.com/hk/emui/tips/management/article4)).

Also at line 267: "(Samsung's Weekly report icon, Huawei's past-week view)".

**#9 (line 154).** Replace "Xiaomi calls it 'Screen time'." with:
> Xiaomi phones sold in Europe use Google's "Digital Wellbeing & parental controls" entry, according to Xiaomi's own FAQ for the Xiaomi 14T ([Xiaomi](https://www.mi.com/uk/support/faq/details/KA-508096/)); guides for some HyperOS builds call the screen "Screen time".

And at line 268: name "Digital Wellbeing & parental controls" for Xiaomi (with "Screen time" as an alternative), and keep the Settings-search tip.

**#10 (line 154).** Replace with:
> All of them are fed by the same AOSP usage-stats service, and their dashboards typically show seven to ten days. Google's and Samsung's Digital Wellbeing apps also keep their own databases, whose retention nobody documents (see the root section below).

**#12 (line 158).** Replace the quoted sentence with:
> In the AOSP source, `dumpsys usagestats file <user>` will "dump all files for every interval for specified user", and adding an interval name (`daily`, `weekly`, `monthly` or `yearly`) limits it to that interval's files. Each file is printed **with its events included** and with raw epoch timestamps.

**#16 (line 158).** Replace "In practice this is the full ten-day event log plus every retained weekly, monthly and yearly total." with:
> According to the source code, this yields the full ten-day event log plus every retained weekly, monthly and yearly total. AOSP has no debuggable-build check on this argument, because the shell user passes the dump and usage-stats permission checks. No published test on a retail Android 15 to 17 phone or a Samsung build was found, though, and phone makers can restrict dumpsys output.

Optional (inference, not verified): add `-t 60` to the `file` commands, because dumpsys stops a service dump after a default 10 seconds ([dumpsys docs](https://developer.android.com/tools/dumpsys)) and ten days of events can be large.

**#21 (line 167).** Replace the command line with:
> `adb shell dumpsys batterystats -c > batterystats.csv  # checkin-format CSV for the period since the last full charge`

And add to the cautions at line 170:
> The same applies to `dumpsys batterystats --checkin`: if a saved snapshot of the previous charge cycle exists, it prints that snapshot instead of the current period and then deletes it, so use `-c` ([AOSP BatteryStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/am/BatteryStatsService.java)).

**#22 (line 170, CONFIRMED but uncited).** Add the citation [AOSP UsageStatsDatabase.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UsageStatsDatabase.java) (`checkinDailyFiles`) after "a second run returns nothing for those days".

**#24 (line 170).** Replace with:
> And expect to write your own parser: the only open-source one found (published in January 2026, with no commits since) targets the default dump, not the `file` output ([dgreen85/Android-Usagestats-Parser](https://github.com/dgreen85/Android-Usagestats-Parser)).

**#25 (line 170).** Replace the last two sentences of the paragraph with:
> Because `dumpsys` runs with the shell's DUMP privilege rather than through the filtered app API, the output also carries data that apps do not get: real notification channel IDs (apps see "unknown_channel_id"), task-root and instance IDs, and shortcut-invocation and locus-ID events ([AOSP UserUsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UserUsageStatsService.java); [AOSP UsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UsageStatsService.java)). Notification-interruption events themselves are not hidden from Usage Access apps in AOSP; whether phone makers change that has not been tested.

**#31 (line 174).** Replace with:
> StayFree promotes "cross-device stats". Its official site mentions no export, while store listings describe a CSV export (and Excel in older versions) ([StayFree](https://stayfreeapps.com/); [APKMirror](https://www.apkmirror.com/apk/stayfree-apps/stayfree-phone-usage-tracker-overuse-reminder/stayfree-phone-usage-tracker-overuse-reminder-6-5-1-release/)).

**#32 (line 174).** Replace "All of them backfill about ten days of detail." with:
> Because they all read the same store, none can backfill more than about ten days of events. UsageDirectPlus says so, and the others do not state a figure.

**#33 (line 178).** Replace "Building your own logger needs no fee and no region." with:
> Building your own logger needs no developer-program fee and works in any region. UsageStatsManager is free to use, and sideloading or a limited-distribution account costs nothing; only publishing on Google Play requires a one-time US$25 registration fee ([Play Console Help](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en)).

**#41 (line 184).** Replace "Android 17 QPR2 adds `queryAppUsageDuration`, with totals aligned to calendar days from midnight to midnight." with:
> Android 17 QPR2 (SDK 37.2) adds `queryAppUsageDuration` ([API 37.2 diff](https://developer.android.com/sdk/api_diff/37.2/changes/pkg_android.app.usage)), whose totals are "pre-aggregated internally into calendar-aligned boundaries", a day being midnight to midnight local time ([UsageStatsManager](https://developer.android.com/reference/android/app/usage/UsageStatsManager)).

**#43 (line 184, CONFIRMED; optional upgrade).** Replace "the classic buckets probably drift from local midnight" with:
> the classic buckets do drift from local midnight: AOSP starts a new daily bucket at the time of the first event after the previous one expired ([AOSP UserUsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UserUsageStatsService.java), `loadActiveStats`)

**#45 (line 200).** Replace with:
> **Developer verification.** Google's verification rollout "will begin in January 2027" with seven app distributors, among them Google Play and the Galaxy Store. It will then expand to all countries and all installation sources on certified devices "over several months". Free limited-distribution accounts for students cover up to 50 devices ([Android Developers Blog](https://developer.android.com/blog/posts/android-developer-verification-2027)), and apps installed with ADB need no verification ([verification FAQ](https://developer.android.com/developer-verification/guides/faq)).

**#50 (line 204).** Replace "Two richer loggers exist, and both are closing." with "Two richer loggers exist, and Google keeps tightening both." Replace the notification-listener sentence with:
> A **notification listener** logs each notification. Since Android 17 QPR2 the system freezes idle listeners between notification events, and Android 18 Beta 1 adds soft memory limits for processes that host one. Neither change stops a listener from receiving notifications, but both cut the background work it can do ([Android 18 Beta 1 blog](https://developer.android.com/blog/posts/the-first-beta-of-android-18)).

## Internal consistency with the summary (lines 1 to 23) and the conclusion

1. **Line 22 vs line 208.** The table says root gives "no longer history". Line 208 says the Digital Wellbeing databases "might hold more history". Suggested table text: "Root copies the usage-stats files (same retention) and the Digital Wellbeing databases (retention undocumented)".
2. **Line 3 vs line 158.** The summary says the one command "prints the whole on-disk usage store with every raw event" as a tested fact. Add "according to the AOSP source; untested on retail phones". Also note that `flush` should run first, or the current day is missing.
3. **Line 17 (table).** "`dumpsys batterystats` covers the time since the last full charge" is fine for the plain dump. If the CSV route is kept, use `-c`, not `--checkin` (see #21).
4. **Line 18 and line 21 (table).** "backfill about 10 days" and "no fee" need the same fixes as #32 and #33.
5. **Line 9.** The retention values are right for Android 15 to 17 (and late Android 14). Yearly files were kept 3 years up to early Android 14 builds, and daily files 7 days in Android 5 to 9. The Fortuna "seven days" figure therefore matches *older* AOSP code, so "contradicts the code" should become "matches only Android 9 and earlier". Suggested sentence: "A 2026 forensics blog claims about seven days for daily files ([Andrea Fortuna](...)), which was the AOSP value only up to Android 9."
6. **Conclusion, line 292.** "Every route ends at a window of ten days to four weeks" conflicts with the Android section: monthly totals are kept 6 months, yearly totals 2 years, and My Activity may hold a year of app opens. Suggested: "Every route to detailed logs ends at a window of ten days to four weeks."
7. **Line 268** repeats the Xiaomi "Screen time" name (see #9). "Digital Wellbeing and parental controls" for Samsung is not on the cited Samsung US page, which says "tap Digital Wellbeing". The name may still be right on current One UI, but it is unverified here.
8. **Line 284** ("possibly developer-verification warnings" for a sideloaded APK). The verification FAQ says ADB installs need no verification, so a demo phone set up over ADB avoids the issue. This is worth one clause.

## Items from the task list not in lines 148 to 211

- **Not mentioned in the report section, so not given a verdict:** the `appops set ... GET_USAGE_STATS allow` command, Metron, ActionDash, Android 17 AAPM timing (Beta 2 vs 17.2), and ALEAPP update dates. For reference: the ALEAPP repo was pushed 8 Dec 2026; `wellbeing.py` was last updated 26 Nov 2026, `usagestats.py` 8 Dec 2026 and `swellbeing.py` 22 Nov / 2 Dec 2026. App Usage History's optional unlock is US$14.99 one-time (confirmed).
- **Kotlin sketch (lines 186 to 195):** `queryEvents(long, long)` is marked "Deprecated in API level 10000" on the reference page. It still works, but `queryEvents(UsageEventsQuery)` is the forward-compatible call. This is a note, not a factual error.
