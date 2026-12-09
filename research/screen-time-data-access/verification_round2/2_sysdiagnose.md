# Verification round 2, part 2: sysdiagnose (report lines 49 to 69 and every other sysdiagnose mention)

Checked 9 December 2026, independently of the research notes. The notes were used only to find sources. Every source below was opened again, code was read in fresh clones, and the hands-on checks were re-run on published test data only.

Report checked: `reports/Screen time collection methods compared.md`. Lines with sysdiagnose content are 3, 23, 49 to 69, 263, 292, 320 and 326.

## Verdict counts

| Verdict | Count |
| --- | --- |
| CONFIRMED | 33 |
| PARTLY (wording fix needed) | 13 |
| NOT SUPPORTED | 0 |
| CONTRADICTED | 1 |
| UNVERIFIABLE | 1 |
| **Total claims** | **48** |

A claim that appears on several lines (summary, tables, conclusion) is counted once, and all its lines are listed.

## Most serious problems

1. **App install history does not go back years (line 68), CONTRADICTED.** Elcomsoft says the Mobile Installation logs "only went back 10 days". Only the shutdown logs and Wi-Fi connection logs reached back to 2022.
2. **Wi-Fi coordinates are not shown for current archives (line 68), PARTLY.** SAF and iLEAPP code can read per-access-point coordinates. But on both iOS 26 sysdiagnoses in iLEAPP's corpus, the known-network, BSS-list and known-network-times artifacts returned **0 rows**. The published iOS 16 test archive holds one network and no coordinates. The privacy argument should rest on what is shown for iOS 26: serial numbers (14 rows on an iOS 26.5.2 sysdiagnose), scans of nearby networks, and about a day of behavioural logs.
3. **The "graph section" does not hold per-day totals (lines 55 and 61), PARTLY.** On iLEAPP's iOS 26.6 and 27.0 fixtures, the ten daily screen-on and screen-off entries are **running totals** from each day to the snapshot day. A single day is the difference between neighbouring entries. One iOS 26.6 "day" holds 89,134 s of screen-off time, which is more than 24 hours.
4. **"About 15 days with an upgrade file" is a single-fixture figure (lines 59, 68 and 320), PARTLY.** An upgrade file is a snapshot of the ten days up to the last iOS update. It adds older days only in relation to when that update happened: the fixture's update was five days before the snapshot, so the total was 15 days.
5. **"2 of 39 matched" overstates the comparison (line 55), PARTLY.** PowerLog had no value at all for 34 of the 39 Battery UI app-hours. Only 5 app-hours were shared, and 2 of those matched.
6. **The pymobiledevice3 command is misdescribed (line 53), PARTLY.** `crash sysdiagnose` does not fetch an existing archive. It waits for a new sysdiagnose that is triggered while the phone is connected, then pulls it.
7. **Retention is not documented (lines 53 and 68), PARTLY.** "Not automatically removed" rests on one forensic vendor, Elcomsoft. Apple documents no retention period, so "left on the visitor's phone indefinitely" should say "for an undocumented time".
8. **The command line does not fit the DMG (line 66), PARTLY.** The report recommends the signed DMG but gives `ileapp.py`, which exists only in a source install.

## Hands-on check (test data only)

Everything ran in `/private/tmp/claude-501/s/328473737053/scratchpad/verify2/v2/`. No sysdiagnose was created, no real personal data was used, and no sudo was needed.

**Setup**
- Fresh clone of iLEAPP at commit 6d45e91 (8 Dec 2026, `v2026.5.0-287`). The two relevant modules are unchanged between the v2026.5.0 tag and that commit (`git diff --stat` was empty).
- Fresh clone of EC-DIGIT SAF at commit 3d56db1. Its latest release is v0.1.1, 3 Dec 2026.
- Python 3.12 venv with `pip install -r requirements.txt` (pandas 3.0.6, protobuf 5.29.6, cryptography 51.0.1). The run printed "iLEAPP v2026.5.1-dev".

