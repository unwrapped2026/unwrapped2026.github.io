# iPhone sysdiagnose as a source of screen time and app-usage data (state: 9 Dec 2026)

Labels: **(V)** verified, meaning the source was opened or the code/data was read in this session; **(S)** single report, or a search-result summary that was not opened; **(I)** inference.
Context: current releases are iOS 27.2 (released 26 Oct 2026; iOS 27.3 expected mid-December) and macOS 27.2.1 on this Mac. The iOS 27.2 date is (S) from [MacRumors](https://macrumors.com/2026/10/26/apple-releases-ios-27-2) and [9to5Mac](https://9to5mac.com/2026/10/26/apple-releases-ios-27-2-heres-whats-new/) search results. No real personal data was handled. All hands-on work used public code and iLEAPP's published, sanitized test fixtures in `/private/tmp/claude-501/s/328473737053/scratchpad/sysdiagnose/`.

What this builds on: the earlier notes (`Screen time data access iOS Android/ios_no_developer_paths.md`) and the fact-check (`verification/1_iphone_no_developer.md`, row 81) established that iLEAPP reads `PLAppTimeService_Aggregate_AppRunTime` from iOS 26.5.2 and 26.6 sysdiagnoses, and Battery UI per-app foreground time including iOS 27.0. The number of days was open. This file re-verifies that from source code and test data and answers the days question for Battery UI (10 daily buckets plus 24 hourly ones). For PowerLog it narrows the question but does not close it.

---

## 1. What a sysdiagnose is, and how an ordinary user triggers it on iOS 26/27

### Takeaway
A sysdiagnose is Apple's built-in diagnostic snapshot: logs, databases and command output packed into one `.tar.gz`. Any user can trigger it with no developer account: press both volume buttons and the side button together briefly, feel a short vibration, then wait about 10 minutes. Apple's support guide (published 21 Oct 2026) still describes this method. No source reports a change for iOS 27. The one inconsistency is the hold time, which Apple gives as 250 ms in a 2023 PDF and as 1 to 1.5 s in the 2026 guide.

### Cited Findings
- (V) Apple describes a sysdiagnose only as something that "extracts information from iPhone and iPad and captures it in a log file", for AppleCare or IT teams to read. It does not describe the contents. — [Apple Platform Support, "Use diagnostics to research device issues", published 21 Oct 2026](https://support.apple.com/guide/platform-support/supd3f43814e/web)
- (V) **Trigger, Apple 2026:** "Press and hold both volume buttons and the side or top button on iPhone or iPad for 1 to 1.5 seconds, then release them." "A short vibration indicates that sysdiagnose started." A message "Diagnostics are in flight…" with Send Feedback / Ignore options may appear. — [Apple Platform Support (21 Oct 2026)](https://support.apple.com/guide/platform-support/supd3f43814e/web)
- (V) **Trigger, Apple 2023 PDF:** press and release both volume buttons and the Side (or Top) button "for 250 milliseconds". Holding too long (>1 s) "will lock the device instead". A screenshot is taken too, the sysdiagnose starts on release, iPhones vibrate (iPads do not), and you "Wait 10 minutes". — [Apple, sysdiagnose Logging Instructions (iOS), PDF dated 25 Jul 2023](https://podcasters.apple.com/assets/iOS-sysdiagnose-logging-instructions.pdf)
- (V) The open-source USB tool pymobiledevice3 prompts "Press Power+VolUp+VolDown for 0.215 seconds" and treats an in-progress sysdiagnose as stale after 600 s (`SYSDIAGNOSE_IN_PROGRESS_MAX_TTL_SECS = 600`). That is consistent with the roughly 10-minute generation time. — [pymobiledevice3 `cli/crash.py`](https://github.com/doronz88/pymobiledevice3/blob/master/pymobiledevice3/cli/crash.py), [`services/crash_reports.py`](https://github.com/doronz88/pymobiledevice3/blob/master/pymobiledevice3/services/crash_reports.py) (release v11.72.1, 8 Dec 2026)
- (V) Elcomsoft (27 Jun 2025) gives the same 250 ms / >1 s lock / 10-minute wait. — [Elcomsoft blog](https://blog.elcomsoft.com/2025/06/extracting-and-analyzing-apple-unified-logs/)
- (V) A 2024 DFIR talk gives "1 to 1.5 seconds" and "Can take up to 10 min". — [CoRIIN 2024, D. Douhine (Randorisec), slides p. 24](https://www.cecyf.fr/wp-content/uploads/2025/04/CoRIIN2024-RANDORISEC.pdf)
- (V) **AssistiveTouch alternative (Apple):** add "System" and then "Analytics" to the AssistiveTouch top-level menu, then tap the Analytics icon. The screen shows "AssistiveTouch Gathering analytics". — [Apple Platform Support](https://support.apple.com/guide/platform-support/supd3f43814e/web)
- (V) AssistiveTouch steps from a third-party blog: Settings → Accessibility → Touch → AssistiveTouch → Custom Actions → Single-Tap → "Analytics". A message "gathering analytics" appears, collection takes about ten minutes, and a second message confirms it is done. — [vowe.net, 3 Dec 2024](https://vowe.net/2024/12/03/collect-sysdiagnose-logs-using-assistivetouch/)
- (V) **Feedback Assistant alternative:** "the Feedback Assistant app automatically attaches a sysdiagnose for each issue". On public iOS releases the app is enabled by installing a beta profile or opened via the `applefeedback://` URL scheme. It requires iOS 12.4 or later. — [Apple, Bug Reporting](https://developer.apple.com/bug-reporting/)
- (V) The same button family drives **Emergency SOS**: "Simultaneously press and hold the side button and either volume button until the sliders appear and the countdown on Emergency SOS ends". With "Call with Hold and Release" on, this calls emergency services. — [Apple Support 102262](https://support.apple.com/102262) (search-result excerpt of the Apple page)
- (S) Kaspersky's iShutdown method (Jan 2024) also starts from a user-generated sysdiagnose. It reads `Shutdown.log`, usually under `system_logs.logarchive/Extra`, and recommends processing sysdiagnose archives with MVT and its own scripts. — [Securelist via search summary](https://securelist.com/shutdown-log-lightweight-ios-malware-detection-method/111734/)

### Inferences
- (I) The trigger is unchanged from iOS 13 to 26: Apple's 2026 guide, the 2023 PDF and the 2024/2025 DFIR sources agree. An iOS 27.0 sysdiagnose exists in iLEAPP's test data (build 24A437, see section 3), so the trigger also works on iOS 27. No iOS 27-specific instructions were found.
- (I) Both hold times work in practice, since the trigger fires on release. The practical rule: press all three buttons together and let go within about a second. Holding longer moves into the power-off/SOS sliders, and with "Call with Hold and Release" on, a fumbled long press can start an emergency-call countdown. That alone is a reason not to coach strangers through the button combination at an exhibition.
- (I) A screenshot is taken at the same moment. It lands in Photos and is a small privacy side effect worth mentioning to users.

### Gaps
- No Apple page states the iOS 27 hold time or whether iOS 27 changed the confirmation UI. Apple's 2026 guide shows only an iOS "26" path in its links.
- Whether the sysdiagnose collects the same data from a locked device (before or after first unlock) was not researched.

---

## 2. Where the archive ends up, how big it is, how long it stays, and how to get it off the iPhone

### Takeaway
The archive appears in Settings > Privacy & Security > Analytics & Improvements > Analytics Data (Apple's 2026 guide calls the entry "View Analytics Logs"; search for "sys"). It is named `sysdiagnose_YYYY.MM.DD_HH-MM-SS±ZZZZ_iPhone-OS_<model>_<build>.tar.gz`. Users get it off the phone by tapping it and sharing via AirDrop (or Files, Mail and other share-sheet targets), by syncing with Finder, or over USB with libimobiledevice or pymobiledevice3. Reported sizes are "a few hundred megabytes". It is not removed automatically, and users cannot delete it in Settings. No source says "Share iPhone Analytics" must be on.

### Cited Findings
- (V) **Location (Apple 2026):** "iOS and iPadOS capture sysdiagnose log files and store them in Analytics & Improvements in Settings": Settings > Privacy & Security > Analytics & Improvements > View Analytics Logs; search "sys". — [Apple Platform Support](https://support.apple.com/guide/platform-support/supd3f43814e/web)
- (V) **Location (Apple 2023):** "Settings.app > Privacy > Analytics & Improvements > Analytics Data". Tap the file and share it via AirDrop to a Mac, where it lands in `~/Downloads`. The transfer "may take several minutes". Name pattern: "sysdiagnose_YYYY.MM.DD_HH-MM-SS-XX…". — [Apple PDF 2023](https://podcasters.apple.com/assets/iOS-sysdiagnose-logging-instructions.pdf)
- (V) **Real file names:** `sysdiagnose_2025.06.24_11-01-29+0200_iPhone-OS_iPhone_22F76.tar.gz` ([Elcomsoft](https://blog.elcomsoft.com/2025/06/extracting-and-analyzing-apple-unified-logs/)). Folders inside iLEAPP's iOS 26.6 and 27.0 test fixtures are named `sysdiagnose_<date>_<time>-0400_iPhone-OS_iPhone_23G71` and `…_24A437`; the dates in the fixtures are shifted. — [iLEAPP test results](https://github.com/abrignoni/iLEAPP/tree/main/admin/test/results/batteryUISysdiagnose)
- (V) **On-device folder:** the crash-report service exposes the archive under `DiagnosticLogs/sysdiagnose` (`SYSDIAGNOSE_DIR = "DiagnosticLogs/sysdiagnose"`). — [pymobiledevice3 `crash_reports.py`](https://github.com/doronz88/pymobiledevice3/blob/master/pymobiledevice3/services/crash_reports.py). The earlier notes give the full path as `…/Logs/CrashReporter/DiagnosticLogs/sysdiagnose` (Elcomsoft).
- (V) **Finder sync:** "click the device below Locations in the Finder sidebar, and click Sync". The file then lands under `Logs > CrashReporter > MobileDevice > [device name] > DiagnosticLogs > sysdiagnose`. — [Apple Platform Support](https://support.apple.com/guide/platform-support/supd3f43814e/web). The 2023 PDF gives `~/Library/Logs/CrashReporter/MobileDevice/[Device]/DiagnosticLogs/sysdiagnose`, plus the Windows iTunes paths. — [Apple PDF](https://podcasters.apple.com/assets/iOS-sysdiagnose-logging-instructions.pdf)
- (V) **USB with pymobiledevice3:** `pymobiledevice3 crash sysdiagnose <out>` "Wait[s] for a sysdiagnose you trigger on the device, then download[s] it". It does not start the sysdiagnose itself. `--erase` deletes the archive from the device after pulling, and `--timeout` limits the wait. The README says the device must be connected by USB, unlocked and trusted. — [pymobiledevice3 `cli/crash.py`](https://github.com/doronz88/pymobiledevice3/blob/master/pymobiledevice3/cli/crash.py), [README](https://github.com/doronz88/pymobiledevice3)
- (V) **USB with libimobiledevice:** `idevicecrashreport` retrieves it; so do Finder/AirDrop and commercial tools (Cellebrite, Magnet). — [CoRIIN 2024 slides p. 24](https://www.cecyf.fr/wp-content/uploads/2025/04/CoRIIN2024-RANDORISEC.pdf)
- (V) **Elcomsoft's route:** iOS Forensic Toolkit `eift_cmd normal dumpcrash` on an unlocked, paired device. — [Elcomsoft 2025](https://blog.elcomsoft.com/2025/06/extracting-and-analyzing-apple-unified-logs/)
- (V) **Mac `log collect` instead of a sysdiagnose:** Elcomsoft found that logs from the `log collect` CLI gave detailed coverage "spanning up to the last 10 days on an iOS device", while the sysdiagnose held "little to no useful information from previous days". — [Elcomsoft 2025](https://blog.elcomsoft.com/2025/06/extracting-and-analyzing-apple-unified-logs/)
- (S) **Size:** "often a few hundred megabytes", so AirDrop to a Mac is recommended. — [vowe.net 2024](https://vowe.net/2024/12/03/collect-sysdiagnose-logs-using-assistivetouch/)
- (S) **Size, low-quality source:** a Dec 2025 community reference for iOS "18.1 / 26.1" gives "Total archive size: 100-500 MB (compressed)": `system_logs.logarchive/` 50–150 MB, `logs/powerlogs/` 10–40 MB. It has 2 commits by a pseudonymous author and mislabels build 23B85 as iOS 18.1 (23B85 is an iOS 26.1 build). — [PushPullCommitPush/ios-sysdiagnose-reference](https://github.com/PushPullCommitPush/ios-sysdiagnose-reference)
- (V) **Retention:** "snapshots, once created, are not automatically removed", and a new snapshot "mainly contains records for the 24 hours preceding the snapshot". — [Elcomsoft, 9 Oct 2025](https://blog.elcomsoft.com/2025/10/evidence-preservation-why-iphone-data-can-expire/)
- (S) Apple Community users report that iPhone offers no way to delete these files, and that Analytics Data held entries from 2023 to 2025 that were never cleared. — [Apple Community 255947905 (search summary)](https://discussions.apple.com/thread/255947905)
- (V) **"Share iPhone Analytics":** none of the Apple pages read (Platform Support 2026, PDF 2023, Bug Reporting) says the toggle must be on, or that it affects local storage of a manually triggered sysdiagnose. — [Apple Platform Support](https://support.apple.com/guide/platform-support/supd3f43814e/web), [Apple PDF](https://podcasters.apple.com/assets/iOS-sysdiagnose-logging-instructions.pdf)

### Inferences
- (I) The ordinary-user route is: trigger, wait about 10 min, open Settings > Privacy & Security > Analytics & Improvements > Analytics Data (or "View Analytics Logs"), search "sys", tap the file, then use the share icon to AirDrop it to a Mac (or Save to Files). A Mac is not strictly needed to *get* the file, but in practice one is needed to *parse* it.
- (I) "Share iPhone Analytics" is very probably not required. The sysdiagnose is a local, user-triggered capture, and the toggle governs automatic sending to Apple. This is unverified: test it once on the user's own phone with the toggle off.
- (I) Because archives persist and cannot be deleted in Settings, anyone who triggers a sysdiagnose on a visitor's phone leaves a large, sensitive file on that phone indefinitely, unless it is pulled off with `--erase` or similar over USB.
- (I) No source supports the task's "up to GB" size figure. "A few hundred MB" is the best-supported order of magnitude.

### Gaps
- No Apple statement on the retention or maximum number of sysdiagnose archives kept on the device.
- No measured size for iOS 26/27 archives from a reliable source.
- No direct test of the "Share iPhone Analytics" toggle.
- Xcode's Devices window and Apple Configurator were not confirmed as routes to pull a sysdiagnose. Apple's 2026 guide mentions neither.

---

## 3. Which files inside contain per-app foreground time (and pickups, unlocks, notifications), with exact names, formats, granularity and days covered

### Takeaway
Two files carry per-app usage. Both are energy telemetry, not Screen Time.
1. **PowerLog:** `logs/powerlogs/powerlog_<date>_<time>_<id>.PLSQL` (SQLite), table `PLAppTimeService_Aggregate_AppRunTime`. It holds per-bundle-ID `ScreenOnTime`, `BackgroundTime` and related seconds in hourly windows, plus daily windows on iOS 17+. History in a sysdiagnose is short: older sources say 3 to 7 days, and nothing is measured for iOS 26/27.
2. **Battery UI property list:** `logs/BatteryUIPlist/BatteryUISysdiagnose.plist`, with an optional `BatteryUIUpgrade_<old>_<new>.plist` after an iOS update. It holds per-app foreground and background runtime in **10 daily buckets** and **24 hourly buckets**, plus a graph section with total screen-on and screen-off time per day (10 days) and per hour (24 h). Coverage is verified on iOS 26.6 and 27.0 test files; an upgrade file can extend it by several days.

Neither file is the Screen Time number. Neither has pickups. Unified logs add app-focus, unlock and pick-up gesture entries, but for only about the last 24 hours. The Screen Time stores (DeviceActivity, RMAdminStore), knowledgeC and Biome are not in a sysdiagnose, according to every parser examined. Only the Screen Time *restriction settings* (`logs/ManagedSettings`) are.

### Cited Findings

**3a. PowerLog (`logs/powerlogs/`)**
- (V) Sysdiagnose archives store PowerLog at `logs/powerlogs/powerlog_*.PLSQL`. iLEAPP added a `*/powerlogs/*.PLSQL*` glob for this on 3 Aug 2026, after testing an iPhone 16 iOS 26.5.2 sysdiagnose. — [iLEAPP PR #1872](https://github.com/abrignoni/iLEAPP/pull/1872)
- (V) iLEAPP's matcher for packed archives reads only `/logs/powerlogs/[^/]+\.(?:PLSQL|EPSQL|BGSQL)$`. These are the PowerLog DB plus the PerfPowerTelemetry (`EPSQL`) and background-task (`BGSQL`) databases. Rotated `.PLSQL.gz` archives are matched only in full-file-system paths. — [iLEAPP `powerlog.py`, line 1445](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/powerlog.py) (code read at commit 6d45e91, 8 Dec 2026)
- (V) The sysdiagnose powerlog file is "extracted from the CurrentPowerlog.PLSQL" (`./*/logs/powerlogs/powerlog_*`). The live DB has more than 426 tables. — [CoRIIN 2024 slides pp. 16, 26](https://www.cecyf.fr/wp-content/uploads/2025/04/CoRIIN2024-RANDORISEC.pdf)
- (S) Example name `powerlog_2025-11-22_19-36_185426FB.PLSQL`, 300–400 tables, 10–40 MB. — [ios-sysdiagnose-reference](https://github.com/PushPullCommitPush/ios-sysdiagnose-reference) (low-quality source, see section 2)
- (V) **Columns of `PLAppTimeService_Aggregate_AppRunTime` that iLEAPP reads:** `timestamp`, `timeInterval`, `BundleID`, `ScreenOnTime`, `ScreenOnPluggedInTime`, `BackgroundTime`, `BackgroundPluggedInTime`, `BackgroundAudioPlayingTime`, `BackgroundAudioPlayingTimePluggedIn`, `BackgroundAudioNowPlayingTime`, `BackgroundAudioNowPlayingPluggedInTime`, `BackgroundLocationTime`, `BackgroundLocationPluggedInTime`, `BackgroundLocationAudioTime`, `BackgroundLocationAudioPluggedInTime`, `InCallScreenOnTime`, `InCallBackgroundTime`. "A column absent from an older schema is empty." — [iLEAPP `powerlog.py`, lines 1720–1727](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/powerlog.py)
- (V) **Semantics (iLEAPP notes, last update 21 Nov 2026):**
  - Each row is one Bundle ID in one aggregation window, with values in seconds.
  - The window is "Hour for 3600 seconds and Day for 86400". "Day rows appeared only on the iOS 17 and later images tested."
  - "Day rows repeat seconds already in Hour rows, so the two must not be totalled together."
  - "A value can be a proportional share, because the writer splits a span across the windows it overlaps."
  - "The time columns must not be added to each other." A PluggedIn column holds time the writer also files in its base column.
  - `PowerOutAccessories` is a literal written by Apple's code, not an app.
  - Timestamps are on PowerLog's monotonic clock and need the `system` value of `PLStorageOperator_EventForward_TimeOffset` added. The nearest offset row can be days or weeks away ("up to about 58 days in the images tested").
  - Apple's code was read on iOS 18.7 only.
  - Source: [iLEAPP `powerlog.py` notes](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/powerlog.py)
- (V) **Measured row counts of this table in sysdiagnoses:** iOS 17.3: 6,266 rows; iOS 26.6: 5,650; iOS 26.5.2 (iPhone 16): 18,883. These corpus images are "Not distributed", so the spans cannot be checked publicly. — [iLEAPP `powerlog.py` sample_data](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/powerlog.py), [public_corpus_images.md](https://github.com/abrignoni/iLEAPP/blob/main/admin/docs/testing/public_corpus_images.md)
- (V) Bundle IDs are stored as plain text (`BundleID TEXT`). APOLLO's query reads `BUNDLEID`, `SCREENONTIME`, `BACKGROUNDTIME`, `BACKGROUNDAUDIONOWPLAYINGTIME` and `BACKGROUNDLOCATIONTIME` per hour (versions listed: iOS 10–14). — [APOLLO module `powerlog_app_usage_by_hour` as vendored in EC-DIGIT SAF](https://github.com/EC-DIGIT-CSIRC/sysdiagnose/tree/main/src/sysdiagnose/utils/apollo_modules)
- (V) **Other PowerLog tables iLEAPP reads from a sysdiagnose, with sysdiagnose row counts (iOS 26.6 / iOS 26.5.2):**
  - `PLApplicationAgent_EventForward_Application` (app state transitions, integer codes not decoded): 1,065 / 8,499
  - `PLSpringBoardAgent_EventForward_SBLock` (lock state): 5 / 27
  - `PLSpringBoardAgent_EventPoint_SBAutoLock`: 18 / 63
  - `PLDisplayAgent_EventForward_Display` (brightness, lux): 163 / 1,434
  - `PLBatteryAgent_EventBackward_BatteryUI` (battery level): 1,746 / 7,827
  - `PLSleepWakeAgent_EventForward_PowerState`
  - camera, torch, audio routing, network usage, time zone
  - Apple Intelligence tables (`GenerativeFunctionMetrics_*`, `ANE_*`)
  - Source: [iLEAPP `powerlog.py`](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/powerlog.py)
- (V) **Notification counts:** APOLLO documents `PLSpringBoardAgent_Aggregate_SBNotifications_Aggregate` (`NotificationBundleID`, `Count`, `NotificationType`, `timeInterval`) for iOS 10–14. iLEAPP has no artifact for it: a grep of all iLEAPP modules found no reference. — [APOLLO `powerlog_springboard_aggregate_notifications`](https://github.com/EC-DIGIT-CSIRC/sysdiagnose/tree/main/src/sysdiagnose/utils/apollo_modules), iLEAPP repo grep
- (V) APOLLO also documents `PLSpringBoardAgent_EventForward_SBScreen`, which records which SpringBoard screen was shown (home 2, lock screen 9, app switcher 4, …; iOS 9–14). — [APOLLO `powerlog_device_screen`](https://github.com/EC-DIGIT-CSIRC/sysdiagnose/tree/main/src/sysdiagnose/utils/apollo_modules)
- **Days covered by PowerLog in a sysdiagnose: conflicting, old, unmeasured for iOS 26/27.**
  - (V) The EC-DIGIT SAF parser docstring says "Script to print from powerlogs (last 3 days of logs)". — [SAF `parsers/powerlogs.py`](https://github.com/EC-DIGIT-CSIRC/sysdiagnose/blob/main/src/sysdiagnose/parsers/powerlogs.py)
  - (S) Search summaries attribute "approximately three days" to a SANS-style note and "approximately seven days" in CurrentPowerLog to Magnet researchers, with older data in gzip backups. Neither was opened; the search engine could not locate the Magnet text. — search summary only
  - (S) A 2022 developer article says a sysdiagnose holds "the system's detailed power consumption over the past few days". — [juejin.cn, 10 Feb 2022](https://juejin.cn/post/7062971437086146568)
  - (S) A 2016 talk (old iOS) describes `CurrentPowerlog.PLSQL` plus `powerlog_YYYY-MM-DD_*.PLSQL.gz` archives covering about 1–2 weeks. — cited in the earlier notes ([2016 slides](https://papers.put.as/papers/ios/2016/summit_archive_1492180788.pdf))
  - (V) In full-file-system images (live DB plus rotated archives), iLEAPP describes PowerLog's span as "weeks", compared with 22 months for the battery `BDC_Daily` telemetry. — iLEAPP commit message "Power Telemetry artifacts from EPSQL and BGSQL databases" ([PR #1874](https://github.com/abrignoni/iLEAPP/pull/1874))

**3b. Battery UI property lists (`logs/BatteryUIPlist/`)**
- (V) **Files:**
  - A sysdiagnose carries `logs/BatteryUIPlist/BatteryUISysdiagnose.plist`.
  - After an OS update it also carries one or more `BatteryUIUpgrade_<old build>_<new build>.plist`.
  - Some builds also carry `BatteryUI.plist`. On iOS 26 it has a different layout with no per-app ranges.
  - The live copy sits in the `systemgroup.com.apple.powerlog` container under `Library/BatteryLife/Debug`.
  - Source: [iLEAPP `batteryUISysdiagnose.py` notes (20–31 Oct 2026)](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/batteryUISysdiagnose.py)
- (V) **Structure I read myself** in iLEAPP's sanitized iOS 27.0 (24A437) fixture:
  - Top-level keys: `Breakdown`, `Graph`, `PLBatteryUILastChargeKey`, `PLBatteryUIPausedChargingKey`, `PLBatteryUIQueryTime`, `PLBatteryUIXPCVersionKey`, `endOfDay`, `endOfHour`.
  - `Breakdown` holds `PLBatteryUIDataDurationKey` and four ranges: `PLBatteryUIQueryRangeDayKey` (1 bucket), `PLBatteryUIQueryRangeDayTapKey` (list of 24), `PLBatteryUIQueryRangeWeekKey` (1 bucket) and `PLBatteryUIQueryRangeWeekTapKey` (list of 10).
  - Each bucket has `PLBatteryUIBucketStartKey`/`EndKey` (Unix epoch), `PLBatteryUIForegroundTimeKey`, `PLBatteryUIBackgroundTimeKey` and `PLBatteryUIAppArrayKey`.
  - Each app entry has `PLBatteryUIAppBundleIDKey`, `PLBatteryUIAppNameKey`, `PLBatteryUIAppForegroundRuntimeKey`, `PLBatteryUIAppBackgroundRuntimeKey` and plug-in/energy keys (`CPU`, `DRAM`, `Foreground`, `Autolock`, …).
  - Source: [iLEAPP test case `case_ios27_sanitized`](https://github.com/abrignoni/iLEAPP/tree/main/admin/test/cases/data/batteryUISysdiagnose), parsed locally with Python `plistlib`
- (V) **Bucket layout, measured on the fixtures.** The fixtures shift all times by a constant number of whole weeks, so relative spans are real. Runtimes and energy values are scaled, so absolute values are not.
  - **iOS 26.6 (23G71):** `WeekTapKey` = 10 buckets × 86,400 s (10 days); `DayTapKey` = 24 × 3,600 s (24 h); `WeekKey` = 1 × 864,000 s; `DayKey` = 1 × 86,400 s.
  - **iOS 27.0 (24A437):** `WeekTapKey` = 10 × 86,400 s; `DayTapKey` and `WeekKey` buckets are *stored* 86,400 s wide although their values are hourly-sized. iLEAPP warns that "the stored bucket times of those entries do not bound the values".
  - The iOS 27.0 upgrade file (`BatteryUIUpgrade_23F84_24A437.plist`) ends 5 days before the main file. Together the two daily ranges span **15 days**.
  - Sources: [iLEAPP test results `batteryUISysdiagnoseBuckets.case_ios26_sanitized` / `case_ios27_sanitized`](https://github.com/abrignoni/iLEAPP/tree/main/admin/test/results/batteryUISysdiagnose), [fixture commit 579d41e3](https://github.com/abrignoni/iLEAPP/commit/579d41e3)
- (V) **Units and meaning (iLEAPP):**
  - Foreground and Background Runtime are in seconds. The evidence: values of exactly 3,600.0 in one-hour buckets, and bucket totals equal to the sum of app values in "236 of 236 bucket rows".
  - `PLBatteryUIDataDurationKey` read 1,036,800 (12 days, unit unstated) on iOS 26.5.2, 26.6 and 27.0, and 864,000 on iOS 14.3.
  - "The last bucket of the main file ended at the local midnight after the date in the sysdiagnose folder name" on both iOS 26 images.
  - App Identifier is "a reverse-DNS bundle identifier for most entries and a short name without a dot for others".
  - Source: [iLEAPP `batteryUISysdiagnose.py`](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/batteryUISysdiagnose.py)
- (V) **Not the same as PowerLog:** on the iOS 26.5.2 sysdiagnose, the main file's 39 hourly app-hours and PowerLog's values for the same hours "shared 5 app-hours, foreground runtime matched ScreenOnTime within 5 seconds or 5% on 2 of them, and 34 app-hours had no PowerLog value; one does not stand in for the other". — [iLEAPP `batteryUISysdiagnose.py`](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/batteryUISysdiagnose.py)
- (V) **Graph section (iLEAPP does not report it: "The Graph, endOfDay and endOfHour sections … are not reported").** I read it in both fixtures:
  - `Graph.PLBatteryUIGraphDays24hrs` is a list of 10 entries, each with `PLBatteryUIScreenOnTimeKey.PLBatteryUIGraphTotal` and `PLBatteryUIScreenOffTimeKey.PLBatteryUIGraphTotal` (integers).
  - `Graph.PLBatteryUIGraph24hrs` holds `PLBatteryUIScreenOnTimeKey.PLBatteryUIGraphHourly` (24 integers) plus a total, the same for screen-off, and `PLBatteryUIBatteryLevelsKey` (96 samples, presumably every 15 min).
  - `-1` marks hours with no data.
  - In both fixtures the 10 daily screen-on values decrease monotonically, and the last equals the 24-hour total.
  - Sources: [iLEAPP fixtures](https://github.com/abrignoni/iLEAPP/tree/main/admin/test/cases/data/batteryUISysdiagnose), local `plistlib` read; [iLEAPP notes](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/batteryUISysdiagnose.py)

**3c. Unified logs (`system_logs.logarchive`) and other files**
- (V) iLEAPP's unified-log artifacts relevant to usage:
  - `logarchive_app_focus`: contextstored `inFocus` values, SpringBoard "Bootstrapping … with intent foreground-interactive", scene lifecycle, icon taps
  - `logarchive_executed_apps`
  - `logarchive_lock_status`: "ScreenOn changed", "Screen shut off"
  - `logarchive_unlock_auth`: apsd "Was locked/unlocked for N seconds", authentication type
  - `logarchive_orientation`: "wake gesture notifications such as a pick-up"; several processes log one event, so "a count of rows is not a count of events"
  - `logarchive_notifications`: removal, tap-through, long-look, reply
  - Native tracev3 parsing needs the `unifiedlog_iterator` binary (mandiant macos-UnifiedLogs v0.7.0).
  - Source: [iLEAPP `logarchive.py` (last update 8 Dec 2026)](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/logarchive.py)
- (V) **Depth of unified logs in a sysdiagnose:** "mainly contains records for the 24 hours preceding the snapshot" ([Elcomsoft Oct 2025](https://blog.elcomsoft.com/2025/10/evidence-preservation-why-iphone-data-can-expire/)); "little to no useful information from previous days" ([Elcomsoft Jun 2025](https://blog.elcomsoft.com/2025/06/extracting-and-analyzing-apple-unified-logs/)).
- (S) Developer-forum reports of 8 to 30 days of logarchive. — [Apple Developer Forums 123393 (search summary)](https://developer.apple.com/forums/thread/123393)
- (V) Other files with longer history, none of them usage time:
  - Mobile Installation logs went back "10 days" in Elcomsoft's test.
  - Shutdown-log reboots and Wi-Fi connection logs went back "all the way to 2022".
  - Source: [Elcomsoft 2025](https://blog.elcomsoft.com/2025/06/extracting-and-analyzing-apple-unified-logs/)
- (V) **Screen Time stores are absent from a sysdiagnose:**
  - iLEAPP's Screen Time segment parser reads only `*/Library/com.apple.DeviceActivity/*/ActivitySegments/*.plist` and `Metadata.plist`, which are full-file-system paths.
  - None of iLEAPP's `knowledgeC*`, `biome*` or `screenTime*` modules lists a sysdiagnose path. Of 574 module files, only 27 modules (78 artifacts) read sysdiagnose archives.
  - Source: [iLEAPP `screenTimeActivitySegments.py`](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/screenTimeActivitySegments.py), local AST scan of all `__artifacts_v2__` blocks
- (V) **Only the Screen Time settings are present:** "A sysdiagnose holds the ManagedSettings stores under logs/ManagedSettings/User and logs/ManagedSettings/System… The folder and key names point to the Screen Time and Family Controls settings store." These are install, web content, shield and similar restriction keys, not usage. — [iLEAPP `managedSettings.py`](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/managedSettings.py)

### Inferences
- (I) **Days covered, best current answer:**

  | Source in the archive | Per-app? | Granularity | History in one sysdiagnose | Status |
  |---|---|---|---|---|
  | Battery UI `WeekTapKey` | yes, bundle ID + name, foreground/background s | 1 day | **10 days** (plus up to ~5 more from an upgrade file) | (V) on iOS 26.6 and 27.0 fixtures |
  | Battery UI `DayTapKey` | yes | 1 h on iOS 26; stored widths unreliable on iOS 27.0 | **last 24 h** | (V) |
  | Battery UI `Graph` | no, device total screen-on/off | 1 day / 1 h | 10 days / 24 h | (V) structure; meaning (I) |
  | PowerLog `PLAppTimeService_Aggregate_AppRunTime` | yes, bundle ID, ScreenOnTime/BackgroundTime s | 1 h (+1 day on iOS 17+) | **a few days** (old reports: 3–7) | days unmeasured for iOS 26/27 |
  | Unified logs | events, not durations | per event | about 24 h | (V) Elcomsoft |
  | Screen Time (DeviceActivity), knowledgeC, Biome | — | — | not included | (V) by parser paths; (I) that Apple never includes them |

- (I) iLEAPP does not read sysdiagnose PowerLog rotated archives, and the community reference lists a single `powerlog_…PLSQL`. So the sysdiagnose most likely carries a snapshot of the current DB only, which is days rather than the weeks seen in full-file-system images.
- (I) The Battery UI files are what Settings > Battery shows ("Last 24 Hours" and "Last 10 Days" with Screen Active/Idle and per-app activity). The 10-day and 24-hour bucket counts match that UI. The Graph section looks like the source of the Screen Active/Idle figures. Its daily values seem **cumulative** (day *i* = sum from day *i* to today, in seconds), so per-day screen-on would be the difference of neighbouring entries. This is an inference from two fixtures with scaled values. Check it against the Battery screen on a real phone before relying on it.
- (I) None of these numbers equals the Screen Time "daily average". Screen Time counts active use per app with its own rules (categories, web domains, pickups). PowerLog/Battery UI count runtime for energy accounting, including time with the screen on but idle, audio, and splitting across windows. For "Your 2026, unwrapped" (it asks for "Average screen time per day" from Settings > Screen Time > Week, per `join.html`), a sysdiagnose figure would be a different measure, covering at most the last 10 to 15 days.
- (I) **Pickups:** no aggregated pickup count exists in PowerLog or Battery UI. A pickup proxy is possible only from unified-log wake-gesture and unlock entries, for about one day. **Unlocks:** PowerLog `SBLock` rows are sparse (5 and 27 rows in the two iOS 26 sysdiagnoses). **Notifications:** a per-bundle aggregate table existed up to iOS 14 (APOLLO); its presence on iOS 26/27 is unverified.

### Gaps
- **PowerLog days in an iOS 26/27 sysdiagnose remain unmeasured.** The only iOS 26 sysdiagnoses with published counts (iLEAPP corpus) are not distributed, and no 2025/2026 article states a span. The user can measure it on their own archive with the span query in section 4.
- Whether `PLSpringBoardAgent_Aggregate_SBNotifications_Aggregate` and `PLSpringBoardAgent_EventForward_SBScreen` still exist on iOS 26/27 is unknown.
- What `PLBatteryUIGraphDays24hrs` exactly expresses (cumulative or not; whether it equals Settings' "Screen Active") was not confirmed against a device.
- How much Day-row history PowerLog keeps beyond the Hour rows is unknown.

---

## 4. Which tools parse it (versions), concrete commands, and the hands-on check on this Mac

### Takeaway
**iLEAPP v2026.5.0** (27 Nov 2026; signed DMGs for macOS arm64/x64) is the most complete free parser. It takes the `.tar.gz` directly and reports "PowerLog - Application Runtime" and "Battery UI - Per-App Runtime / Time Buckets / Snapshots", plus unified-log artifacts. I installed it from source in an isolated venv on this Mac and ran it on its own sanitized iOS 27.0 fixture: it works, in about 4 s. The EC-DIGIT **Sysdiagnose Analysis Framework (SAF) v0.1.1** (3 Dec 2026, tested up to iOS 26) is the main sysdiagnose-specific alternative; its PowerLog parser reuses old APOLLO queries. Plain `sqlite3` and `plutil`/`plistlib` are enough for a single person's own archive.

### Cited Findings
- (V) **iLEAPP versions:** latest release `v2026.5.0`, published 27 Nov 2026, with assets `iLEAPP-2026.5.0-macos-arm64.dmg` (67 MB), `-macos-x64.dmg`, Windows portable zips and Linux AppImages. The source head is `v2026.5.1-dev` (commit 6d45e91, 8 Dec 2026). Both the PowerLog per-window rewrite (PR #2838, merged 21 Nov 2026) and the Battery UI modules (PR #2521, 20 Oct; PR #2646, 31 Oct 2026) are included in v2026.5.0, checked with `git merge-base --is-ancestor`. — [iLEAPP releases](https://github.com/abrignoni/iLEAPP/releases/tag/v2026.5.0), [PR #2838](https://github.com/abrignoni/iLEAPP/pull/2838), [PR #2521](https://github.com/abrignoni/iLEAPP/pull/2521)
- (V) **iLEAPP CLI:** `-t {fs,tar,zip,gz,itunes,file,raw}`, `-i` input, `-o` output (which "must already exist"), `-m` profile to limit modules, `-tz` time zone. Python 3.11 to 3.15. — [iLEAPP README](https://github.com/abrignoni/iLEAPP); `ileapp.py --help` output read locally
- (V) **Tested input forms for sysdiagnose:** Battery UI was run "through the real `ileapp.py` (`-t gz` on the archive and `-t fs` on an extracted folder…)" on real iOS 27.0 and 26.6 sysdiagnoses, and a folder holding the `sysdiagnose_*.tar.gz` also works. — [PR #2521](https://github.com/abrignoni/iLEAPP/pull/2521). PowerLog reads packed archives since PR #2204 (18 Sep 2026). — [PR #2204](https://github.com/abrignoni/iLEAPP/pull/2204)
- (V) **iLEAPP sysdiagnose-capable modules (27):** `powerlog` (28 artifacts), `batteryUISysdiagnose` (3), `logarchive` (about 65 log artifacts), `mobileInstall`, `sysShutdown`, `sysdiagnoseProcess`, `tcc`, `appleWifiPlist`, `managedSettings`, `containerManagerState`, `mobileActivationLogs`, `systemVersionPlist`, and the `sdl_*` modules (account devices, bluetooth, brctl, disks, fdrInfo, mc_events, network_extension, preferences, remotectl_dump, spindump, swcutil, taskinfo, transparency, user_settings, wifi_status). — local AST scan of the [iLEAPP artifacts folder](https://github.com/abrignoni/iLEAPP/tree/main/scripts/artifacts)
- (V) **EC-DIGIT SAF:**
  - Version and tests: v0.1.1 (3 Dec 2026), "Tested on … iOS15 … iOS18, iOS26", Python ≥3.11. On macOS: `pip3 install .`, `brew install graphviz libmagic`.
  - Commands: `saf create <sysdiagnose…tar.gz>`, `saf -c 1 parse <parser>`, `saf -c 1 analyse <analyser>`.
  - Parsers include `powerlogs`, `logarchive`, `shutdownlogs`, `wifi_known_networks`, `mobileinstallation`, `crashlogs`, `battery_bdc`, `accessibility_tcc` and others.
  - The `powerlogs` parser globs `logs/powerlogs/powerlog_*` and `logs/powerlogs/log_*` and runs the APOLLO queries with `os_version="yolo"`, with the comment "FIXME get right OS version, but also update the Apollo modules to be aware of the latest OS versions".
  - Sources: [SAF README](https://github.com/EC-DIGIT-CSIRC/sysdiagnose), [`parsers/powerlogs.py`](https://github.com/EC-DIGIT-CSIRC/sysdiagnose/blob/main/src/sysdiagnose/parsers/powerlogs.py)
- (V) **APOLLO (Sarah Edwards):** modules `powerlog_app_usage_by_hour` (`PLAppTimeService_Aggregate_AppRunTime`, version tags iOS 10–14), `powerlog_springboard_aggregate_notifications`, `powerlog_device_screen` and others. Each applies the `PLStorageOperator_EventForward_TimeOffset` correction. — [APOLLO modules in SAF](https://github.com/EC-DIGIT-CSIRC/sysdiagnose/tree/main/src/sysdiagnose/utils/apollo_modules)
- (S) Plaso's `ios_powerlog` parser expects `PLAppTimeService_Aggregate_AppRunTime` in `CurrentPowerlog.PLSQL`. — [Plaso docs](https://plaso.readthedocs.io/en/latest/_modules/plaso/parsers/sqlite_plugins/ios_powerlog.html) (from the earlier notes, not re-opened)
- (V) **Pitfall in published one-liners:** the community reference's query `SELECT BundleID, SUM(ScreenOnTime) … GROUP BY BundleID` neither filters `timeInterval` nor corrects the clock offset ([ios-sysdiagnose-reference](https://github.com/PushPullCommitPush/ios-sysdiagnose-reference)). On iOS 17+ this double-counts, because "Day rows repeat seconds already in Hour rows" ([iLEAPP notes](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/powerlog.py)).
- (V) **Hands-on on this Mac (macOS 27.2.1), read-only towards personal data:**
  1. Cloned iLEAPP (6d45e91) and SAF into the scratch folder.
  2. Created a Python 3.12 venv there.
  3. `pip install -r requirements.txt` finished with exit 0 (about 45 packages, including pandas 3.0.6, protobuf 5.29.6 and cryptography 51.0.1).
  4. `ileapp.py --help` printed "iLEAPP v2026.5.1-dev".
  5. `ileapp.py -p` listed the artifact paths.
  6. Running `ileapp.py -t zip -i <iLEAPP's case_ios27_sanitized fixture> -o out` registered 1,484 artifacts and finished in about 4 s wall clock. It wrote `Battery UI - Per-App Runtime.tsv` (699 rows), the Time Buckets and Snapshots TSVs, and HTML/LAVA output.
  7. No sysdiagnose was created, and no real archive was parsed.
  - Sources: local run; fixture from [iLEAPP test data](https://github.com/abrignoni/iLEAPP/tree/main/admin/test/cases/data/batteryUISysdiagnose)

### Inferences
- (I) **Recipe for the user's own data.** Work in a local folder outside iCloud Drive, so the archive never syncs:
  ```sh
  mkdir -p ~/sysdiag_local/out && cd ~/sysdiag_local       # not in iCloud Drive
  # A) iLEAPP: release DMG v2026.5.0, or from source in a venv
  python3 -m venv venv && ./venv/bin/pip install -r iLEAPP/requirements.txt
  ./venv/bin/python iLEAPP/ileapp.py -t gz -i sysdiagnose_YYYY.MM.DD_*.tar.gz -o out
  # open out/iLEAPP_Output_*/index.html → "PowerLog - Application Runtime",
  # "Battery UI - Per-App Runtime", "Battery UI - Time Buckets"

  # B) by hand
  tar -xzf sysdiagnose_YYYY.MM.DD_*.tar.gz
  ls sysdiagnose_*/logs/powerlogs/ sysdiagnose_*/logs/BatteryUIPlist/
  plutil -p sysdiagnose_*/logs/BatteryUIPlist/BatteryUISysdiagnose.plist | less
  ```
- (I) **How many days does *my* PowerLog cover?** Read-only query. The offset uses the latest offset row, which is approximate; iLEAPP uses the nearest row per window:
  ```sql
  -- sqlite3 -readonly sysdiagnose_*/logs/powerlogs/powerlog_*.PLSQL
  WITH o AS (SELECT system AS off FROM PLStorageOperator_EventForward_TimeOffset ORDER BY ID DESC LIMIT 1)
  SELECT timeInterval,
         datetime(MIN(timestamp)+o.off,'unixepoch','localtime') AS first_window,
         datetime(MAX(timestamp)+o.off,'unixepoch','localtime') AS last_window,
         ROUND((MAX(timestamp)-MIN(timestamp))/86400.0,1)        AS days,
         COUNT(*) AS rows
  FROM PLAppTimeService_Aggregate_AppRunTime, o
  GROUP BY timeInterval;
  ```
- (I) **Per-day, per-app screen-on minutes** (hour rows only, so nothing is double-counted):
  ```sql
  WITH o AS (SELECT system AS off FROM PLStorageOperator_EventForward_TimeOffset ORDER BY ID DESC LIMIT 1)
  SELECT date(timestamp+o.off,'unixepoch','localtime') AS day, BundleID,
         ROUND(SUM(ScreenOnTime)/60.0,1) AS screen_on_min
  FROM PLAppTimeService_Aggregate_AppRunTime, o
  WHERE timeInterval = 3600 AND BundleID <> 'PowerOutAccessories'
  GROUP BY day, BundleID ORDER BY day, screen_on_min DESC;
  ```
- (I) **Per-day, per-app foreground minutes from Battery UI** (10 daily buckets):
  ```sh
  python3 -I -c 'import plistlib,sys,datetime as d
  p=plistlib.load(open(sys.argv[1],"rb"))["Breakdown"]["PLBatteryUIQueryRangeWeekTapKey"]
  for b in p:
      day=d.datetime.fromtimestamp(b["PLBatteryUIBucketStartKey"]).date()
      for a in sorted(b.get("PLBatteryUIAppArrayKey",[]),key=lambda a:-a.get("PLBatteryUIAppForegroundRuntimeKey",0))[:5]:
          print(day,a.get("PLBatteryUIAppBundleIDKey"),round(a.get("PLBatteryUIAppForegroundRuntimeKey",0)/60,1))' \
    sysdiagnose_*/logs/BatteryUIPlist/BatteryUISysdiagnose.plist
  ```
- (I) A sysdiagnose may hold several PLSQL/plist copies. iLEAPP de-duplicates rows across databases, while the raw SQL above does not. For anything beyond a quick look, iLEAPP's output is the safer number.
- (I) Unified logs can be browsed on a Mac without extra tools: `log show --archive sysdiagnose_*/system_logs.logarchive --predicate 'process == "SpringBoard"'`. Only about one day is in there.

### Gaps
- SAF was not installed or run here; only its source was read.
- Cellebrite, Magnet AXIOM and Belkasoft support for sysdiagnose PowerLog/Battery UI on iOS 26/27 was not checked. The only evidence is CoRIIN 2024's mention of them as retrieval tools.
- The SQL and Python snippets above are written from the documented schema and the fixture structure. On 9 Dec 2026 the Python snippet was run on iLEAPP's sanitized iOS 26.6 fixture, and the two SQL queries on a synthetic SQLite file with the same table and column names. All ran without errors. They were not run on a real iOS 26/27 PowerLog, because no public one exists.

---

## 5. Apple bug-reporting profiles: is there a Screen Time / Family Controls / DeviceActivity profile, and does any profile make the sysdiagnose richer for screen time?

### Takeaway
No. Apple's "Profiles and Logs" page (checked 9 Dec 2026) has no Screen Time, Family Controls, DeviceActivity or Managed Settings entry for any platform. The closest is **Battery Life for iOS** (`BatteryLife.mobileconfig` plus instructions). DFIR practitioners say it makes PowerLog more detailed, but Apple's own description sits behind an Apple Account sign-in. All profile and instruction downloads redirect to Apple's sign-in page.

### Cited Findings
- (V) The iOS/iPadOS list runs alphabetically from "3rd Party Apps" to "Wi-Fi". It includes Battery Life (profile + instructions), Sysdiagnose (instructions only), Unlock (instructions), Location Services, Significant Locations, Spotlight, Screenshots and Screen Recordings, and others. There is no Screen Time, Family Controls, DeviceActivity, Managed Settings or parental-controls entry on any platform. — [Apple Profiles and Logs](https://developer.apple.com/bug-reporting/profiles-and-logs/) (page fetched and its HTML grepped for links)
- (V) Exact iOS links: `…/services-account/download?path=/iOS/iOS_Logs/BatteryLife.mobileconfig`, `…/iOS/iOS_Logs/Battery_Life_Logging_Instructions.pdf`, `…/iOS/iOS_Logs/sysdiagnose_Logging_Instructions.pdf`, `…/iOS/iOS_Logs/Unlock_Logging_Instructions__iPhone.pdf`. watchOS has a separate `SystemDebugProfile.mobileconfig`. — [Apple Profiles and Logs](https://developer.apple.com/bug-reporting/profiles-and-logs/)
- (V) A HEAD request to the sysdiagnose PDF link returns `302` to `idmsa.apple.com/IDMSWebAuth/signin…`. Downloads require signing in with an Apple Account. The page does not say whether paid Developer Program membership is needed. — local `curl -sI` (headers only)
- (V) Apple: "You may be asked to install a debug profile so you can provide extra reporting and logging details… download it to your device from the Profiles and Logs page." Feedback Assistant can also run "area-specific diagnostics… beyond the scope of a sysdiagnose". — [Apple Bug Reporting](https://developer.apple.com/bug-reporting/)
- (V) Mahalik (2019) lists Battery Life, Disk Space Diagnostics and Wi-Fi as "the most interesting profiles from a digital forensics perspective". On when "PowerLogs" matter ("What happened in the last 10 mins on the device?"), she says "you would install the Battery Life profile first". — [Mahalik, "Using Apple Bug Reporting for Forensic Purposes" (2019)](https://smarterforensics.com/wp-content/uploads/2019/10/Heather-Mahalik-Using-Apple-Bug-Reporting-for-Forensic-Purposes.pdf)
- (S) "iOS only records the most detailed power data after installation" of the power profile. — [juejin.cn 2022](https://juejin.cn/post/7062971437086146568)

### Inferences
- (I) A Battery Life profile mainly adds detail *from the moment it is installed*. It would not add Screen Time history, and it would not extend the hourly app-runtime aggregates backwards. It is irrelevant for an exhibition and of marginal use for a self-study.
- (I) A free Apple Account is probably enough to download profiles; the redirect is to the general Apple sign-in. This is not verified, so treat "developer account required" as unconfirmed either way.

### Gaps
- The Battery Life instructions PDF and profile contents could not be read without signing in, so what the profile changes (log levels, PowerLog detail, retention) is unverified.
- No information was found on whether the profile changes `PLAppTimeService` aggregation or retention.

---

## 6. What else is in the archive, and whether this is realistic for (a) the user's own data and (b) exhibition visitors

### Takeaway
Apple does not document a sysdiagnose's contents. Parsers show it holds much more than usage:
- Wi-Fi networks with per-BSS GPS coordinates
- dialed phone numbers in the clear (seen in unified logs)
- serial numbers of the user's other Apple devices
- installed and uninstalled app history, app permissions (TCC), process lists, crash logs, reboots back years
- Apple Intelligence usage metadata

For **the user's own data** it is realistic as a one-off self-study: 10 minutes to generate, AirDrop to the Mac, iLEAPP locally. It yields 10 to 15 days of per-app foreground time, not a Screen Time figure. For **exhibition visitors** it is unrealistic and disproportionate. It takes too long, the file is large, Mac-side tooling is needed, the archive is highly sensitive, and the result is not the "daily average" the prototype asks for.

### Cited Findings
- (V) Apple describes the contents only generically ("extracts information … captures it in a log file"). — [Apple Platform Support](https://support.apple.com/guide/platform-support/supd3f43814e/web)
- (V) A 2024 DFIR talk: "Sysdiagnose contains no user data but lots of metadata": apps installed, hardware details, device and network configuration and connections, logs, "Usage overview", results of commands run on the device. Formats: SQLite, Plist, CSV, text, GZIP. — [CoRIIN 2024 slide 25](https://www.cecyf.fr/wp-content/uploads/2025/04/CoRIIN2024-RANDORISEC.pdf)
- (V) **Wi-Fi locations:** SAF's `wifi_geolocation` analyser builds a GPX track from each known network's `BSSList` entries `LocationLatitude`, `LocationLongitude` and `LocationAccuracy`, with `AddedAt`/`JoinedByUserAt` timestamps. — [SAF `analysers/wifi_geolocation.py`](https://github.com/EC-DIGIT-CSIRC/sysdiagnose/blob/main/src/sysdiagnose/analysers/wifi_geolocation.py). iLEAPP reads known networks, BSS lists and private-MAC lists from sysdiagnose copies of `com.apple.wifi.known-networks.plist` and related files. — [iLEAPP `appleWifiPlist.py`](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/appleWifiPlist.py)
- (V) **Phone numbers:** iLEAPP's `logarchive_dialed_numbers` finds CommCenter `kPhoneNumber` entries. "On an iOS 26.5.2 full file system image, three kActionType 0 blocks each carried a phone number in the clear in E.164 form." It also finds ContactSearchManager entries holding search text. — [iLEAPP `logarchive.py`](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/logarchive.py)
- (V) **Device identifiers:**
  - `otctl_status.txt` lists iCloud Keychain peers with model, OS build and serial number.
  - The unified log carries "the name, device type, OS build and serial number of each peer that securityd lists".
  - `Networking/preferences.plist` holds the device name.
  - Sources: [iLEAPP `sdl_account_devices.py`](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/sdl_account_devices.py), [`logarchive.py`](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/logarchive.py), [`sdl_preferences.py`](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/sdl_preferences.py)
- (V) **Behavioural logs** (about one day of depth): unified-log artifacts for URL opens, navigation (Maps), calls, AirDrop, CarPlay, media playback, keyboard activity (no typed text seen), passcode-field appearance, location-manager state, camera and microphone capture sessions, VPN state. — [iLEAPP `logarchive.py`](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/logarchive.py)
- (V) **Longer history:** app install/uninstall history (Mobile Installation logs, about 10 days), shutdown/reboot history and Wi-Fi connection logs "back … to 2022". — [Elcomsoft 2025](https://blog.elcomsoft.com/2025/06/extracting-and-analyzing-apple-unified-logs/)
- (V) **Permissions and settings:** `TCC.db` (`logs/Accessibility/TCC.db`, app permissions), configuration-profile restrictions (`MCState/Shared/UserSettings.plist`), Screen Time restrictions (`logs/ManagedSettings`). — iLEAPP [`tcc.py`](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/tcc.py), [`sdl_user_settings.py`](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/sdl_user_settings.py), [`managedSettings.py`](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/managedSettings.py)
- (V) **Apple Intelligence metadata:** PowerLog `GenerativeFunctionMetrics_*` tables with use-case identifiers such as `summarization.summarizeMailMessage`; "no message content exists in these tables". — [iLEAPP PR #1872](https://github.com/abrignoni/iLEAPP/pull/1872)
- (V) A sysdiagnose is not captured by full-file-system extractions; it is "live forensics" on the device. — [Mahalik 2019](https://smarterforensics.com/wp-content/uploads/2019/10/Heather-Mahalik-Using-Apple-Bug-Reporting-for-Forensic-Purposes.pdf)
- (V) The exhibition prototype asks for "Average screen time per day", with a guide to Settings > Screen Time > Week > "daily average". It stores first name, daily hours (0–16), top app, books and feeling. — `~/Developer/university_related/unwrapped2026.github.io/join.html` and `README.md` (read-only)

### Inferences
- (I) **Never upload a sysdiagnose to a cloud service**, including iCloud Drive (this course folder syncs), shared drives, online "log analyzers" or chatbots. The archive combines stable identifiers (serial numbers, device names, BSSIDs) with location-bearing Wi-Fi records, phone numbers and behavioural timelines. Uploading it means disclosing exactly what forensic tools are built to extract. Keep it in a local non-synced folder and delete it after parsing. The on-phone copy cannot be deleted from Settings.
- (I) **(a) Own data, a realistic one-off.** Cost: about 10 min of generation, a few minutes of AirDrop, about 5 min of iLEAPP. Yield: per-app foreground seconds per day for 10 days (Battery UI), hourly for the last 24 h, PowerLog hourly per-app screen-on for a few days, and a 10-day screen-on total. Useful as a sanity check against the Screen Time UI or as a personal "where did my week go" view. Useless for a yearly 2026 total.
- (I) **(b) Visitors, not realistic and not appropriate**, because of:
  - **Time:** about 10 min per phone before any transfer.
  - **Size:** hundreds of MB over AirDrop to a staff laptop.
  - **Skill and risk:** the button combination overlaps Emergency SOS.
  - **Sensitivity:** the GDPR principle of data minimisation (Art. 5(1)(c)) would be hard to justify when a single typed number answers the question. This is a legal inference, not checked with the TU Wien data protection office.
  - **Residue:** the archive stays on the visitor's phone indefinitely.
  - **Validity:** the result is a different metric from the Screen Time "daily average" and covers at most 10 to 15 days.
  - Even a "visitor runs it at home and sends only one number" variant asks more of people, with less accuracy, than reading Settings > Screen Time.
- (I) A possible exhibition use is not as data collection, but as an *explainer*: show an anonymised, scaled Battery UI or PowerLog excerpt, for example from iLEAPP's own sanitized fixtures, to illustrate "your phone keeps a second, hidden usage ledger for battery accounting". This would need care to keep it accurate: energy telemetry, not Screen Time.

### Gaps
- No Apple document lists sysdiagnose contents or states a privacy policy for them beyond the general analytics notice.
- Whether dialed numbers actually appear in a *sysdiagnose's* logarchive (rather than a full-file-system log) within its about 24 h window was not shown by iLEAPP. It is plausible but unconfirmed.
- No legal review of collecting sysdiagnose data from visitors was done; the GDPR point is an inference.
