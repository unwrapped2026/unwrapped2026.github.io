# Android end-user routes to view, save and export screen time / app-usage history (state: 9 Dec 2026)

Labels used on every claim: **[verified]** = I opened the source page myself; **[search summary]** = only seen via a search-engine summary or snippet of the named page (page itself not opened or it returned 403); **[forum]** = a single user or forum report; **[inference]** = my own reasoning, not stated by a source; **[recollection, unverified]** = from prior knowledge, not checked in this session. ADB / root routes are covered by another researcher and only mentioned in passing.

## 1. Google Digital Wellbeing (Pixel / stock Android 15-17): what it shows, how far back, export, sync, where it lives

### Takeaway
Digital Wellbeing shows daily screen time, per-app time, unlocks/"times opened" and notifications received, but Google documents no history length and no export, share, backup or account sync; the only "file" is a screenshot. The underlying Android usage database keeps per-day buckets for only 10 days, which matches the commonly reported roughly 10-day window.

### Cited Findings
- [verified] Google's Android help page: open Settings > Digital Wellbeing (turn on "Show icon in the app list" to get an app icon); first launch requires profile setup. The page says "The chart shows your device use today." Metrics listed: **Screen time** (which apps were on screen and for how long), **Times opened** (how often you unlocked the device and opened certain apps), **Notifications received** (how many and from which apps); tap an app for details. No hourly breakdown, no history length, no export/share/backup/sync is mentioned. A "Manage your data" item exists in the More menu during setup but is not explained. "Some of these steps may vary based on your device." — [Google Android Help 9346420](https://support.google.com/android/answer/9346420?hl=en)
- [verified] Pixel help page repeats the same three metrics and the "device use today" wording; again no history length, no storage/export/sync statement. — [Pixel Help 9137850](https://support.google.com/pixelphone/answer/9137850?hl=en)
- [verified] AOSP source, `UsageStatsDatabase.prune()`: daily usage files are deleted after **10 days** (`mCal.addDays(-10)`), weekly after **4 weeks**, monthly after **6 months**, yearly after **2 years**. This is the system store that Digital Wellbeing and third-party trackers read via the Usage Access permission. — [AOSP UsageStatsDatabase.java (GitHub mirror)](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/master/services/usage/java/com/android/server/usage/UsageStatsDatabase.java)
- [verified] Consistent with that: the F-Droid app UsageDirectPlus advertises "Reliable app usage statistics from up to ten days before the app was installed." — [F-Droid: UsageDirectPlus](https://f-droid.org/packages/aah.mozart.usagedirectplus/)
- [search summary] A Glasswire forum reply (third-party app, not Digital Wellbeing) says the API "can only show as much data as the phone itself allows"; a Pixel 5 user there reported 3+ months of history in Glasswire. — [Glasswire forum](https://forum.glasswire.com/t/google-pixel-only-shows-3-months-of-history/11667)
- [verified] Secondary guide (dsgreen.io, 26 Jan 2026): "Google doesn't provide an easy export button" for Digital Wellbeing; "Google Takeout doesn't include Digital Wellbeing data"; recommends `adb shell dumpsys usagestats` (ADB route, out of scope here). — [dsgreen.io: export Android screen time](https://www.dsgreen.io/insights/export-android-screen-time)
- [verified] 9to5Google opinion piece (20 Feb 2026): Digital Wellbeing is still essentially the 2018 (Android 9) design, still carries a "Beta" label; dashboard = app usage, unlock counts, notifications; no export or sync mentioned. — [9to5Google, Feb 2026](https://9to5google.com/2026/02/20/google-has-ignored-androids-digital-wellbeing-tools-for-years-so-whats-next/)
- [verified] Android Authority APK teardown (3 Sep 2026, Digital Wellbeing 1.47.x beta): redesigned app-activity dashboard that groups usage stats and a **weekly graph** in one card, multi-app timers, Bedtime mode changes. Not rolled out: "there's no telling if and when these UI changes might make their way out to users." No export mentioned. — [Android Authority, Sep 2026](https://www.androidauthority.com/google-digital-wellbeing-redesign-app-timers-bedtime-mode-3707329/)
- [search summary] A further teardown found an AI recap feature first called "Weekly Wrap", renamed "Weekly Insights" (v1.50.x beta), reportedly summarising a week of activity on-device with Gemini Nano; reported as in development, no release guarantee. — [Android Authority teardown (403 when fetched)](https://androidauthority.com/google-digital-wellbeing-weekly-insights-apk-teardown-3732858); [Android Authority: Weekly Wrap](https://androidauthority.com/google-digital-wellbeing-weekly-wrap-3707169)
- [search summary] Material 3 Expressive redesign of the main Digital Wellbeing screen first appeared in Android 16 QPR1 beta (Aug 2025). — [Android Authority: DW Expressive](https://www.androidauthority.com/digital-wellbeing-expressive-3585065/)
- [search summary] OnePlus (OxygenOS) and Oppo (ColorOS) use the same Google entry: Settings > Digital Wellbeing & parental controls > Dashboard (third-party TechBone guides and older manuals, not official OnePlus/Oppo docs). — [TechBone OnePlus app timer](https://www.techbone.net/oneplus/smartphone/app-timer); [TechBone Oppo app time limits](https://www.techbone.net/oppo/smartphone/app-time-limits)

### Inferences
- [inference] Practical history window in Digital Wellbeing on stock Android is about 10 days of per-day/per-app detail, because that is the AOSP daily-bucket retention. Anything older than about 10 days is only kept by Android as coarse weekly (4 weeks), monthly (6 months) and yearly (2 years) aggregates, which Digital Wellbeing does not surface to the user.
- [inference] The yearly/monthly aggregate buckets mean a per-app "this year" total technically still exists on the phone, but no ordinary-user UI exposes it; reaching it needs either an app that queries those buckets or the ADB route.
- [inference] No source says Digital Wellbeing syncs to the Google account; its absence from Takeout (section 4) and the lack of any cross-device view suggests the data is device-local. A new phone or factory reset starts from zero.
- [recollection, unverified] On recent Pixel builds the dashboard has a dropdown to switch between Screen time / Notifications received / Times opened, a day-by-day arrow navigation and a per-app detail screen with daily and hourly charts. Not confirmed in this session; check on a device.
- [recollection, unverified] Settings > Battery > Battery usage on Pixel shows per-app screen/usage time for roughly the last 24 hours (or since last full charge); this is probably what the exhibition page's "under Battery" hint refers to. Not verified here.

### Gaps
- No official Google statement on exact history length in the Digital Wellbeing UI, or on whether any data is uploaded to Google; "Manage your data" is undocumented.
- No confirmation whether Android 17 changed anything (no Android 17 Digital Wellbeing sources found).
- Whether the per-hour chart exists on all versions could not be verified from official pages.

## 2. Samsung (One UI 7/8): Digital Wellbeing history, weekly report, export, Samsung account data

### Takeaway
Samsung's own Digital Wellbeing offers a daily view and a weekly report (daily average, most-used apps, notifications, unlocks) but no export; users report only about one week of history. Samsung account data requests exist, and Samsung's Customization Service states it may collect how, when and how long devices are used, but no source confirms that app-usage data appears in a downloadable Samsung data copy.

### Cited Findings
- [verified] Samsung US support: Settings > Digital Wellbeing (and parental controls); set a Screen time goal; tap the goal tracker and then a weekday to see that day; **Weekly report** icon (four vertical lines, top right). The report shows "your daily average screen time, as well as the apps you've used most frequently during the week" plus "the number of notifications you've received, and the number of times you've unlocked your phone or tablet." No export, share or backup is mentioned; "Digital Wellbeing cannot be removed or disabled." Requires Android 10+; page undated, images reference Galaxy S25 Ultra. — [Samsung US ANS00085547](https://www.samsung.com/us/support/answer/ANS00085547)
- [forum] Samsung community user: Digital Wellbeing "deletes the data that is one week old"; others report seeing only the current day or week, some after Android 10 updates; one user says older data reappeared after changing the device date. — [Samsung Community (r2)](https://r2.community.samsung.com/t5/Galaxy-A/Why-does-the-Digital-Wellbeing-app-delete-the-data-that-is-one/m-p/11680287/highlight/true); [Samsung EU Community](https://eu.community.samsung.com/t5/mobile-apps-services/digital-wellbeing-problem/td-p/1487471)
- [forum] A Samsung community post wishes for backup to Samsung Cloud or an export option, implying none exists. — [Samsung Community](https://r2.community.samsung.com/t5/Tech-Talk/Why-digital-wellbeing-data-gets-erased-over-time/m-p/11508934/highlight/true)
- [verified] Samsung Customization Service (Samsung account): it "may collect information about how, when and for how long you use the devices connected to your Samsung Account" and "may check the applications installed or currently running on your device." Users can delete data categories in Samsung Account privacy settings and can "request access to and rectification of your own personal information" via customer service; no self-service download of this data is described. — [Samsung Account: Customization Service](https://www.samsung.com/us/account/customization-service)
- [search summary] Samsung's APAC privacy request site offers access requests with exports in ".csv or .xlsx"; Samsung's Data Privacy Framework notice lists "usage information such as the time and duration of your use of the Services". Neither names Digital Wellbeing or per-app device usage. — [Samsung privacypost (SEA)](https://privacypost.sea.samsung.com/); [Samsung Data Privacy Framework](https://www.samsung.com/us/account/privacy-policy/data-privacy-framework/)
- [search summary] Samsung Health (separate app) does have "Download personal data" (files land in My Files > Downloads > Samsung Health); this is health data, not screen time. — [Samsung US ANS10001379](https://www.samsung.com/us/support/answer/ANS10001379)

### Inferences
- [inference] On Samsung the best end-user record is a screenshot of the Weekly report each week; history beyond about a week is not reliably retained in the UI.
- [inference] Samsung Digital Wellbeing reads the same AOSP usage store as Google's, so a third-party tracker installed on a Galaxy phone can still backfill roughly 10 days (section 6).
- [inference] A GDPR access request to Samsung could in principle return Customization Service usage data if the user had that service on, but this is untested and may contain app-level rather than screen-time data.

### Gaps
- No official Samsung statement on Digital Wellbeing retention length.
- No source found listing what an EU Samsung account data download (Samsung Privacy portal) actually contains; whether it includes any Digital Wellbeing or app-usage records is unknown.
- One UI 8 specific changes not found.

## 3. Xiaomi/HyperOS, OnePlus/Oppo, Huawei and other brands

### Takeaway
Xiaomi, Huawei and others have their own screen-time dashboards (daily plus about one week), none with a documented export. OnePlus and Oppo use Google's Digital Wellbeing. No brand-account data export was found that contains screen time.

### Cited Findings
- [search summary] Xiaomi HyperOS: screen time sits in Settings (feature called "Screen time"/"Healthy device usage" in guides), with daily and weekly dashboards, a bar chart comparing with previous weeks, notification counts per day or week; GSMArena (2025) reported the MIUI/HyperOS Digital-Wellbeing-like feature. No retention length or export stated. — [ximitime guide](https://ximitime.com/how-to-check-screen-time-on-xiaomi-3668/); [GSMArena](https://m.gsmarena.com/latest_miui_global_beta_brings_in_digital_wellbeinglike_feature-news-36606.php); [AirDroid guide](https://www.airdroid.com/screen-time/how-to-check-screen-time-on-xiaomi/)
- [search summary] Xiaomi has official FAQ pages "How to check how many times you have opened applications on the Xiaomi 14T / 14T Pro" (page returned 403 to my fetch, content not verified). — [mi.com FAQ KA-503784](https://www.mi.com/global/support/faq/details/KA-503784/)
- [search summary] Huawei (EMUI): Settings > Digital balance > More (or tap the screen-time block) shows **Today** and **Last seven days**: screen time, app usage, unlocks. Day counted 00:00:00 to 23:59:59; background use not counted. No longer history found; HarmonyOS not covered by these sources. — [Huawei: Introducing Digital Balance](https://consumer.huawei.com/hk/emui/tips/management/article4); [HuaweiCentral tip](https://www.huaweicentral.com/emui-tip-how-to-monitor-manage-and-balance-your-phone-usage-habits-with-digital-balance/amp/)
- [search summary] OnePlus/Oppo: Settings > Digital Wellbeing & parental controls > Dashboard (Google's Digital Wellbeing). — [TechBone OnePlus](https://www.techbone.net/oneplus/smartphone/parental-control-settings); [Vodafone: Oppo parenting guide](https://www.vodafone.co.uk/newscentre/smart-living/digital-parenting/digital-parenting-pro/oppo-smartphones/)

### Inferences
- [inference] For the exhibition instructions, menu names to list: "Digital Wellbeing & parental controls" (Pixel, OnePlus, Oppo, Motorola, Nokia and most Google-certified phones), "Digital Wellbeing and parental controls" (Samsung), "Screen time" (Xiaomi/HyperOS; global Xiaomi phones may also carry Google Digital Wellbeing), "Digital balance" (Huawei). Telling users to type "screen time" or "wellbeing" into the Settings search box covers all of them.
- [inference] All of these dashboards sit on the same AOSP usage store, so a 7 to 10 day ceiling is typical across brands.

### Gaps
- No official Xiaomi page verified (403); no data on Mi account "request your data" contents; no HarmonyOS NEXT info; no Honor, Motorola or Nothing specifics.

## 4. Google Takeout and My Activity: does any product contain per-app usage or screen time?

### Takeaway
Takeout has no Digital Wellbeing product, and nothing in it contains screen-time durations. The only candidate for long-range raw logs is **My Activity**: if Web & App Activity was on, older reports show "Used <app>" entries with timestamps (app-open events, not durations) exportable as JSON; whether these are still logged in 2026 is unconfirmed.

### Cited Findings
- [verified] Wikipedia's Takeout product list (as of May 2025) includes Android Device Configuration Service, My Activity, Google Play, Google Fit, Fitbit, Timeline etc.; **no "Digital Wellbeing"** product. — [Wikipedia: Google Takeout](https://en.wikipedia.org/wiki/Google_Takeout)
- [search summary] Android Device Configuration Service export contains identifiers (serial, Android ID, MACs), device attributes, software/security versions, network data, and timestamps of the last 50 configuration check-ins; not app usage. — [Google Android Help 9021432](https://support.google.com/android/answer/9021432?hl=en)
- [verified] Google's My Activity schema (Data Portability API): fields `header` (app, domain or product name), `title`, `titleUrl`, `subtitles`, `description`, `time` (e.g. "2023-08-23T03:49:28.734Z"), `products`, `details`, `activityControls`, `locationInfos`, attachment fields. Listed resource groups: youtube, maps, search, myadcenter, shopping, play; **no Android group**. — [Google Data Portability: My Activity schema](https://developers.google.com/data-portability/schema-reference/my_activity)
- [verified] 2019 user analysis: Takeout > select only "My Activity" > choose JSON > create archive; parsed records had `header` = app name (e.g. "OnePlus Launcher", "Gmail"), `title` = "Used …", `titleUrl` = a Play Store link, `time`, `products`, `details`. The author notes the data includes apps shown in notifications, not only apps opened. — [r-bloggers / datascienceplus (Feb 2019)](https://www.r-bloggers.com/2019/02/data-driven-introspection-of-my-android-mobile-usage-in-r/)
- [search summary] Older Make Tech Easier guide (about 7 years old): Google logs app opens on Android, visible under "Takeout -> My Activity -> Android". A recent (Nov 2026) Androidsis guide says turning off Web & App Activity stops Google saving this data, and that the Play Store "Last used" sort only shows each app's last use. — [Make Tech Easier](https://maketecheasier.com/find-searches-data-stored-by-google/); [Androidsis](https://en.androidsis.com/ver-eliminar-historial-aplicaciones-android/)
- [verified] Google's Web & App Activity help: with the subsetting on, it saves "Android usage & diagnostics, like battery level and system errors" (if Usage & diagnostics is on) and "Info on your device, like recent searches for apps or contact names"; requires "Include Chrome history and activity from sites, apps, and devices that use Google services"; history is subject to the chosen auto-delete option. "Used <app>" entries are not mentioned explicitly. — [Google Search Help 54068](https://support.google.com/websearch/answer/54068?hl=en)
- [search summary] Takeout Reader, a commercial browser tool, claims to parse Takeout JSON locally and report Android app usage. Privacy claims not verified. — [takeoutreader.com](https://takeoutreader.com/)
- [verified] dsgreen.io (Jan 2026): "Google Takeout doesn't include Digital Wellbeing data in its exports." — [dsgreen.io](https://www.dsgreen.io/insights/export-android-screen-time)

### Inferences
- [inference] Example shape of a Takeout My Activity app-usage record, reconstructed from the 2019 fields (exact current values not verified): `{"header": "Instagram", "title": "Used Instagram", "titleUrl": "https://play.google.com/store/apps/details?id=com.instagram.android", "time": "2026-03-14T18:22:05.123Z", "products": ["Android"]}`. It gives app-open timestamps, not session length, so screen time cannot be computed from it, but "first/last app of the day", most-opened apps and opens per month for a whole year could be.
- [inference] Quick user check before ordering Takeout: open myactivity.google.com, filter by product "Android" (or search "Used"). If entries exist, a Takeout export of My Activity in JSON gives up to the auto-delete window (often 18 months by default for newer accounts [recollection, unverified]).
- [inference] Google Play (Takeout) gives install history and library, not usage time. Google Fit/Fitbit give activity, not phone use.

### Gaps
- No 2025-2026 source confirms that "Used <app>" entries are still written; the official schema does not list an Android group. Needs a hands-on test on a current account.
- Exact current Takeout product name list for Dec 2026 not verified (takeout.google.com needs login).

## 5. GDPR Art. 15/20 requests to Google and Samsung: more than Takeout?

### Takeaway
Google's formal access route exists beyond Takeout but Google says it withholds some categories; in Austria the data protection authority (DSB) ruled in Aug 2025 that a Takeout-only answer did not satisfy Art. 15. Since Digital Wellbeing data does not appear to be stored on Google's servers, an access request is unlikely to return screen time.

### Cited Findings
- [verified] Google: "there are some circumstances under which we do not include certain data in our responses to access requests" (others' data, unverifiable identity, security systems, trade secrets, unlawful content, local-law exemptions); access requests beyond Takeout go via the Privacy Help Center "Your account controls" and a privacy operations team, with identity verification. — [Google Policies: data withheld](https://support.google.com/policies/answer/10972441?hl=en)
- [verified] Austrian DSB decision of 7 Aug 2025 (noyb case): YouTube/Google violated Art. 15; the 2018 Takeout download (8 JSON/OPML files) lacked purposes, storage periods, recipients, tracking/server-log data, data sources and intelligible explanations; Google ordered to provide full access within four weeks, appeal possible. — [PPC Land, 30 Aug 2025](https://ppc.land/austrian-authority-orders-youtube-to-honor-data-access-request-after-5-year-case/)
- [verified] Samsung: access requests for Customization Service data go through customer service (see section 2). — [Samsung Account: Customization Service](https://www.samsung.com/us/account/customization-service)
- [search summary] An arXiv study (2025) qualitatively analysed DSAR responses of major online services; researchers are increasingly using subject access request packages. — [arXiv 2503.04259](https://arxiv.org/html/2503.04259v1)

### Inferences
- [inference] An Art. 15 request to Google might add server-side Android telemetry ("usage & diagnostics") or My Activity detail beyond Takeout, but takes up to one month (extendable) and is not a practical route for exhibition visitors.
- [inference] Art. 20 (portability) covers data "provided by" the user; on-device Digital Wellbeing data that never reaches Google cannot be ported by Google.

### Gaps
- No report found of anyone receiving Digital Wellbeing or per-app screen-time data through a GDPR request to Google or Samsung.

## 6. Third-party apps that track usage and export (CSV/JSON)

### Takeaway
Several current apps export usage, but all depend on the Android usage store and so backfill at most about 10 days of detail before install; long histories exist only from install onward. Strongest options for raw logs: **UsageDirectPlus** (F-Droid, open source, per-session intervals plus lock/unlock events, database export, no internet) and **App Usage History & Timeline** (sessions, free CSV + JSON, no cloud).

### Cited Findings
- [verified] **UsageDirectPlus** (F-Droid, GPL-3.0+, fork of usageDirect), v0.9.3 added 9 Nov 2026, Android 8+: start and end time of every app session, per-day usage and unlock timeline charts, screen on/off and lock/unlock event history, "Database export to a folder of your choice, on demand or on a schedule, with optional GZIP compression"; backfills "up to ten days before the app was installed"; "The app has no internet permission"; uses Usage Access permission. Export format (likely SQLite DB) not stated. — [F-Droid: UsageDirectPlus](https://f-droid.org/packages/aah.mozart.usagedirectplus/)
- [verified] **App Usage History & Timeline** (Super Evil Robots): lists each session with start time and duration; daily totals/averages; free export "to a spreadsheet file (CSV) and a backup file (JSON)"; unlocks and installs shown free; "Nothing expires... every day is kept until you delete it"; "Android can delay or drop events, so where it recorded nothing the app shows a gap"; "The app does not sync to a cloud by itself"; no mandatory account, no ads SDK; optional one-time US$14.99 unlock (scheduled exports, yearly view, Focus blocking). Backfill depth not stated. — [superevilrobots.com](https://superevilrobots.com/apps/app-usage-history/)
- [search summary] **StayFree** (com.burockgames.timeclocker): export usage history to CSV or Excel; location reported inconsistently (History tab vs Settings > Backup > Export CSV). Not from official docs. — [APK4Fun listing](https://www.apk4fun.com/apps/com.burockgames.timeclocker/); [GitHub android-usage.el (mentions StayFree export path)](https://github.com/khaalidrafi/android-usage.el)
- [verified] StayFree official site: platforms Windows, Mac, Android, iOS, Chrome; "clear, cross-device stats" (implies account/cloud sync); no export or history length stated. The iOS export goes through a Shortcuts automation. — [stayfreeapps.com](https://stayfreeapps.com/); [StayFree iOS data export guide](https://stayfreeapps.com/ios-data-export-guide)
- [verified] **ActionDash** official site: screen-time, notification and unlock tracking, trends over days/weeks/months, focus mode, Gmail cleanup; **no export** mentioned; email data processed on servers. — [actiondash.com](https://www.actiondash.com/)
- [search summary] **App Usage Tracker: Screen Time** (Play, id app.screentime.usage.tracker.digital.wellbeing): "Export your full app usage history as CSV or JSON", data stays on device, listing dated Sep 2026. Play page could not be fetched. — [Google Play listing](https://play.google.com/store/apps/details?id=app.screentime.usage.tracker.digital.wellbeing)
- [search summary] **Screeny: Screen Time Tracker**: one-tap CSV or JSON export, free, no account. — [microappdigital.com/app/screeny](https://www.microappdigital.com/app/screeny)
- [search summary] **Metron** (open source, GitHub): offline tracker with usage history and CSV export of daily totals; README warns exports contain sensitive data (sideload/build, not a store app). — [GitHub ay-mich/metron](https://github.com/ay-mich/metron)
- [verified] dsgreen.io claims third-party apps "can only access recent data (typically 2 weeks or less)". — [dsgreen.io](https://www.dsgreen.io/insights/export-android-screen-time)

### Inferences
- [inference] Backfill rule for every Usage-Access app: per-session/event detail about 10 days back (AOSP daily retention, section 1); coarse aggregates (weekly 4 weeks, monthly 6 months, yearly 2 years) could in theory be read but none of the apps checked advertises this.
- [inference] For a "year on the phone" story, a visitor would need to have installed a tracker long before; at the exhibition the realistic data is "the last 7 to 10 days" plus estimates.
- [inference] Privacy ranking: UsageDirectPlus and App Usage History (local, no cloud) are safest; StayFree and ActionDash involve accounts/servers.
- [inference] YourHour, Digitox, QualityTime: not checked in this session. QualityTime is believed discontinued [recollection, unverified].

### Gaps
- Exact export field lists (columns) for StayFree, App Usage History, Screeny and App Usage Tracker not verified; Play Store pages could not be fetched (data-safety sections unverified).
- No 2025-2026 independent comparison of export-capable trackers found.

## 7. Family Link (parent view) and work profile / MDM

### Takeaway
Family Link shows a parent the child's per-app time and screen time (Highlights tab) across Android and Chromebook, but no export or long history was found. Android 16 adds a Parental Controls section in Settings on Pixel. No ordinary-user MDM route to more history was found.

### Cited Findings
- [search summary] Family Link: Highlights tab gives a snapshot of app usage, screen time and recently installed apps; parents can "check how much time your child spends on apps on their Android devices or Chromebooks" (foreground time only). No 7/30-day range or export found for Google; the 7/14/30-day filter seen in results belongs to Norton Family. — [Google Family Link blog](https://blog.google/technology/families/familylink-newlook/); [Norton Family](https://support.norton.com/sp/en/uk/norton-family/current/solutions/v125442346)
- [verified] Family Link help covers limits only (Screen time > Time limits; limits per device), not reports or export. — [Family Link Help 7103340](https://support.google.com/families/answer/7103340?hl=en)
- [search summary] Android 16 added a Parental Controls section in Settings (daily device limits, app restrictions), only on Pixel phones and tablets with Android 16+. — [Google blog: Android 16 December update](https://blog.google/products/android/android-16-december/)
- [search summary] Enterprise tools exist that export device usage details (e.g. Absolute), but these are organisation-managed, not end-user. — [Absolute help](https://help.absolute.com/corporate/html5/en-us/Content/Common%20Topics/CT_ExportUsage.htm)

### Inferences
- [inference] Family Link reads the same on-device usage store and its server copy is not exposed in Takeout (no Family Link usage product in the Takeout list), so it is not a route to more raw history for adults.

### Gaps
- Family Link's exact report range (days/weeks) not verified; work-profile behaviour (whether Digital Wellbeing separates work apps) not researched.

## 8. Screenshot route and what to tell exhibition visitors ("Your 2026, unwrapped")

### Takeaway
For an ordinary Android visitor there is no screen-time file to export from the system. The realistic options are: screenshots of the daily/weekly dashboard (about 7 to 10 days), a local tracker app with CSV/JSON export (about 10 days backfill, longer only going forward), and a My Activity JSON export of "Used <app>" timestamps if that logging was on.

### Cited Findings
- [verified] Visible on Google Digital Wellbeing: today's total screen time chart, per-app time list, times opened/unlocks, notifications per app; tap an app for details. — [Google Android Help 9346420](https://support.google.com/android/answer/9346420?hl=en)
- [verified] Visible on Samsung Weekly report: daily average screen time, most-used apps of the week, notifications received, unlock count; individual days selectable via the goal tracker. — [Samsung US ANS00085547](https://www.samsung.com/us/support/answer/ANS00085547)
- [search summary] Visible on Huawei Digital balance: Today / Last seven days with screen time, app usage, unlocks. — [Huawei](https://consumer.huawei.com/hk/emui/tips/management/article4)
- [verified] Third-party local trackers offer CSV/JSON files with sessions and timestamps (UsageDirectPlus, App Usage History). — [F-Droid](https://f-droid.org/packages/aah.mozart.usagedirectplus/); [superevilrobots.com](https://superevilrobots.com/apps/app-usage-history/)

### Inferences
- [inference] Suggested wording update for the phone page (currently: Settings > Digital Wellbeing & parental controls, "on some phones it's under Apps or Battery"): add brand names (Samsung: "Digital Wellbeing and parental controls" > Weekly report icon; Xiaomi: "Screen time"; Huawei: "Digital balance"), tell users to search Settings for "screen time"/"wellbeing", and say the system only keeps about one week of detail, so "screenshot this week, then estimate the year".
- [inference] Best screenshot set per visitor: (1) weekly/daily total, (2) full per-app list for one day, (3) unlocks/times opened view, (4) notifications view. Numbers can be read manually or via OCR.
- [inference] For visitors who want raw data: install UsageDirectPlus (F-Droid) or App Usage History & Timeline (Play) at the exhibition, grant Usage Access, export immediately; they get about 10 days of past sessions in a file. Note that F-Droid needs enabling installs from unknown sources, which may be too much for a casual visitor; a Play Store app is easier.
- [inference] For a year-scale number: Google My Activity "Used <app>" entries (if present) are the only end-user route to a 12-month raw timeline; otherwise extrapolate from the 7 to 10 day sample. ADB `dumpsys usagestats` (other researcher) can reach the yearly/monthly aggregates.

### Gaps
- No hands-on test on a 2026 Pixel, Samsung or Xiaomi device in this session; all UI descriptions come from documentation and secondary sources.
