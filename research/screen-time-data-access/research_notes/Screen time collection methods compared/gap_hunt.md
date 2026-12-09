# Red-team gap hunt: what the screen-time dossier missed or under-weighted (as of 9 Dec 2026)

Scope and method. I read the pre-verification report (`reports_BACKUPS/2026-12-09_0411_before_verification/`), the five files in `verification/`, and the five notes in `research_notes/Screen time data access iOS Android/`. I did not use the report in `reports/`, because it is being edited. Topics other researchers cover were skipped: sysdiagnose, Android in depth, screenshot OCR, manual entry and Shortcuts, battery, in-app and platform data downloads, off-phone sensors, and the EU Data Act. The verification files already found the DPLA 3.3.3(P) problem, the iOS 27 "Daily Average" path, iOS 27 Pickups and Notifications, and the RMAdminStore to DeviceActivity store move, so this file does not repeat them.

Labels: **[verified]** means I opened the source myself (web page, PDF or AOSP source file). **[single report]** means one non-authoritative source, or a source I saw only as a search-engine summary and did not open. That case is marked "search summary". **[inference]** means my own reasoning.

The prototype was checked read-only at `~/Developer/university_related/unwrapped2026.github.io` (`join.html`).

## Which topics does the dossier not cover, and which gaps matter most?

### Takeaway
The dossier is strong on access routes and weak on preconditions, measurement definitions, age and law, and the TU Wien process. The items most likely to make a recommended method fail or mislead are these:
- Advice to toggle Screen Time off and on can wipe the very history being read.
- iPhone totals can silently include iPad and Mac time.
- The dossier's ADB commands read only the main Android user.
- Android's "daily" and "yearly" buckets are not calendar days or years. This is now verified from the code; the dossier only inferred it.
- The exhibition page has no age gate, although visitors under 14 cannot consent alone in Austria.
- The page's privacy text lacks the elements TU Wien's own consent guide requires.

