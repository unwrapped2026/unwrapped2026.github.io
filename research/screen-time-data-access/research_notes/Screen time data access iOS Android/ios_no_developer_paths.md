# iOS Screen Time data: every developer-free access path (state as of 9 Dec 2026)

Researched 9 Dec 2026. Current releases are iOS/iPadOS/macOS 27 (shipped Sept 2026; the latest 26.x line was 26.6 in Aug 2026). The local test Mac reports macOS 27.2.1.

Labels used on every claim:
- **(V)**: verified. I opened the source and the claim is in it.
- **(S)**: taken from a search-engine summary only. I did not open the page. Treat as a lead.
- **(F)**: from a single forum or community report, or one unanswered thread.
- **(VC)**: the vendor's own claim, written to promote its product.
- **(L)**: verified locally on Aaron's MacBook in this session. Read-only checks, no personal data.
- **(I)**: my inference.

The developer route (Screen Time API: FamilyControls / DeviceActivity / DeviceActivityReport, SensorKit) is out of scope here. It is mentioned only where it touches a user-facing path.

---

## 1. What Settings > Screen Time shows on iOS 26/27, how much history it keeps, and whether there is any built-in export

### Takeaway
The Settings report is still the richest developer-free view of iPhone usage. It has Day and Week views, totals per app, category and website, pickups, and notifications, and you swipe back through history. Detail is kept for roughly four weeks. Apple offers **no export, share or copy function** for usage data. iOS 27 redesigned Screen Time around parental controls, schedules and "Time Allowances", and added no export. iOS 26 added a Shortcuts action, "Get App & Website Data", which is the only built-in programmatic hook (see section 5).

