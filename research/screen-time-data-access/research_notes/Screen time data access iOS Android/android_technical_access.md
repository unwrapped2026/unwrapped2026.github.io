# Android screen time and app-usage logs: technical and developer routes (state as of 9 December 2026)

Labels used on every claim: **[verified]** = I opened the source and read the passage; **[snippet]** = taken from a web-search result summary, page not opened; **[single report]** = one forum post, vendor note or user report; **[inference]** = my own reasoning or training knowledge, not checked against a source in this session. AOSP quotes refer to the `refs/heads/main` branch of `platform/frameworks/base` as fetched on 9 Dec 2026, which may be ahead of what ships on a given phone.

Platform state on 9 Dec 2026: Android 17 (API 37) is the current major release; QPR1 = SDK 37.1, QPR2 = SDK 37.2, pushed to AOSP and Pixels on 3 Dec 2026 **[verified]** ([Android Developers Blog, 3 Dec 2026](https://developer.android.com/blog/posts/android-17-qpr-2-is-live-in-aosp)). Android 17 went stable on 16 June 2026 **[snippet]** ([Android Authority](https://androidauthority.com/android-17-release-date-3639790)). Android 18 (API 38) Beta 1 was released on 4 Dec 2026, platform stability targeted for February 2027, and Q2 2027 is the only release with planned app-breaking changes **[verified]** ([Android Developers Blog, 4 Dec 2026](https://developer.android.com/blog/posts/the-first-beta-of-android-18)).

## 1. UsageStatsManager and UsageEvents: what the API yields, which events exist, how to compute screen time and unlocks, and why totals differ from Digital Wellbeing

### Takeaway
With the special "Usage access" permission a normal app can read per-app aggregates (`queryUsageStats`, foreground and visible time, last used) and a raw per-event log (`queryEvents`) that includes activity resume/pause/stop, screen interactive/non-interactive, keyguard shown/hidden, foreground-service start/stop, shutdown/startup and standby-bucket changes, each with a millisecond timestamp, package and class. Screen-on time and unlocks must be computed from SCREEN_* and KEYGUARD_* events (or pre-aggregated via `queryEventStats`). Several useful system fields (launch count, task root, instance ID, notification channel) are hidden, and the only new "app usage duration" API (Android 17 QPR2) is restricted to privileged role holders.

### Cited Findings
**API surface (public)**
- `UsageStatsManager` aggregates usage into days, weeks, months and years; "A request for data in the middle of a time interval will include that interval." Most methods need `android.permission.PACKAGE_USAGE_STATS`, which the user grants in Settings (`Settings.ACTION_USAGE_ACCESS_SETTINGS`); methods returning only the caller's own data (`getAppStandbyBucket()`, `queryEventsForSelf()`) need no permission **[verified]** ([UsageStatsManager reference](https://developer.android.com/reference/android/app/usage/UsageStatsManager)).
- Public methods: `queryUsageStats(intervalType, begin, end)`, `queryAndAggregateUsageStats(begin, end)` (best interval, merged, keyed by package), `queryEvents(begin, end)`, `queryEvents(UsageEventsQuery)`, `queryEventsForSelf`, `queryEventStats`, `queryConfigurations`, `isAppInactive`, `getAppStandbyBucket`, and the new `queryAppUsageDuration(AppUsageDurationQuery)` **[verified]** ([UsageStatsManager reference](https://developer.android.com/reference/android/app/usage/UsageStatsManager)).
- Interval constants: `INTERVAL_DAILY`=0, `INTERVAL_WEEKLY`=1, `INTERVAL_MONTHLY`=2, `INTERVAL_YEARLY`=3, `INTERVAL_BEST`=4 **[verified]** (same page).
- `queryUsageStats`: "The begin and end times of the time range may be expanded to the nearest whole interval period." Since Android R (11) all query methods return `null` while the user is not unlocked **[verified]** (same page).
- `queryEvents(long, long)`: "Events are only kept by the system for a few days." The reference page currently shows this overload as "Deprecated in API level 10000" (the placeholder for an unreleased SDK) **[verified]** (same page).
- `queryEventStats` aggregates exactly four event types: SCREEN_INTERACTIVE, SCREEN_NON_INTERACTIVE, KEYGUARD_SHOWN, KEYGUARD_HIDDEN **[verified]** (same page).
- `UsageStats` public getters: `getTotalTimeInForeground()` ("the user is actively interacting with the app"), `getTotalTimeVisible()` ("An app may be visible but not considered foreground ... visible time includes time in the foreground"), `getLastTimeUsed()`, `getLastTimeVisible()`, `getTotalTimeForegroundServiceUsed()`, `getLastTimeForegroundServiceUsed()`, `getFirstTimeStamp()`, `getLastTimeStamp()`, `getPackageName()`. There is no public launch-count getter **[verified]** ([UsageStats reference](https://developer.android.com/reference/android/app/usage/UsageStats)).
- `UsageEventsQuery.Builder(begin, end)` with `setEventTypes(int...)` and `setPackageNames(String...)`; the allowed event types are only the public ones (NONE, ACTIVITY_RESUMED/PAUSED/STOPPED, CONFIGURATION_CHANGE, USER_INTERACTION, SHORTCUT_INVOCATION, STANDBY_BUCKET_CHANGED, SCREEN_INTERACTIVE/NON_INTERACTIVE, KEYGUARD_SHOWN/HIDDEN, FOREGROUND_SERVICE_START/STOP, DEVICE_SHUTDOWN/STARTUP) **[verified]** ([UsageEventsQuery.Builder reference](https://developer.android.com/reference/android/app/usage/UsageEventsQuery.Builder)).
- New in the Android 17 QPR2 cycle: `AppUsageDuration`, `AppUsageDurationQuery`, `AppUsageDurationQuery.Builder` appear as added classes in the API diff "37.1 to c-2-beta2" **[verified]** ([API diff, android.app.usage](https://developer.android.com/sdk/api_diff/c-2-beta2/changes/pkg_android.app.usage)). `queryAppUsageDuration` returns per-app usage "pre-aggregated internally into calendar-aligned boundaries (e.g., for INTERVAL_DAILY, a day is defined as midnight to midnight local time)", only for the past 30 days, and requires `Manifest.permission.QUERY_APP_USAGE` **[verified]** ([UsageStatsManager reference](https://developer.android.com/reference/android/app/usage/UsageStatsManager); [AppUsageDurationQuery](https://developer.android.com/reference/android/app/usage/AppUsageDurationQuery)). `QUERY_APP_USAGE` has protection level `internal|role` **[verified]** ([Manifest.permission](https://developer.android.com/reference/android/Manifest.permission#QUERY_APP_USAGE)).
- `PACKAGE_USAGE_STATS` protection level: `signature|privileged|development|appop|retailDemo` **[verified]** ([Manifest.permission](https://developer.android.com/reference/android/Manifest.permission#PACKAGE_USAGE_STATS)).

**Event types (public reference)**
- Public constants and values: NONE 0, ACTIVITY_RESUMED 1 (MOVE_TO_FOREGROUND, deprecated API 29), ACTIVITY_PAUSED 2 (MOVE_TO_BACKGROUND, deprecated API 29), CONFIGURATION_CHANGE 5, USER_INTERACTION 7, SHORTCUT_INVOCATION 8, STANDBY_BUCKET_CHANGED 11, SCREEN_INTERACTIVE 15, SCREEN_NON_INTERACTIVE 16, KEYGUARD_SHOWN 17, KEYGUARD_HIDDEN 18, FOREGROUND_SERVICE_START 19, FOREGROUND_SERVICE_STOP 20, ACTIVITY_STOPPED 23, DEVICE_SHUTDOWN 26, DEVICE_STARTUP 27 **[verified]** ([UsageEvents.Event reference](https://developer.android.com/reference/android/app/usage/UsageEvents.Event)).
- Semantics quoted from the reference: ACTIVITY_RESUMED/PAUSED are reported per activity ("If a package has multiple activities, this event is reported for each activity"); SCREEN_INTERACTIVE means "turned on for full user interaction, not ambient display"; SCREEN_NON_INTERACTIVE includes ambient display; KEYGUARD_SHOWN fires "whether or not the screen is off"; KEYGUARD_HIDDEN "typically happens when the user unlocks their phone after turning it on" **[verified]** (same page).
- DEVICE_SHUTDOWN: its timestamp "is actually the last time UsageStats database is persisted before the actual shutdown"; "any open events without matching close events between DEVICE_SHUTDOWN and DEVICE_STARTUP should be ignored because the closing time is unknown" **[verified]** (same page).
- Public `Event` getters: `getPackageName`, `getClassName` (may be null), `getTimeStamp` (ms since epoch), `getEventType`, `getAppStandbyBucket`, `getConfiguration`, `getShortcutId`, `getExtras` (USER_INTERACTION only, with EXTRA_EVENT_CATEGORY / EXTRA_EVENT_ACTION) **[verified]** (same page). `getExtras()` is a `@FlaggedApi` gated by `FLAG_USER_INTERACTION_TYPE_API` **[verified]** ([AOSP UsageEvents.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/app/usage/UsageEvents.java)).

**Event types (hidden / system-only, AOSP source)**
- Hidden constants: END_OF_DAY 3, CONTINUE_PREVIOUS_DAY 4, SYSTEM_INTERACTION 6 (@SystemApi), CHOOSER_ACTION 9, NOTIFICATION_SEEN 10 (@SystemApi), NOTIFICATION_INTERRUPTION 12 (@SystemApi, "App posted an interruptive (visual or audible) notification"), SLICE_PINNED_PRIV 13, SLICE_PINNED 14, CONTINUING_FOREGROUND_SERVICE 21, ROLLOVER_FOREGROUND_SERVICE 22, ACTIVITY_DESTROYED 24, FLUSH_TO_DISK 25, USER_UNLOCKED 28, USER_STOPPED 29, LOCUS_ID_SET 30, APP_COMPONENT_USED 31 (= MAX_EVENT_TYPE) **[verified]** ([AOSP UsageEvents.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/app/usage/UsageEvents.java)).
- Hidden per-event fields/getters: `getInstanceId()` (unique per activity), `getTaskRootPackageName()`, `getTaskRootClassName()`, `getNotificationChannelId()`, `isInstantApp()` are `@SystemApi @hide`; `getLocusId()`, `getStandbyReason()` are `@hide` **[verified]** (same file).
- Server-side filtering of `queryEvents` results per caller: SHORTCUT_INVOCATION hidden unless the caller has shortcut-host permission; LOCUS_ID_SET hidden unless `ACCESS_LOCUS_ID_USAGE_STATS`; NOTIFICATION_SEEN and NOTIFICATION_INTERRUPTION "obfuscated" unless the caller holds `MANAGE_NOTIFICATIONS`; instant apps obfuscated unless the caller can access instant apps **[verified]** ([AOSP UsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UsageStatsService.java); [UserUsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UserUsageStatsService.java)).
- The obfuscation only replaces the notification channel ID with `"unknown_channel_id"`; package name, event type and timestamp are copied unchanged **[verified]** ([AOSP UsageEvents.java, getObfuscatedNotificationEvent](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/app/usage/UsageEvents.java)).
- `queryEvents` reads from the daily interval files only, and rejects event types outside NONE..MAX_EVENT_TYPE **[verified]** ([AOSP UserUsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UserUsageStatsService.java)).

**Computing usage measures**
- Parry and Toth (2025), "Extracting meaningful measures of smartphone usage from Android event log data: A methodological primer", *Computational Communication Research* 7(1), 1-32, doi:10.5117/CCR2025.1.8.PARR, define glances, sessions and app episodes and give a step-by-step extraction procedure with pseudo-code and R code **[verified, abstract only]** ([VU research portal](https://research.vu.nl/en/publications/extracting-meaningful-measures-of-smartphone-usage-from-android-e/)).
- ALEAPP's parser notes warn that "KEYGUARD_HIDDEN does not by itself establish a user action" and that SCREEN_INTERACTIVE "does not record keyguard (lock) state" **[verified]** ([ALEAPP wellbeing.py and usagestats.py, fetched via GitHub API](https://github.com/abrignoni/ALEAPP/tree/main/scripts/artifacts)).

**Why totals differ from Digital Wellbeing**
- Interval expansion in `queryUsageStats` ("may be expanded to the nearest whole interval period") and the foreground vs. visible distinction are documented sources of mismatch **[verified]** ([UsageStatsManager](https://developer.android.com/reference/android/app/usage/UsageStatsManager); [UsageStats](https://developer.android.com/reference/android/app/usage/UsageStats)).
- User reports of mismatches between battery-settings screen time and Digital Wellbeing on Pixel, and Samsung users saying Digital Wellbeing "only measures the time spent in apps" **[single report]** ([Android Central forum](https://forums.androidcentral.com/threads/inconsistent-screen-time-information.1063581); [Samsung Community](https://r2.community.samsung.com/t5/Tech-Talk/Their-data-do-not-match/m-p/16775134/highlight/true)). No authoritative Google explanation was found.

### Inferences
- **The classic aggregates are probably not midnight-aligned.** The new QPR2 API explicitly advertises "calendar-aligned boundaries (midnight to midnight local time)", which implies the classic `queryUsageStats` buckets are not. My reading of AOSP (not re-verified this session) is that a daily interval begins at the moment the previous one rolled over and expires `beginTime + 1 day`, so "daily" buckets drift from local midnight; weekly/monthly/yearly buckets likewise start when they were created. For a Wrapped-style "per calendar day" story, compute days yourself from raw events and only use buckets for coarse totals. **[inference]**
- **Recipe for per-app foreground time from events:** sort events by timestamp; per (package, class) open a session on ACTIVITY_RESUMED (1) and close it on the next ACTIVITY_PAUSED (2) or ACTIVITY_STOPPED (23) for the same activity; additionally force-close all open sessions at SCREEN_NON_INTERACTIVE (16) and DEVICE_SHUTDOWN (26) and discard sessions left open across a SHUTDOWN/STARTUP gap (per the docs). Clip sessions at local midnight to assign them to calendar days. Exclude the launcher (resolve the default HOME package) and `com.android.systemui` if you want numbers close to Digital Wellbeing. **[inference]**
- **Screen-on time:** sum SCREEN_INTERACTIVE (15) to next SCREEN_NON_INTERACTIVE (16) intervals; `queryEventStats(INTERVAL_DAILY, ...)` returns the same as pre-aggregated `count` and `totalTime` per bucket (subject to the bucket-alignment caveat). **[inference]**
- **Unlocks:** count KEYGUARD_HIDDEN (18), ideally only those that follow a SCREEN_INTERACTIVE within a few seconds; devices with no lock screen, Smart Lock or face unlock can produce misleading counts, so label the metric "unlocks (approx.)". **[inference]**
- **Notifications:** a third-party app with usage access likely still receives NOTIFICATION_INTERRUPTION (type 12) events with real package names, because the AOSP obfuscation only blanks the channel ID. Type 12 is hidden, so it cannot be requested through `UsageEventsQuery.setEventTypes`, only seen in unfiltered `queryEvents(begin, end)` results. Verify on a real Android 15-17 device before relying on it. **[inference]**
- **Pickups/glances/sessions** (Parry and Toth style): session = SCREEN_INTERACTIVE..SCREEN_NON_INTERACTIVE; a glance = a session with no app episode (only lock screen/notifications). **[inference]**
- **Reasons Digital Wellbeing differs** (best guesses): it computes from its own event database with its own exclusions (launcher, system UI, possibly PiP/visible-only apps), it uses local calendar days, it may count notifications from NOTIFICATION_INTERRUPTION with full privileges, and OEMs (Samsung) run their own implementation (`com.samsung.android.forest`). **[inference]**
- Minimal Kotlin sketch (untested) **[inference]**:

```kotlin
val usm = getSystemService(UsageStatsManager::class.java)
val now = System.currentTimeMillis(); val day = 86_400_000L
// Aggregates: yearly buckets (~2 years kept), monthly (~6 months)
usm.queryUsageStats(UsageStatsManager.INTERVAL_YEARLY, now - 730 * day, now)
   .forEach { s -> println("${s.packageName},${s.firstTimeStamp},${s.lastTimeStamp},${s.totalTimeInForeground},${s.totalTimeVisible},${s.lastTimeUsed}") }
// Raw events: ~10 days kept
val events = usm.queryEvents(now - 11 * day, now)   // or queryEvents(UsageEventsQuery) on API 35+
val e = UsageEvents.Event()
while (events.hasNextEvent()) { events.getNextEvent(e)
    println("${e.timeStamp},${e.eventType},${e.packageName},${e.className}") }
// Screen/keyguard aggregates
usm.queryEventStats(UsageStatsManager.INTERVAL_DAILY, now - 11 * day, now)
   .forEach { es -> println("${es.eventType},${es.firstTimeStamp},${es.count},${es.totalTime}") }
```

### Gaps
- I did not find the API level in which `UsageEventsQuery`/`queryEvents(UsageEventsQuery)` was added on the fetched pages (my training knowledge says API 35, Android 15; unverified), nor the API level of `Event.getExtras()`.
- Which Android release will actually deprecate `queryEvents(long, long)` ("API level 10000" placeholder) is not stated; likely Android 18, unconfirmed.
- No authoritative Google documentation explains Digital Wellbeing's computation rules or exclusions.
- Not verified on a device whether NOTIFICATION_INTERRUPTION events reach third-party callers on Android 15-17.

## 2. Retention: how much raw-event and aggregate history the system keeps

### Takeaway
AOSP keeps 10 days of daily files (which are the only files containing raw events), 4 weeks of weekly, 6 months of monthly and 2 years of yearly aggregates; the developer docs only say events are kept "for a few days". Root access does not extend this window, and apps' data is purged when they are uninstalled. The only way to build a longer per-event log is to install a collector early and copy events out continuously.

### Cited Findings
- `UsageStatsDatabase.prune()` on AOSP main: "prune all files older than 2 years in the yearly directory" (`addYears(-2)`), "older than 6 months in the monthly directory" (`addMonths(-6)`), "older than 4 weeks in the weekly directory" (`addWeeks(-4)`), and daily files older than 10 days (`addDays(-10)`; the code comment wrongly says "weekly directory") **[verified]** ([AOSP UsageStatsDatabase.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UsageStatsDatabase.java)).
- Chooser counts are kept for `SELECTION_LOG_RETENTION_LEN`, read from system property `ro.usagestats.chooser.retention`, default 14 days **[verified]** (same file).
- `MAX_FILES_PER_INTERVAL_TYPE = {100, 50, 12, 10}` caps files per interval during indexing **[verified]** (same file).
- Pruning runs at each rollover (`rolloverStats()` calls `mDatabase.prune(currentTimeMillis)`); data of uninstalled packages is removed by `pruneUninstalledPackagesData()` **[verified]** ([AOSP UserUsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UserUsageStatsService.java)).
- Raw events have no separate retention rule; they live inside interval files and age out with them **[verified]** (UsageStatsDatabase.java). `queryEvents` reads only daily files **[verified]** (UserUsageStatsService.java). On an Android 15 emulator image, ALEAPP found event-log rows "in the daily folder only" while package/configuration aggregates appear in all four interval folders **[verified]** ([ALEAPP usagestats.py notes](https://github.com/abrignoni/ALEAPP/blob/main/scripts/artifacts/usagestats.py)).
- Official docs: "Events are only kept by the system for a few days" (no number) **[verified]** ([UsageStatsManager](https://developer.android.com/reference/android/app/usage/UsageStatsManager)).
- The new role-only `queryAppUsageDuration` is limited to the past 30 days **[verified]** ([AppUsageDurationQuery](https://developer.android.com/reference/android/app/usage/AppUsageDurationQuery)).
- The open-source app UsageDirectPlus states it can provide "usage statistics from up to ten days before installation", consistent with the 10-day daily retention **[verified]** ([F-Droid UsageDirectPlus](https://f-droid.org/packages/aah.mozart.usagedirectplus/)).
- Conflicting secondary source: a 2026 DFIR blog claims daily files hold "about 7 days", weekly "about the last month", monthly "six months or more" **[verified that the blog says this]** ([Andrea Fortuna, 23 Apr 2026](https://andreafortuna.org/2026/04/23/android-pattern-of-life-hidden-artifacts-reconstruct-daily-routine/)); this contradicts the AOSP 10-day value for daily files.

### Inferences
- For "Your 2026, unwrapped" on a visitor's phone in December 2026: per-day timelines and unlock counts are only available for roughly the last 10 days; per-app totals by month for roughly the last 6 months (about June to December 2026); and per-app totals for the most recent one or two yearly buckets (which are probably not calendar-year aligned). A true January-to-December per-day story is impossible without a logger installed since January. **[inference]**
- Apps uninstalled during the year disappear from all buckets, so a "your forgotten apps" slide cannot be built from usage stats. **[inference]**
- The 10 days / 4 weeks / 6 months / 2 years values have, to my knowledge, been unchanged since Android 5; I did not verify older branches in this session. OEMs could change them. **[inference]**

### Gaps
- No OEM-specific retention values (Samsung One UI, Xiaomi HyperOS) were found.
- I did not verify in the source whether interval boundaries are calendar-aligned for the classic buckets.

## 3. Permission flow, Google Play policy, sideloading, and version differences (Android 13 to 17, plus 18 beta)

### Takeaway
Usage access is an app-op ("special app access") the user toggles in Settings; there is no runtime dialog. Play's sensitive-permission policy page has no PACKAGE_USAGE_STATS-specific declaration (unlike Accessibility and QUERY_ALL_PACKAGES). For sideloaded APKs, Android 15 added usage access to "restricted settings", so a study APK installed from a browser or file manager needs the extra "Allow restricted settings" step; ADB-based granting avoids the UI. From January 2027 Android developer verification starts rolling out globally to all install sources, so a sideloaded study APK should be registered (free limited-distribution accounts allow up to 50 devices).

### Cited Findings
- Declaring `PACKAGE_USAGE_STATS` "implies intention to use the API and the user of the device still needs to grant permission through the Settings application", see `Settings.ACTION_USAGE_ACCESS_SETTINGS` **[verified]** ([UsageStatsManager](https://developer.android.com/reference/android/app/usage/UsageStatsManager)). Protection level includes `appop` **[verified]** ([Manifest.permission](https://developer.android.com/reference/android/Manifest.permission#PACKAGE_USAGE_STATS)).
- Restricted settings: Android 13 restricted accessibility and notification-listener access for sideloaded apps; Android 15 extended restricted settings to device admin, display over other apps, **usage access**, the dialer and SMS roles and SMS runtime permissions; apps installed via the session-based install API (app stores) are not restricted; the CDD requires a way to allow a restricted setting from the app info page; restricted settings must be on by default on Android 15 devices **[verified]** ([Android Authority, 12 Sep 2024](https://www.androidauthority.com/android-15-restricted-settings-sideloading-3481098/)).
- AdGuard's support page confirms that on Android 15 "App usage access" requires the extra restricted-settings permission and notes a different menu path on Samsung One UI 7 **[snippet]** ([AdGuard KB](https://adguard.com/kb/adguard-for-android/solving-problems/extending-restricted-settings/)).
- ADB grant: `adb shell appops set <package> GET_USAGE_STATS allow` is documented by an MDM vendor as the way to enable Usage Access without the Settings UI **[single report]** ([Hexnode docs](https://www.hexnode.com/mobile-device-management/help/grant-permissions-for-hexnode-apps-using-android-debug-bridge-adb.md)); a SOTI forum thread shows `adb shell pm grant <pkg> android.permission.PACKAGE_USAGE_STATS` on Samsung, and another user reports scripted grants not working on some OEMs **[single report]** ([SOTI forum](https://pulse.soti.net/community/thread/3486e93e-d9f9-4234-b1ee-1590d2593787)).
- Google Play "Permissions and APIs that Access Sensitive Information" page: no mention of PACKAGE_USAGE_STATS or usage access (only "App usage tracking" as a VpnService exception); AccessibilityService use requires a Play Console declaration and demo video unless `isAccessibilityTool`; QUERY_ALL_PACKAGES only for apps whose core purpose needs broad visibility; upcoming policy changes effective 27 Jan, 14 Apr and 25 Aug 2027 **[verified]** ([Play policy 9888170](https://support.google.com/googleplay/android-developer/answer/9888170?hl=en)).
- Android developer verification: live since 30 Sep 2026 in Brazil, Indonesia, Singapore, Thailand; "global rollout will begin in January 2027", gradually covering "all installation sources on certified Android devices over several months"; free "limited distribution accounts" for students and hobbyists, now up to 50 authorized devices; an "advanced flow" lets experienced users install unregistered apps **[verified]** ([Android Developers Blog, 19 Nov 2026](https://developer.android.com/blog/posts/android-developer-verification-2027)).
- Android 17 QPR2: installing non-store apps (`REQUEST_INSTALL_PACKAGES`) now shows an inline "Only this time / Always allow / Don't allow" prompt instead of a trip to Settings **[verified]** ([Android 17 QPR2 blog](https://developer.android.com/blog/posts/android-17-qpr-2-is-live-in-aosp)).
- Android 17 QPR2 adds `queryAppUsageDuration` gated by `QUERY_APP_USAGE` (`internal|role`) **[verified]** (see section 1).
- Android 18 Beta 1 introduces per-process soft memory limits for processes running a service without visible UI, explicitly including most foreground-service types and `NotificationListenerService`; crossing the limit triggers reclaim, not termination **[verified]** ([Android 18 Beta 1 blog](https://developer.android.com/blog/posts/the-first-beta-of-android-18)).

### Inferences
- **Permission check and request (Kotlin, untested):**

```kotlin
val ops = getSystemService(AppOpsManager::class.java)
val mode = ops.unsafeCheckOpNoThrow(AppOpsManager.OPSTR_GET_USAGE_STATS, Process.myUid(), packageName)
if (mode != AppOpsManager.MODE_ALLOWED) startActivity(Intent(Settings.ACTION_USAGE_ACCESS_SETTINGS))
// Manifest: <uses-permission android:name="android.permission.PACKAGE_USAGE_STATS" tools:ignore="ProtectedPermissions"/>
```
  **[inference]**
- **Sideloaded study APK on Android 15-17:** installing from Chrome/Files marks the app as a local-file install, so the Usage access toggle is greyed out until the user opens App info, taps the overflow menu and chooses "Allow restricted settings" (exact wording/menu varies by OEM). Installing via `adb install` (session-based) or via a store app is, to my knowledge, not restricted. **[inference]**
- **Play distribution:** because Play has no dedicated declaration for usage access, a Play-listed screen-time app mostly faces the general User Data policy (prominent disclosure, Data safety form) plus QUERY_ALL_PACKAGES scrutiny if it wants names/icons of every installed app; using `<queries>` or deriving labels only for packages that appear in usage stats is the safer design. **[inference]**
- **Exhibition implication (Austria, 2027):** once verification reaches Austria (rollout "over several months" from January 2027), an unregistered APK may trigger warnings or need the advanced flow on visitors' certified phones; registering the app under a limited-distribution account (max 50 devices) or a full developer account avoids that. Whether ADB installs stay exempt is not stated in the post. **[inference]**
- **Version table (summary)** **[inference built from the cited findings]**:
  - Android 13 (API 33): restricted settings for accessibility + notification listener (sideloaded apps).
  - Android 14 (API 34): no usage-stats-specific change found.
  - Android 15 (API 35): restricted settings extended to usage access, overlay, device admin; `UsageEventsQuery` (API level unverified).
  - Android 16 (API 36): Advanced Protection Mode introduced (see section 6); no usage-stats change found.
  - Android 17 (API 37; QPR1 37.1; QPR2 37.2): AAPM blocks non-accessibility-tool accessibility services; QPR2 adds role-only `queryAppUsageDuration`; idle NotificationListenerService freezing.
  - Android 18 (API 38, beta): soft memory limits for background services and NLS; `queryEvents(long,long)` apparently heading for deprecation.

### Gaps
- No source found that describes any Android 16 or Android 17 change to restricted settings for usage access specifically.
- No official confirmation of whether `adb install`-ed apps are exempt from restricted settings or from developer verification.
- Which role holds `QUERY_APP_USAGE` (e.g. a system wellbeing role) is not documented on the pages fetched.
- Whether Play requires a declaration form for PACKAGE_USAGE_STATS in the Play Console (outside the policy page) was not confirmed.

## 4. ADB without root: dumpsys usagestats, cmd usagestats, batterystats, bugreport

### Takeaway
`adb shell dumpsys usagestats` gives the last 24 hours of events plus current in-memory aggregates, but the much richer and lesser-known `adb shell dumpsys usagestats file <user> [daily|weekly|monthly|yearly]` prints every on-disk usage-stats file including all raw events, i.e. the full 10-day event log and all retained aggregates, plus app launch counts that the public API hides. This is the richest no-root route; it needs USB debugging and an unlocked user. `--checkin` has a side effect (marks daily files as checked in). `batterystats` adds screen-on and interactive time since last charge.

### Cited Findings
- `dumpsys usagestats` arguments handled in `UsageStatsService.dump()`: `--checkin`, `-c` (compact), `flush` ("Flushed stats to disk."), `is-app-standby-enabled`, `apptimelimit`, `file`, `database-info`, `stats-directory`, `mappings` (these four take a user ID and reject unknown or locked users), `appstandby`, `broadcast-response-stats`, `app-component-usage`; any other non-dash argument is treated as a package filter. No `--proto` option was found **[verified]** ([AOSP UsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UsageStatsService.java)).
- Default dump: events of the last 24 hours (`yesterday.addDays(-1)`), printed only when not compact; per event: time, type, package, plus class, config, shortcutId, standby bucket and reason, instanceId (for RESUMED/PAUSED/STOPPED), taskRootPackage/taskRootClass, notification channelId, USER_INTERACTION extras, and flags in hex. Per package in each interval: `totalTimeUsed`, `lastTimeUsed`, `totalTimeVisible`, `lastTimeVisible`, `lastTimeComponentUsed`, `totalTimeFS`, `lastTimeFS`, `appLaunchCount`, plus `ChooserCounts`. "event aggregations" (only without a package filter) print `screen-interactive`, `screen-non-interactive`, `keyguard-shown`, `keyguard-hidden` as "label: Nx for duration" **[verified]** ([AOSP UserUsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UserUsageStatsService.java)).
- An older AOSP commit introduced "the last 24 hours of events will be dumped rather than the events since the arbitrary time point" with second-level timestamps **[snippet]** ([/e/OS mirror of AOSP commit](https://gitlab.e.foundation/e/os/android_frameworks_base/-/commit/06e4940237e51d04aa196dc74016a6f9b35e38c3)).
- `dumpFile()`: with no extra args "dump all files for every interval for specified user"; `args[0]` = interval name (`daily`, `weekly`, `monthly`, `yearly`) or index; optional `args[1]` = file name (begin timestamp). Each file is printed via `printIntervalStats(ipw, stats, false, false, null)`, i.e. raw (non-pretty) times and **events included** **[verified]** ([AOSP UserUsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UserUsageStatsService.java)).
- `checkin()` processes daily files only, with events, and `checkinDailyFiles()` starts after the last file already carrying the checked-in suffix, then renames processed files with `CHECKED_IN_SUFFIX` **[verified]** ([UserUsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UserUsageStatsService.java); [UsageStatsDatabase.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UsageStatsDatabase.java)).
- `adb shell cmd usagestats` supports only `clear-last-used-timestamps PACKAGE [-u USER]`, `delete-package-data PACKAGE [-u USER]` ("Deletes all the usage stats for the given package") and `help` **[verified]** ([AOSP UsageStatsShellCommand.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UsageStatsShellCommand.java)).
- `adb shell dumpsys batterystats --charged <pkg>` reports usage since last charge, including "History of battery-related events"; `--checkin` gives CSV rows, where section `m` (Misc) contains `screen on time`, `interactive time` and others, `ua` user activity (other/button/touch), `br` screen brightness buckets, `dc` discharge with screen on/off; Battery Historian visualises it **[verified]** ([dumpsys docs](https://developer.android.com/tools/dumpsys)).
- `dumpsys` general syntax: `adb shell dumpsys [-t timeout] [--help | -l | --skip services | service [args] | -c | -h]` **[verified]** (same page).
- Open-source parser: `dgreen85/Android-Usagestats-Parser` (Python, stdlib only) parses `adb shell dumpsys usagestats > usagestats_full.txt` into per-app breakdowns with launch counts and CSV export; last push 27 Jan 2026, 16 stars **[verified]** ([GitHub](https://github.com/dgreen85/Android-Usagestats-Parser)).
- ALEAPP ships bugreport parsers including `bugreportUsageJobs.py`, `bugreportActivity.py`, `batterystats.py`, `batteryUsageStatsStore.py` **[verified]** ([ALEAPP scripts/artifacts](https://github.com/abrignoni/ALEAPP/tree/main/scripts/artifacts), repo pushed 8 Dec 2026).

### Inferences
- **Command set for the richest no-root pull** (phone unlocked, USB debugging authorised) **[inference, built on the verified source]**:

```bash
adb shell dumpsys usagestats flush                      # persist in-memory stats first
adb shell dumpsys usagestats database-info 0            # list daily/weekly/monthly/yearly files
adb shell dumpsys usagestats file 0 daily   > us_daily.txt    # ~10 days, raw events + per-app aggregates
adb shell dumpsys usagestats file 0 weekly  > us_weekly.txt   # ~4 weekly aggregates
adb shell dumpsys usagestats file 0 monthly > us_monthly.txt  # ~6 monthly aggregates
adb shell dumpsys usagestats file 0 yearly  > us_yearly.txt   # ~2 yearly aggregates
adb shell dumpsys usagestats > us_24h.txt               # human-readable last 24 h + event aggregations
adb shell dumpsys batterystats --checkin > batterystats.csv   # screen-on/interactive time since last charge
adb bugreport bugreport.zip                             # everything, slow, contains far more personal data
```
- `dumpsys usagestats file` (no user ID) should dump all unlocked users. Output timestamps from `file` are raw epoch milliseconds (prettyDates=false), which is convenient for parsing. Per-file event lists are the same events `queryEvents` returns, but with system-only fields (instanceId, taskRoot, launch counts, unobfuscated notification channel IDs and hidden types such as NOTIFICATION_INTERRUPTION 12, NOTIFICATION_SEEN 10, END_OF_DAY 3), because `dumpsys` runs with the shell's DUMP privilege rather than through the filtered app API. **[inference]**
- Avoid `--checkin` on visitors' phones: it renames files on the device (harmless to data, but it changes state other system consumers may rely on), and a second run returns nothing for already-checked-in days. Never run `cmd usagestats delete-package-data` or `clear-last-used-timestamps`. **[inference]**
- `dumpsys batterystats` only covers the period since the last full charge or stats reset (usually hours to a couple of days), so it is a cross-check, not a history source. **[inference]**
- ADB at an exhibition requires every visitor to enable Developer options and USB debugging and authorise a stranger's laptop; that is a high-friction, security-sensitive step and should be weighed against an installable app. Wireless debugging (Android 11+) removes the cable but not the trust problem. **[inference]**

### Gaps
- I did not verify a real device's `dumpsys usagestats file` output on Android 16/17 or OEM builds (Samsung may customise or restrict dumpsys output).
- I did not verify what `adb bugreport` includes from usagestats on current versions (full file dump vs. 24 h only).
- No maintained, well-tested open-source parser for the `file`/`--checkin` output was found; the Python parser above targets the default dump.

## 5. Root and forensic routes: on-disk usage stats, Digital Wellbeing databases, other artifacts

### Takeaway
With root (or a forensic full-file-system extraction) you can copy `/data/system_ce/<user>/usagestats/` (older: `/data/system/usagestats/<user>/`) with daily/weekly/monthly/yearly protobuf files, plus Google Digital Wellbeing's `app_usage` SQLite database and Samsung's `dwbCommon.db`. ALEAPP parses all of these. The system usage-stats store has the same retention as the API, so root mainly buys system-only fields and the wellbeing app databases, not a longer history; Digital Wellbeing's own retention is undocumented.

### Cited Findings
- On-disk layout (AOSP): directories `daily`, `weekly`, `monthly`, `yearly`; a `version` file (schema version and build fingerprint); a `mappings` file holding "obfuscated package-to-token mapping"; `backups` and `breadcrumb` used during migrations; files named by their begin timestamp (`Long.toString(stats.beginTime)`), checked-in files get a suffix **[verified]** ([AOSP UsageStatsDatabase.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UsageStatsDatabase.java)).
- Format versions: `DEFAULT_CURRENT_VERSION = 5`; version 4 written with `UsageStatsProto` (protobuf); version 5 obfuscates package names with tokens and writes `UsageStatsProtoV2`; versions 1-3 are XML and writing them now logs a WTF error; `BACKUP_VERSION = 4`; `KEEP_BACKUP_DIR = false` **[verified]** (same file).
- ALEAPP `usagestats.py` (last updated 8 Dec 2026) reads paths `*/system/usagestats/*` and `*/system_ce/*/usagestats*`, both XML and protobuf; stored times are offsets from the file's begin time; sample data includes Android 10, 13, 14, 15 and 16 images (e.g. Samsung A16 on Android 16: 13,885 rows; Pixel 7a on Android 14: 35,075 rows) **[verified]** ([ALEAPP usagestats.py](https://github.com/abrignoni/ALEAPP/blob/main/scripts/artifacts/usagestats.py)). `usagestatsVersion.py` reads `*/system_ce/*/usagestats/version` to recover the OS build **[verified]** ([ALEAPP usagestatsVersion.py](https://github.com/abrignoni/ALEAPP/blob/main/scripts/artifacts/usagestatsVersion.py)).
- Google Digital Wellbeing: ALEAPP reads `*/com.google.android.apps.wellbeing/databases/app_usage*`, tables `events` (type, timestamp, package_id) joined to `packages`, and `component_events` joined to `components`; stored event types observed: 1, 2, 12 (NOTIFICATION_INTERRUPTION), 18, 19, 20, 23, 26, 27; on 23 test images 152,577 event rows; `component_events` was present but empty on every image; last updated 26 Nov 2026 **[verified]** ([ALEAPP wellbeing.py](https://github.com/abrignoni/ALEAPP/blob/main/scripts/artifacts/wellbeing.py)).
- Samsung Digital Wellbeing: `*/com.samsung.android.forest/databases/dwbCommon.db`, table `usageEvents` (timeStamp, eventType, pkgName or pkgId joined to `foundPackages`), a `Logging` table with time-zone changes and app-timer log rows, app timers (`apptimer_schedule_table`); sample data includes an Android 16 Samsung A16 with 4,561 rows for user 0 **[verified]** ([ALEAPP swellbeing.py](https://github.com/abrignoni/ALEAPP/blob/main/scripts/artifacts/swellbeing.py)).
- Other usage-related artifacts ALEAPP parses: Google Device Health Services `com.google.android.apps.turbo/shared_prefs/app_usage_stats.xml` (per-package timestamp lists); Android System Intelligence `com.google.android.as/databases/reflection_gel_events.db`; `usage-history.xml`; Google Play Services screen-lock state history (`...DeviceStateSyncManager.xml`, added 26 Oct 2026); notification history protobufs `**/system_ce/*/notification_history/history/*` and the `notification_history_enabled` setting **[verified]** ([ALEAPP scripts/artifacts](https://github.com/abrignoni/ALEAPP/tree/main/scripts/artifacts)).
- Digital Wellbeing database retention: no authoritative figure found; Belkasoft says records keep only recent activity and vary by manufacturer; a Samsung community user says data about a week old is deleted; a low-quality consumer page claims 4 weeks **[snippet / single report]** ([Belkasoft](https://belkasoft.com/android-system-artifacts-forensic-analysis-of-application-usage); [Samsung Community](https://r2.community.samsung.com/t5/Galaxy-A/Why-does-the-Digital-Wellbeing-app-delete-the-data-that-is-one/m-p/11680287/highlight/true)).
- Conflicting/erroneous secondary source: the 2026 Andrea Fortuna blog places `dwbCommon.db` under the Google wellbeing package and labels event code 23 as "notification received" **[verified that the blog says this]** ([Andrea Fortuna](https://andreafortuna.org/2026/04/23/android-pattern-of-life-hidden-artifacts-reconstruct-daily-routine/)); ALEAPP's code instead ties `dwbCommon.db` to Samsung's `com.samsung.android.forest` and AOSP defines 23 as ACTIVITY_STOPPED **[verified]** (ALEAPP swellbeing.py; UsageEvents reference). The same blog mentions Samsung's "Rubin" store sometimes holding unlock events missing from `dwbCommon.db` **[verified that the blog says this; unconfirmed elsewhere]**.
- Commercial DFIR vendors (Cellebrite "I Beg to DFIR" episode 6, Magnet Forensics, Forensic Focus webinar) cover Digital Wellbeing/Screen Time artifacts **[snippet]** ([Cellebrite](https://cellebrite.com/en/series/beg-dfir/episode-6-nothing-to-see-here-i-beg-to-dfir-how-to-use-ios-screen-time-and-android-digital-wellbeing-apps-to-find-valuable-information/); [Forensic Focus](https://www.forensicfocus.com/webinars/ios-screentine-and-android-digital-wellbeing-apps/)).

### Inferences
- Root pull (own rooted test phone only) **[inference]**:

```bash
adb shell su -c 'tar -cf /sdcard/us.tar /data/system_ce/0/usagestats /data/data/com.google.android.apps.wellbeing/databases'
adb pull /sdcard/us.tar
# then: python3 aleapp.py -t fs -i <extracted_dir> -o <report_dir>
```
- The move of the store to credential-encrypted storage (`system_ce`) is consistent with the docs' "Starting from Android R ... null will be returned" when the user is locked; parsing v5 files needs the `mappings` file to turn tokens back into package names. **[inference]**
- Digital Wellbeing's `app_usage` database is the best candidate for history beyond the system's 10-day event window (it records notification interruptions and unlock-related keyguard events with full privileges), but its retention is unknown; test on a rooted Pixel before planning around it. **[inference]**
- Rooting a modern phone requires unlocking the bootloader, which wipes user data and is blocked on many carrier/Samsung models, so root is not a realistic route for exhibition visitors' phones; it is only useful for validating your parser on your own device. **[inference]**

### Gaps
- No primary source gives the retention period of Google's `app_usage` database or Samsung's `dwbCommon.db`.
- I did not confirm the Android version in which usagestats moved from `/data/system/usagestats` to `/data/system_ce/<user>/usagestats`, nor the exact version that introduced format v5 (my understanding: protobuf from Android 10, obfuscated v5 from Android 11; unverified).
- Commercial tool feature lists (Cellebrite, Magnet AXIOM, Oxygen) were not opened.

## 6. Accessibility service and notification listener as alternative loggers

### Takeaway
An AccessibilityService can log every window/screen change (package and activity/class), scrolls, clicks and on-screen text in real time, far finer than usage events, and a NotificationListenerService logs each notification posted/removed with package and timestamps. Both are now heavily restricted: restricted settings for sideloaded apps since Android 13, a Play declaration plus demo video for accessibility, and in Android 17 Advanced Protection Mode revokes accessibility access for any app not flagged as an accessibility tool. They only log from install onward, never retroactively.

### Cited Findings
- Android 13 restricted settings already covered accessibility and notification-listener access for sideloaded apps **[verified]** ([Android Authority](https://www.androidauthority.com/android-15-restricted-settings-sideloading-3481098/)).
- Play policy: apps whose core function directly supports people with disabilities may use `isAccessibilityTool`; others must meet prominent disclosure and consent requirements and "Provide a clear Play Console declaration and demo video if using AccessibilityService API"; prohibited to "Work around Android built-in platform security controls, privacy controls and notifications" **[verified]** ([Play policy 9888170](https://support.google.com/googleplay/android-developer/answer/9888170?hl=en)).
- Android 17 (first in Beta 2): with Advanced Protection Mode (introduced in Android 16) enabled, apps not declaring `isAccessibilityTool="true"` lose accessibility-service access, existing grants are revoked and cannot be re-granted while AAPM is on **[snippet, several outlets]** ([The Hacker News, Mar 2026](https://thehackernews.com/2026/03/android-17-blocks-non-accessibility.html); [Android Authority](https://www.androidauthority.com/android-17-beta-2-advanced-protection-mode-accessibility-apps-3648860); [Malwarebytes](https://www.malwarebytes.com/blog/mobile/2026/03/google-cracks-down-on-android-apps-abusing-accessibility)). Malwarebytes says it is live in Android 17.2 while others describe it as a beta feature **[snippet, conflicting on timing]**.
- Android 17 QPR2 introduced "idle NotificationListenerService freezing between notification events"; Android 18 Beta applies soft memory limits to processes hosting an NLS **[verified]** ([Android 18 Beta 1 blog](https://developer.android.com/blog/posts/the-first-beta-of-android-18)).
- ScreenLife Capture is a free, open-source Android app for collecting "screenomes" (periodic screenshots of screen content) for social-science research, piloted with 20 students over two weeks (Yee et al., *Behavior Research Methods*, 2023) **[snippet]** ([Springer BRM](https://link.springer.com/article/10.3758/s13428-022-02006-z); [author PDF](https://kwanhui.github.io/publications/2023-BRM-screenlife.pdf)).

### Inferences
- Accessibility events give: `TYPE_WINDOW_STATE_CHANGED` (package + class name of each new screen, so per-screen sequences such as "Instagram Reels vs. Feed" can be inferred from activity/fragment class names where apps expose them), `TYPE_VIEW_SCROLLED` (scroll counts as a proxy for doomscrolling), clicks, text changes and the full view tree. This is the only non-root route to "scrolling" metrics. **[inference]**
- A NotificationListenerService yields per-notification `postTime`, package, channel, category and removal reason, which is richer than NOTIFICATION_INTERRUPTION events; combined with usage events it allows "notifications received vs. opened" stories. **[inference]**
- For an exhibition where visitors arrive with their own phones, both services are useless retroactively (no history) and add heavy consent and policy burden; they suit a longitudinal study app installed weeks in advance. **[inference]**

### Gaps
- No primary Google documentation for the Android 17 AAPM accessibility change was opened; status in stable 17.0 vs. QPR releases is unclear.
- No Play policy text specific to NotificationListenerService was found on the sensitive-permissions page.

## 7. Open-source apps, libraries and research platforms that export usage data

### Takeaway
For a ready-made, maintained export on Android 15-17, the strongest open-source option is UsageDirectPlus (F-Droid, GPL-3.0, updated November 2026), which keeps a permanent session log, back-fills ~10 days at install and exports its database. AWARE is archived. Murmuras offers a free academic tier (Android, CSV export, servers in Germany). For ADB pulls, a small Python parser exists for `dumpsys usagestats`. Researchers processing event logs can follow the Parry and Toth (2025) primer.

### Cited Findings
- UsageDirectPlus (fork of usageDirect): daily screen time, app sessions with start/end, usage and unlock timelines, screen on/off and lock/unlock history, database export to a chosen folder (on demand or scheduled, optional GZIP); "keeps a permanent log"; statistics "from up to ten days before installation"; no internet permission; v0.9.3 added 9 Nov 2026; GPL-3.0-or-later; min Android 8.0; source at github.com/aahmozart/UsageDirectPlus **[verified]** ([F-Droid](https://f-droid.org/packages/aah.mozart.usagedirectplus/)).
- dgreen85/Android-Usagestats-Parser: Python, parses `adb shell dumpsys usagestats` output, no root, launch counts, year filter, CSV export; last push 27 Jan 2026 **[verified]** ([GitHub](https://github.com/dgreen85/Android-Usagestats-Parser)).
- AWARE Android client: repository archived, last push 18 Jun 2023; AWARE device_usage plugin (usage sessions from screen unlock to lock) archived, last push 29 Oct 2019 **[verified via GitHub API]** ([aware-client](https://github.com/denzilferreira/aware-client); [device_usage plugin](https://github.com/denzilferreira/com.aware.plugin.device_usage)).
- Murmuras: free for people affiliated with an academic institution; collects app sessions (which apps, how long, sequence), aggregated daily/hourly app and screen time, location, questionnaires; CSV export filterable by time and participant; "GDPR compliant", data stored in Germany; based on the Menthal framework (University of Bonn); in the free tier Murmuras may use aggregated pseudonymised data for its own studies; page dated 23 Apr 2021, Android only **[verified]** ([Murmuras blog](https://murmuras.com/en/blog/murmuras-free-version-for-students)).
- Small recent GitHub projects using UsageStatsManager (very low adoption, e.g. 20210717/ScreenTime pushed 6 Dec 2026, PaulRychkov/phone-focus pushed 5 Oct 2026) **[verified via GitHub search]** ([ScreenTime](https://github.com/20210717/ScreenTime); [phone-focus](https://github.com/PaulRychkov/phone-focus)).
- Other research tools mentioned in search results: the "Usage Logger" app with R scripts and Jupyter notebooks, and MART (Android logging; iOS via Screen Time data donation) **[snippet]** ([Springer BRM](https://link.springer.com/10.3758/s13428-021-01585-7)). GESIS Methods Hub has a tutorial "How to work with Android App Logging Data" **[snippet]** ([GESIS Methods Hub](https://methodshub.gesis.org/library/tutorials/How-to-work-with-Android-App-Logging-Data/1/)).
- Parry and Toth (2025) primer with R code for sessions, glances, app episodes **[verified, abstract]** ([VU research portal](https://research.vu.nl/en/publications/extracting-meaningful-measures-of-smartphone-usage-from-android-e/)).

### Inferences
- For the "Your 2026, unwrapped" prototype the most practical path is a small own Kotlin app (or a fork of UsageDirectPlus, GPL-3.0 obligations apply) that, on first launch, reads yearly/monthly aggregates and the last ~10 days of raw events, computes the Wrapped metrics on-device and hands them to the web story as JSON (QR code or local file), instead of visitors typing numbers. **[inference]**
- AWARE should not be used on Android 15-17 (archived, old target SDK; Play and restricted-settings changes postdate it). **[inference]**

### Gaps
- mobileDNA (Ghent University) could not be found in searches or on GitHub; its status is unknown.
- I did not test UsageDirectPlus on Android 16/17 or check its export schema (SQLite only, no CSV/JSON mentioned).
- ScreenLife Capture repository location and maintenance status were not verified.
- The Google `android/platform-samples` repo is active (pushed 3 Dec 2026), but I did not confirm it still contains a usage-stats sample (the old `android-AppUsageStatistics` sample repo now returns 404).

## 8. Health Connect, Google Fit and any official Digital Wellbeing API for third parties

### Takeaway
There is no screen-time or app-usage data type in Health Connect, and no public Digital Wellbeing export API; the only new platform API for app-usage durations (Android 17 QPR2) is limited to privileged role holders. Third-party developers must use UsageStatsManager.

### Cited Findings
- Health Connect data categories are Activity, Body Measurement, Cycle Tracking, Nutrition, Sleep, Vitals and Wellness (mindfulness); the full data-type table contains no screen-time, phone-usage or app-usage type **[verified]** ([Health Connect data types](https://developer.android.com/health-and-fitness/guides/health-connect/plan/data-types)).
- Health Connect read of data older than 30 days needs `READ_HEALTH_DATA_HISTORY` **[verified]** (same page).
- `queryAppUsageDuration` requires `QUERY_APP_USAGE` with protection level `internal|role` **[verified]** ([Manifest.permission](https://developer.android.com/reference/android/Manifest.permission#QUERY_APP_USAGE)).
- Android 18 Beta 1 adds `HealthConnectManager.ACTION_SHOW_HEALTH_PERMISSIONS` for in-app permission management (no usage data) **[verified]** ([Android 18 Beta 1 blog](https://developer.android.com/blog/posts/the-first-beta-of-android-18)).

### Inferences
- Google Fit's APIs were deprecated in favour of Health Connect (my training knowledge, not re-checked) and never carried screen time either. **[inference]**
- Users can see Digital Wellbeing dashboards and Google Takeout may contain some device-activity data, but that is an end-user route covered in the separate end-user notes, not a developer API. **[inference]**

### Gaps
- I found no documentation naming the role that receives `QUERY_APP_USAGE` or whether Google plans to open it to third parties.
- Google Fit API shutdown status in 2026 was not verified.