### Cited Findings
Topics the dossier (report, verification and notes) does not cover, or mentions only in passing. Each is detailed in the sections below:
- Whether Screen Time is on at all; what turning it off does to history; whether history survives a restore or a new phone. The notes contain only one inference line: "If Screen Time was switched off, reset, or the phone was replaced or restored, history may be missing." [verified: `ios_no_developer_paths.md` line 60]
- Share Across Devices appears only as "merges devices into one total". The dossier never asks how to isolate the iPhone, although the exhibition help text depends on it. [verified: report backup line 249]
- Not covered at all: CarPlay; idle or "stuck" counters; Android work profile, private space and multiple users; wall-clock changes; Google's GMS rule that guarantees only one week of Digital Wellbeing history. A grep of all dossier files found 0 hits for "CarPlay", "multiple users", "Quick Start" and "Digital Fairness". "work profile" appears once, as an open gap. [verified: local grep]
- No coverage of children or age: Austria's GDPR consent age, Apple's Austrian child-account age, the EU KIDS Act, or Austria's under-14 social-media law. [verified: local grep, 0 hits for "under 14", "consent age", "KIDS"]
- App Store 5.1.1 and 5.1.2, Google Play's User Data and Prominent Disclosure rules, and QUERY_ALL_PACKAGES appear only as one line in `android_technical_access.md` (line 130). They are not in the report. [verified]
- TU Wien's research ethics committee, consent guide and data protection officer are absent. "ethic" appears only in the SensorKit context. [verified: local grep]
- Late-2026 regulation (Digital Fairness Act proposal of 11 Nov 2026, EU KIDS Act proposal of 17 Sep 2026, the EU standstill on Austria's law of 29 Oct 2026) and iOS 27's Screen Time problems are absent. [verified: local grep]

### Inferences
- None of these gaps changes the dossier's main exhibition recommendation: a guided lookup that the visitor types in. Several do change the wording of the help text, the consent screen, the ADB command list, and the claims about what "a day" or "a year" means.

### Gaps
- I could not check the report currently being edited in `reports/`, so some of these items may already have been added there.

## Preconditions: does the data exist at all?

### Takeaway
On the iPhone, history exists only if Screen Time was turned on. Turning it off probably erases history, and Apple does not document that. History probably does not move to a new phone. On Android, a Digital Wellbeing-style dashboard is mandatory on Google-certified phones, but Google requires only **one week** of stored history. The system usage store keeps recording even when Digital Wellbeing is switched off.

### Cited Findings
**iPhone: is Screen Time on?**
- Apple's Setup Assistant has a dedicated **Screen Time pane** on iPhone, iPad and Mac. Apple's deployment guide (17 Sep 2026) lists it among the skippable panes and says: "When skipping a pane, the service uses the more privacy-preserving setting for that feature." The guide does not say what that setting is for Screen Time. — [Apple Platform Deployment: Setup Assistant panes](https://support.apple.com/guide/deployment/depdeff4a547/web) [verified]
- The iOS 27 user guide gives the turn-on step as "Tap Screen Time Schedule, then tap Turn On App & Website Activity". It does not say whether Screen Time is on by default. — [Apple iPhone User Guide, iOS 27: Set up Screen Time for yourself](https://support.apple.com/guide/iphone/get-started-with-screen-time-iphbfa595995/ios) [verified]
- Asensio et al. had to tell iOS participants to switch Screen Time on in advance, because it is not on for everyone. The notes have this, but the report does not use it. — [Asensio et al. 2025](https://researchonline.lse.ac.uk/id/eprint/130038/1/What_is_the_best_way_of_collecting_data_donations_An_experiment_assessing_the_feasibility_of_different_data_donation_approaches_to_measure_mobile_and.pdf) [verified in dossier notes]

**iPhone: turning it off probably deletes history; Apple's guides are silent**
- Apple's iOS 27 guide only says "Turn off Screen Time: Tap Manage Screen Time, then tap Turn Off App & Website Activity", with nothing about existing data. The Mac guide says only that tracking stops. — [Apple iPhone User Guide, iOS 27](https://support.apple.com/guide/iphone/get-started-with-screen-time-iphbfa595995/ios) [verified]; [Apple Mac User Guide](https://support.apple.com/guide/mac-help/mchl7a0a2743/mac) [single report, search summary]
- An Apple Community answer from Feb 2026 says that turning off Screen Time erases recorded usage, and that turning it back on starts fresh with no restored history. Asurion says the same. One user reports that on iOS 18 data survived a three-hour off period. — [Apple Community 256197228](https://discussions.apple.com/thread/256197228); [Asurion](https://www.asurion.com/connect/tech-tips/turn-off-screen-time-iphone/); [Apple Community 256053528](https://discussions.apple.com/thread/256053528) [single report, search summary]
- Timing's iOS 27 guide (updated 24 Nov 2026) recommends "toggling Screen Time off and on" as a fix for inaccurate numbers. — [Timing: Screen Time on iPhone and iPad](https://timingapp.com/blog/screen-time-on-iphone-and-ipad.md) [verified]

**iPhone: new phone, restore, migration**
- No Apple document says whether Screen Time usage history moves with Quick Start or an iCloud backup. Apple's Quick Start page does not address it. — [Apple: Use Quick Start](https://support.apple.com/en-gb/HT210216) [single report, search summary]
- The Roots app's help says Apple does not include Screen Time history in iCloud or device backups. A MacRumors thread reports Screen Time *settings* transferring while usage did not. An Apple Community user reports usage "was not moved". — [Roots help](https://intercom.help/roots/en/articles/11204430-can-i-transfer-my-roots-screen-time-data-from-my-old-iphone-to-my-new-iphone); [MacRumors forum](https://forums.macrumors.com/threads/screen-time-settings-not-restoring-from-icloud-backup.2406695); [Apple Community 254884628](https://discussions.apple.com/thread/254884628) [single report, search summary]

**Android: is a dashboard present, and how much history must it keep?**
- Since 3 Sep 2019, Google's GMS agreement requires every device that launches on or upgrades to Android 9 or 10 to have a digital wellbeing solution with parental controls. That is either Google's app or a custom one. A custom one must show "total screen-on time, device unlocks, and notifications received, broken down by app, day, and hour" and keep "Stored historical data for at least one week". — [9to5Google, 7 Oct 2019](https://9to5google.com/2019/10/07/google-now-requires-all-android-devices-to-have-a-digital-wellbeing-app/) [verified; secondary report of the GMS document, also reported by XDA]
- Google's own help page hedges: "On some phones, you can get info about how you spend time on your phone." — [Google Android Help 9346420](https://support.google.com/android/answer/9346420?hl=en) [verified]
- Third-party guides describe "Turn off usage access" in Digital Wellbeing as fully disabling it on Pixel, with a warning about data loss. — [Android Central](https://www.androidcentral.com/how-turn-digital-wellbeing-your-pixel-phone); [9to5Google](https://9to5google.com/?p=289181) [single report, search summary]
- In AOSP `UsageStatsService`, events are recorded by the system service itself. I found no user setting in the service that switches recording off; the only switches are debug system properties such as `persist.debug.time_correction`. — [AOSP UsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UsageStatsService.java) [verified for what the file contains]

### Inferences
- **Own data (iPhone).** Before installing the Mac exporter or building the iOS 26.4 app, check that App & Website Activity is on. Never use the "toggle Screen Time off and on" fix while history is still unexported: that is a likely way to lose the four weeks the dossier says are available. Treat history as starting when the current iPhone was set up (or restored) unless shown otherwise.
- **Own data (Android).** Disabling Digital Wellbeing probably deletes only Digital Wellbeing's own database, not the system usage store. ADB and Usage Access apps therefore still work.
- **Exhibition.** Some visitors will find Screen Time off, or a short history because they have a new phone. The prototype already allows "Can't find it or switched it off? A good guess is fine." Staff at the stand should **not** suggest turning Screen Time off and on. If a visitor turns Screen Time on at the stand, there is no history yet, so their entry is a guess and should be flagged as one.
- **Exhibition (Android help text).** One week is the only history length Google guarantees across brands. "Last 7 days / weekly view" is therefore the safest instruction; asking for more could fail on custom OEM dashboards.

### Gaps
- No Apple primary source states what happens to stored usage when App & Website Activity is turned off, or whether usage history is in iCloud or Finder backups or Quick Start. A hands-on test on a spare device would settle it.
- Whether the GMS one-week minimum still holds in 2026 GMS requirements: I found no later report.
- Which setting Setup Assistant applies when the user taps "Set Up Later" for Screen Time (rather than when MDM skips the pane): not documented.

## Measurement quirks that change the numbers

### Takeaway
Several definitions silently change the totals: cross-device merging on iOS, CarPlay, bug-induced phantom hours on iOS 26 and 27, Android per-user storage (work profile and private space), Android buckets that are rolling 24-hour, 30-day and 365-day windows rather than calendar periods, and wall-clock changes that move stored files. The two that most affect the dossier's recommendations are cross-device merging and per-user storage, which the ADB commands get wrong.

### Cited Findings
**iPhone: Share Across Devices merges iPad and Mac; iOS 27 documents no per-device filter**
- The iOS 27 guide says that with Share Across Devices on, "your Screen Time Schedule, Time Allowances, and usage data are shared across your devices" and "You can also see your combined Screen Time activity across devices". It describes **no device picker**. The iOS 26 guide described choosing a device (cited in the dossier). — [Apple iPhone User Guide, iOS 27](https://support.apple.com/guide/iphone/get-started-with-screen-time-iphbfa595995/ios) [verified]
- Timing's iOS 27 guide says the same ("you can view your combined screen time") and does not mention a per-device view either. — [Timing](https://timingapp.com/blog/screen-time-on-iphone-and-ipad.md) [verified]
- In the API, an Apple Developer Forums "Unresolved Screen Time Issues Mega Thread" (posted early Dec 2026 by the one sec team, +1 from Opal) reports that a background Instagram tab on a Mac contributes to an iPhone limit, and asks for device-specific monitoring (FB24363336, FB25576930). — [Apple Developer Forums 862067](https://developer.apple.com/forums/thread/862067) [verified]
- An iOS 26 community answer says the per-device view is under "Devices" at the top right of the Screen Time screen. — [Apple Community 256215194](https://origin-discussions2-us-dr-prz.apple.com/thread/256215194) [single report, search summary]

**iPhone: CarPlay, idle time and phantom hours**
- Several users report that CarPlay use (Apple Maps, Podcasts, Spotify, Waze) is counted in Screen Time, sometimes with the phone locked. A Lifehacker test found Google Maps on CarPlay with the phone's screen off was not counted. Apple has made no statement. — [Apple Community 256225309](https://discussions.apple.com/thread/256225309); [Spotify Community](https://community.spotify.com/t5/iOS-iPhone-iPad/Spotify-adding-to-Screen-Time-report-from-CarPlay-Use/td-p/5142884); [MacRumors forum](https://forums.macrumors.com/threads/carplay-waze-counts-towards-screentime.2276359) [single report, search summary]
- Timing: Screen Time adds up time "actively using your device", but an iOS 18 bug showed "10 or even 21+ hours of daily use when the phone was idle". Timing also says accuracy complaints are common "especially after major iOS updates". — [Timing](https://timingapp.com/blog/screen-time-on-iphone-and-ipad.md) [verified]
- iOS 27, reported problems: BGR (12 Oct 2026) reports usage reports that differed depending on which device the parent checked, apps blocked after five minutes despite a one-hour allowance, and the new controls requiring every Family Sharing device to run version 27. It cites The Verge that Apple "has acknowledged the problems and is working on a solution"; iOS 27.0.1 listed no Screen Time fixes. — [BGR](https://www.bgr.com/2283944/apple-parental-control-update-problems-for-users/) [verified]
- Further iOS 26 and 27 reports: an Apple Community thread titled "Screen Time logs 60 min/hr to Settings/Other, not resetting" (the thread page redirected, so it was not read), and a Reddit post that iOS 27 data "makes literally no sense", covered by a fix-guide site. — [Apple Community 256311937](https://discussions.apple.com/thread/256311937); [iTechify, 1 Dec 2026](https://itechify.com/2026/12/01/ios-27-screen-time-wrong-numbers-fix/) [single report, search summary]

**iPhone developer route: Apple's API still has timing bugs (December 2026)**
- The same mega-thread lists these open issues: thresholds fire immediately (FB18061981); usage ignored for the first ~116 s, so a 2-minute limit takes almost 4 minutes (FB24654139, 4 Sep 2026); usage freezes until the app leaves the foreground (FB25222967, 17 Oct 2026); a registered monitor stops delivering callbacks (FB25822046, 2 Dec 2026); Family Controls authorization delayed ~107 s by "slow CloudKit synchronization" (FB25340910). No Apple reply in the thread. — [Apple Developer Forums 862067](https://developer.apple.com/forums/thread/862067) [verified]

**Android: buckets are rolling windows, not calendar days or years (code-verified)**
- `UnixCalendar` defines DAY = 24 h, WEEK = 7 days, **MONTH = 30 days, YEAR = 365 days**. `loadActiveStats()` starts a new bucket at the current event time (`beginTime = currentTimeMillis`) when no current bucket fits, and `updateRolloverDeadline()` sets the next daily rollover to `beginTime + 1 day`. Daily buckets are therefore 24-hour windows anchored wherever the chain started, not local midnight, and the "yearly" bucket is a 365-day window from an arbitrary start. — [AOSP UnixCalendar.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UnixCalendar.java); [AOSP UserUsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UserUsageStatsService.java) [verified, main branch, read 9 Dec 2026]
- The dossier stated this only as an inference ("the classic buckets probably drift from local midnight"; yearly buckets "probably don't start on 1 January"). [verified: report backup lines 11 and 184]

**Android: wall-clock changes move stored files**
- With `persist.debug.time_correction` defaulting to true, the service treats any jump of more than 2 s between the expected and actual wall clock as a time change. It then calls `UsageStatsDatabase.onTimeChanged()`, which renames every stored file by the time difference and **deletes files whose new start time would be negative**. — [AOSP UsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UsageStatsService.java); [AOSP UsageStatsDatabase.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UsageStatsDatabase.java) [verified]

**Android: usage is stored per user; the dossier's ADB commands read only user 0**
- In `UsageStatsService.dump`, `dumpsys usagestats file` with **no further argument dumps every unlocked user** ("dump everything for all users"). `file <userId>` dumps only that user. Users that are not unlocked are skipped. — [AOSP UsageStatsService.java, lines ~1947 to 1971](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UsageStatsService.java) [verified]
- The dossier's command block uses `file 0 daily`, `file 0 weekly` and so on, and never mentions other users. — [verified: report backup lines 161 to 166]
- Google: "Some work and school accounts might not work with app timers." The page says nothing about whether work-profile usage appears in the dashboard. — [Google Android Help 9346420](https://support.google.com/android/answer/9346420?hl=en) [verified]
- Android's private space is hidden from Settings and other surfaces while locked. A Samsung user reports that Digital Wellbeing does not show Secure Folder usage. — [AOSP: Private space](https://source.android.com/docs/security/features/private-space); [Samsung Community](https://r2.community.samsung.com/t5/Galaxy-S/Screen-Time/m-p/17859008/highlight/true) [single report, search summary]

**Android: the uninstall purge has an exception**
- Data of an uninstalled package is deleted only "if a profile owner is not defined for the user". `shouldDeleteObsoleteData()` checks `getProfileOwnerOrDeviceOwnerSupervisionComponent`, so on managed or supervised users the data is kept. — [AOSP UsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UsageStatsService.java) [verified]

### Inferences
- **Own data (iPhone).** If Aaron has an iPad or uses the Mac with Share Across Devices, the "daily average" in iOS 27 Settings may be a cross-device figure. The Mac Biome exporter and the 26.4 API both carry a device field (dossier), so filter by device there rather than trusting the Settings total.
- **Exhibition (iPhone).** The help text should say something like "make sure it shows this iPhone only (if you see Devices, pick your iPhone)". This needs a 2-minute test on iOS 27, because the iOS 27 guide no longer documents the picker. Visitors who drive with CarPlay or hit an iOS 27 glitch may report implausibly high numbers. The database's 16 h cap plus a "this looks off" flag is a reasonable guard.
- **Own data (Android).** Replace `dumpsys usagestats file 0 …` with `dumpsys usagestats file` (all unlocked users), or loop over user IDs from `adb shell pm list users`. Unlock any private space first. Otherwise work-profile and private-space use is silently missing. Convert epoch timestamps to Europe/Vienna yourself and compute calendar days from raw events. Never sum `INTERVAL_DAILY` buckets as if they were days, and never present the "yearly" bucket as a 2026 total. Avoid changing the phone's clock between dumps.
- **Exhibition (Android).** Visitors with a work profile may see lower Digital Wellbeing totals than their real phone time. This is one more reason to frame the figure as "what your phone shows".

### Gaps
- Whether Google's Digital Wellbeing (a privileged system app) includes work-profile or private-space apps in its totals: no official statement found.
- How iOS Screen Time treats time-zone changes, picture-in-picture, split view on iPad, background audio, and Apple Watch: no reliable source found in this pass.
- Whether Android Focus mode or Bedtime mode change how usage is recorded: no source found. My inference is that they don't; they only pause or grey apps.

## Children and age: consent, Apple child accounts, visitors under 14

### Takeaway
In Austria a child's own GDPR consent to an online service counts only from **14** (DSG § 4(4)). Apple also treats Austrians **under 14** as children who need Family Sharing. The exhibition page asks for a first name and screen time behind a single "I'm fine with…" checkbox with **no age question**, and shows names publicly. That is the clearest legal and ethical gap in the dossier's exhibition section.

### Cited Findings
- DSG § 4(4) (in force 1 Jan 2020, BGBl. I Nr. 14/2019): for information society services offered directly to a child, the child's consent under Art. 6(1)(a) GDPR is lawful "wenn das Kind das vierzehnte Lebensjahr vollendet hat" (once the child has turned 14). — [RIS: DSG § 4](https://www.ris.bka.gv.at/Dokumente/Bundesnormen/NOR40212006/NOR40212006.html) [verified]
- Below 14, consent must come from the person with parental responsibility. — [WKO](https://www.wko.at/einwilligung-verarbeitung-personenbezogener-daten) [single report, search summary]
- Apple's region rules (published 26 Oct 2026): the child-account age is "Under 14 in Austria, Bulgaria, China mainland, Cyprus, Israel, Italy, Lithuania, South Korea, and Spain", and "Under 13 in all other countries and regions". Such children "must be part of a Family Sharing group". — [Apple Support 125666](https://support.apple.com/en-us/125666) [verified]
- iOS 27 parental Screen Time requires every device in the Family Sharing group on version 27. Parents reported inconsistent usage reports between devices (see the previous section). — [Apple iPhone User Guide, iOS 27](https://support.apple.com/guide/iphone/get-started-with-screen-time-iphbfa595995/ios); [BGR](https://www.bgr.com/2283944/apple-parental-control-update-problems-for-users/) [verified]
- The prototype's consent is one checkbox: "I'm fine with my first name and answers being used as described above." The page has no age question. The privacy text says name, screen time and app are shown "on the big screen and on the leaderboard". — `join.html` lines ~127 to 136 [verified, read-only]
- **EU KIDS Act proposal (17 Sep 2026):** under 13, no social media access; 13 to under 15, "a mini account managed by a parent or guardian, with limited features and a time restriction of 1 hour per day"; 15+, own account. Online services and app stores must check ages, and features such as infinite scroll must be limited. It is still a proposal before Parliament and Council. — [European Commission news](https://commission.europa.eu/news-and-media/news/eu-kids-act-helping-children-navigate-safer-online-world-2026-09-17_en) [verified]
- **Austria's under-14 social-media ban:** the draft went to consultation and EU notification on 27 Jul 2026, implemented through an amendment to the AMD-G. On 29 Oct 2026 the Commission extended the standstill period by one year, citing the KIDS Act, so the law can take effect "frühestens Ende Juli 2027" (end of July 2027 at the earliest). — [ORF, 29 Oct 2026](https://orf.at/stories/3446502/) [verified]; [Bundeskanzleramt, Jul 2026](https://www.bundeskanzleramt.gv.at/bundeskanzleramt/nachrichten-der-bundesregierung/2026/07/gesetzesentwurf-fuer-social-media-verbot-unter-14-geht-mit-dem-heutigen-tag-in-begutachtung.html) [single report, search summary]
- **DSA Article 28 guidelines (adopted 14 Jul 2025, C/2025/5519):** platforms accessible to minors should offer them effective time-management tools. — [Commission: guidelines on protection of minors](https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-protection-minors); [EUR-Lex C/2025/5519](https://eur-lex.europa.eu/eli/C/2025/5519/oj) [single report, search summary]

### Inferences
- Art. 8 GDPR and DSG § 4(4) strictly cover "information society services", that is, services normally provided for remuneration. Whether a free student prototype counts is doubtful. Even if it does not, a 10 to 13 year old ticking a box is weak consent, especially for a public display of their name. The simplest fix is a required "I am 14 or older" checkbox, with "under 14? come with a parent to the stand" as the alternative.
- Showing a child's first name next to "TikTok" or "Instagram" on a public leaderboard becomes more sensitive under the KIDS Act's framing (no social media under 13) and Austria's planned ban. Neither is in force, but a picture of a 12-year-old's "Instagram: 5 h" on the big screen could embarrass the child and the team.
- For Aaron's own data none of this applies. For any future study app, child Apple accounts are parent-managed, and the FamilyControls `.child` path needs a parent. The dossier's "individual" path does not apply to under-14 Austrian accounts.
- The KIDS Act's 1-hour-per-day cap for 13 to 15 year olds would turn per-app screen time into a legally relevant quantity. That makes it more sensitive (a record of possible under-age use), not more available. Neither proposal obliges platforms to give users their usage data.

### Gaps
- No Austrian data protection authority (DSB) or EDPB guidance found on consent capacity of under-14s for non-commercial web forms. The general Austrian civil-law threshold (mündige Minderjährige from 14) is my recollection and was not checked.
- The current text of the Austrian draft and whether parliament has voted on it: the latest found is the 29 Oct 2026 standstill.

## Store and platform policies for a companion app

### Takeaway
Beyond App Review 4.10 and DPLA 3.3.3(P), which the verification already found, an App Store companion app also needs an in-app privacy policy and explicit permission before transmitting data (5.1.1, 5.1.2). A Play app needs an in-app Prominent Disclosure immediately before the consent request. Play's QUERY_ALL_PACKAGES policy does not name screen-time apps. AOSP shows that usage results are **not** filtered by package visibility, so package names arrive without that permission; only labels and icons need visibility.

### Cited Findings
- **App Review Guidelines** (Last Updated 16 Oct 2026):
  - 5.1.1(i): every app must link its privacy policy "in the App Store Connect metadata field and within the app", and the policy must identify what data is collected, how, and all uses.
  - 5.1.2(i): "you may not use, transmit, or share someone's personal data without first obtaining their permission … obtain explicit permission before" sharing with third parties.
  - 4.10 names "Screen Time APIs" among capabilities that may not be monetized.
  - [App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) [verified]
- **Google Play User Data policy:**
  - A Prominent Disclosure is required where data use "may not be within the reasonable expectation of the user" (example: collection "when the user is not engaging with your app").
  - It "Must be within the app itself, not only in the app description or on a website", "displayed in the normal usage of the app", "Cannot only be placed in a privacy policy", and the consent request "must be immediately preceded by an in-app disclosure".
  - "inventory of other apps on the device" is listed as personal and sensitive data. Usage Access is not mentioned.
  - [Play Console Help 10144311](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en) [verified]
- **QUERY_ALL_PACKAGES:**
  - "Permitted uses include device search, antivirus apps, file managers, and browsers". Invalid uses include "When the required task can be done with a less broad app-visibility method".
  - Wellbeing, screen time, parental control and usage tracking are not named. The invalid-use list is "not exhaustive".
  - [Play Console Help 10158779](https://support.google.com/googleplay/android-developer/answer/10158779?hl=en) [verified]
- **AOSP:** `UsageStatsService` filters usage results only for instant apps (`canAccessInstantApps`). It contains no package-visibility filter such as `filterAppAccess`. — [AOSP UsageStatsService.java](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/usage/java/com/android/server/usage/UsageStatsService.java) [verified by grep of main]

### Inferences
- **Exhibition.** Any iOS app that sends a visitor's Screen Time numbers to the team's Supabase table and shows them on a public screen collides with DPLA 3.3.3(P) ("no sharing beyond … the individual and their device"), even with consent. It would also need a 5.1.1 privacy policy. This strengthens the dossier's "native app only as an exhibit on a team phone" conclusion; it does not merely add paperwork.
- **Android companion app on Play.** It would need an in-app disclosure screen before sending the user to Usage Access settings, plus a Data safety entry for app activity and installed apps. To show readable app names without QUERY_ALL_PACKAGES, declare a `<queries>` intent for MAIN/LAUNCHER: launchable apps become visible, which is the "less broad method" the policy asks for. This follows from Android's package-visibility model; I did not open the Android docs page in this pass.
- **Own data.** Sideloaded or ADB-only tools are untouched by store policy. `dumpsys` output gives package names only, so a name lookup is still needed. Do it offline (`pm list packages`, or `aapt` on the device's APKs) rather than through a web API.

### Gaps
- Whether Play has rejected or accepted screen-time loggers that request QUERY_ALL_PACKAGES in 2025 and 2026: no case found.
- Whether Apple's separate "Family Controls App and Website Usage" entitlement comes with its own App Review guideline text: none found in the 16 Oct 2026 guidelines (the grep for "Family Controls" found nothing).

## Research ethics and data protection at TU Wien

### Takeaway
TU Wien's Research Ethics Committee (since Oct 2023) is an advisory peer-review body that PhD students can use. For master's work the route is the supervisor plus the Service Unit or the Informatics "Mentors of Responsible Research Practices". Course projects are not mentioned, so a formal ethics vote is very likely not required for this course exhibition. TU Wien's own consent guide lists information-sheet elements that the prototype's privacy text lacks: the controller, a DPO contact, the legal basis, and an explicit right to withdraw.

### Cited Findings
- **TU Wien Responsible Research Practices FAQ:**
  - "as of Octobers [sic] 2023 TU Wien has a Research Ethics Committee (TUW REC), which conducts ethical peer reviews"; "PhD students can submit their work for review".
  - "For master's theses, the thesis supervisor should contact the Service Unit of Responsible Research Practices". Informatics students can get help from Mentors of Responsible Research Practices.
  - Journals and conferences "are likely to require proof of formal ethical review (ethics vote)".
  - "the informed consent for processing personal data (GDPR) alone does not cover the research participation".
  - Data protection questions go to the Data Protection Officer (Christina Thirsfeld) or Research and Transfer Support.
  - [TU Wien RRP FAQ](https://www.tuwien.at/en/research/rti-support/responsible-research-practices/faq) [verified]
- The REC "is not primarily a body that approves your research proposal", and its contact is ethics@tuwien.ac.at. — [TU Wien Research Ethics FAQ](https://tuwien.at/en/research/rti-support/research-ethics/faq) [single report, search summary]
- TU Wien's HCI group offers "Core Principles", a "Quick Self Check" ("questions that can help to assess whether your research is ethically sensitive") and an "Ethics Document Template". — [HCI TU Wien: Ethics](https://hci.tuwien.ac.at/ethics/) [verified]
- **TU Wien informed-consent guide** (Koordination Forschungsethik; PDF created 27 Jul 2022). The information sheet must:
  - explain the purpose and the legal basis, and list the personal data collected;
  - name the responsible researchers and contacts;
  - name the GDPR "Verantwortlicher" (controller), which is "you" if you and your team decide purposes and means;
  - give the Data Protection Officer's contact details;
  - state that participation is voluntary and that consent can be withdrawn at any time without consequences.
  - The guide does not mention minors.
  - [TU Wien Leitfaden Einverständnis](https://www.tuwien.at/fileadmin/Assets/forschung/Forschungsethik/Leitfaden_Einverstaendnis.pdf) [verified via pdftotext]
- The prototype's privacy text names no controller, no contact person or email, no DPO and no legal basis. It offers "Questions or want your entry removed now? Ask us at the stand" and promises deletion after the exhibition. — `join.html` [verified, read-only]

### Inferences
- **Exhibition.** Before the event, run the HCI group's Quick Self Check, get the course lecturers (Tellioğlu, Wu, Vrecar) to agree to the data handling, and add to the page: who is responsible (the team as students in course 187.B09, with an email), the legal basis (consent), withdrawal at any time, and the TU Wien DPO contact. Send a short note to the DPO if the team is unsure whether TU Wien is the controller. Together with the age gate and the world-readable Supabase table (found by verification 5), this is the minimum.
- If the team later wants to publish exhibition results (for example a CHI late-breaking work), a formal ethics review would likely be required after the fact. Plan that before collecting data.

### Gaps
- No TU Wien rule found for course projects (bachelor's or master's) that collect data from the public. The DPO's view on who is the controller for student course work was not found. Older TU Wien privacy statements name the Rektorat as controller ([TU Wien documents](https://www.tuwien.at/tu-wien/organisation/zentrale-bereiche/datenschutz-und-dokumentenmanagement/datenschutz/dokumente)) [single report, search summary].

## What changed in late 2026 that the dossier missed

### Takeaway
No iOS 27.x or Android 18 Beta change to Screen Time or usage-stats data access was found. What is new is regulatory and about reliability. Two EU proposals target addictive design and children's access, the DFA (11 Nov 2026) and the KIDS Act (17 Sep 2026); neither gives users their usage data. Austria's under-14 law is delayed to mid-2027 at the earliest. iOS 27 Screen Time has acknowledged problems and an open developer bug list.

### Cited Findings
- **Digital Fairness Act proposal:** COM(2026) 1100, procedure 2026/0356(COD), published 11 Nov 2026 (page updated 20 Nov 2026). It "would give consumers the right to switch off certain features that can encourage compulsive or excessive use" and adds special protections for minors (no profiling-based ads, paid loot boxes or pay-to-progress). The page describes no obligation to give users usage information. — [European Parliament Legislative Train: DFA](https://www.europarl.europa.eu/legislative-train/package-consumer-package/file-digital-fairness-act) [verified]
- Press coverage names infinite scroll, streaks and autoplay, and fines of up to 6% of turnover. — [Euronews, 11 Nov 2026](https://www.euronews.com/2026/11/11/eu-targets-subscription-traps-addictive-design-and-hidden-fees-with-new-digital-rules); [gHacks](https://www.ghacks.net/2026/11/11/eu-proposes-digital-fairness-act-to-ban-dark-patterns-and-let-users-turn-off-streaks-and-autoplay/) [single report, search summary]
- **iOS 27.2** (released about 26 Oct 2026): coverage lists Siri AI languages, Messages suggestions, iPhone Duo Pencil support, Home and Music changes, and security fixes. No Screen Time item was found. — [MacRumors: iOS 27.2 features](https://www.macrumors.com/2026/10/26/ios-27-2-features/); [9to5Mac](https://9to5mac.com/2026/10/26/apple-releases-ios-27-2-heres-whats-new/) [single report, search summary]
- **Android 18 Beta 1** (about 4 Dec 2026): highlights cover memory limits, ART and Photo Picker. No usage-stats change appeared in the search results. — [9to5Google](https://9to5google.com/2026/12/04/android-18-beta-1/); [Android 18 behavior changes](https://developer.android.com/about/versions/18/behavior-changes-all) [single report, search summary]
- The iOS 27 Screen Time problems and the Dec 2026 API bug list are covered in the measurement section above. — [BGR](https://www.bgr.com/2283944/apple-parental-control-update-problems-for-users/); [Apple Developer Forums 862067](https://developer.apple.com/forums/thread/862067) [verified]

### Inferences
- Regulation in late 2026 makes screen-time data **more sensitive** (minors, addictive design, age assurance), not more available. The only availability change remains Apple's EU-only iOS 26.4 data access, which the dossier covers.
- **Exhibition.** The DFA's "switch off addictive features" right and the KIDS Act's 1 h/day cap for 13 to 15 year olds make good story hooks ("the EU is now debating the hour you just typed in"). They do not change the data method.

### Gaps
- iOS 27.3 beta release notes and whether any 27.x release fixed Screen Time reporting: not found.
- The Android 18 Beta 1 behavior-changes page was not opened in full.

## Accuracy of the built-in counters

### Takeaway
I found no 2024 to 2026 study that validates iOS Screen Time or Digital Wellbeing against independent ground truth such as video or a screen-state logger. Research treats them as the reference. The device number is "what the phone shows", with known definition differences: across OEM dashboards, across devices (Share Across Devices), and in reported bugs (idle phantom hours, CarPlay). The dossier's notes already list the missing validation as a gap; this pass confirms it and adds the 2026 bug evidence.

### Cited Findings
- Search results show Screen Time used as the objective benchmark (a 2023 study in Telematics and Informatics Reports; a Lancaster manuscript) and a 2026 JMIR mHealth *reliability* study comparing Screen Time summaries with an Android logger. None validates Screen Time itself. — [JMIR mHealth 2026 e82846](https://mhealth.jmir.org/2026/1/e82846); [DOAJ: Telematics and Informatics Reports 2023](https://doaj.org/article/decd263eb46843b2ae00077e9940c62b) [single report, search summary]
- Google's GMS rule fixes what a compliant dashboard must show: screen-on time, unlocks, notifications, by app, day and hour. Phone makers implement their own counters, so definitions can differ between brands. — [9to5Google 2019](https://9to5google.com/2019/10/07/google-now-requires-all-android-devices-to-have-a-digital-wellbeing-app/) [verified]
- Phantom hours and bug reports on iOS 18, 26 and 27 are listed in the measurement section above (Timing [verified], BGR [verified], community threads [single report]).

### Inferences
- **Exhibition.** Present the checked number as "what your phone counted". A gap between guess and phone is the story, but neither value is ground truth. Outliers above about 14 h should be flagged, not ranked first on the leaderboard.
- **Own data.** Cross-check one day by hand. For example, compare the Mac Biome sessions or Android raw events with the Settings total for the same day and device. The size of the difference tells you which counter to trust for the "year unwrapped".

### Gaps
- No ground-truth validation of iOS Screen Time or Digital Wellbeing found (Elicit and Consensus were not queried in this pass because of the call budget).
