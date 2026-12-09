# Android screen time and app-usage data, state of 9 December 2026: on-device routes, Android 16/17/18 changes, and step-by-step routes

Labels on every claim: **[verified]** = I opened the page or read the code myself in this session; **[verified earlier]** = verified in the earlier notes or fact-check (`../Screen time data access iOS Android/android_technical_access.md`, `../../verification/3_android.md`) and not re-opened here; **[snippet]** = only seen in a search-engine summary; **[single report]** = one user, forum post, issue or vendor; **[inference]** = my own reasoning. No real device was attached: every command and step below is **UNTESTED** on hardware. The parser at the end was tested only on synthetic text built from the AOSP print code.

**Correction that affects all earlier AOSP citations [verified].** AOSP `refs/heads/main` of `platform/frameworks/base` has not moved since **26 March 2025** (last commit "Gerrit Code Review", Wed Mar 26 2025) ([gitiles log](https://android.googlesource.com/platform/frameworks/base/+log/refs/heads/main)). The earlier notes quoted "main as fetched 9 Dec 2026", which is in fact Android 16-era code. Current code is only published as release tags; the newest are `android-17.0.0_r1` and `android-17.0.0_r2` ([tag list via git ls-remote](https://android.googlesource.com/platform/frameworks/base)). The r2 manifest is dated 1 Dec 2026, "Manifest for Android 17.0.0 Release 2" ([platform/manifest r2](https://android.googlesource.com/platform/manifest/+/refs/tags/android-17.0.0_r2)), and r2 is the first tag that contains `queryAppUsageDuration` (r1 and 16.0.0_r4 do not), so r2 is the QPR2 (SDK 37.2) source pushed on 3 Dec 2026 **[verified for the files; "r2 = QPR2" is inference]**. Everything below was re-checked against `android-17.0.0_r2`.

## 1. On-device ADB-level access without a computer: Wireless debugging plus Shizuku, aShell You, LADB

### Takeaway
Yes, it works in principle on Android 11 to 17: Wireless debugging lets the phone open an ADB session to itself, Shizuku (adb mode) then runs a helper process as the shell user, and the shell user passes both permission checks of `dumpsys usagestats`. So `dumpsys usagestats file 0 daily` typed into a Shizuku-backed terminal (aShell You) or run by an app returns the same roughly 10-day raw event log a computer gets. One open-source app (ScreenTrace, v1.0.0 of 8 Dec 2026) already does exactly this, though with the side-effect-laden `--checkin` variant. Android 17 made the route more fragile: ADB over Wi-Fi now stops whenever the phone is not on a Wi-Fi network, the official Shizuku build (13.6.0, May 2025) fails to start on some Android 17 phones, and community forks are needed. The shell identity does **not** hold the new `QUERY_APP_USAGE` permission, so Shizuku cannot call `queryAppUsageDuration`.

### Cited Findings
**Why the shell user can dump usage stats**
- `UsageStatsService.BinderService.dump()` is guarded only by `DumpUtils.checkDumpAndUsageStatsPermission()` (line ~3394) **[verified]** ([AOSP r2 UsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/services/usage/java/com/android/server/usage/UsageStatsService.java)). `checkUsageStatsPermission()` lets `ROOT_UID` and `SHELL_UID` through without an app-op check (lines 120 to 126), and `checkDumpAndUsageStatsPermission` = DUMP permission AND usage-stats check (line 176) **[verified]** ([AOSP r2 DumpUtils.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/com/android/internal/util/DumpUtils.java)).
- The Shell package declares `DUMP`, `PACKAGE_USAGE_STATS`, `OBSERVE_APP_USAGE`, `MANAGE_NOTIFICATIONS`, `ACCESS_SHORTCUTS`, `ACCESS_LOCUS_ID_USAGE_STATS`, `ACCESS_INSTANT_APPS`, `INTERACT_ACROSS_USERS`, `WRITE_SECURE_SETTINGS`; it does **not** declare `QUERY_APP_USAGE` **[verified]** ([AOSP r2 packages/Shell/AndroidManifest.xml](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/packages/Shell/AndroidManifest.xml)).
- App-API path: `hasQueryPermission()` accepts a caller whose `OP_GET_USAGE_STATS` app-op is allowed, or (mode default) who holds `PACKAGE_USAGE_STATS`; notification events are only obfuscated for callers without `MANAGE_NOTIFICATIONS`; shortcut and locus-ID events are hidden from callers without shortcut-host or `ACCESS_LOCUS_ID_USAGE_STATS` rights **[verified]** (AOSP r2 UsageStatsService.java, lines ~1020, 2717 to 2731, 2839 to 2848).
- `queryAppUsageDuration` throws `SecurityException("Caller doesn't have QUERY_APP_USAGE permission")` unless `hasPermissions(QUERY_APP_USAGE)`; only `SYSTEM_UID` bypasses the check **[verified]** (AOSP r2 UsageStatsService.java, lines ~2758 to 2772 and 3793 to 3804).

**Shizuku status (December 2026)**
- Shizuku's own description: "Using system APIs directly with adb/root privileges from normal apps through a Java process started with app_process." Official repo RikkaApps/Shizuku: 35,891 stars, last push 18 Jun 2025, last release v13.6.0 (25 May 2025) **[verified]** ([GitHub API, RikkaApps/Shizuku](https://github.com/RikkaApps/Shizuku)).
- Active forks: thedjchi/Shizuku (7,293 stars, release v13.7.0 on 2 Jul 2026) and rushiranpise/Shizuku-Next (3,414 stars, pushed 9 Dec 2026) **[verified]** ([thedjchi/Shizuku](https://github.com/thedjchi/Shizuku); [Shizuku-Next](https://github.com/rushiranpise/Shizuku-Next)).
- Official setup guide for Android 11+: start pairing in Shizuku, enable Developer options and USB debugging, turn on Wireless debugging, tap "Pair device with pairing code", type the code into Shizuku's notification; "Due to system limitations, the startup steps need to be performed again after each reboot"; "Searching for pairing service requires access to the local network". Vendor notes: MIUI needs the notification style set to "Android" and "USB debugging (Security options)"; ColorOS needs "Permission monitoring" disabled; EMUI needs "Allow ADB debugging options in 'Charge only' mode". The computer route `adb shell sh /sdcard/Android/data/moe.shizuku.privileged.api/start.sh` is for Android 10 and below **[verified]** ([Shizuku setup guide](https://shizuku.rikka.app/guide/setup/)).
- Android 17 problems, all user or fork-maintainer reports: official 13.6.0 on a Pixel 7 with Android 17 loops on "usb debugging is not enabled" after successful pairing (issue opened 14 Oct 2026; others confirm on Pixel 8a, point to forks) **[single report]** ([RikkaApps #2599](https://github.com/RikkaApps/Shizuku/issues/2599)); a patch-notes repo claims third-party apps reading `Settings.Global.ADB_ENABLED` on Android 17 get a forced fake `0`, tested on a Pixel 10 Pro, build CP3A.260905.009 **[single report]** ([pengyuw96 patch notes](https://github.com/pengyuw96/shizuku-android17-patch-notes)); on a Galaxy S24 Ultra with Android 17 the already-paired start triggers a system "Choose a device to connect" picker tied to Local Network Protection (`ACCESS_LOCAL_NETWORK` on SDK 37) **[single report]** ([thedjchi #302](https://github.com/thedjchi/Shizuku/issues/302)); the Shizuku-Next maintainer says Android 17's `AdbWifiNetworkMonitor` "refuses to enable adbwifi when no wireless network is connected and stops adbd again, even with the app's local-only hotspot up", so the no-Wi-Fi start was gated to Android 11 to 16 **[single report]** ([Shizuku-Next #209](https://github.com/rushiranpise/Shizuku-Next/issues/209)); a crash on Start via wireless debugging on Android 17 QPR2 Beta 5, Pixel 11 Pro XL (opened 4 Dec 2026) **[single report]** ([RikkaApps #2775](https://github.com/RikkaApps/Shizuku/issues/2775)).
- The AOSP code supports the Wi-Fi claim: `AdbWifiNetworkMonitor` (class comment: enable ADB over Wi-Fi "when the device connects to a trusted network and disable it otherwise") sends `MSG_STOP_TLS_SERVICE` on `onLost()` ("Wi-Fi network lost. Stopping adb over Wi-Fi.") and when Wi-Fi info has no network ID, BSSID or SSID **[verified]** ([AOSP r2 AdbWifiNetworkMonitor.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/services/core/java/com/android/server/adb/AdbWifiNetworkMonitor.java)). The class also exists in android-16.0.0_r4 **[verified, directory listing]**.
- Android 17: apps targeting API 37 need the runtime permission `ACCESS_LOCAL_NETWORK` (NEARBY_DEVICES group) to reach LAN devices; Android 16 apps could opt in **[verified]** ([Android 17 behavior changes, targeting 37](https://developer.android.com/about/versions/17/behavior-changes-17)).
- Android 17 QPR2: "Android blocks enabling Developer options during calls with unknown numbers" **[verified]** ([Android 17 QPR2 blog, 3 Dec 2026](https://developer.android.com/blog/posts/android-17-qpr-2-is-live-in-aosp)).

**On-device terminals**
- aShell You (DP-Hridayan): runs commands "locally using Shizuku (non-root) or root access, wirelessly over Wi-Fi via pairing code or QR code, or through USB OTG cable to control other Android devices"; can "export terminal logs to text files, and share output"; on F-Droid (`in.hridayan.ashell`) and IzzyOnDroid; v8.1.1 released 3 Dec 2026; 2,739 stars, pushed 9 Dec 2026 **[verified]** ([aShellYou README and releases](https://github.com/DP-Hridayan/aShellYou)). The original aShell (sunilpaulmathew) mirror was pushed 20 Nov 2026 **[verified]** ([aShell mirror](https://github.com/sunilpaulmathew/aShell)).
- LADB bundles an ADB server and uses Wireless debugging so "the server and the client [can] speak to each other locally"; pairing needs split-screen with Settings; "LADB is sadly incompatible with Shizuku ... You must uninstall it and reboot"; last push 26 Jul 2026 **[verified]** ([LADB README](https://github.com/tytydraco/LADB)).

**Apps that already pull usage stats through Shizuku**
- ScreenTrace (屏迹, Sunbeam-5): Apache-2.0, repo created 11 Nov 2026, v1.0.0 released 8 Dec 2026, 0 stars, Chinese UI. Its primary channel "parses `dumpsys usagestats` (checkin + plain text)" through Shizuku and falls back to `UsageStatsManager` without Shizuku; exports JSON/CSV/HTML; optional WebDAV sync with AES-256-GCM **[verified]** ([ScreenTrace README](https://github.com/Sunbeam-5/ScreenTrace)). Its code runs `dumpsys usagestats --checkin` (main source) and plain `dumpsys usagestats` (for today's in-memory stats) via `IShizukuService.newProcess`, because "api 13.1.5 removed `Shizuku.newProcess` from the public API", reading stdout through a `ParcelFileDescriptor` since "10 days of `dumpsys usagestats --checkin` is about 13 MB of text" **[verified code comment; size is a single report]** ([ShizukuShell.kt](https://github.com/Sunbeam-5/ScreenTrace/blob/main/app/src/main/java/com/screentrace/app/data/pull/ShizukuShell.kt)).
- ScreenTrace's requirements document, based on real dumps from vivo and Redmi (HyperOS) phones: full export "about 2.4 MB plain text + 13 MB checkin"; "the system only keeps about 10 rolling days of daily files, so you must pull at least every 9 days"; vivo's user 666 (private space) and 999 (app clone) are real user spaces, and system events (SCREEN_*/KEYGUARD_*) are mirrored across users so naive sums are about 2.98x too high; `NOTIFICATION_INTERRUPTION` and `NOTIFICATION_SEEN` are present in both checkin and plain dumps with package names, partly with `channelId` **[single report]** ([ScreenTrace requirements doc](https://github.com/Sunbeam-5/ScreenTrace/blob/main/docs/%E9%9C%80%E6%B1%82%E6%96%87%E6%A1%A3-%E5%B1%8F%E5%B9%95%E4%BD%BF%E7%94%A8%E6%97%B6%E9%97%B4App.md)).
- Other Shizuku-capable apps named in the brief do something else: Canta = "Uninstall any Android app without root (with power of Shizuku)"; Inure = app manager whose tools include "Usage Stats" and work "with both Root and Shizuku modes"; App Manager (MuntashirAkon) can "Display app usage, data usage ... (requires 'Usage Access' permission)". None advertises a usage-history export **[verified READMEs]** ([Canta](https://github.com/samolego/Canta); [Inure](https://github.com/Hamza417/Inure); [App Manager](https://github.com/MuntashirAkon/AppManager)).
- GitHub code search for "dumpsys usagestats" + Shizuku found ScreenTrace and unrelated tools; Shizuku is otherwise mostly used for `dumpsys batterystats` battery tools (e.g. BatteryPulse, drainscope) **[verified search; snippet for BatteryPulse]** ([GitHub search API](https://github.com/search?q=%22dumpsys+usagestats%22+Shizuku&type=code); [drainscope](https://github.com/santo1993/drainscope); [batterypulse](https://github.com/ma-04/batterypulse)).
- `dumpsys` stops a service dump after a default 10 seconds unless `-t TIMEOUT_SEC` is given ("TIMEOUT to use in seconds instead of default 10 seconds") **[verified]** ([AOSP r2 dumpsys.cpp](https://android.googlesource.com/platform/frameworks/native/+/refs/tags/android-17.0.0_r2/cmds/dumpsys/dumpsys.cpp)).

### Inferences
- **Two ways to use Shizuku [inference built on verified code]:** (a) shell command through `newProcess` (what aShell You and ScreenTrace do): `dumpsys -t 120 usagestats file 0 daily` returns every daily file with raw events, no side effects; (b) binder calls to `IUsageStatsManager` wrapped by Shizuku, with calling package `com.android.shell`: `queryEvents` then returns events with real notification channel IDs (shell holds `MANAGE_NOTIFICATIONS`) and probably shortcut/locus events too; hidden fields (`instanceId`, `taskRootPackage`) still need hidden-API reflection in the app process. (a) is simpler and gives launch counts and all intervals.
- **Root-mode Shizuku** runs as UID 0; Android generally grants all permissions to UID 0, so `queryAppUsageDuration` would likely pass the check if the feature flag is on. Not tested, and root is not realistic for visitors.
- **Risks:** any app the user authorises in Shizuku gets shell power (install/uninstall apps, grant permissions, read notifications through dumpsys, dump every system service). Forks and especially debug-signed patch builds of Shizuku are an extra supply-chain risk. Wireless debugging exposes adbd on the current Wi-Fi (pairing and TLS required). Developer options left on can make some banking apps refuse to run (users raise this in Google's own FAQ, see section 3). Shizuku stops at reboot, which limits exposure.
- **`--checkin` is the wrong choice for a one-off export**: ScreenTrace's use of it marks daily files as checked in, so any later `--checkin` consumer (another app, a bug-report pipeline, possibly Google's own check-in tooling) gets fewer days. `file` has no such effect.
- **Exhibition fit:** the on-device route avoids a stranger's laptop but still needs Developer options, Wireless debugging, a Wi-Fi network, Shizuku and a terminal app: realistic for the team's own phones or committed study participants, not for walk-up visitors.
- Whether an app installed through a Shizuku-backed installer (shell-UID install session) counts as an "ADB install" for developer verification is not stated anywhere I found.

### Gaps
- No published test of `dumpsys usagestats file 0 daily` via Shizuku on Android 16/17 or on Samsung One UI 8; Xiaomi's separate "USB debugging (Security options)" switch suggests vendor limits on shell rights.
- No Google documentation confirms the Android 17 `ADB_ENABLED` fake-value change.
- Not verified whether aShell You's own wireless pairing can target the phone it runs on (README speaks of "other Android devices").

## 2. What `adb bugreport` contains about usage, battery and Digital Wellbeing

### Takeaway
A bug report does **not** contain the 10-day usage-stats file dump. It carries the default `dumpsys usagestats` output (last 24 hours of events, pretty-printed), a second compact copy of the same 24 hours with epoch-millisecond times (`CHECKIN USAGESTATS`, `usagestats -c`), the current in-memory daily/weekly/monthly/yearly aggregates and the list of stored files. It also carries full `dumpsys batterystats` (battery history since the last charge or reset, including screen on/off and "top" app changes) plus `batterystats -c`, and the system and event logs, which cover only hours. There is no Digital Wellbeing database in it. It can be created on the phone itself (Developer options, "Take bug report"), and Perfetto opens the zip directly; Battery Historian has been archived since 2019.

### Cited Findings
- `RunDumpsysNormal()` runs `RunDumpsysTextNormalPriority("DUMPSYS", 90s, 10s)`, which dumps all services of priority NORMAL and then of priority DEFAULT **[verified]** ([AOSP r2 dumpstate.cpp](https://android.googlesource.com/platform/frameworks/native/+/refs/tags/android-17.0.0_r2/cmds/dumpstate/dumpstate.cpp), lines ~1393 to 1406). Usage stats is published with `publishBinderService(Context.USAGE_STATS_SERVICE, new BinderService())` (default priority) **[verified]** (AOSP r2 UsageStatsService.java line 506; [SystemService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/services/core/java/com/android/server/SystemService.java)). For DEFAULT services dumpsys only adds `-a`, and `UsageStatsService.dump()` ignores arguments starting with "-" **[verified]** (dumpsys.cpp `setServiceArgs`; UsageStatsService.java `dump()`). So the "DUMPSYS - usagestats" section equals plain `dumpsys usagestats` **[inference from verified code]**.
- `DumpCheckins()` adds `RunDumpsys("CHECKIN BATTERYSTATS", {"batterystats", "-c"})` and `RunDumpsys("CHECKIN USAGESTATS", {"usagestats", "-c"})`, plus netstats, procstats and package check-ins **[verified]** (dumpstate.cpp lines ~1680 to 1684). The full `RunDumpsys("BATTERYSTATS", {"batterystats"})` and "APP SERVICES NON-PLATFORM" (`activity service all-non-platform`) are also included, as are `EVENT LOG` (`logcat -b events`) and `SYSTEM LOG` **[verified]** (dumpstate.cpp lines ~1622 to 1628, 1718, 2220).
- `UserUsageStatsService.dump(pw, pkgs, compact)` always calls `printLast24HrEvents(pw, !compact, pkgs)` and then prints the in-memory stats of each interval with events skipped, then the database summary. **Correction to the earlier notes:** the compact (`-c`) mode does print the last-24-hour events, only with raw epoch-ms times instead of pretty dates **[verified]** ([AOSP r2 UserUsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/services/usage/java/com/android/server/usage/UserUsageStatsService.java)). The window is `yesterday.addDays(-1)` to now **[verified]** (same file).
- Battery history event names include `"top"`, `"fg"`, `"screenwake"`, `"pkginst"`, `"pkgunin"`, and the state flag `"screen"` **[verified]** ([AOSP r2 BatteryStats.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/os/BatteryStats.java), `HISTORY_EVENT_NAMES`, line ~2840).
- Measured coverage in 7 real bug reports (Android 10, 15, 16; four Samsung): the event log "never covered more than 0.121 days (2.9 h)", the body of the system log reached at most 3.1 hours (median 1.0 h), with a few stray lines up to 16.6 days old on Samsung **[verified]** ([Addai et al., "Retention Horizons of Volatile Stores in iOS and Android Extractions", arXiv:2611.10309, 6 Nov 2026, not peer reviewed](https://arxiv.org/abs/2611.10309)).
- Perfetto UI and Trace Processor "can directly open and process Android bugreport `.zip` files": the dumpstate text goes into an `android_dumpstate` table "tagged with the dumpstate `section` and dumpsys `service`", logcat into `android_logs`, and battery statistics from the `CHECKIN BATTERYSTATS` section into `battery_stats.*` tracks. The same page says a bug report can be taken on the device from Developer options ("Bug report"/"Take bug report") **[verified]** ([Perfetto docs, other formats](https://github.com/google/perfetto/blob/main/docs/getting-started/other-formats.md)).
- google/battery-historian is archived, last push 15 Jul 2019 **[verified]** ([GitHub API](https://github.com/google/battery-historian)). ALEAPP has bug-report parsers (e.g. `bugreportUsageJobs.py`, `batterystats.py`) **[verified earlier]** ([ALEAPP artifacts](https://github.com/abrignoni/ALEAPP/tree/main/scripts/artifacts)).

### Inferences
- For screen-time purposes a bug report gives: 24 hours of raw usage events (in `CHECKIN USAGESTATS`, machine-readable, which the parser below accepts after cutting that section out), today's/this week's/this month's/this year's in-memory per-app totals, and a battery history since the last full charge with screen-on and top-app transitions (useful as a cross-check of screen-on time over one to two days). It is no substitute for `dumpsys usagestats file`.
- Privacy: a bug report bundles system and event logs, package lists, service dumps (notifications, accounts metadata, network state) and more; it is far broader than the usage data needed, so it should not be the route for exhibition visitors or study participants.
- Size and run time were not measured here; expect minutes and a zip in the tens of MB (my experience, not sourced).

### Gaps
- No source states whether Google's or Samsung's Digital Wellbeing app implements `dump()` so that something appears under "APP SERVICES NON-PLATFORM".
- No measured size or duration of a bug report on Android 16/17.

## 3. Re-verification and what changed: retention, `dumpsys usagestats file`, `--checkin`, `cmd usagestats`, calendar alignment, restricted settings, developer verification, `queryAppUsageDuration`

### Takeaway
On the current Android 17 QPR2 source the core findings hold: daily files (the only ones with raw events) are kept 10 days, weekly 4 weeks, monthly 6 months, yearly 2 years; a 2026 study of 13 real phones measured daily horizons of 9 to 10.2 days. Two changes are new and were not in any earlier note: (1) under the feature flag `enable_supervision_package_usage_apis`, daily files are kept **30 days for supervised users**, and (2) under the same flag **all users'** buckets become calendar-aligned (daily at local midnight, weekly on ISO Monday, monthly on the 1st, yearly on 1 January). `dumpsys usagestats` arguments, the `file` print code, the event types and `cmd usagestats` are unchanged. `queryAppUsageDuration` is limited to two system-only supervision roles. ADB installs stay exempt from developer verification.

### Cited Findings
**Retention**
- `UsageStatsDatabase.prune()` in r2: `addYears(-2)`, `addMonths(-6)`, `addWeeks(-4)`, `addDays(-mDailyRetentionDays)`; `DEFAULT_DAILY_STAT_RETENTION_DAYS = 10`; new `setDailyRetentionDays(int)`; chooser log retention from `ro.usagestats.chooser.retention`, default 14 days **[verified]** ([AOSP r2 UsageStatsDatabase.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/services/usage/java/com/android/server/usage/UsageStatsDatabase.java), lines ~116 to 184, 1013 to 1037).
- `SUPERVISED_DAILY_STAT_RETENTION_DAYS = 30`; at user init, if `enableSupervisionPackageUsageApis()` and `SupervisionManager.isSupervisionEnabledForUser()`, retention is set to 30 days, else 10; when supervision is switched off the database is pruned immediately "to respect the new, shorter retention" **[verified]** (AOSP r2 UserUsageStatsService.java, lines ~98, 139 to 150, 208 to 220).
- Older releases differ: yearly files were kept 3 years up to android-14.0.0_r20, daily files 7 days in Android 5 to 9 **[verified earlier, AOSP tags]** ([AOSP UsageStatsDatabase.java history](https://android.googlesource.com/platform/frameworks/base/+log/refs/tags/android-17.0.0_r1/services/usage/java/com/android/server/usage/UsageStatsDatabase.java)).
- Measured: 13 Android phones (9 on Android 16, 11 Samsung): "Daily usage statistics never exceeded 10.2 days, and 10 of 13 phones lay between 9 and 10.2 days"; "Usage files of any interval reached a median of 331 days, which reflects the long-interval aggregate files"; notification history never exceeded 1.5 days (source limit 1 day) **[verified]** ([arXiv:2611.10309](https://arxiv.org/abs/2611.10309)).

**Calendar alignment (new in the QPR2 source)**
- `loadActiveStats()`: "The enableSupervisionPackageUsageApis flag gates a change in how intervals are calculated, specifically aligning them to midnight based on the system's time zone. This change affects all users, not just supervised ones, when the flag is enabled." New buckets start at local midnight (daily), `dayOfWeek = 1` in `WeekFields.ISO` (weekly), `withDayOfMonth(1)` (monthly), `withDayOfYear(1)` (yearly); without the flag `beginTime = currentTimeMillis` as before. A TODO notes "b/487303884 - Handle timezones changes to ensure files are midnight aligned" **[verified]** (AOSP r2 UserUsageStatsService.java, lines ~1600 to 1690). `updateRolloverDeadline()` schedules the daily rollover at the next local midnight under the flag, else begin + 1 day **[verified]** (same file, lines ~1710 to 1725).
- New `injectRollover()` synthesises an `END_OF_DAY` event at midnight minus 1 ms in the closing bucket and re-emits the still-running activity events at midnight in the new bucket "for query integrity" **[verified]** (same file, lines ~285 to 350).

**`dumpsys usagestats`, `--checkin`, `cmd usagestats`**
- The `dump()` argument list in r2 is unchanged: `--checkin`, `-c`, `flush`, `is-app-standby-enabled`, `apptimelimit`, `file`, `database-info`, `appstandby`, `stats-directory`, `mappings`, `broadcast-response-stats`, `app-component-usage`; anything else not starting with "-" is a package filter **[verified]** (AOSP r2 UsageStatsService.java, lines ~2380 to 2484).
- The code from `dumpFile()` through `printIntervalStats()`/`printEvent()` is byte-identical between the frozen main and r2, and `eventToString()` is unchanged; event types still run 0 to 31 (`MAX_EVENT_TYPE = 31`) **[verified, diff run in scratch]** (AOSP r2 UserUsageStatsService.java; [AOSP r2 UsageEvents.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/app/usage/UsageEvents.java)). Output layout: `file=<begin ms>`, then `beginTime=... endTime=...`, sections `packages` (`package= totalTimeUsed= lastTimeUsed= totalTimeVisible= lastTimeVisible= lastTimeComponentUsed= totalTimeFS= lastTimeFS= appLaunchCount=`), `ChooserCounts`, `configurations`, `event aggregations` (`screen-interactive: Nx for <ms>` etc.), `events` (`time= type= package= class= instanceId= taskRootPackage= taskRootClass= channelId= flags=0x..`), each pair printed as `key=value ` by `IndentingPrintWriter` **[verified]** (same file; [IndentingPrintWriter.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/util/IndentingPrintWriter.java)).
- Minor bug for parser writers: `printEventAggregation()` prints "(now running, started at " and then discards the formatted time, so the line ends "started at )" **[verified]** (same file).
- `readIntervalStatsForFile()` reads each file with events (`readLocked(..., false)`), and the `file` branch skips locked users **[verified]** (UsageStatsDatabase.java line ~1588; UsageStatsService.java `dump()`).
- `checkinDailyFiles()` processes daily files from just after the last file ending in the checked-in suffix up to, but excluding, the newest file, then renames them; a repeat run returns only newly completed days **[verified]** (UsageStatsDatabase.java lines ~243 to 295). Batterystats: a real `--checkin` deletes `mCheckinFile` after printing (lines ~3377 to 3440) **[verified]** ([AOSP r2 BatteryStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/services/core/java/com/android/server/am/BatteryStatsService.java)).
- `cmd usagestats` in r2: only `help`, `clear-last-used-timestamps PACKAGE_NAME [-u USER_ID]`, `delete-package-data PACKAGE_NAME [-u USER_ID]` ("Deletes all the usage stats for the given package") **[verified]** ([AOSP r2 UsageStatsShellCommand.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/services/usage/java/com/android/server/usage/UsageStatsShellCommand.java)).
- `queryEvents(long, long)` is `@Deprecated` behind `@FlaggedApi(Flags.FLAG_DEPRECATE_OLD_QUERY_EVENTS_API)`, "Use queryEvents(UsageEventsQuery) instead" **[verified]** ([AOSP r2 UsageStatsManager.java](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/app/usage/UsageStatsManager.java), line ~622).

**`queryAppUsageDuration` (SDK 37.2)**
- Javadoc: usage "pre-aggregated internally into calendar-aligned boundaries (e.g., for INTERVAL_DAILY, a day is defined as midnight to midnight local time)"; "Data can only be queried for the past 30 days"; `@FlaggedApi(FLAG_ENABLE_SUPERVISION_PACKAGE_USAGE_APIS)`, `@RequiresPermission(QUERY_APP_USAGE)`; returns an empty list when the flag is off **[verified]** (AOSP r2 UsageStatsManager.java lines ~1670 to 1700).
- `QUERY_APP_USAGE`: `protectionLevel="internal|role"`, `featureFlag="android.app.supervision.flags.enable_supervision_package_usage_apis"` **[verified]** ([AOSP r2 core/res/AndroidManifest.xml](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/res/AndroidManifest.xml), line ~8100).
- Roles that grant it: `android.app.role.SYSTEM_SUPERVISION` (exclusive, systemOnly, invisible) and `android.app.role.SUPERVISION` (non-exclusive, systemOnly, invisible) **[verified]** ([AOSP r2 roles.xml](https://android.googlesource.com/platform/packages/modules/Permission/+/refs/tags/android-17.0.0_r2/PermissionController/res/xml/roles.xml), lines ~1405 to 1505).

**Restricted settings and developer verification**
- Android 15 added usage access to restricted settings for sideloaded apps; session-installer (store) installs are not restricted **[verified earlier]** ([Android Authority, 12 Sep 2024](https://www.androidauthority.com/android-15-restricted-settings-sideloading-3481098/)); steps via App info, More, allow restricted settings **[verified earlier]** ([Google help 12623953](https://support.google.com/android/answer/12623953?hl=en)). A December 2026 search found no Android 16 or 17 change to restricted settings for usage access; the Android 17 QPR2 change concerns install prompts ("Only this time", "Always allow", "Don't allow") **[verified for QPR2; absence from search]** ([QPR2 blog](https://developer.android.com/blog/posts/android-17-qpr-2-is-live-in-aosp)).
- Developer verification FAQ: "As a developer, you are free to install apps without verification with ADB" (updated 3 Sep 2025); "Apps installed using ADB won't require verification" (11 Sep 2025); "The waiting period does not apply to ADB installs" (23 Mar 2026); enforcement applies to "all certified Android devices running Android 8 (API level 26) or higher", delivered through Google Play services (10 Nov 2026); managed-store enterprise apps exempt; checks do not run in comprehensively sanctioned countries (30 Sep 2026); limited distribution accounts "share apps with up to 50 specific devices ... at no cost and without ID verification" (30 Nov 2026); advanced flow = enable developer mode, "Confirm you aren't being coached", restart and re-authenticate, "a one-time, one-day wait", biometric or PIN, then install unverified apps "for 7 days or indefinitely" with an "Install Anyway" warning; unregistered apps can only be installed or updated with advanced flow on or via ADB; a user question notes "Some apps (e.g. banking, etc.) won't let me use it if I have Developer Mode on" **[verified]** ([verification FAQ](https://developer.android.com/developer-verification/guides/faq)). Global rollout from January 2027 starting with participating distributors, all sources "over several months" **[verified earlier]** ([Android Developers Blog, 19 Nov 2026](https://developer.android.com/blog/posts/android-developer-verification-2027)).

### Inferences
- **Practical consequence of calendar alignment:** if a phone's build ships the supervision flag on, the yearly bucket that starts after the update begins on 1 January, so from 2027 on a "calendar year 2027" per-app total could sit on the phone. In December 2026 the running yearly bucket was created before the change and still drifts. Check on a device with `dumpsys usagestats database-info 0`: if daily file names (epoch ms) fall on local midnight, the flag is on. `adb shell aflags list | grep supervision` may also show it (aflags availability on retail builds not checked).
- **Supervised accounts (Family Link children) on flag-enabled builds keep 30 days of raw events**, three times the adult window; irrelevant for adult visitors, relevant if the study ever involves minors.
- The earlier "midnight drift" statement remains true for builds without the flag (all Android 10 to 17 builds before QPR2, and QPR2 builds with the flag off).

### Gaps
- Whether `enable_supervision_package_usage_apis` is enabled on retail Pixel QPR2 builds, or on Samsung/Xiaomi Android 17 builds, is unknown; aconfig flags can be staged server-side.
- No Android 18 source is published (tags stop at 17.0.0_r2), so Android 18 Beta 1 code could not be checked.

## 4. Digital Wellbeing in 2026 (Google and Samsung): redesign, Weekly Insights, export, database retention

### Takeaway
Nothing new has demonstrably shipped by 9 December 2026: the redesigned dashboard (Digital Wellbeing 1.47 beta, Sept) and the Weekly Insights recap (1.50 beta, Nov) are known only from APK teardowns, and no source mentions an export, a "Manage your data" download or account sync. Google's own Digital Wellbeing database retention is still undocumented; the only hands-on figures are from 2020 (Pixel: a little over two weeks seen, longer not tested; Samsung: one week). Samsung's One UI 8 history depth rests on user reports of one to four weeks.

### Cited Findings
- Android Headlines (10 Nov 2026): "Google is testing a new Weekly Insights feature in Digital Wellbeing v1.50 beta"; "Google has not announced an official public release date"; slides group usage into categories (social, browsers, streaming) and show most-opened apps and average daily screen time; a final button opens Gemini, but "Gemini cannot read your actual device usage statistics directly just yet"; "the core statistical recap runs smoothly without downloading any local AI models" **[verified]** ([Android Headlines](https://www.androidheadlines.com/2026/11/google-digital-wellbeing-weekly-insights-gemini.html)).
- How-To Geek (5 Dec 2026) cites the beta build 1.50.1015162751.beta and says the feature is unreleased "if it ships as tested" **[verified]** ([How-To Geek](https://www.howtogeek.com/google-wants-you-to-use-your-phone-less-at-the-cost-of-hyper-intrusive-ai/)). A search-engine summary claimed a How-To Geek writer already had Gemini briefings enabled by default; the fetched article does not say this **[snippet, contradicted by the page]**.
- September 2026 teardown (1.47 beta): redesigned app-activity card with weekly graph, multi-app timers, Bedtime changes, "no telling if and when" **[verified earlier]** ([Android Authority](https://www.androidauthority.com/google-digital-wellbeing-redesign-app-timers-bedtime-mode-3707329/)). February 2026: app still essentially the 2018 design with a "Beta" label **[verified earlier]** ([9to5Google](https://9to5google.com/2026/02/20/google-has-ignored-androids-digital-wellbeing-tools-for-years-so-whats-next/)).
- Google help lists only an unexplained "Manage your data" item in the More menu; no export **[verified earlier]** ([Google Android Help 9346420](https://support.google.com/android/answer/9346420?hl=en)).
- 2020 forensic test (Pixel 3, Android 10): "there is no documentation about how long Digital Wellbeing keeps its data"; data reached back a little over two weeks, not tested further; if Digital Wellbeing is turned off the data "will be flushed from the app_usage database within 24 hours", and after turning it back on "the last ten (10) days of data" return; Samsung (Galaxy A30) "seems to be strictly adhering to the GMS requirement" of one week. Tables: `events(_id, timestamp, package_id, type)`, `packages(_id, package_name)`, `component_events`, `components`; Samsung `usageEvents(eventId, timeStamp, pkgId, eventType)`, `foundPackages(pkgId, name)` **[verified, 2020 data]** ([thebinaryhick](https://thebinaryhick.blog/2020/02/22/walking-the-android-timeline-using-androids-digital-wellbeing-to-timeline-android-activity/)).
- ALEAPP's current parsers (updated 26 Nov and 22 Nov / 2 Dec 2026) document the tables and stored event types (1, 2, 12, 18, 19, 20, 23, 26, 27 in Google's `events`), an Android 16 Samsung A16 test image, but no retention figure **[verified]** ([ALEAPP wellbeing.py](https://github.com/abrignoni/ALEAPP/blob/main/scripts/artifacts/wellbeing.py); [swellbeing.py](https://github.com/abrignoni/ALEAPP/blob/main/scripts/artifacts/swellbeing.py)).
- The 2026 retention study did not include either Digital Wellbeing database among its seven Android stores **[verified]** ([arXiv:2611.10309](https://arxiv.org/abs/2611.10309)).
- Samsung users report one week, "nearly a month", or "past 4 weeks" of visible history **[snippet / single reports]** ([Samsung Community thread](https://r2.community.samsung.com/t5/Galaxy-A/Why-does-the-Digital-Wellbeing-app-delete-the-data-that-is-one/m-p/11680287/highlight/true)); a search summary also mentions a Galaxy S23 Ultra user on Android 16 / One UI 8 whose screen-on time showed 0 (thread not identified or opened) **[snippet]**. Samsung's support page still describes the Weekly report without a retention or export statement **[verified earlier]** ([Samsung US ANS00085547](https://www.samsung.com/us/support/answer/ANS00085547)).
- A screenshot-plus-AI route is in use: Android Police reports a user asking Gemini to analyse a Digital Wellbeing screenshot **[snippet, title only]** ([Android Police](https://www.androidpolice.com/gemini-digital-wellbeing-screenshot/)).

### Inferences
- Because Digital Wellbeing on Android 15 to 17 refills itself from the system store ("last ten days" after re-enabling), its own database probably holds little beyond the system's window; a longer history, if any, would only show on a rooted test phone.
- Weekly Insights, if it ships, would be a display, not a data export; the brief's "on-device Gemini Nano" framing is contradicted by Android Headlines' test (recap runs without a local model).

### Gaps
- No 2025 or 2026 measurement of the `app_usage` or `dwbCommon.db` retention on Android 15 to 17 or One UI 8.
- What "Manage your data" in Digital Wellbeing does remains undocumented.

## 5. Google account side: My Activity "Used <app>", Takeout format, Data Portability, EU Data Act exports

### Takeaway
No account-side export of screen time exists. The Data Portability API has no Android or app-usage category. Whether My Activity still records "Used <app>" entries in 2026 is unconfirmed, with a user report that app activity became delayed or missing. Google's EU Data Act offer for Pixel phones covers battery and temperature data (JSON, about 55 days, via a request form while Takeout support is pending); app usage is not listed there, although Pixel "usage & diagnostics" does collect "how often you use your apps" and can be tied to the Google account on Pixel 6+ with Android 15+. Samsung runs an "EU Data Act Portal", but I found no Galaxy-phone-specific content.

### Cited Findings
- Data Portability scopes for My Activity are only `myactivity.maps`, `.myadcenter`, `.play`, `.search`, `.shopping`, `.youtube`; Play scopes cover devices, installs, library, purchases etc.; "No resource group or scope named 'android' or 'myactivity.android'", no app-usage scope **[verified]** ([Data Portability scopes](https://developers.google.com/data-portability/user-guide/scopes)).
- My Activity record fields: `header`, `title`, `titleUrl`, `subtitles`, `description`, `time`, `products`, `details`, `activityControls`, `locationInfos` **[verified earlier]** ([My Activity schema](https://developers.google.com/data-portability/schema-reference/my_activity)); 2019 Takeout example records `header` = app name, `title` = "Used ...", `titleUrl` = Play link, `time` **[verified earlier]** ([r-bloggers, Feb 2019](https://www.r-bloggers.com/2019/02/data-driven-introspection-of-my-android-mobile-usage-in-r/)).
- A Google Account Community thread is titled "Google My Activity: Missing App History and Loss of Unified Timeline"; the search summary says app activity that used to appear shortly after opening "is now sometimes delayed or missing entirely" (page body not loadable) **[snippet / single report]** ([Google Account Community](https://support.google.com/accounts/thread/477122039/google-my-activity-missing-app-history-and-loss-of-unified-timeline)). Auto-delete choices of 3, 18 or 36 months **[snippet]** ([biztechpost](https://www.biztechpost.com/how-to-access-and-use-googles-my-activity-feature/)).
- Pixel help page: EU Data Act data "may include" battery health information, charge cycles, battery capacity, device temperature; JSON; estimated volume 2 MB (low) to 800 MB (high) per device; collected continuously; "stored on Google's servers for approximately 55 days"; Google is "working to make EUDA Data available via Google Takeout", until then a Data Access Request form in the Privacy Help Center. The same page's usage-and-diagnostics section lists "How often you use your apps", tied to a device identifier "such as serial number", and says linking this data to the Google Account is available on Pixel 6 and later with Android 15 or later **[verified]** ([Pixel Help 14116441](https://support.google.com/pixelphone/answer/14116441?hl=en)).
- Samsung notices describe a "Samsung EU Data Act Portal ('EUDA Portal')" through which users access data on connected products and digital services; found for health and SmartThings Pro products, not Galaxy phones **[snippet]** ([Samsung Healthcare notice](https://previous.samsunghealthcare.com/en/notice/39)).
- The Data Act's on-request access (Art. 4) has applied since 12 Sep 2025; access-by-design (Art. 3) applies to products placed on the market after 12 Sep 2026 **[snippet]** ([EU Data Act overview, Wikipedia](https://en.wikipedia.org/wiki/Data_Act_(European_Union))). The legal analysis is another researcher's scope.

### Inferences
- Expected shape of a Takeout My Activity app entry today, if any are still written: `{"header":"Instagram","title":"Used Instagram","titleUrl":"https://play.google.com/store/apps/details?id=com.instagram.android","time":"2026-11-14T18:22:05.123Z","products":["Android"],"activityControls":["Web & App Activity"]}`. Timestamps of app opens only, no durations.
- The one account-side store that plausibly holds per-app usage frequency is Pixel usage & diagnostics when linked to the account; an Art. 15 GDPR or Data Act request to Google might return it, but nobody has reported receiving it.

### Gaps
- No hands-on 2026 check of a My Activity or Takeout export for "Used" entries.
- No Galaxy-phone EUDA portal page or data list found.

## 6. Health Connect, Android 17 APIs, Android 18 Beta 1

### Takeaway
Still no public screen-time API: Health Connect has no phone-usage data type, Android 17 QPR2's only new usage API is the supervision-role `queryAppUsageDuration`, and Android 18 Beta 1 (4 Dec 2026) mentions nothing about usage stats or Digital Wellbeing.

### Cited Findings
- Health Connect categories: Activity, Body Measurement, Cycle Tracking, Nutrition, Sleep, Vitals, Wellness (mindfulness sessions); the full type table has no screen-time or app-usage type **[verified]** ([Health Connect data types](https://developer.android.com/health-and-fitness/guides/health-connect/plan/data-types)).
- Android 18 Beta 1, 4 Dec 2026, build DP21.261120.004: per-process soft memory limits for background services including `NotificationListenerService`; lock-free `MessageQueue` for all apps; `HealthConnectManager.ACTION_SHOW_HEALTH_PERMISSIONS`; Web App Installer on by default; restricted implicit URI grants for apps targeting 38; platform stability targeted for February; Android 17 QPR3 beta wrapping up in parallel; Q2 release the only one with planned app-breaking changes. No usage-stats, Digital Wellbeing, ADB or sideloading item **[verified]** ([Android 18 Beta 1 blog](https://developer.android.com/blog/posts/the-first-beta-of-android-18)).
- Android 17 QPR2 blog (3 Dec 2026) lists memory budgets, exit reasons, PiP, MANAGE_CONTACTS, inline install prompt, Developer-options block during unknown calls, idle NLS freezing; it does not mention `queryAppUsageDuration` **[verified]** ([QPR2 blog](https://developer.android.com/blog/posts/android-17-qpr-2-is-live-in-aosp)).
- Android 17 all-apps behavior changes contain no usage-stats item (memory limits, SMS OTP, cross-profile loopback block, etc.) **[verified]** ([Android 17 behavior changes, all apps](https://developer.android.com/about/versions/17/behavior-changes-all)).

### Inferences
- `queryAppUsageDuration` plus the 30-day supervised retention looks like plumbing for Google's parental-control features (Family Link / Pixel Parental Controls), not a step toward a third-party screen-time API.

### Gaps
- Android 18 code is not public; later Android 18 betas could still change usage stats.

## 7. Apps with Usage Access that export: formats and fields (December 2026)

### Takeaway
For a free, offline, verifiable export, UsageDirectPlus (F-Droid) writes its whole SQLite database (session intervals, daily totals, screen/keyguard events). App Usage History & Timeline (Play) exports CSV and JSON but documents no columns. Metron (open source, no store) has a documented CSV schema of daily per-app totals. ScreenTrace is the only one that reads the richer shell dump (via Shizuku). Every app is limited to about 10 days of back-fill.

### Cited Findings
- **UsageDirectPlus** (fork of usageDirect, GPL-3.0; F-Droid v0.9.3 added 9 Nov 2026 **[verified earlier]**; GitHub HEAD 15 Oct 2026, 9 stars **[verified]**). Room database `history`, schema version 9, tables: `usageStats(day, timeUsed, appId, hidden)` with `day` = local `LocalDate.toEpochDay()`; `lastUsed(appId, lastUsed)`; `appColors`; `usageIntervals(beginTime, endTime, appId)`; `apps(id, applicationId)`; `screenEvents(timestamp, eventType)` with 15 = screen on, 16 = off, 17 = keyguard shown, 18 = keyguard hidden; `browserTabSessions` and `hostnames` (an accessibility prototype "was prototyped but removed", tables kept). Export copies the database via the Storage Access Framework as `usageDirectPlus-YYYY-MM-DD_HHmmss.sqlite3` or `.sqlite3.gz`; README gives SQL for recent intervals, unlocks today, daily minutes **[verified, code read]** ([UsageDirectPlus source](https://github.com/aahmozart/UsageDirectPlus)).
- **App Usage History & Timeline** (`com.superevilrobots.appusagehistory`): "Export to a spreadsheet file (CSV) and a backup file (JSON)" in the free tier, no column names published; "Nothing expires"; "does not sync to a cloud by itself"; US$14.99 one-time unlock; Focus uses Accessibility; optional notification history keeps app and time only **[verified]** ([superevilrobots.com](https://superevilrobots.com/apps/app-usage-history/)).
- **Metron** (ay-mich, 1 star, pushed 8 Dec 2026): CSV header `date,app_name,package_name,category,included_in_totals,duration_minutes,duration_ms,open_count,last_used,preference`; JSON backup (full history or date range; restore up to 32 MiB); "Rebuild from Android"; reads `queryUsageStats(INTERVAL_DAILY, ...)` and `queryEvents`; distributed as a CI debug APK, no store **[verified, code read]** ([Metron csvFormat.ts](https://github.com/ay-mich/metron/blob/main/src/domain/csvFormat.ts); [privacy doc](https://github.com/ay-mich/metron/blob/main/docs/privacy.md)).
- **ScreenTrace**: Shizuku primary channel, JSON/CSV/HTML export (see section 1) **[verified]** ([ScreenTrace](https://github.com/Sunbeam-5/ScreenTrace)).
- **StayFree**: CSV export appears only in store listings; the official site mentions none **[verified earlier]** ([stayfreeapps.com](https://stayfreeapps.com/)).
- Small new repos: fzinnah17/UsageManagerApp ("CSV export", 0 stars, Sep 2026), AI-InTheTitle/digitalwellbeingexport (0 stars, Aug 2026) **[verified listings only]** ([UsageManagerApp](https://github.com/fzinnah17/UsageManagerApp); [digitalwellbeingexport](https://github.com/AI-InTheTitle/digitalwellbeingexport)).
- For ADB text: dgreen85/Android-Usagestats-Parser targets the default dump, not `file` **[verified earlier]** ([GitHub](https://github.com/dgreen85/Android-Usagestats-Parser)).

### Inferences
- None of these apps reads the monthly (6 months) or yearly (2 years) buckets for a long-range view, so "your year" numbers still need either the ADB/Shizuku `file monthly|yearly` dump or an own app calling `queryUsageStats(INTERVAL_YEARLY, ...)`.
- For the exhibition prototype, the cleanest data handover would be an own small app or the UsageDirectPlus SQLite file turned into a JSON summary; App Usage History's CSV is usable but its columns must be inspected first.

### Gaps
- App Usage History's and StayFree's CSV columns could not be verified (closed source, Play pages not fetched).
- No app was installed or run.

## 8. Route matrix and step-by-step instructions (all UNTESTED), plus dump-to-table parser

### Takeaway
The best three routes are: (1) computer + USB ADB with `dumpsys usagestats file` (richest: 10 days of raw events, launch counts, 4 weekly, 6 monthly, 2 yearly per-app totals, no side effects); (2) the same command on the phone itself through Wireless debugging + Shizuku + aShell You (no computer, but fragile on Android 17 and needs Wi-Fi); (3) a Usage Access exporter app (easiest; about 10 days back-filled, longer only going forward). A tested-on-synthetic-data Python parser turns route 1/2 output into daily CSV tables.

### Cited Findings
- All commands rely on the verified AOSP behaviour in sections 1 to 3 (`file` argument, user-unlocked requirement, shell permissions, `-t` timeout, checkin side effects) **[verified]** (sources there).
- Platform tools and pairing: Android 11+ Wireless debugging pairing via code **[verified]** ([Shizuku setup guide](https://shizuku.rikka.app/guide/setup/)); ADB Wi-Fi stops without a Wi-Fi network on Android 17 **[verified code]** (section 1).
- Parser test run (scratch, 9 Dec 2026): on a synthetic two-day `file 0 daily` dump (Europe/Vienna) built from the AOSP print code, the script reproduced the hand-computed values: 2026-12-07 screen-on 40.12 min, 2 screen-ons, 2 unlocks, 1 notification, WhatsApp 10.0 min, Instagram 20.0 min, YouTube 9.9 min (closed by a QPR2-style `END_OF_DAY` at midnight); 2026-12-08 screen-on 20.17 min including the part of a session that crossed midnight, YouTube 20.08 min counted as a continuation (no extra "open"), one Instagram session open at `DEVICE_SHUTDOWN` dropped. The same numbers came out of the multi-user `file` dump (user 10 filtered out), the `-c` "Last 24 hour events" layout, and a UTF-16/CRLF copy (Windows PowerShell case); pretty-date input is rejected with a message **[verified in scratch, synthetic data only]**.

### Inferences
**Route matrix (synthesis of sections 1 to 7) [inference]**

| Route | What the user needs | Yields | How far back | Android 16/17/18 caveats |
|---|---|---|---|---|
| Settings UI (Digital Wellbeing, Samsung Weekly report, Battery) | nothing | daily totals, per-app time, unlocks, notifications on screen | about 7 to 10 days (Samsung users: 1 to 4 weeks) | no export; screenshots only |
| Usage Access app (UsageDirectPlus, App Usage History, Metron) | install app, grant Usage access (sideloaded: allow restricted settings) | sessions, daily totals, screen/keyguard events; SQLite/CSV/JSON | about 10 days back-fill, then unlimited going forward | Android 15+ restricted settings; developer verification for sideloaded APKs from 2027 |
| Computer + ADB `dumpsys usagestats file` | Developer options, USB debugging, platform-tools | raw events with instanceId/taskRoot/channelId, launch counts, all interval totals | daily 10 days (30 for supervised users on flag-on QPR2), weekly 4 wk, monthly 6 mo, yearly 2 yr | locked user returns nothing; vendor dumpsys limits untested |
| On-device Wireless debugging + Shizuku + aShell You | Wi-Fi network, Developer options, Shizuku (fork on some Android 17 phones), terminal app | same as ADB | same as ADB | Android 17: Wi-Fi required, Shizuku start bugs, local-network prompt; redo after reboot |
| Bug report (computer or on-device "Take bug report") | Developer options | 24 h events, in-memory totals, battery history, logs (hours) | 24 h (battery: since last charge) | very broad personal data |
| Root / forensic copy | unlocked bootloader (wipes phone) | protobuf usagestats files, Digital Wellbeing DBs | same as system store; DW DB undocumented | not for visitors |
| Google account (My Activity, Takeout, Data Act request) | Google account | app-open timestamps if still logged; Pixel EUDA = battery data | auto-delete window (3/18/36 months); EUDA about 55 days | no Android scope in Data Portability API |

**Route 1: computer + USB ADB, full dump (UNTESTED)**
1. On the computer install Android SDK Platform-Tools (Google's download page) and open a terminal in its folder. On Windows prefer `cmd.exe` or PowerShell 7: Windows PowerShell 5.1 `>` writes UTF-16 (the parser copes, other tools may not).
2. On the phone: Settings, About phone, tap "Build number" 7 times; then Settings, System (Samsung: Settings), Developer options, turn on "USB debugging". Unlock the phone and keep it unlocked (the `file` dump skips locked users).
3. Connect by USB, run `adb devices`, accept the "Allow USB debugging?" fingerprint prompt on the phone; the device should show as `device`.
4. Run, saving into an empty folder:
   ```bash
   adb shell dumpsys usagestats flush                                   # write today's in-memory stats to disk
   adb shell dumpsys usagestats database-info 0      > us_database_info.txt  # file list = history window; midnight-aligned names = QPR2 flag on
   adb exec-out dumpsys -t 120 usagestats file 0 daily   > us_daily.txt    # ~10 days of raw events + per-day app totals (MBs)
   adb exec-out dumpsys -t 120 usagestats file 0 weekly  > us_weekly.txt
   adb exec-out dumpsys -t 120 usagestats file 0 monthly > us_monthly.txt  # ~6 monthly per-app totals
   adb exec-out dumpsys -t 120 usagestats file 0 yearly  > us_yearly.txt   # ~2 yearly per-app totals
   adb exec-out dumpsys usagestats -c                    > us_24h_compact.txt
   adb exec-out dumpsys batterystats -c                  > batterystats_checkin.csv   # NOT --checkin (deletes a snapshot)
   ```
   Do not run `--checkin`, `cmd usagestats delete-package-data` or `clear-last-used-timestamps`. If the phone has a work profile or app-clone space, repeat with its user id (see `adb shell pm list users`).
5. Check the file is complete: the last lines of `us_daily.txt` must not contain "DUMP TIMEOUT"; if they do, raise `-t`.
6. Convert: `python3 -I usagestats_to_csv.py us_daily.txt out --tz Europe/Vienna`, then open `out/daily_device.csv` and `out/daily_apps.csv`. Per-app totals from `us_monthly.txt`/`us_yearly.txt` land in `out*/package_totals.csv` (`totalTimeUsed` in ms; bucket boundaries in `beginTime`/`endTime`, usually not calendar-aligned).
7. Afterwards: Developer options, "Revoke USB debugging authorizations", then turn USB debugging (or Developer options) off.

**Route 2: on the phone only, Wireless debugging + Shizuku + aShell You (UNTESTED)**
1. Connect the phone to a Wi-Fi network (on Android 17 ADB over Wi-Fi stops without one; a hotspot from another phone works as a network, the phone's own hotspot does not).
2. Enable Developer options (Build number x7; on Android 17 QPR2 not possible during a call with an unknown number), turn on "USB debugging", then open "Wireless debugging" and switch it on ("Always allow on this network").
3. Install Shizuku. First try the official app (Google Play or GitHub v13.6.0); if it loops on "USB debugging is not enabled" on Android 17, users report success with the thedjchi fork (v13.7.0) or Shizuku-Next. Grant its notification permission and, if asked, Nearby devices / local network.
4. In Shizuku tap "Pairing", then in Wireless debugging tap "Pair device with pairing code" and type the 6-digit code into Shizuku's notification reply. Back in Shizuku tap "Start". Vendor tweaks: Xiaomi turn on "USB debugging (Security settings)" and set notification style to Android; OPPO/OnePlus disable "Permission monitoring"; Huawei allow ADB in "Charge only" mode.
5. Install aShell You from F-Droid (`in.hridayan.ashell`) or GitHub, choose Shizuku mode, allow it in the Shizuku prompt.
6. In aShell You run:
   ```sh
   dumpsys usagestats flush
   dumpsys usagestats database-info 0
   dumpsys -t 120 usagestats file 0 daily   > /sdcard/Download/us_daily.txt
   dumpsys -t 120 usagestats file 0 monthly > /sdcard/Download/us_monthly.txt
   dumpsys -t 120 usagestats file 0 yearly  > /sdcard/Download/us_yearly.txt
   ls -l /sdcard/Download/us_*.txt
   ```
   Redirecting to a file avoids pushing about 13 MB through the terminal view (size from ScreenTrace's report). The shell user can normally write to `/sdcard` (as with `adb shell screencap /sdcard/...`).
7. Get a table: copy the files to a computer and use the parser, or run it on the phone in Termux (`pkg install python`, `termux-setup-storage`, then `python usagestats_to_csv.py ~/storage/downloads/us_daily.txt ~/storage/downloads/us_out --tz Europe/Vienna`). An exhibition web page could also parse the text file in the browser without uploading it.
8. Clean up: stop Shizuku (it also stops at reboot), revoke apps in Shizuku, turn off Wireless debugging and Developer options; uninstall Shizuku/aShell if no longer needed.
   Without Shizuku, LADB can run the same commands (uninstall Shizuku first; pair in split-screen). Without any terminal, "Take bug report" in Developer options gives only 24 hours of usage events.

**Route 3: Usage Access exporter (UNTESTED)**
1. Install UsageDirectPlus: F-Droid client or the APK from f-droid.org (Android 17 QPR2 shows an inline "Only this time / Always allow" install prompt for the browser or F-Droid).
2. Open it and grant Usage access (Settings, Apps, Special app access, Usage access). If the switch is greyed out (Android 15+ sideloaded app): App info, three-dot menu, "Allow restricted settings", confirm, then grant again.
3. The app back-fills about 10 days from the system store. In its export settings choose a folder and tap "Export now" (optionally GZIP); the file is `usageDirectPlus-<date>_<time>.sqlite3(.gz)`.
4. Open with DB Browser for SQLite or `sqlite3` and run, for example:
   ```sql
   -- minutes and sessions per local day and app
   SELECT date(i.beginTime/1000,'unixepoch','localtime') AS day, a.applicationId,
          ROUND(SUM(i.endTime - i.beginTime)/60000.0, 1) AS minutes, COUNT(*) AS sessions
   FROM usageIntervals i JOIN apps a ON a.id = i.appId
   GROUP BY day, a.applicationId ORDER BY day, minutes DESC;
   -- unlocks and screen-ons per day
   SELECT date(timestamp/1000,'unixepoch','localtime') AS day,
          SUM(eventType = 18) AS unlocks, SUM(eventType = 15) AS screen_on
   FROM screenEvents GROUP BY day ORDER BY day;
   ```
   Alternative with a store install and a plain CSV: App Usage History & Timeline (Play), export CSV/JSON from its settings and inspect the columns.

**Parser `usagestats_to_csv.py` (stdlib Python 3.9+; tested on synthetic data only; copy kept at `/private/tmp/claude-501/s/328473737053/scratchpad/android/tool/usagestats_to_csv.py`, synthetic generator `make_synthetic_dump.py` next to it). Outputs `events.csv`, `package_totals.csv`, `event_aggregations.csv`, `daily_apps.csv` (date, package, fg_minutes, opens, notifications, launcher_or_systemui), `daily_device.csv` (date, screen_on_minutes, screen_on_count, unlocks, notifications, app_fg_minutes_excl_launcher). Known limits: pretty default dumps are rejected; system events are not de-duplicated across users (it keeps one user, default 0); the default time zone is a fixed offset, so pass `--tz`.**

```python
#!/usr/bin/env python3
"""Turn Android `dumpsys usagestats` text into CSV tables (stdlib only, Python 3.9+).

Accepted input (format of AOSP UserUsageStatsService.printIntervalStats, Android 10-17):
  adb shell dumpsys -t 120 usagestats file 0 daily   > daily.txt   (raw epoch-ms times, events included)
  adb shell dumpsys -t 120 usagestats file 0         > all.txt     (all intervals; has interval= lines)
  adb shell dumpsys usagestats --checkin                          (same layout, daily only; HAS SIDE EFFECTS)
  adb shell dumpsys usagestats -c                                 ("Last 24 hour events" in epoch ms)
Pretty default output (dates in quotes) is NOT supported: use `file` or `-c`.

Usage: python3 -I usagestats_to_csv.py INPUT.txt OUTDIR [--tz Europe/Vienna] [--user 0]

Writes: events.csv, package_totals.csv, event_aggregations.csv, daily_apps.csv, daily_device.csv
Daily tables are computed from raw events (local calendar days in --tz):
  fg_minutes   = union of ACTIVITY_RESUMED..PAUSED/STOPPED intervals per package,
                 force-closed at SCREEN_NON_INTERACTIVE / END_OF_DAY; sessions still open at
                 DEVICE_SHUTDOWN are dropped (Android docs: closing time unknown)
  opens        = ACTIVITY_RESUMED where the package differs from the last paused package
                 (same rule AOSP uses for appLaunchCount)
  notifications= NOTIFICATION_INTERRUPTION events (interruptive notifications only)
  screen_on_minutes / screen_on_count = SCREEN_INTERACTIVE..SCREEN_NON_INTERACTIVE
  unlocks      = KEYGUARD_HIDDEN events (approximate)
"""
import argparse, csv, os, re, sys
from collections import defaultdict
from datetime import datetime, timedelta
try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    sys.exit("Python 3.9+ needed (zoneinfo)")

KV = re.compile(r'(?:(?<=\s)|^)([A-Za-z]+)=(\S*)')
AGG = re.compile(r'^(screen-interactive|screen-non-interactive|keyguard-shown|keyguard-hidden): (\d+)x for (\d+)')
EVENT_KEYS = ["time", "type", "package", "class", "instanceId", "taskRootPackage",
              "taskRootClass", "channelId", "shortcutId", "standbyBucket", "reason", "config"]
PKG_KEYS = ["package", "totalTimeUsed", "lastTimeUsed", "totalTimeVisible", "lastTimeVisible",
            "lastTimeComponentUsed", "totalTimeFS", "lastTimeFS", "appLaunchCount"]
LAUNCHERS = {"com.google.android.apps.nexuslauncher", "com.android.launcher3",
             "com.sec.android.app.launcher", "com.miui.home", "com.mi.android.globallauncher",
             "net.oneplus.launcher", "com.oppo.launcher", "com.huawei.android.launcher",
             "com.motorola.launcher3", "com.nothing.launcher", "com.android.systemui"}


def parse(path, want_user):
    events, pkgs, aggs = [], [], []
    user, interval, fname, section = None, None, None, None
    begin = end = None
    n_users = set()
    data = open(path, "rb").read()
    # Windows PowerShell 5.1 `>` writes UTF-16 with BOM; adb itself writes UTF-8
    enc = "utf-16" if data[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
    for raw in data.decode(enc, errors="replace").splitlines():
        line = raw.strip()
        if not line:
            continue
        m = re.match(r'^user=(\d+)', line)
        if m:
            user = int(m.group(1)); n_users.add(user); continue
        if line.startswith("interval="):
            interval = line.split("=", 1)[1].strip(); continue
        if line.startswith("file="):
            fname = line.split("=", 1)[1].strip(); continue
        if line.startswith("beginTime=") or line.startswith("Last 24 hour events"):
            kv = dict(KV.findall(line.replace("(", " ").replace(")", " ")))
            begin, end = kv.get("beginTime"), kv.get("endTime")
            section = "events" if line.startswith("Last 24") else None
            continue
        if line in ("packages", "ChooserCounts", "configurations", "event aggregations", "events"):
            section = line; continue
        if line.startswith("In-memory "):
            section = None; continue   # in-memory blocks in -c output carry no events
        if want_user is not None and user is not None and user != want_user:
            continue
        ctx = {"user": user if user is not None else want_user, "interval": interval or "",
               "file": fname or "", "beginTime": begin or "", "endTime": end or ""}
        if section == "events" and line.startswith("time="):
            kv = dict(KV.findall(line))
            if not kv.get("time", "").isdigit():
                sys.exit("Event times are not epoch ms: use `dumpsys usagestats file ...` or `-c`.")
            row = dict(ctx); row.update({k: kv.get(k, "") for k in EVENT_KEYS})
            events.append(row)
        elif section == "packages" and line.startswith("package="):
            kv = dict(KV.findall(line))
            row = dict(ctx); row.update({k: kv.get(k, "") for k in PKG_KEYS})
            pkgs.append(row)
        elif section == "event aggregations":
            m = AGG.match(line)
            if m:
                row = dict(ctx); row.update({"name": m.group(1), "count": m.group(2), "duration_ms": m.group(3)})
                aggs.append(row)
    # de-duplicate events (the same daily file can appear twice if two dumps were concatenated)
    seen, uniq = set(), []
    for e in events:
        k = (e["user"], e["time"], e["type"], e["package"], e["class"], e["instanceId"])
        if k not in seen:
            seen.add(k); uniq.append(e)
    uniq.sort(key=lambda e: int(e["time"]))
    return uniq, pkgs, aggs, n_users


def split_by_day(start, end, tz, add):
    """Distribute [start,end) ms over local calendar days via add(date_str, ms)."""
    while start < end:
        d = datetime.fromtimestamp(start / 1000, tz)
        nxt = int((datetime(d.year, d.month, d.day) + timedelta(days=1)).replace(tzinfo=tz).timestamp() * 1000)
        stop = min(end, nxt)
        add(d.strftime("%Y-%m-%d"), stop - start)
        start = stop


def union_ms(intervals):
    out = []
    for s, e in sorted(intervals):
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out


def compute(events, tz):
    open_act = {}                       # (pkg, instanceId or class) -> start ms
    app_iv = defaultdict(list)          # pkg -> [(s,e)]
    screen_iv, screen_start = [], None
    opens = defaultdict(int); notifs = defaultdict(int); unlocks = defaultdict(int)
    screen_cnt = defaultdict(int); dropped = 0; last_bg = None
    rolled = set()                      # packages closed by END_OF_DAY (next RESUMED continues, not an open)
    last_t = int(events[-1]["time"]) if events else 0
    day = lambda t: datetime.fromtimestamp(t / 1000, tz).strftime("%Y-%m-%d")

    def close_all(t, keep=True):
        nonlocal dropped
        for (pkg, _), s in list(open_act.items()):
            if keep and t > s:
                app_iv[pkg].append((s, t))
            elif not keep:
                dropped += 1
        open_act.clear()

    for e in events:
        t, typ, pkg = int(e["time"]), e["type"], e["package"]
        key = (pkg, e["instanceId"] or e["class"])
        if typ == "ACTIVITY_RESUMED":
            if pkg in rolled:
                rolled.discard(pkg)
            elif pkg != last_bg:
                opens[(day(t), pkg)] += 1
            open_act.setdefault(key, t)
        elif typ in ("ACTIVITY_PAUSED", "ACTIVITY_STOPPED"):
            if typ == "ACTIVITY_PAUSED":
                last_bg = pkg
            s = open_act.pop(key, None)
            if s is not None and t > s:
                app_iv[pkg].append((s, t))
        elif typ == "END_OF_DAY":
            rolled.add(pkg)
            for k in [k for k in open_act if k[0] == pkg]:
                s = open_act.pop(k)
                if t > s:
                    app_iv[pkg].append((s, t))
        elif typ == "SCREEN_INTERACTIVE":
            screen_start = t; screen_cnt[day(t)] += 1
        elif typ == "SCREEN_NON_INTERACTIVE":
            if screen_start is not None and t > screen_start:
                screen_iv.append((screen_start, t))
            screen_start = None
            close_all(t, keep=True)
        elif typ == "DEVICE_SHUTDOWN":
            screen_start = None
            close_all(t, keep=False)
        elif typ == "KEYGUARD_HIDDEN":
            unlocks[day(t)] += 1
        elif typ == "NOTIFICATION_INTERRUPTION":
            notifs[(day(t), pkg)] += 1
    # still open at end of data: close at last event time (conservative)
    close_all(last_t, keep=True)
    if screen_start is not None and last_t > screen_start:
        screen_iv.append((screen_start, last_t))

    fg = defaultdict(int)
    for pkg, ivs in app_iv.items():
        for s, e in union_ms(ivs):
            split_by_day(s, e, tz, lambda d, ms, p=pkg: fg.__setitem__((d, p), fg[(d, p)] + ms))
    scr = defaultdict(int)
    for s, e in union_ms(screen_iv):
        split_by_day(s, e, tz, lambda d, ms: scr.__setitem__(d, scr[d] + ms))
    return fg, opens, notifs, scr, screen_cnt, unlocks, dropped


def write(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=header, extrasaction="ignore")
        w.writeheader(); w.writerows(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input"); ap.add_argument("outdir")
    ap.add_argument("--tz", default=None, help="IANA zone of the phone, e.g. Europe/Vienna (default: this computer's)")
    ap.add_argument("--user", type=int, default=0, help="Android user id to keep (default 0; work/clone profiles are other ids)")
    a = ap.parse_args()
    tz = ZoneInfo(a.tz) if a.tz else datetime.now().astimezone().tzinfo
    events, pkgs, aggs, users = parse(a.input, a.user)
    os.makedirs(a.outdir, exist_ok=True)
    ctx = ["user", "interval", "file", "beginTime", "endTime"]
    for e in events:
        e["local_time"] = datetime.fromtimestamp(int(e["time"]) / 1000, tz).isoformat(timespec="seconds")
    write(os.path.join(a.outdir, "events.csv"), ctx + ["local_time"] + EVENT_KEYS, events)
    write(os.path.join(a.outdir, "package_totals.csv"), ctx + PKG_KEYS, pkgs)
    write(os.path.join(a.outdir, "event_aggregations.csv"), ctx + ["name", "count", "duration_ms"], aggs)
    fg, opens, notifs, scr, scnt, unl, dropped = compute(events, tz)
    keys = sorted(set(fg) | set(opens) | set(notifs))
    write(os.path.join(a.outdir, "daily_apps.csv"),
          ["date", "package", "fg_minutes", "opens", "notifications", "launcher_or_systemui"],
          [{"date": d, "package": p, "fg_minutes": round(fg.get((d, p), 0) / 60000, 2),
            "opens": opens.get((d, p), 0), "notifications": notifs.get((d, p), 0),
            "launcher_or_systemui": "yes" if p in LAUNCHERS else "no"} for d, p in keys])
    days = sorted(set(scr) | set(scnt) | set(unl) | {d for d, _ in keys})
    write(os.path.join(a.outdir, "daily_device.csv"),
          ["date", "screen_on_minutes", "screen_on_count", "unlocks", "notifications", "app_fg_minutes_excl_launcher"],
          [{"date": d, "screen_on_minutes": round(scr.get(d, 0) / 60000, 2), "screen_on_count": scnt.get(d, 0),
            "unlocks": unl.get(d, 0), "notifications": sum(v for (dd, _), v in notifs.items() if dd == d),
            "app_fg_minutes_excl_launcher": round(sum(v for (dd, p), v in fg.items() if dd == d and p not in LAUNCHERS) / 60000, 2)}
           for d in days])
    print(f"events={len(events)} package_rows={len(pkgs)} aggregation_rows={len(aggs)} "
          f"users_seen={sorted(users) or ['(none listed)']} kept_user={a.user} dropped_open_at_shutdown={dropped}")
    if events:
        print(f"event range: {events[0]['local_time']} .. {events[-1]['local_time']}")


if __name__ == "__main__":
    main()
```

### Gaps
- None of the three routes was run on a real phone; real dumps (especially Samsung One UI 8, Xiaomi HyperOS, vivo with users 666/999) may contain extra lines or vendor event types that the parser ignores, and system events mirrored across users must be de-duplicated if several users are summed.
- Screen-time totals computed from events will not exactly match Digital Wellbeing, whose exclusions are undocumented.
- The parser's daily numbers are only as complete as the 10-day daily window; older months come only as stored per-app totals without per-day detail.