**Test data**
- iLEAPP's sanitized fixtures `case_ios26_sanitized` (iOS 26.6, 23G71) and `case_ios27_sanitized` (iOS 27.0, 24A437, main file plus `BatteryUIUpgrade_23F84_24A437.plist`).
- The two published, non-sensitive CTF test sysdiagnoses in [EC-DIGIT-CSIRC/sysdiagnose-testdata](https://github.com/EC-DIGIT-CSIRC/sysdiagnose-testdata), EUPL-1.2:
  - iOS 15 (19H349): 93,899,558 bytes, SHA-256 4491d5e4…
  - iOS 16.0 (20A362): 194,633,316 bytes, SHA-256 5297ff48…

**Results**

| Check | Result |
| --- | --- |
| Battery UI bucket counts | `PLBatteryUIQueryRangeWeekTapKey` held 10 buckets and `PLBatteryUIQueryRangeDayTapKey` held 24 in **all four** archives (iOS 15, 16.0, 26.6, 27.0). |
| Bucket widths, iOS 26.6 | WeekTap 10 × 86,400 s, DayTap 24 × 3,600 s, WeekKey 864,000 s. |
| Bucket widths, iOS 27.0 | WeekTap 10 × 86,400 s. DayTap is *stored* 24 × 86,400 s (spanning 24 days) while its values are hour-sized, up to 3,600.0. |
| Bucket times, iOS 15 and 16 | The buckets carry no start or end keys. |
| Main plus upgrade file, iOS 27.0 | The union of the two WeekTap ranges is 15 days (fixture dates 3 to 18 Aug 2027). The upgrade file ends 5 days before the main file. |
| Graph section | iOS 26.6 and 27.0 use the key `PLBatteryUIGraphDays24hrs` (10 entries, see problem 3); iOS 15 and 16 use `PLBatteryUIGraphDays`. iOS 27.0: the differences between neighbouring screen-on entries match the daily foreground totals (24,126 vs 26,231 s; 14,123 vs 14,446; 25,803 vs 26,421; 31,407 vs 31,887; 40,062 vs 38,651; 0 vs 0; 18,877 vs 18,679). iOS 26.6: the last entry (3,972 s) equals the 24-hour total. |
| PowerLog table and columns | Both EC archives hold `logs/powerlogs/powerlog_*.PLSQL` (368 and 548 tables) with `PLAppTimeService_Aggregate_AppRunTime` and the columns `BundleID`, `ScreenOnTime`, `BackgroundTime`, `timeInterval` and the PluggedIn, Audio and Location variants. `PLStorageOperator_EventForward_TimeOffset` is present in both. |
| PowerLog window types | Hour rows only (`timeInterval` 3600). This fits "Day rows on iOS 17 and later". |
| PowerLog days in the test data | iOS 15: 53 rows, 42 bundles, about 1 hour. iOS 16.0: 232 rows, 120 bundles, **6 hours of one day**. Every other PowerLog table spans the same window, and the iOS 16 Battery UI holds data in only 1 of 10 days, so these CTF phones were freshly set up. **The day coverage of a lived-in iOS 26/27 PowerLog stays unmeasured; no public iOS 26/27 PowerLog exists** (iLEAPP's iOS 26 corpus images are "Not distributed"). |
| iLEAPP on the iOS 27.0 fixture | `-t zip`, 1,484 artifacts registered, **699** "Battery UI - Per-App Runtime" rows. 3.8 s wall clock when warm, 10.5 s on the first run. |
| iLEAPP on the iOS 16.0 archive | `ileapp.py -t gz -i <archive>.tar.gz -o out` read the `.tar.gz` directly in 6.2 s: "PowerLog - Application Runtime" 232 rows (all Hour), "Battery UI - Per-App Runtime" 99 rows, plus Wi-Fi, apps, shutdown and other sysdiagnose artifacts. |
| iLEAPP with a missing output folder | `ileapp.py: error: OUTPUT path … does not exist!`, exit code 2. |
| Unified logs in iLEAPP | Nothing is parsed without the `unifiedlog_iterator` binary ("cannot be read natively"). |
| Screen Time stores | The 1,124 members of the iOS 16 archive contain no knowledgeC, Biome, DeviceActivity or RMAdminStore file. There is only `Preferences/ScreenTimeEnabled_CurrentUser.txt` (an empty dictionary on this CTF phone). |
| Notification counts | The iOS 16.0 PowerLog still has `PLSpringBoardAgent_Aggregate_SBNotifications_Aggregate` (4 rows). Its presence on iOS 26/27 is unknown, and iLEAPP has no artifact for it. |

## Claim-by-claim table

Verdict key: C = CONFIRMED, P = PARTLY, X = CONTRADICTED, U = UNVERIFIABLE. Quotes are under 15 words.

| # | Line(s) | Claim | Source checked | Verdict | Evidence |
| --- | --- | --- | --- | --- | --- |
| 1 | 51 | Apple describes a sysdiagnose only as something that "extracts information … captures it in a log file", for support staff (guide of 21 Oct 2026) | [Apple Platform Support](https://support.apple.com/guide/platform-support/supd3f43814e/web) | C | Exact quote. "Your IT team or AppleCare can then read the file." Page shows "Published Date: October 21, 2026". |
| 2 | 51 | Any user can trigger one without a developer account | same; [Apple PDF 2023](https://podcasters.apple.com/assets/iOS-sysdiagnose-logging-instructions.pdf) | C | Both describe button or AssistiveTouch steps with no account requirement. |
| 3 | 51 | 2026 guide: hold both volume buttons and the side button "for 1 to 1.5 seconds, then release them"; a short vibration confirms | Apple Platform Support; second sources [Elcomsoft Oct 2025](https://blog.elcomsoft.com/2025/10/evidence-preservation-why-iphone-data-can-expire/), [CoRIIN 2024 p. 24](https://www.cecyf.fr/wp-content/uploads/2025/04/CoRIIN2024-RANDORISEC.pdf) | C | Exact quote. "A short vibration indicates that sysdiagnose started." Elcomsoft gives "~1–1.5 seconds"; CoRIIN "1 to 1.5 seconds". |
| 4 | 51 | Apple 2023: 250 ms; holding longer than a second locks the device | Apple PDF (created 25 Jul 2023) | C | "for 250 milliseconds. Holding too long (>1s) will lock the device instead." |
| 5 | 51 | "since the capture starts on release both work" | Apple PDF; Apple Platform Support | **P** | Only the 2023 PDF says it "is triggered upon button release", and the same PDF says >1 s locks the device. No source tests either hold time on iOS 27, so this is an inference. |
| 6 | 51, 320 | This updates the earlier report's 250 ms figure | earlier report line 60 | C | The earlier report says "about 250 ms" (citing Elcomsoft). |
| 7 | 51 | Collection takes about ten minutes | Apple PDF; [vowe.net](https://vowe.net/2024/12/03/collect-sysdiagnose-logs-using-assistivetouch/); CoRIIN p. 24 | C | PDF: "Wait 10 minutes". vowe: "about ten minutes". CoRIIN: "up to 10 min". The 2026 guide gives no duration, so the PDF is the right citation. |
| 8 | 51 | An AssistiveTouch "Analytics" action does the same without the buttons | Apple Platform Support | C | Customize Top Level Menu > System > Analytics; "AssistiveTouch Gathering analytics" appears. |
| 9 | 51 | The same buttons, held longer, drive Emergency SOS | [Apple Support 102262](https://support.apple.com/102262), which redirects to [Personal Safety guide](https://support.apple.com/guide/personal-safety/emergency-call-text-iphone-apple-watch-ips4f0cd709b/web) | C | "press and hold the side button and either volume button until the sliders appear". The link now redirects; consider citing the target URL. |
| 10 | 51 | "a screenshot lands in Photos as a side effect" | Apple PDF | **P** | The PDF says "A screenshot will also be taken". Neither Apple document says where it ends up, and the 2026 guide does not mention it. |
| 11 | 53 | Archive under Settings > Privacy & Security > Analytics & Improvements > Analytics Data; the 2026 guide says "View Analytics Logs"; search "sys" | Apple Platform Support; second source [Apple Device Analytics & Privacy (dated 2026-09-14)](https://www.apple.com/legal/privacy/data/en/device-analytics/); vowe; CoRIIN | C | The guide gives "View Analytics Logs" and says type "sys". Apple's privacy page (Sept 2026) says "tapping Analytics Data". Both labels are Apple's own, as the report says. |
| 12 | 53 | File names like `sysdiagnose_2025.06.24_11-01-29+0200_iPhone-OS_iPhone_22F76.tar.gz` | [Elcomsoft Jun 2025](https://blog.elcomsoft.com/2025/06/extracting-and-analyzing-apple-unified-logs/); EC test data | C | Exact name in Elcomsoft. The EC archives follow the same pattern (`sysdiagnose_2025.04.07_08-06-18-0700_iPhone-OS_iPhone_20A362`). |
| 13 | 53 | Tapping it lets the user AirDrop it to a Mac or save it to Files | Apple Platform Support | C | Apple: tap the file, then "the box with an arrow"; AirDrop lands in ~/Downloads. Files is a standard share-sheet target that Apple does not name. |
| 14 | 53 | A Finder sync copies it to `Logs > CrashReporter > MobileDevice > [device] > DiagnosticLogs > sysdiagnose` | Apple Platform Support; Apple PDF | C | Exact path. Apple places it in the hidden `~/Library` (see omissions). |
| 15 | 53 | `pymobiledevice3 crash sysdiagnose <out>` pulls it over USB and can remove it with `--erase` | [pymobiledevice3 cli/crash.py](https://github.com/doronz88/pymobiledevice3/blob/master/pymobiledevice3/cli/crash.py), [services/crash_reports.py](https://github.com/doronz88/pymobiledevice3/blob/master/pymobiledevice3/services/crash_reports.py) (release v11.72.1, 8 Dec 2026) | **P** | The docstring reads "Wait for a sysdiagnose you trigger on the device, then download it". The code looks only for a new `IN_PROGRESS_` file under 600 s old, so an archive made earlier needs `crash pull`. `--erase` is confirmed. |
| 16 | 53 | Reported sizes are "a few hundred megabytes" (single report) | vowe.net; EC test archives | C | vowe: "usually a few hundred Megabytes". The two published test archives are 94 MB and 195 MB compressed (freshly set-up phones). |
| 17 | 53, 68 | Archives are "not automatically removed"; visitor's file left "indefinitely" | Elcomsoft Oct 2025; [MacPaw](https://macpaw.com/how-to/delete-analytics-data-iphone) | **P** | The Elcomsoft quote is accurate, but it is the only source. Apple documents no retention. A consumer-software vendor claims analytics files are auto-deleted after up to 12 months (unsourced). "Indefinitely" goes beyond the evidence. |
| 18 | 53 | "users report no way to delete them in Settings" | none cited in the report; [Apple Community 255947905](https://discussions.apple.com/thread/255947905) and similar threads | **U** | Every Apple Community thread tried (255947905, 256049657, 252984321, 255998932) redirected an automated fetch to the support.apple.com home page. Only search-result titles were seen, such as "iPhone Analytics Data - Unable to delete". Later web searches hit a usage limit, which was not worked around. |
| 19 | 53 | None of Apple's pages says "Share iPhone Analytics" must be on | Apple Platform Support; Apple PDF; Apple Device Analytics page | C | None of the three mentions the toggle as a requirement. The privacy page ties the toggle only to sharing with Apple. |
| 20 | 3, 23, 55 | `logs/BatteryUIPlist/BatteryUISysdiagnose.plist` holds per-app foreground and background seconds in 10 daily and 24 hourly buckets (summary: "ten days of per-app foreground seconds") | [iLEAPP batteryUISysdiagnose.py](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/batteryUISysdiagnose.py); fixtures; EC test archives | C | Measured 10 and 24 buckets on iOS 15, 16.0, 26.6 and 27.0. iLEAPP: runtimes are "PLBatteryUIAppForegroundRuntimeKey … in seconds". |
| 21 | 55, 61 | A graph section holds device screen-on and screen-off totals per day for ten days | fixtures `case_ios26_sanitized`, `case_ios27_sanitized` (iLEAPP does not report the Graph section) | **P** | Ten entries exist, but on iOS 26.6 and 27.0 they are running totals (see hands-on). One iOS 26.6 entry holds 89,134 s of screen-off time, more than a day. |
| 22 | 55 | After an OS update a `BatteryUIUpgrade_<old>_<new>.plist` adds older days; on the iOS 27.0 fixture the two files together spanned 15 days | fixture `case_ios27_sanitized`; iLEAPP notes | C | Union of WeekTap ranges: 15 days. The upgrade file ends 5 days before the main file. |
| 23 | 59, 68, 320 | Battery UI daily: "**10 days**, about 15 with an upgrade file"; own use yields "ten to fifteen days" | same | **P** | The 15 comes from one fixture whose update was 5 days earlier. An upgrade file covers the ten days up to the last update, so it extends the range only by however long ago that was (and can leave a gap). The iLEAPP corpus also shows several upgrade files in one archive. Ten days also requires ten days of device history: the iOS 16 test phone had 1. |
| 24 | 60 | Hourly buckets: last 24 hours; stored widths unreliable on iOS 27.0 | fixtures; iLEAPP notes | C | iOS 27.0 DayTap is stored 86,400 s wide with hour-sized values. iLEAPP: stored times "do not bound the values". |
| 25 | 55, 62 | PowerLog `logs/powerlogs/powerlog_*.PLSQL`, table `PLAppTimeService_Aggregate_AppRunTime` with per-bundle `ScreenOnTime` and `BackgroundTime` in hourly windows | EC test archives; [iLEAPP powerlog.py](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/powerlog.py); CoRIIN p. 26 | C | Table and columns read directly in both test DBs. iLEAPP: "Window is Hour for 3600 seconds and Day for 86400." |
| 26 | 55, 62 | Daily rows on iOS 17+ repeat the hourly seconds and must not be added | iLEAPP powerlog.py notes | C | "Day rows repeat seconds already in Hour rows". "Day rows appeared only on the iOS 17 and later images tested". Test data (iOS 15/16): Hour rows only. |
| 27 | 55 | Timestamps need a clock-offset correction | iLEAPP powerlog.py; EC test DBs | C | iLEAPP adds the "system value of PLStorageOperator_EventForward_TimeOffset". The table is present in both test DBs. |
| 28 | 23, 55, 62 | PowerLog days in an iOS 26/27 sysdiagnose unmeasured; "a few days"; an older parser's docstring says three | [SAF parsers/powerlogs.py](https://github.com/EC-DIGIT-CSIRC/sysdiagnose/blob/main/src/sysdiagnose/parsers/powerlogs.py); test data | C | Docstring: "Script to print from powerlogs (last 3 days of logs)". The test archives cannot measure this (1 h and 6 h on new phones), so "unmeasured" stands. |
| 29 | 55, 63 | Unified logs add app-focus, unlock and pick-up gesture entries, only for about the last 24 hours | [iLEAPP logarchive.py](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/logarchive.py); Elcomsoft Oct and Jun 2025 | C | Artifacts `logarchive_app_focus`, `logarchive_unlock_auth`, and `logarchive_orientation` ("wake gesture notifications such as a pick-up"). Elcomsoft Oct: records "for the 24 hours preceding the snapshot"; Jun: "little to no useful information from previous days". |
| 30 | 55, 64 | Screen Time stores, knowledgeC and Biome are absent from every parser's sysdiagnose paths; only Screen Time's restriction settings are included | iLEAPP module scan (574 files, AST read of `__artifacts_v2__`); SAF parsers list; [iLEAPP managedSettings.py](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/managedSettings.py); EC iOS 16 archive | C | No knowledgeC, Biome or Screen Time module lists a sysdiagnose path. SAF has no such parser. The iOS 16 archive has none of these stores. iLEAPP: ManagedSettings stores "under logs/ManagedSettings/User and logs/ManagedSettings/System". |
| 31 | 55 | "only 2 of 39 hourly per-app values matched within 5%" (iOS 26.5.2) | iLEAPP batteryUISysdiagnose.py notes | **P** | The notes say the files "shared 5 app-hours", 2 matched "within 5 seconds or 5%", and "34 app-hours had no PowerLog value". |
| 32 | 66 | iLEAPP v2026.5.0, 27 Nov 2026, signed macOS DMGs | [release v2026.5.0](https://github.com/abrignoni/iLEAPP/releases/tag/v2026.5.0) | C | Published 2026-11-27 00:15 UTC. DMGs "signed with a Developer ID and notarised by Apple". arm64 DMG is 67.3 MB. |
| 33 | 66 | v2026.5.0 reads the `.tar.gz` directly and reports "PowerLog - Application Runtime" and "Battery UI - Per-App Runtime" | release page; module code at tag v2026.5.0; own run | **P** | True in the v2026.5.0 code (both modules glob `*/sysdiagnose_*.tar.gz`), and confirmed by the `-t gz` run. The cited release page names neither artifact, so the citation should point to the modules. |
| 34 | 66 | From source on the sanitized iOS 27.0 fixture: about four seconds, 699 per-app rows | own re-run | C | 699 rows; 3.8 s warm, 10.5 s cold. |
| 35 | 66 | "The command is `ileapp.py -t gz -i sysdiagnose_*.tar.gz -o out`, where the output folder must already exist" | own run; release notes | **P** | The options and the folder rule are confirmed. But `ileapp.py` exists only in a source install. Release notes: DMG users call `/Applications/iLEAPP.app/Contents/MacOS/ileapp`. |
| 36 | 66 | Apple's bug-reporting page offers no Screen Time or Family Controls profile | [Apple Profiles and Logs](https://developer.apple.com/bug-reporting/profiles-and-logs/) (HTML grepped) | C | No Screen Time, Family Controls, DeviceActivity, ManagedSettings or parental entry. |
| 37 | 66 | Battery Life "adds PowerLog detail only from installation onward" | Apple Profiles and Logs; [Mahalik 2019](https://smarterforensics.com/wp-content/uploads/2019/10/Heather-Mahalik-Using-Apple-Bug-Reporting-for-Forensic-Purposes.pdf) | **P** | Apple's page has `BatteryLife.mobileconfig` but no description; the instructions are behind sign-in. Mahalik only says "some logs require the installation of a profile". "Only from installation onward" is inference. |
| 38 | 66 | Battery Life sits behind an Apple Account sign-in | `curl -sI` of the profile link | C | `302` to `idmsa.apple.com/IDMSWebAuth/signin…`. |
| 39 | 68 | Parsers extract known Wi-Fi networks with per-access-point coordinates | [SAF wifi_geolocation.py](https://github.com/EC-DIGIT-CSIRC/sysdiagnose/blob/main/src/sysdiagnose/analysers/wifi_geolocation.py); [iLEAPP appleWifiPlist.py](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/appleWifiPlist.py); EC iOS 16 archive | **P** | The code reads `LocationLatitude` and `LocationLongitude` from the sysdiagnose known-networks plist. But iLEAPP's sample data shows `ai16_ios26_sysdiag` "0 rows" and `hc_ios26_sysdiag` "0 rows" for the Known Networks Info, Times and BSS List artifacts (Scanned Networks: 13 and 2 rows). The iOS 16 test archive has 1 network and no coordinates. |
| 40 | 68 | Phone numbers in the clear from unified logs | iLEAPP logarchive.py; [Korver, Thesis Friday 24](https://thesisfriday.com/thesis-friday-24-recovering-a-dialed-number-from-the-unified-log/) | **P** | iLEAPP saw them "on an iOS 26.5.2 full file system image", not in a sysdiagnose. Korver (iOS 26.6) does not name the acquisition method. That they appear in a sysdiagnose is plausible within its roughly one-day window, but not shown. |
| 41 | 68 | Serial numbers of the owner's other Apple devices | [iLEAPP sdl_account_devices.py](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/sdl_account_devices.py) | C | `otctl_status.txt` peers give "model, OS build and serial". Sample data: "iOS 26.5.2 sysdiagnose \| 14 rows". |
| 42 | 68 | "app install history, shutdowns and Wi-Fi connections going back years" | Elcomsoft Jun 2025 | **X** | Mobile Installation logs "only went back 10 days". Shutdown logs and Wi-Fi connection logs "went back all the way to 2022". |
| 43 | 68 | Own phone: about ten minutes, an AirDrop, a few minutes of iLEAPP, a cross-check of Settings, archive kept outside iCloud Drive and deleted afterwards | Apple; own runs | C | Steps and timings hold. iLEAPP took 6 s on a 195 MB test archive, longer once unified logs are parsed. The day range is covered in row 23. |
| 44 | 68 | Visitors: ten minutes, hundreds of MB, buttons next to Emergency SOS, a different metric, GDPR Art. 5(1)(c) data minimisation | rows 7, 9, 16, 20; GDPR Art. 5(1)(c) | C | Art. 5(1)(c) is the data-minimisation principle (known statutory text). EUR-Lex returned a bot challenge (HTTP 202) and was not re-read. The retention element is in row 17. |
| 45 | 263 | Comparison table: "Sysdiagnose, ADB, Shizuku dump \| raw logs \| richest \| 10 min plus a computer \| very high \| no, own data only" | rows 20, 21, 31 | **P** | For the iPhone, the sysdiagnose holds battery-accounting runtime, not raw usage logs. Its two sources do not line up, so "richest" is not accuracy evidence. |
| 46 | 292 | Sysdiagnose at the stand would expose far more data than needed | rows 39 to 42 | C | It holds serial numbers, network scans, about a day of behavioural logs and reboot history back years. |
| 47 | 320 | Corrections row: earlier "Trigger 250 ms; days covered unverified"; now "Apple now says hold 1 to 1.5 s … PowerLog days still unmeasured" | rows 3, 6, 28 | C | Correct, except for the "about 15" part (row 23). |
| 48 | 326 | Conclusion: "a battery ledger inside a sysdiagnose that disagrees even with PowerLog" | row 31 | C | Fair summary of the 5 shared and 34 missing app-hours. |

## Exact replacement sentences for every non-confirmed claim

**Row 5 (line 51).** Replace "Apple's 2023 instructions say 250 milliseconds instead and warn that holding longer than a second locks the device ([…PDF]); since the capture starts on release both work, and this **updates the earlier report's 250 ms figure**." with:
> Apple's 2023 instructions say 250 milliseconds instead and warn that holding longer than a second locks the device ([Apple sysdiagnose instructions, PDF](https://podcasters.apple.com/assets/iOS-sysdiagnose-logging-instructions.pdf)). The two Apple documents conflict, and no source has tested either hold time on iOS 27. The 2023 PDF says the capture starts on release, so a short press of all three buttons together is probably enough (inference). This **updates the earlier report's 250 ms figure** to Apple's current wording.

**Row 10 (line 51).** Replace "and a screenshot lands in Photos as a side effect." with:
> and Apple's 2023 instructions add that a screenshot is taken at the same moment, so a stray screenshot may appear ([Apple sysdiagnose instructions, PDF](https://podcasters.apple.com/assets/iOS-sysdiagnose-logging-instructions.pdf)).

**Row 15 (line 53).** Replace "and `pymobiledevice3 crash sysdiagnose <out>` pulls it over USB and can remove it from the phone with `--erase`" with:
> and over USB `pymobiledevice3 crash sysdiagnose <out>` (v11.72.1, 8 December 2026) waits for a sysdiagnose triggered while the phone is connected, downloads it and, with `--erase`, deletes it from the phone, while an archive made earlier is fetched with `pymobiledevice3 crash pull <dir> DiagnosticLogs/sysdiagnose` ([pymobiledevice3](https://github.com/doronz88/pymobiledevice3/blob/master/pymobiledevice3/cli/crash.py))

**Row 17 (lines 53 and 68).** Line 53: replace "archives are "not automatically removed" ([Elcomsoft, Oct 2025](…))," with:
> Elcomsoft writes that archives are "not automatically removed" ([Elcomsoft, Oct 2025](https://blog.elcomsoft.com/2025/10/evidence-preservation-why-iphone-data-can-expire/)), Apple documents no retention period,

Line 68: replace "a sensitive file left on the visitor's phone indefinitely" with:
> a sensitive file left on the visitor's phone for an undocumented time, removable only from a computer

**Row 18 (line 53).** Replace "and users report no way to delete them in Settings." with:
> and users in Apple's community forums report that Settings offers no way to delete them (seen only as search results); from a computer, `pymobiledevice3 crash clear --match '^sysdiagnose_'` removes finished archives ([pymobiledevice3](https://github.com/doronz88/pymobiledevice3/blob/master/pymobiledevice3/cli/crash.py)).

**Row 21 (line 55).** Replace "plus a graph section with device screen-on and screen-off totals per day for ten days." with:
> plus a graph section with ten daily screen-on and screen-off entries. On iLEAPP's iOS 26.6 and 27.0 fixtures these are running totals from each day up to the snapshot, so one day's figure is the difference between neighbouring entries (measured here; not checked against a real phone's Battery screen).

Line 61, last cell: replace "10 days, 24 hours" with:
> 10 running daily totals (subtract neighbours for one day), 24 hours

**Row 23 (lines 59, 68 and 320).** Line 59, last cell: replace "**10 days**, about 15 with an upgrade file" with:
> **10 days** (if the phone has that much history); an upgrade file adds the ten days up to the last iOS update (15 days in total on iLEAPP's iOS 27.0 fixture)

Line 68: replace "yielding ten to fifteen days of per-app foreground time" with:
> yielding ten days of per-app foreground time, plus the ten days before the last iOS update if an upgrade file is present,

Line 320, last cell: replace "Battery UI covers 10 days (about 15 with an upgrade file)" with:
> Battery UI covers 10 days, plus the ten days before the last iOS update from an upgrade file (15 days on iLEAPP's iOS 27.0 fixture)

**Row 31 (line 55).** Replace "The two energy sources do not even agree with each other: on one iOS 26.5.2 sysdiagnose, only 2 of 39 hourly per-app values matched within 5% (…)." with:
> The two energy sources do not even line up. On one iOS 26.5.2 sysdiagnose, PowerLog had no value for 34 of the Battery UI file's 39 hourly per-app values, and only 2 of the 5 shared ones matched within 5 seconds or 5% ([iLEAPP batteryUISysdiagnose.py](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/batteryUISysdiagnose.py)).

**Row 33 (line 66).** Replace "reads the `.tar.gz` directly and reports "PowerLog - Application Runtime" and "Battery UI - Per-App Runtime" ([iLEAPP release v2026.5.0](…))." with:
> reads the `.tar.gz` directly and reports "PowerLog - Application Runtime" and "Battery UI - Per-App Runtime" ([iLEAPP release v2026.5.0](https://github.com/abrignoni/iLEAPP/releases/tag/v2026.5.0); [powerlog.py](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/powerlog.py); [batteryUISysdiagnose.py](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/batteryUISysdiagnose.py)).

**Row 35 (line 66).** Replace "The command is `ileapp.py -t gz -i sysdiagnose_*.tar.gz -o out`, where the output folder must already exist." with:
> With the DMG the command is `/Applications/iLEAPP.app/Contents/MacOS/ileapp -t gz -i sysdiagnose_*.tar.gz -o out` (from source, `python3 ileapp.py` with the same options), and the output folder must already exist.

**Row 37 (line 66).** Replace "the closest, Battery Life, adds PowerLog detail only from installation onward and sits behind an Apple Account sign-in" with:
> the closest, Battery Life, very probably adds logging detail only from installation onward (inference; Apple's instructions sit behind an Apple Account sign-in, and forensic sources say some logs "require the installation of a profile" ([Mahalik 2019](https://smarterforensics.com/wp-content/uploads/2019/10/Heather-Mahalik-Using-Apple-Bug-Reporting-for-Forensic-Purposes.pdf)))

**Rows 39, 40 and 42 (line 68).** Replace "Parsers extract known Wi-Fi networks with per-access-point coordinates (…), phone numbers in the clear from unified logs (…), serial numbers of the owner's other Apple devices (…), and app install history, shutdowns and Wi-Fi connections going back years (…)." with:
> Parsers extract serial numbers of the owner's other Apple devices, also on iOS 26 ([iLEAPP sdl_account_devices.py](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/sdl_account_devices.py)), nearby Wi-Fi networks, and shutdown and Wi-Fi connection logs going back years, plus app install logs for about ten days ([Elcomsoft](https://blog.elcomsoft.com/2025/06/extracting-and-analyzing-apple-unified-logs/)). Older archives also hold known Wi-Fi networks with per-access-point coordinates ([SAF wifi_geolocation](https://github.com/EC-DIGIT-CSIRC/sysdiagnose/blob/main/src/sysdiagnose/analysers/wifi_geolocation.py)), but on both iOS 26 sysdiagnoses iLEAPP documents, those artifacts were empty. Dialled numbers can appear in the clear in the unified log, which a sysdiagnose holds for about a day (shown on an iOS 26.5.2 full file system image, not yet on a sysdiagnose: [iLEAPP logarchive.py](https://github.com/abrignoni/iLEAPP/blob/main/scripts/artifacts/logarchive.py)).

**Row 45 (line 263).** Replace the row with:
> | Sysdiagnose (iPhone), ADB or Shizuku dump (Android) | battery-accounting runtime, 10 days (iPhone); raw usage events (Android) | Android: the system's own event log; iPhone: a different metric that does not line up with PowerLog | 10 min plus a computer | very high | no, own data only |

## Crucial omissions (what a user needs to do this on their own iPhone)

1. **Check that the phone has enough history.** Battery UI reaches back ten days only if the phone has been in use that long. On the freshly set-up iOS 16 test phone, 9 of 10 daily buckets were empty and PowerLog held 6 hours (EC test archive, measured here). Do not toggle Screen Time or restore the phone first.
2. **Note the exact time when triggering, and wait.** Apple's 2026 guide says to note the date and time and to use it to pick the right file after searching "sys". A message "Diagnostics are in flight" may appear ([Apple Platform Support](https://support.apple.com/guide/platform-support/supd3f43814e/web)). Until it is finished, the file sits under an `IN_PROGRESS_` name ([pymobiledevice3 crash_reports.py](https://github.com/doronz88/pymobiledevice3/blob/master/pymobiledevice3/services/crash_reports.py)). Wait about ten minutes before looking.
3. **Where the file lands on the Mac.** AirDrop puts it in `~/Downloads`, and the transfer "may take several minutes". A Finder sync puts it in the hidden `~/Library/Logs/CrashReporter/MobileDevice/<device name>/DiagnosticLogs/sysdiagnose`; open it with Option held while clicking Finder's Go menu ([Apple Platform Support](https://support.apple.com/guide/platform-support/supd3f43814e/web); [Apple PDF](https://podcasters.apple.com/assets/iOS-sysdiagnose-logging-instructions.pdf)). Both folders are outside iCloud Drive; do not move the file into this course folder.
4. **Running iLEAPP.** The DMG's command-line binary is `/Applications/iLEAPP.app/Contents/MacOS/ileapp`; started without arguments, it opens a window. A source install needs Python 3.11 to 3.15 and a clone of about 1.1 GB ([release notes](https://github.com/abrignoni/iLEAPP/releases/tag/v2026.5.0); [README](https://github.com/abrignoni/iLEAPP)). Bucket times are shown in UTC, while iLEAPP's notes say daily buckets end at local midnight, so set `-tz Europe/Vienna` or convert. In "PowerLog - Application Runtime", sum only rows whose Window is "Hour".
5. **Unified-log artifacts need an extra binary.** Without `unifiedlog_iterator`, iLEAPP reports that the logs "cannot be read natively" and produces no unified-log rows (seen in the run here). macOS's own `log show --archive <…>/system_logs.logarchive` is the tool-free alternative (standard macOS tool, not tested here).
6. **Removing the phone copy.** Settings apparently offers no delete option (row 18). From a Mac, `pymobiledevice3 crash sysdiagnose <out> --erase` (triggered while connected) or `pymobiledevice3 crash clear --match '^sysdiagnose_'` removes finished archives; running or interrupted ones cannot be deleted ([pymobiledevice3](https://github.com/doronz88/pymobiledevice3/blob/master/pymobiledevice3/services/crash_reports.py)). Also delete the copy on the Mac.
7. **Per-app notification counts may exist.** `PLSpringBoardAgent_Aggregate_SBNotifications_Aggregate` (per bundle ID: count and type) is still present in the iOS 16.0 PowerLog (4 rows in the test archive). Whether it exists on iOS 26/27 is unknown, and iLEAPP has no artifact for it; it can be queried with `sqlite3 -readonly`.
8. **The Battery screen may be the easier cross-check.** The ten daily buckets are probably what Apple's Battery view draws on (inference from the file name and the bucket counts). The report's own Battery-screen row says iOS 26 shows 8 days of percentages, which sits oddly next to a 10-day plist. That should be checked on a real phone before claiming the sysdiagnose shows "more" than Settings.

## What could not be done

- Web search hit a usage limit partway through and was not worked around. This affected a second source for row 18 and any public report on whether iOS 26/27 sysdiagnoses still carry `com.apple.wifi.known-networks.plist` with coordinates.
- Apple Community threads redirect automated fetches to the support home page, and EUR-Lex returned a bot challenge. Neither was bypassed.
- No public iOS 26/27 sysdiagnose with a lived-in PowerLog exists (iLEAPP's are "Not distributed"), so PowerLog day coverage remains unmeasured, as the report says.
- Josh Hickman's public full-file-system images (which contain iOS 13/14 sysdiagnoses) were not downloaded. They are multi-GB and too old to answer any iOS 26/27 question.