### Cited Findings
- (V) Steps on iOS 26: Settings > Screen Time > See All App & Website Activity. Tap **Devices** to pick a device, then **Week** or **Day**. Apple: "Tap Week to show a summary of weekly use, or tap Day to show a summary of daily use." — [Apple iPhone User Guide, iOS 26](https://support.apple.com/guide/iphone/iphbfa595995/ios/26)
- (V) What the report covers, in Apple's words: "how much time you spend using certain kinds of apps, how often you pick up your iPhone and other devices, which apps send you the most notifications, and more". The weekly report shows "the total amount of time spent on apps, by category and by app". — [Apple iPhone User Guide, iOS 26](https://support.apple.com/guide/iphone/iphbfa595995/ios/26)
- (V) History: "You can swipe left and right on your Screen Time summary to view your history." The page does not say how far back. — [Apple iPhone User Guide, iOS 26](https://support.apple.com/guide/iphone/iphbfa595995/ios/26)
- (V) Apple's page mentions no export or share function. The other surfaces it lists are a **Screen Time Weekly Report notification** (which stays in Notification Center) and a **Home Screen widget** ("the larger the widget you add, the more information it displays"). — [Apple iPhone User Guide, iOS 26](https://support.apple.com/guide/iphone/iphbfa595995/ios/26)
- (S) An Apple Community thread from 2020 asking for CSV export was closed without a solution. — [Apple Community 252119950](https://discussions.apple.com/thread/252119950)
- (VC) A vendor blog dated 7 May 2026 says there is "no export button" in Settings, behind a long-press, or in iCloud, and that Screen Time keeps roughly **four weeks** of detail. Older detail is deleted permanently. — [finit blog](https://getfinit.com/blog/export-screen-time-data)
- (V) Retention evidence from other sources is consistent:
  - Timing (a commercial Mac app) says Screen Time keeps the "four weeks Apple allows" and, elsewhere on the same page, "the last couple of weeks". — [Timing help: Screen Time](https://timingapp.com/help/screen-time)
  - A gist comment from 2 Dec 2026 says the data disappears after about four weeks. — [0xdevalias gist](https://gist.github.com/0xdevalias/38cfc92278f85ae89a46f0c156208fd5)
  - The underlying Biome stream holds about 28 days. — [nichtlegacy/screentime README](https://github.com/nichtlegacy/screentime); [Apple Dev Forums 842219](https://developer.apple.com/forums/thread/842219) (F)
- (V) **Older iOS only:** in iOS 12 (2018) the Screen Time UI showed 7 days. — [Magnet Forensics, Dec 2018](https://www.magnetforensics.com/blog/getting-evidence-from-ios-screen-time-artifacts/)
- (V) The on-device data model behind the report (Magnet, iOS 12): per-app usage in **one-hour windows** with window start, seconds of active use, notification count and pickup count. Pickups and notifications also carry timing. — [Magnet Forensics](https://www.magnetforensics.com/blog/getting-evidence-from-ios-screen-time-artifacts/)
- (V) The macOS RMAdminStore analysis lists per-app **notification counts per hourly usage block** and "pickup analysis" with **first pickup times** and longest session. — [macfor docs, Screen Time plugin](https://docs-macfor-io.pages.dev/plugins/system-screentime/)
- (V) What's new in iOS 27 (Sept 2026):
  - "Redesigned" Screen Time with a "new architecture" that makes parental controls sync faster across devices in a Family Sharing group.
  - Parents get weekly usage summaries and kids' most-used apps at a glance, plus quick pause and schedule switching.
  - All Family Sharing devices must run the 27 releases to use the new Screen Time experience.
  - Source: [9to5Mac, 14 Sept 2026](https://9to5mac.com/2026/09/14/heres-whats-new-with-parental-control-features-in-ios-27-ipados-27-and-macos-27/)
- (S) Apple's own newsroom release adds "Time Allowances" by category (Entertainment, Games, Social Media). — [Apple Newsroom, Sept 2026](https://apple.com/newsroom/2026/09/apples-new-child-safety-features-now-available)
- (V) For combined cross-device Screen Time on iOS 27/macOS 27, every device needs the latest version. — [Timing blog](https://timingapp.com/blog/screen-time-on-iphone-and-ipad/)
- (S) A vendor page says Time Allowances are called "App Limits" on iOS 26 and earlier. — [Screen Time History](https://screentimehistory.com/screen-time-shortcuts-automation/)
- (S) iOS 26 changes were mainly parental: blocking apps outright via App Limits, guardian approval for new contacts, and teen defaults. iOS 26.4 requires the Screen Time passcode for app permissions. — [search summary of Fox5 / Techlockdown coverage](https://www.fox5ny.com/news/apple-parental-controls-ios26)
- (VC) Turning Screen Time off and on again erased the on-device usage history in the vendor's own iOS 26 test. — [finit blog via search](https://getfinit.com/blog/turn-off-screen-time) (S)
- (S) Developers report implausible or inconsistent usage numbers from Screen Time on iOS 26. — [Apple Dev Forums 819997](https://developer.apple.com/forums/thread/819997)

### Inferences
- (I) This is the element list of the classic report (iOS 12 to 26), from long-standing UI knowledge. It is not re-verified on iOS 27 in this session:
  - Total time, with daily average and change against the previous week.
  - A bar chart per day (Week view) or per hour (Day view), with category colour segments.
  - Category totals.
  - A "Most Used" list (apps, websites, or categories).
  - **Pickups**: total, per hour or day, the "First Pickup" time, and the "First Used After Pickup" list per app.
  - **Notifications**: total, per hour, per app.
  - Per-app drill-down: daily average, chart, notifications, pickups.

  Magnet's hourly data model (pickups and notifications per app per hour) supports this.
- (I) Practical history depth: the current week plus about three prior weeks (about 28 days). Anything older is gone on the phone and on synced Macs. For "Your 2026, unwrapped" a visitor can at most supply the last about four weeks, not the whole year.
- (I) Screen Time data is per Apple Account and device. If Screen Time was switched off, reset, or the phone was replaced or restored, history may be missing.

### Gaps
- No primary source opened confirms that the **iOS 27 redesign still shows Pickups, First Used After Pickup and Notifications** for an adult's own device. The iOS 27 coverage is parental-control focused. This needs a hands-on check on an iOS 27 iPhone.
- Apple does not document the exact retention length anywhere I found. The about four weeks figure comes from third parties.
- No official iOS 27 user-guide page for Screen Time was opened. The iOS 26 guide page was used.

---

## 2. "Share Across Devices": iPhone data on a Mac, and the macOS on-disk stores (knowledgeC, RMAdminStore, Biome), Full Disk Access, and existing export tools

### Takeaway
With Share Across Devices on, iPhone Screen Time syncs to the Mac through end-to-end encrypted CloudKit. You can see it in System Settings > Screen Time on the Mac, which gives bigger screenshots, and it lands in protected on-disk stores. On current macOS (26/27), **working open-source tools read the iPhone's per-session app-focus events from Biome**, not from knowledgeC:
- the stream is `~/Library/Biome/streams/restricted/App.InFocus/remote/<device_id>/` (SEGB files);
- device metadata is in `~/Library/Biome/sync/sync.db`;
- knowledgeC (`/app/usage`) is used only for the Mac's own usage.

RMAdminStore-Local/Cloud.sqlite holds the hourly aggregates, pickups and notification counts. Every route needs **Full Disk Access (FDA)**. On Aaron's Mac (macOS 27.2.1) all three stores exist, but this shell has no FDA, so none could be opened.

### Cited Findings
**Sync and Mac UI**
- (V) Share Across Devices syncs settings and reports across iPhone, iPad and Mac on the same Apple Account. "You can also see your combined Screen Time activity across devices." — [Apple iPhone User Guide, iOS 26](https://support.apple.com/guide/iphone/iphbfa595995/ios/26)
- (V) Screen Time usage data syncs between same-account devices with CloudKit **end-to-end encryption**. This requires two-factor authentication and is on by default. "No specific app or web usage data is gathered by Apple." — [Apple Platform Security guide](https://support.apple.com/guide/security-pdf/secd8831e732/web)
- (S) On the Mac, System Settings > Screen Time > App & Website Activity shows "statistics about how you use apps on all your Apple devices". Parents can choose a family member. — [Apple Mac User Guide, App & Website Activity](https://support.apple.com/guide/mac-help/mchle37ec855/mac)

**Biome (the current route for iPhone events)**
- (V) ActivityWatch's importer reads `~/Library/Biome/streams/restricted/App.InFocus/remote/<device_id>/*`, one SEGB file per stream file, and takes device metadata from `~/Library/Biome/sync/sync.db`. More details:
  - It needs FDA for the terminal or IDE.
  - Share Across Devices must be on for both iOS and macOS.
  - The **ccl-segb** library is needed to parse SEGB.
  - Output is stitched intervals with "true timestamps" per iOS device, enriched with App Store names.
  - Caveat: macOS sometimes logs incomplete foreground durations, so intervals may be shorter than Screen Time shows.
  - Source: [ActivityWatch/aw-import-screentime](https://github.com/ActivityWatch/aw-import-screentime)
- (V) The nichtlegacy "Screen Time Exporter" (MIT licence) reads iPhone and iPad data from the Biome **App.InFocus** SEGB stream, synced via iCloud with Share Across Devices on. It reads the Mac's own data from knowledgeC `/app/usage` through a temporary copy.
  - **Exported fields:** individual **sessions with start time, duration, app (bundle ID mapped to a name), category, device name**, plus daily, app, category and hourly aggregates and late-night splits. It runs every 15 minutes via launchd.
  - It says it was "Tested on macOS 27 on Apple silicon".
  - It needs FDA for the terminal and for the Python interpreter, and the FDA grant must be repeated after Python upgrades.
  - Biome holds about four weeks, so history before installation is lost.
  - Unknown bundle IDs are sent to Apple's iTunes Lookup API unless lookup is disabled. This matters for privacy.
  - Only 7 commits and no releases.
  - Source: [nichtlegacy/screentime](https://github.com/nichtlegacy/screentime)
- (F) One developer forum post (Aug 2026, iPhone 16 Pro on iOS 26.6 and MacBook Air on macOS 26.6) reports that the Mac **stopped receiving the iPhone's in-focus Biome stream** after a burst of about 18,000 tombstone (deletion) records. Details:
  - In `~/Library/Biome/sync/sync.db`, table `CRDTLocation` (stream, site, day, state), a 27-day band went to state 4.
  - Biome retention is about 28 days.
  - The thread has no replies and no fix.
  - Source: [Apple Dev Forums 842219](https://developer.apple.com/forums/thread/842219)
- (V) Biome is in active use on macOS Tahoe 26: Unit 42 documented a new `~/Library/Biome/streams/restricted/App.MenuItem/local` stream (SEGB-encapsulated protobuf) that common commercial tools did not parse. — [Unit 42, 12 Jun 2026](https://unit42.paloaltonetworks.com/new-macos-artifact-discovered/)
- (V) Sarah Edwards' 2024 slides place "Apps In Focus" data in `~/Library/Biome` (macOS) and `/private/var/mobile/Library/Biome` (iOS). — [0xdevalias gist](https://gist.github.com/0xdevalias/38cfc92278f85ae89a46f0c156208fd5)

**knowledgeC**
- (V) knowledgeC.db is at `~/Library/Application Support/Knowledge/knowledgeC.db`, with tables `ZOBJECT`, `ZSOURCE`, `ZSTRUCTUREDMETADATA`, `ZCUSTOMMETADATA`, `ZSYNCPEER`, `ZKEYVALUE`.
  - On **macOS 14.5** the streams `/app/usage`, `/app/webUsage`, `/app/mediaUsage`, `/app/intents` and `/notification/usage` exist.
  - The older `/app/inFocus` and `/safari/history` streams **no longer appear**.
  - Source: [0xdevalias gist, last active 2 Dec 2026](https://gist.github.com/0xdevalias/38cfc92278f85ae89a46f0c156208fd5)
- (V) ScreenTime2CSV (Felix Kohlhas, blog post 10 Jun 2023) queries macOS knowledgeC.db and exports CSV. For iOS data it requires the same iCloud account and Share Across Devices. The repo has 9 commits and 4 open issues, which I did not read. — [FelixKohlhas/ScreenTime2CSV](https://github.com/FelixKohlhas/ScreenTime2CSV)
- (S) From iOS 16 and macOS 13, most data that used to be in knowledgeC.db is recorded in Biome. — [GMU / McGee paper](https://dfor.gmu.edu/wp-content/uploads/2022/12/An_alternate_James-McGee.pdf); [Belkasoft](https://belkasoft.com/knowledgec-database-forensics-with-belkasoft)

**RMAdminStore (the Screen Time agent's own store)**
- (V) An `lsof` listing (macOS version not stated) shows ScreenTimeAgent writing `/var/folders/.../0/com.apple.ScreenTimeAgent/Store/RMAdminStore-Local.sqlite` and `RMAdminStore-Cloud.sqlite`, with -wal and -shm files. — [0xdevalias gist](https://gist.github.com/0xdevalias/38cfc92278f85ae89a46f0c156208fd5)
- (V) A macOS forensics plugin (macOS 10.15+) reads `RMAdminStore-Local.sqlite` and `RMAdminStore-Cloud.sqlite`, plus the preferences plist `~/Library/Containers/com.apple.ScreenTimeAgent/Data/Library/Preferences/com.apple.ScreenTimeAgent.plist`. Details:
  - It gives the store folder as `~/Library/Application Support/com.apple.ScreenTimeAgent/Store/`. This contradicts the `lsof` path above and my local check below.
  - Artifacts: notification counts per app per hourly block; pickup frequency, first pickup times and longest session; devices; installed apps; downtime; limits.
  - The Cloud DB covers devices and users.
  - Source: [macfor docs](https://docs-macfor-io.pages.dev/plugins/system-screentime/)
- (V) Evian-Zhang/ScreenTimeController is cited as an early reference for the store location and tables. — [0xdevalias gist](https://gist.github.com/0xdevalias/38cfc92278f85ae89a46f0c156208fd5)

**Other tools listed in the gist (status not checked):** APOLLO (mac4n6), OSX_Forensics, barrettotte/screentime, katiabestcat/screen-time, UncleGravity/screentime-scraper, AndreasInk/FocusPandas, VitamintK/screentime-reader. — [0xdevalias gist](https://gist.github.com/0xdevalias/38cfc92278f85ae89a46f0c156208fd5)

**Commercial, developer-free for the user**
- (V) **Timing** (Mac) imports iPhone and iPad Screen Time.
  - Requirements: Expert+ tiers, Share Across Devices on all devices, and **Full Disk Access** "to read the Screen Time database".
  - The first import takes hours. Its timeline shows "exactly when you used each device", meaning sessions rather than hourly buckets, and imported data is kept permanently, beyond Apple's four weeks.
  - It cannot import mobile Safari URLs, and it may break with future OS updates.
  - Source: [Timing help](https://timingapp.com/help/screen-time)
- (S) **Screen Time History** is a Mac app (macOS 14+) that saves Screen Time history. — [Screen Time History](https://screentimehistory.com/screen-time-shortcuts-automation/)

**Local feasibility check on Aaron's MacBook (macOS 27.2.1; Terminal/shell without Full Disk Access)**
- (L) The `sw_vers` output: ProductVersion **27.2.1**. The BuildVersion string returned was "26B131".
- (L) `~/Library/Application Support/Knowledge/`: directory listing gives **"Operation not permitted"** (TCC). The file itself exists: `knowledgeC.db`, about 47.6 MB, modified today. `sqlite3 'file:…?mode=ro'` fails with "unable to open database file". No schema could be read.
- (L) `$(getconf DARWIN_USER_DIR)com.apple.ScreenTimeAgent/` and `…/Store/` both give **"Operation not permitted"**. Opening `RMAdminStore-Local.sqlite` read-only fails. Whether the file exists could not be confirmed.
- (L) `~/Library/Application Support/com.apple.ScreenTimeAgent` **does not exist** on this Mac, which contradicts the macfor docs path. `~/Library/Containers/com.apple.ScreenTimeAgent/` exists, last modified 13 Nov.
- (L) `~/Library/Biome/` and `~/Library/Biome/streams/` give "Operation not permitted" for listing. `~/Library/Biome/streams/restricted/App.InFocus` **exists** (created Oct 2023). `~/Library/Biome/sync/sync.db` **exists**, about 72 MB, modified today. The `remote/` subfolders and device counts were not readable.
- (L) Not checked, by design: table names, row counts, timestamp ranges and device counts. This would need Aaron to grant FDA to Terminal (System Settings > Privacy & Security > Full Disk Access) himself. I did not try to circumvent TCC.

### Inferences
- (I) On macOS 26/27, the developer-free **raw log** route for iPhone data is: Share Across Devices on, FDA granted, then parse Biome `App.InFocus/remote/<iPhone>` with ccl-segb, using aw-import-screentime or nichtlegacy/screentime. This yields **per-session foreground events with start and end timestamps per app**, which is finer than what the Settings UI shows. Pickups and notifications are not in this stream. They live in RMAdminStore (hourly) and possibly other Biome streams.
- (I) knowledgeC-based iPhone exporters such as ScreenTime2CSV (2023) probably no longer see iPhone data on recent macOS. The tool that is maintained and tested on macOS 27 deliberately uses knowledgeC only for the Mac and Biome for iOS. I found no explicit breakage report, so treat this as likely, not confirmed.
- (I) RMAdminStore probably holds the Settings-UI-equivalent hourly aggregates, including pickups and notifications per hour, for all synced devices. The iOS 27/macOS 27 "new architecture" may have changed its schema or location, so any RMAdminStore script must be re-validated on macOS 27.
- (I) Sync is fragile. The Mac only has what iCloud delivered, the delay is minutes to hours, and the tombstone bug can silently stop it. The Mac copy also ages out at about 28 days. To get history, the export must run continuously **before** it is needed.
- (I) For an exhibition, the Mac route only works for visitors who own a Mac with Share Across Devices on, and only at home, not at the booth.

### Gaps
- None of the sources I opened lists RMAdminStore table and column names (ZUSAGETIMEDITEM, ZUSAGECATEGORY, ZUSAGEBLOCK, ZCOREDEVICE, etc.) for current macOS. Those names come from the brief and older community work and are unverified here.
- I could not confirm whether RMAdminStore on macOS 27 still contains remote iPhone rows, or whether its path moved with the iOS 27/macOS 27 re-architecture.
- I did not read the GitHub issues of ScreenTime2CSV or aw-import-screentime (9 open issues), or their last commit dates.
- The schema facts, row counts and device counts on Aaron's Mac are unknown because this shell has no FDA.

---

## 3. On the iPhone itself: which databases hold usage, what local or encrypted backups include, and what forensic and backup tools and sysdiagnose give

### Takeaway
On the iPhone, usage lives in three places:
- **Biome** streams (App.InFocus and others, SEGB format; the main store since iOS 16/17);
- the legacy **knowledgeC.db**, which is rich only up to about iOS 15;
- **RMAdminStore-Local/Cloud.sqlite** under `com.apple.remotemanagementd`, which holds the hourly Screen Time aggregates for this and synced devices.

All three are **not in iTunes/Finder backups** and need a **full file system (FFS) extraction**. FFS is a law-enforcement-grade capability, not something an ordinary user can do on current iOS. iLEAPP, iMazing and iBackup Viewer therefore cannot give Screen Time usage from a normal backup.

The one user-reachable partial exception is a **sysdiagnose**, which contains PowerLog databases with per-app screen-on time. Its coverage on current iOS is unverified.

### Cited Findings
- (V) The iOS Screen Time databases are `RMAdminStore-Local.sqlite` and the Cloud variant in `/private/var/mobile/Library/Application Support/com.apple.remotemanagementd/`. Their contents:
  - hourly per-app seconds, notification counts and pickup counts;
  - for synced devices, data from all devices on the account (including Family Sharing members' device UDIDs).
  - They are **"not part of a standard iOS backup"** and need FFS (e.g. a GrayKey image).
  - This is from iOS 12, Dec 2018.
  - Source: [Magnet Forensics](https://www.magnetforensics.com/blog/getting-evidence-from-ios-screen-time-artifacts/)
- (S) Cellebrite also identifies RMAdminStore-Local.sqlite as the Screen Time store. Their page returned 403 to my fetch. — [Cellebrite blog](https://cellebrite.com/en/a-look-into-apples-screen-time-feature-and-what-insights-it-lends-to-digital-intelligence)
- (V) The iOS knowledgeC.db is at `/private/var/mobile/Library/CoreDuet/Knowledge/knowledgeC.db`, per Sarah Edwards' 2018 article. — [0xdevalias gist](https://gist.github.com/0xdevalias/38cfc92278f85ae89a46f0c156208fd5)
- (S) knowledgeC.db is "not found using traditional iOS imaging techniques, nor … in a local iTunes backup". — [Magnet Forensics, GrayKey/AXIOM](https://www.magnetforensics.com/blog/analysis-of-graykey-images-with-axiom-new-knowledgec-database-artifact-additions/)
- (S) knowledgeC is "only accessible in the full file system copy" and is valuable up to iOS 15. — [Belkasoft](https://belkasoft.com/knowledgec-database-forensics-with-belkasoft)
- (S) Biome needs FFS. An advanced logical extraction of an iOS 15.0.2 iPhone did not contain the Biome directory. The paths are `private/var/mobile/Library/Biome/streams/...`. — [GMU / McGee paper](https://dfor.gmu.edu/wp-content/uploads/2022/12/An_alternate_James-McGee.pdf)
- (V) Zena Forensics research (iOS 18 and iOS 26, reported 27 Jul 2026):
  - Most forensic data once in knowledgeC moved to Biome.
  - 84 useful streams: 16 system-level and 68 user-level, covering app usage and installs, Safari, power and device state.
  - A standard iOS 26 device can hold **300+ stream folders**, of which most tools parse only 10 to 20.
  - Many streams keep about four weeks, but **some keep months**.
  - SEGBv2 has been used since iOS 17.
  - The analysis used FFS acquisitions.
  - Source: [Cyber Security News](https://cybersecuritynews.com/researchers-find-hidden-ios-data-streams/)
- (S) The SEGB format changed in iOS 17. Cellebrite decodes the new format. — [Cellebrite SEGB](https://cellebrite.com/en/understanding-and-decoding-the-newest-ios-segb-format/)
- (V) **iLEAPP** accepts these inputs: `fs`, `zip`, `tar`, `gz`, `itunes` (iTunes/Finder backup folder) and `file`. It supports **encrypted** iTunes/Finder backups with `--itunes_password`. Its README does not list Screen Time, Biome or knowledgeC artifacts and points to leapps.org/artifacts, which did not render for me. — [abrignoni/iLEAPP](https://github.com/abrignoni/iLEAPP)
- (S) iLEAPP forks add knowledgeC and PowerLog artifacts. — [search summary, iLEAPP forks](https://github.com/hmahalik/iLEAPP)
- (V) **sysdiagnose**:
  - A user triggers it by pressing both volume buttons and the side button together for about 250 ms. The phone vibrates, and collection takes about 10 minutes.
  - It is stored under `.../Logs/CrashReporter/DiagnosticLogs/sysdiagnose`.
  - iLEAPP parses sysdiagnose archives (`-t tar` / `-t gz`).
  - Contents: unified logs, app launches, unlocks, orientation and power events, and Mobile Installation logs (about 10 days back in Elcomsoft's test).
  - Unified log entries mostly expire within minutes to hours.
  - Elcomsoft's article does not mention PowerLog or Screen Time.
  - Source: [Elcomsoft, 27 Jun 2025](https://blog.elcomsoft.com/2025/06/extracting-and-analyzing-apple-unified-logs/)
- (S) Without a jailbreak, the usual way to get PowerLog is to take a sysdiagnose, extract it, and look in `logs/powerlogs`. PLSQL files are SQLite. — [EffectivePower (PowerLog viewer)](https://github.com/ciphercom/EffectivePower)
- (S) The Plaso parser for `CurrentPowerlog.PLSQL` expects table `PLAppTimeService_Aggregate_AppRunTime`, with timestamp, bundle ID, **screen-on time** and background time. — [Plaso ios_powerlog](https://plaso.readthedocs.io/en/latest/_modules/plaso/parsers/sqlite_plugins/ios_powerlog.html)
- (S) APOLLO's `powerlog_app_usage` modules extract per-hour app bundle ID, screen time and background time from CurrentPowerlog.PLSQL. — [mac4n6 APOLLO, Dec 2018](https://mac4n6.com/blog/2018/12/16/on-the-third-day-of-apollo-my-true-love-gave-to-me-application-usage-to-determine-who-has-been-naughty-or-nice)
- (S) A 2016 presentation describes `CurrentPowerlog.PLSQL` plus archived `powerlog_YYYY-MM-DD_*.PLSQL.gz` files with a short (about 1 to 2 week) window. This is from old iOS. — [2016 summit slides](https://papers.put.as/papers/ios/2016/summit_archive_1492180788.pdf)
- (S) PowerLog contents include app usage, screen logs and battery. Some timestamps are calculated, with offsets of about 6 minutes observed. — [Forensic Focus webinar](https://www.forensicfocus.com/webinars/time-well-spent-precision-timing-monotonic-clocks-and-the-powerlogs-database-for-ios/)

### Inferences
- (I) **Encrypted local backup (Finder/iTunes):** no source shows Screen Time usage (RMAdminStore, knowledgeC, Biome) in any backup, encrypted or not. Encryption adds Keychain, Health and similar data, but these system databases are excluded by backup domain. So **iMazing and iBackup Viewer cannot show Screen Time usage**. I found no feature claim from either vendor.
- (I) **Commercial forensic tools** (Cellebrite, Magnet AXIOM/GrayKey, Elcomsoft):
  - With FFS they parse RMAdminStore, knowledgeC and Biome App.InFocus. That means per-app hourly aggregates, pickups and notifications, plus per-session in-focus events.
  - FFS on a current iPhone (iOS 26/27) depends on vendor exploits and agents sold to law enforcement or corporate examiners. It is not an ordinary-user route.
  - Using one on your own phone is legal in principle, but these tools are not sold or affordable to students.
  - No public jailbreak for iOS 26/27 was found in this research.
- (I) **sysdiagnose** is the only free, Apple-built way for a normal user to pull a raw usage database off an unmodified iPhone. The steps: trigger it; Settings > Privacy & Security > Analytics & Improvements > Analytics Data > `sysdiagnose_…tar.gz`; share it via AirDrop or Files; unpack; open `logs/powerlogs/*.PLSQL` with sqlite3, Effective Power or iLEAPP.
  - It yields at best per-app screen-on and background seconds per aggregation period for the last few days.
  - It has no pickups and no notification counts, unless other PowerLog tables carry them. That is unverified.
  - It is a large archive with a lot of other personal data. Bad for a public exhibition, possibly fine for a self-study.
  - The Analytics Data menu path is from long-standing iOS knowledge and was not re-verified for iOS 27.

### Gaps
- Does the current iOS 26/27 sysdiagnose still include `logs/powerlogs`? Which tables does it hold (`PLAppTimeService_Aggregate_AppRunTime`?), and how many days do they cover? No 2025/2026 source was found.
- I found no 2024 to 2026 source that explicitly tests whether an **encrypted** backup contains RMAdminStore or Biome. The "not in backup" sources date from 2018 to 2022.
- I could not get iLEAPP's current artifact list (leapps.org did not render), so it is unclear which Screen Time and Biome parsers exist today.
- I found no source on iMazing, iBackup Viewer or the AXIOM/Cellebrite 2026 Screen Time parsers. The Cellebrite page was blocked.

---

## 4. iOS Shortcuts: logging app sessions with "When app is opened or closed" automations, limitations, and actions that read Screen Time totals

### Takeaway
Personal automations with the **App** trigger ("Is Opened" / "Is Closed") can run without asking since iOS 17. Each run can append a timestamp and the app name to a note or file. This is a crude **forward-looking session log for apps the user pre-selects**. It has known problems:
- false "closed" events when Control Center or Notification Center opens (iOS 26.6 bug);
- notification banners;
- no history before setup;
- no pickups.

Separately, **iOS 26 added a Screen Time Shortcuts action, "Get App & Website Data"**. It is listed by Apple. What it returns (per-app minutes for a chosen day?) is contested between vendor blogs and must be tested on a device.

### Cited Findings
- (S) In Apple's Shortcuts guide, the App trigger's "Is Opened" fires "when you open or switch to the selected app", and "Is Closed" fires "when you close or switch from the selected app". App is among the triggers that can run automatically. With run-without-asking on, the guide says the automation will not notify you. — [Apple Shortcuts User Guide, triggers](https://support.apple.com/guide/shortcuts/apde31e9638b/ios)
- (V) Run Immediately arrived with iOS 17 (betas in 2023) for most automation types. Cassinelli: Apple "requires that these automation types *always* notify you", and the "Notify When Run" toggle is hidden in that mode. — [Matthew Cassinelli, 1 Aug 2023](https://matthewcassinelli.com/automations-run-immediately-shortcuts-notifications/)
  - This partly **contradicts** the Apple guide summary above (S) and the iOS 15.4 "Notify When Run" toggle. — [iMore](https://www.imore.com/shortcuts-beta-adds-notify-when-run-toggle-hide-automations-summary-view) (S)
- (V) **iOS 26.6 bug (Aug 2026):** "When App Is Closed" fires when the user opens Control Center or Notification Center over an app. Dismissing the overlay does **not** fire "Is Opened" again. Confirmed on an iPhone 13 mini, 13 Pro Max and 17 Pro Max. The Feedback ID is FB24505842 and no workaround has been posted. — [Apple Dev Forums 841128](https://developer.apple.com/forums/thread/841128)
- (S) Some users report automations that still prompt, or that fail while the phone is locked. — [Apple Community 255525609](https://discussions.apple.com/thread/255525609)
- (S) Personal automations are per device. They back up to iCloud but do not sync. — [search summary of Apple Shortcuts guide](https://support.apple.com/guide/shortcuts/apd690170742/ios)
- (V) **New in iOS 26:** a Screen Time action **"Get App & Website Data"** on iOS, iPadOS and macOS. Apple's page (published 26 Mar 2026) gives no description of inputs or outputs. — [Apple: What's new in Shortcuts 26](https://support.apple.com/125148); [9to5Mac, 9 Dec 2025](https://9to5mac.com/2025/12/09/ios-26s-shortcuts-app-adds-25-new-actions-heres-everything-new/)
- (VC) finit calls the action "Get App & Website **Activity**". Point it at a day and it returns that day's Screen Time: which apps and how long, as data. finit's tips:
  - A DIY shortcut can append yesterday's data to a note or file daily.
  - The output format is unstable across shortcut builds and device languages.
  - finit's own app schedules this nightly into a permanent on-device and iCloud record.
  - Source: [finit, 7 May 2026](https://getfinit.com/blog/export-screen-time-data)
- (V) Cult of Mac describes a community "Daily Screen Time Report" shortcut that lists most-used apps with usage time. It can be set to today, yesterday, or a specific day, week or month, and to a target device, including Family Sharing devices. The article does not name the action. — [Cult of Mac, 11 Nov 2025](https://www.cultofmac.com/?p=916466)
- (VC) **Contradiction:** a Mac-app vendor page updated 2 Dec 2026 says Shortcuts "doesn't include an action that returns your Screen Time total or per-app usage", and that automations can't read totals or export the report. — [Screen Time History](https://screentimehistory.com/screen-time-shortcuts-automation/)

### Inferences
- (I) **Session-logger recipe**, untested here:
  1. Create a personal automation: App, choose the apps, "Is Opened", Run Immediately. Action: Append to Note or Text File with `Current Date (ISO 8601) | app | open`.
  2. Create a twin automation for "Is Closed".
  3. Optionally log to Data Jar or Numbers via third-party or Apple actions.

  What you get: per-app open and close timestamps going forward. What you don't get:
  - no unlock or pickup events;
  - no apps outside the selected list;
  - corrupted closes from the overlay bug;
  - possible notification banners;
  - gaps when automations fail.

  It suits a 1 to 2 week diary-style self-study, not a "year unwrapped".
- (I) The **"Get App & Website Data"** action is the most promising developer-free, on-phone route to **per-app daily totals as structured data**, which could be turned into JSON or CSV with a shortcut. If it works as finit describes, a visitor could run a shared shortcut that summarises the last about 4 weeks. Two points to check: whether it exposes pickups and notifications, and whether it still works after the iOS 27 Screen Time redesign. It needs a hands-on test on iOS 26 and iOS 27.
- (I) Privacy design for the exhibition: a shortcut that outputs a QR code or text the visitor shows or pastes keeps data on the visitor's phone. Uploading to a server would need GDPR consent.

### Gaps
- No primary documentation states the inputs and outputs of "Get App & Website Data", or whether it returns minutes, categories, pickups or notifications. The action name is also inconsistent (Data vs Activity).
- I found no source confirming whether App-trigger automations show a notification banner on iOS 26/27 when Run Immediately is on (Cassinelli vs Apple guide).
- I found no test of whether the 26.6 overlay bug persists in iOS 27.

---

## 5. Apple's privacy portal (privacy.apple.com, GDPR Art. 15/20): does the data package include Screen Time?

### Takeaway
No. The data copy covers Apple Account, iCloud content, store purchases, support and "app usage information" for **Apple services** (iCloud, Music, Game Center). It does not include on-device Screen Time. Apple states it gathers no app or web usage data from Screen Time, and Screen Time sync is end-to-end encrypted, so Apple has nothing readable to hand over. EU users get extra options (recurring downloads, separate App Store and push-notification subsets, an EU Data Act note), but none of them is documented to cover Screen Time.

### Cited Findings
- (V) The data copy request covers these categories:
  - Apple Account details and sign-in records;
  - iCloud contacts, calendars, notes, bookmarks, reminders, mail, photos and documents;
  - "app usage information related to iCloud, Apple Music, Game Center, and other services";
  - store purchase, download and browsing history;
  - Apple Store and support records;
  - marketing;
  - Health data;
  - Apple Media Services.

  App usage information comes as spreadsheets or JSON, CSV or PDF, with dates in UTC. You get 14 days to download. **Screen Time is not mentioned.** — [Apple Support 102208](https://support.apple.com/en-us/102208)
- (V) EU, UK and Japan users can request App Store information and **app install and push notification activity** separately, and can schedule recurring downloads (daily for 30 days or weekly for 180 days). "Certain on-device data … may be covered by applicable EU regulations", with a link to the EU Data Act. — [Apple Support 102208](https://support.apple.com/en-us/102208)
- (V) "No specific app or web usage data is gathered by Apple". Screen Time usage sync uses CloudKit end-to-end encryption. Parent and child devices exchange usage over end-to-end encrypted IDS. — [Apple Platform Security guide](https://support.apple.com/guide/security-pdf/secd8831e732/web)
- (S) The request flow: sign in at privacy.apple.com > Request a copy of your data > choose categories, with "Show more" for subcategories. — [MacRumors](https://www.macrumors.com/how-to/get-a-copy-of-your-apple-account-data/)
- (F) A developer forum thread mentions a new **EU-specific "Family Controls App and Website Usage API"** (`DeviceActivityData.activityData(filteredBy:using:)`, described as exporting activity data for use in another app). It is unanswered, undated beyond "3w" old, and comes from the developer side only. — [Apple Dev Forums 857037](https://developer.apple.com/forums/thread/857037)

### Inferences
- (I) A GDPR Art. 15/20 request to Apple will not return Screen Time history, because Apple holds it only as end-to-end-encrypted CloudKit blobs it cannot decrypt. The person's own devices are the data source.
- (I) The "push notification activity" subset available to EU users might give per-app push-notification records. This is a partial proxy for the Screen Time notifications metric, but it is server-side data and was not verified.
- (I) The EU-specific usage export API, if it exists, is a developer route for the other researcher. It may let EU users export Screen Time through third-party apps, and is worth flagging to them.

### Gaps
- I did not open Apple's "Learn more about the EU Data Act" page. Whether Apple offers any on-device usage data under the EU Data Act (in force since Sept 2025) is unknown.
- I did not verify what the EU "app install and push notification activity" file actually contains (granularity, per app or not).

---

## 6. Family Sharing / parent view, and reports by email or weekly notification

### Takeaway
A Family Sharing organizer can view a child's usage on their own device (Settings, widget, and in iOS 27 at-a-glance weekly summaries and most-used apps). That is the same report the child sees, with **no export**. Apple sends a **weekly report notification** on the device. I found no evidence of email reports.

### Cited Findings
- (V) The family organizer can "view usage data and manage Screen Time settings for their children". Usage and settings move between parent and child devices over end-to-end encrypted IDS. — [Apple Platform Security guide](https://support.apple.com/guide/security-pdf/secd8831e732/web)
- (V) On iOS 26, a parent taps the child's name in Settings > Screen Time to see their report. The widget can show a family member list. — [Apple iPhone User Guide, iOS 26](https://support.apple.com/guide/iphone/iphbfa595995/ios/26)
- (V) **Screen Time Weekly Report notification:** tapping it opens the summary, and it stays in Notification Center. — [Apple iPhone User Guide, iOS 26](https://support.apple.com/guide/iphone/iphbfa595995/ios/26)
- (V) iOS 27 gives parents weekly usage summaries and kids' most-used apps at a glance, and requires all family devices to run 27. — [9to5Mac, Sept 2026](https://9to5mac.com/2026/09/14/heres-whats-new-with-parental-control-features-in-ios-27-ipados-27-and-macos-27/)
- (V) The family database on synced devices exposes family members' apps and device UDIDs to forensic examiners (iOS 12). — [Magnet Forensics](https://www.magnetforensics.com/blog/getting-evidence-from-ios-screen-time-artifacts/)
- (V) A community shortcut can target Family Sharing devices. — [Cult of Mac](https://www.cultofmac.com/?p=916466)

### Inferences
- (I) The parent view adds no extra granularity or export. It just lets a second device see the same data, which is useful only as another screenshot surface.
- (I) Apple does not email Screen Time reports. The weekly report exists only as an on-device notification and summary. No source states this negative explicitly.

### Gaps
- No Apple source explicitly confirms or denies email reports.
- I did not establish whether the weekly notification persists for adults in iOS 27 after the redesign.

---

## 7. Screenshots as a practical workaround: what is visible for a study

### Takeaway
Screenshots of the Week and Day views, and of an app's detail page, are the most universally available, lowest-risk method. They work on any iPhone and need no Mac, FDA or tools. They capture whatever the UI shows: totals, daily average, per-day or per-hour bars, top apps and categories, pickups and notifications on iOS 26 and older (iOS 27 to be checked). They only reach back about four weeks and need OCR or manual transcription.

### Cited Findings
- (V) The report has Day and Week views, totals by category and by app, pickups and notifications, a device selector, and history you swipe through. — [Apple iPhone User Guide, iOS 26](https://support.apple.com/guide/iphone/iphbfa595995/ios/26)
- (VC) A vendor suggests screenshotting the Week view every Sunday into an album, and warns that screenshots cannot be summed or charted and that people abandon the habit after about three weeks. — [finit blog](https://getfinit.com/blog/export-screen-time-data)
- (V) The Mac's Screen Time pane can show the iPhone's data (combined or per device) with Share Across Devices on. That gives larger, consistent screenshots. — [Apple iPhone User Guide, iOS 26](https://support.apple.com/guide/iphone/iphbfa595995/ios/26); [Apple Mac User Guide](https://support.apple.com/guide/mac-help/mchle37ec855/mac) (S)

### Inferences
- (I) Screens to capture per visitor, in order:
  1. Week view, top: weekly total, daily average, change against last week, per-day bar chart with category colours.
  2. Scroll down in Week view: Most Used (apps, with a categories toggle).
  3. Pickups: total, daily average, First Used After Pickup.
  4. Notifications: total and per app.
  5. Optionally, the same in Day view for an hourly profile (when they use the phone).
  6. Swipe back up to 3 weeks for trends.

  That is about 6 to 10 screenshots for about four weeks of aggregate data.
- (I) For "Your 2026, unwrapped", a booth flow of "upload or AirDrop 2 to 4 screenshots, then OCR, then story" would get far more data than one typed daily average. It could be done fully on the booth device with visitor consent and immediate deletion. Screenshots carry app names, which are personal data under GDPR. Process locally, don't store, and get explicit consent.
- (I) **Overall ranking of developer-free paths:**

| Path | Granularity | History | Who can do it | Reliability / risk |
|---|---|---|---|---|
| Settings UI read-off or screenshots (iPhone or Mac pane) | Daily and weekly totals, per app and category, pickups, notifications, hourly bars | About 4 weeks | Anyone | High availability; manual or OCR; iOS 27 layout to check |
| Shortcuts "Get App & Website Data" (iOS 26+) | Probably per-app daily totals as data (unverified) | About 4 weeks (inference) | Anyone with Shortcuts | Undocumented output; contested; test first |
| Shortcuts App-opened/closed logger | Per-app open and close timestamps for selected apps | Forward only | Anyone | Banners, overlay bug, failures when locked |
| Mac + FDA + Biome App.InFocus parser (aw-import-screentime, nichtlegacy) | **Per-session events with timestamps**, per device | About 28 days, then forward if run continuously | Mac owners with Share Across Devices | Works on macOS 27 per one repo; sync can stall; private formats |
| Mac + FDA + RMAdminStore / knowledgeC scripts, or Timing (paid) | Hourly aggregates, pickups, notifications (RMAdminStore); sessions (Timing) | About 4 weeks | Mac owners | Schema may have changed in the 27 re-architecture; knowledgeC likely Mac-only now |
| sysdiagnose, then PowerLog PLSQL | Per-app screen-on and background seconds per period (if still present) | Days | Technically confident users | Huge, sensitive archive; current contents unverified |
| Finder/iTunes backup (encrypted or not) + iMazing / iBackup Viewer / iLEAPP | None for Screen Time | n/a | Anyone | Screen Time DBs are not in backups |
| Forensic FFS (Cellebrite, AXIOM/GrayKey) | Everything: hourly aggregates, Biome events, months for some streams | 4+ weeks | Law enforcement and labs only | Not accessible or affordable for students |
| privacy.apple.com (GDPR) | No Screen Time | n/a | Anyone | Apple has no readable copy (end-to-end encrypted) |

### Gaps
- I did not check whether the iOS 27 Screen Time layout keeps pickups and notifications on screen. This needs one test device.
- I found no published study protocol that uses Screen Time screenshots plus OCR (accuracy figures). This was outside the searched sources.
