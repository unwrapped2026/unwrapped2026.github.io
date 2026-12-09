# Verification round 2, part 3: Apple's developer route (report lines 70 to 136)

Checked on 9 December 2026 against `reports/Screen time collection methods compared.md` (328 lines): lines 70 to 136, plus every other mention of the developer account, Family Controls, DeviceActivity, `activityData`, TestFlight or the licence (lines 3, 7, 24, 26, 43, 47, 51, 64, 66, 264, 292, the corrections table and the conclusion).

**Sources opened for this round (none taken from the notes on trust):**
- Apple documentation JSON (`developer.apple.com/tutorials/data/documentation/<path>.json`) for `approvedWithDataAccess`, `activityData(filteredBy:using:)`, `FamilyActivityData`, the App and Website Usage entitlement, `DeviceActivityReport`, `requestAuthorization(for:)`, `Policy.live` / `.cached`, Configuring Family Controls, Requesting the Family Controls entitlement, `Application.bundleIdentifier`, SensorKit `bundleIdentifier` / `reportApplicationIdentifier`, Enabling Developer Mode.
- Apple Developer Program License Agreement (DPLA), fetched with curl: version **LYL262, last updated 29 October 2026**. App Store Review Guidelines, **last updated 16 October 2026**.
- Apple help and program pages: Supported capabilities (iOS) (table HTML parsed), Capability requests, About your developer account (free-account limits), What's included, Enroll, Fee waivers, TestFlight, Profiles and Logs, the old University Program URL (now "Page Not Found").
- Local toolchain: `xcodebuild -version` = **Xcode 27.2, build 27B52**; iOS 27.2 SDK `.swiftinterface` files for FamilyControls, DeviceActivity and `_DeviceActivity_SwiftUI`; Xcode 27.2 extension templates.
- MacRumors (16 May 2024), DEV article (posted 7 Oct 2026), Apple Health Research SensorKit page, screentime.md repository (`gh api`, README pushed 8 Dec 2026).

**Apple Developer Forums.** Every thread URL (803362, 834794, 730624, 820283, 857037, 862067) answered with a 302 to `forums/verify-human`. I did not try to get past it. Instead I used (a) Apple's public forum **tag listing pages** (`developer.apple.com/forums/tags/<tag>?page=N`), which load without a check and show each thread's opening post, reply count, view count and solved / Apple-recommended markers, and (b) search-engine snippets. Claims that depend on the text of a *reply* are marked "(snippet)" or UNVERIFIABLE. The web search tool hit a usage limit late in the run, so a final search on TestFlight and data access could not be run. That claim rests on Apple's own pages, which say nothing about TestFlight.

## Verdict counts

| Verdict | Count |
|---|---|
| CONFIRMED | 49 |
| PARTLY (wording fix) | 14 |
| NOT SUPPORTED | 0 |
| CONTRADICTED | 0 |
| UNVERIFIABLE | 1 |
| **Total** | **64** |

**Swift sketch:** it typechecks without errors or warnings in Swift 5 and Swift 6 modes (details below).

## Most serious problems

1. **The licence paraphrase dropped the clause that matters most for the exhibit (line 133).** DPLA 3.3.3(P) also says the framework may not be used for other purposes, "such as ad blocking, in organizational settings, or for managing the device of another adult individual". The companion report (`Screen time data access iOS Android.md`, line 160) still has this. The merge lost it.
2. **"Two uses remain legitimate" (line 135) is overstated, and the table on line 264 contradicts it.** The development build on Aaron's own iPhone is well supported (DPLA 2.1 allows provisioning profiles on one's own test devices "for the sole purpose of developing and testing"). A personal app "on the visitor's own phone" would need App Store distribution plus Apple's Family Controls approval, because TestFlight is licensed only for testing (point 3). The comparison table instead says "exhibit on a team phone only". That case is a licence grey zone: the data stays on the device, but showing it to the public at a university exhibition is not obviously "individual device management" and may count as an "organizational setting". DPLA 3.3 applies the Program Requirements to registered-device (Ad Hoc) builds as well.
3. **TestFlight is presented only as slow (lines 96 and 135), not as outside the licence.** DPLA 7.4 limits external TestFlight to testers' "testing and evaluation" and forbids "continuous distribution of demo versions". Review Guideline 2.2 says TestFlight builds should be intended for public distribution. This strengthens the report's own conclusion and should be stated.
4. **The "deliberate architectural decision" quote (line 78) is attributed to "Apple's support engineers" without proof.** The phrase is not in the opening post of thread 834794 (read in the public tag listing). The thread's single reply is behind human verification, so its author and date cannot be checked.
5. **"Unanswered" is not quite right for thread 730624 (line 80).** The listing shows 2 replies, none marked as the answer.
6. **Step 8 misses an open question.** Apple does not say whether the **App and Website Usage** entitlement needs its own distribution approval; screentime.md's README lists both entitlements as awaiting Apple.

## Claims table

Line numbers refer to the current report. URLs are given once per row; "listing" means the public forum tag page.

| # | Line | Claim | Source checked | Verdict | Evidence (paraphrase or quote under 15 words) | URL |
|---|---|---|---|---|---|---|
| 1 | 70 | Heading: the route costs 99 USD and "cannot feed the exhibit" | Section, DPLA, What's included | CONFIRMED | Price confirmed. "Cannot" is a licence reading, supported by 3.3.3(P) (see #44 to #47, #55) | https://developer.apple.com/programs/whats-included/ |
| 2 | 74 | A developer account is needed, and a paid one, even for one's own iPhone | Supported capabilities (iOS), table HTML | CONFIRMED | "Family Controls (development) *" is ticked only for ADP; not ADEP, not free "Apple Developer" | https://developer.apple.com/help/account/reference/supported-capabilities-ios |
| 3 | 74 | Free Apple ID: Xcode says "Personal development teams … do not support the Family Controls (Development) capability" | Thread 803362, opening post in listing | CONFIRMED | The exact error text appears in the student's post (Oct 2025) | https://developer.apple.com/forums/thread/803362 |
| 4 | 74 | Apple's developer support said there is "no supported way" around it | 803362 (listing + snippet) | CONFIRMED (snippet) | Thread marked answered and Apple-recommended, 1 reply; snippet: DTS says no supported way | same |
| 5 | 74 | 99 USD per membership year, or a local-currency price | What's included; Enroll | CONFIRMED | "99 USD per membership year, or in local currency where available." | https://developer.apple.com/programs/whats-included/ |
| 6 | 74 | iOS Developer University Program ended May 2024 | MacRumors; old Apple URL | CONFIRMED | Discontinued "as of May 15"; `/programs/universities/` returns "Page Not Found" | https://www.macrumors.com/2024/05/16/apple-ends-ios-developer-university-program/ |
| 7 | 74 | The fee waiver excludes individuals | Fee waivers help page (old URL redirects here) | CONFIRMED | Must "Not be an individual, sole proprietor, or single-person business" | https://developer.apple.com/help/account/membership/fee-waivers/ |
| 8 | 74 | "The only free option is an invitation to an existing institutional team" | Fee waivers page | PARTLY | Accredited educational institutions can enrol fee-waived, so TU Wien could also create a team; it is not limited to existing teams | same |
| 9 | 78 | Without data access, usage data is visible only inside a DeviceActivityReport extension whose sandbox "prevents … network requests or moving sensitive content…" | DeviceActivityReport doc | CONFIRMED | Quote exact in the Overview. (Threshold-derived totals can still leave via a monitor extension; see thread 834794's opening post.) | https://developer.apple.com/documentation/deviceactivity/deviceactivityreport |
| 10 | 78 | "Apple's support engineers called this 'a fundamental, deliberate architectural decision' in June 2026" | 834794: listing, search | UNVERIFIABLE | Phrase not in the opening post; 1 reply behind human verification; author and date unknown | https://developer.apple.com/forums/thread/834794 |
| 11 | 78 | iOS 26.4 added `approvedWithDataAccess`, which unlocks `activityData(filteredBy:using:)` | Doc JSON; SDK | CONFIRMED | Doc: "It also grants access to activityData(filteredBy:using:)"; SDK `@available(iOS 26.4, *)` | https://developer.apple.com/documentation/familycontrols/authorizationstatus/approvedwithdataaccess |
| 12 | 78 | Apple describes the method as a way "to export family activity data, for use in another app" | activityData doc | CONFIRMED | Full sentence continues "… another app or platform"; truncation is harmless | https://developer.apple.com/documentation/deviceactivity/deviceactivitydata/activitydata(filteredby:using:) |
| 13 | 78 | Needs a separate entitlement, Family Controls App and Website Usage | Entitlement doc | CONFIRMED | `com.apple.developer.family-controls.app-and-website-usage`, iOS 26.4; Xcode label "Family Controls App & Website Usage" | https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.family-controls.app-and-website-usage |
| 14 | 78 | Development builds reach the status "on devices in all regions" | approvedWithDataAccess doc | CONFIRMED | Exact; Apple adds "by using an Apple-provided provisioning profile" | as #11 |
| 15 | 78 | Customer installs only on EU-located devices signed in with an EU-country Apple Account | approvedWithDataAccess, activityData, FamilyActivityData docs | CONFIRMED | Same rule on all three pages | as #11 |
| 16 | 78 | One app per device; granting a second app reverts the first to `.notDetermined` | approvedWithDataAccess doc | CONFIRMED | Exact | as #11 |
| 17 | 78 | An Austrian account on a phone in Vienna meets every condition | Inference from #15 | CONFIRMED | Austria is in the EU; also needs iOS 26.4+; how "located" is judged is undocumented | — |
| 18 | 80 | Report contents: user; device name and model; hourly, daily or weekly segments; segment totals, longest activity, first pickup, pickups without app; categories; apps with duration, pickups, notifications; web domains | iOS 27.2 SDK `DeviceActivity` + `_DeviceActivity_SwiftUI` | CONFIRMED | All fields declared; `Device.Model` = iPhone, iPod, iPad, mac | local SDK |
| 19 | 80 | Finest grain is the hour; no per-session log, unlock count or screen-on event | SDK `SegmentInterval` | CONFIRMED | Only `.hourly/.daily/.weekly`; no unlock or screen fields | local SDK |
| 20 | 80 | How far back `activityData` reaches is undocumented | activityData doc; SDK | CONFIRMED | No retention statement in the doc or the interface | as #12 |
| 21 | 80 | "An unanswered 2023 forum post says report data begins at installation" | 730624 listing | PARTLY | Listing: 2 replies, 1.2k views, not marked solved; the opening post gives it as a testing impression | https://developer.apple.com/forums/thread/730624 |
| 22 | 80 | DeviceActivityMonitor gives threshold callbacks with known timing bugs | 862067 opening post (listing) | CONFIRMED | Lists thresholds firing immediately or minutes late; FB18061981 still open | https://developer.apple.com/forums/thread/862067 |
| 23 | 80 | December 2026 "mega thread": usage ignored for the first ~116 s; monitors stop delivering callbacks | 862067 (listing) | CONFIRMED | FB24654139 (~116 s ignored), FB25822046 (2 Dec 2026, callbacks stop) | same |
| 24 | 80 | SensorKit device usage needs a per-study research entitlement | Apple Health Research | CONFIRMED | Private entitlement "reviewed separately for each study" | https://healthresearch.apple.com/resources/accessing-sensorkit-data/ |
| 25 | 80 | SensorKit shows third-party apps only as pseudonyms | SensorKit docs (not the cited page) | PARTLY | True: bundle ID only for Apple apps, else a pseudonym. The cited research page does not say it | https://developer.apple.com/documentation/sensorkit/srdeviceusagereport/applicationusage/bundleidentifier |
| 26 | 84 | For own data, steps 1 to 7 suffice: a development build reaches data access in any region without distribution approval | approvedWithDataAccess; Configuring Family Controls | CONFIRMED | Distribution entitlement is needed "to distribute" (TestFlight, App Store, Ad Hoc) | https://developer.apple.com/documentation/xcode/configuring-family-controls |
| 27 | 88 | Step 1: enrol (99 USD) or join an institutional team; only the Account Holder requests distribution entitlements | Capability requests; Requesting doc | CONFIRMED | "Required role: Account Holder."; the Requesting doc agrees | https://developer.apple.com/help/account/capabilities/capability-requests |
| 28 | 89 | Step 2: Xcode 27.2 with the iOS 27.2 SDK on Aaron's Mac; deployment target iOS 26.4 | `xcodebuild -version`; typecheck | CONFIRMED | Xcode 27.2 (27B52), iOS 27.2 SDK; at target 26.0 the sketch fails on two 26.4-only symbols | local |
| 29 | 90 | Step 3: add Family Controls, App Groups, Family Controls App and Website Usage | Entitlement docs; capability table | CONFIRMED | Both Family Controls capabilities documented; App Groups available on all tiers | as #13 |
| 30 | 90 | One unanswered report: users can then grant only full access or none | 820283 listing | CONFIRMED | Opening post says exactly this; 0 replies, Mar 2026 | https://developer.apple.com/forums/thread/820283 |
| 31 | 91 | Step 4: Device Activity Report Extension with the same capability and App Group; the worldwide view | Xcode 27.2 templates; Configuring doc | CONFIRMED | Template present; Apple says these templates enable Family Controls automatically | local; as #26 |
| 32 | 92 | Step 5: optional Monitor extension; threshold bugs, tight memory limit | Template; 862067 | CONFIRMED | Template present; mega thread lists monitor memory-limit reports (FB22279215). Cell has no citation | as #22 |
| 33 | 93 | Step 6: `requestAuthorization(for: .individual)` uses Face ID or Touch ID | requestAuthorization doc; SDK | CONFIRMED | "the device tries to authorize that individual using Face ID or Touch ID" | https://developer.apple.com/documentation/familycontrols/authorizationcenter/requestauthorization(for:) |
| 34 | 94 | Step 7: physical iPhone with Developer Mode and Screen Time on; authorization never completes in the Simulator | Developer Mode doc; DEV article | PARTLY | Developer Mode: Apple doc (not cited). Simulator: DEV, single source. "Screen Time on": no source found | https://developer.apple.com/documentation/xcode/enabling-developer-mode-on-a-device |
| 35 | 95 | Step 8: "for other people's phones only", request Family Controls (Distribution) per bundle ID via Apple's form; no published waiting time | Requesting doc; Configuring doc | PARTLY | Per-extension requests and no timeline: confirmed. But distribution is needed for any TestFlight, Ad Hoc or App Store build, not just "other people's phones"; App and Website Usage approval is undocumented | https://developer.apple.com/documentation/familycontrols/requesting-the-family-controls-entitlement |
| 36 | 95 | Form URL and Account Holder requirement | Requesting doc JSON references | CONFIRMED | Link target `developer.apple.com/contact/request/family-controls-distribution` (302 to Apple sign-in) | same |
| 37 | 96 | Step 9: "100 internal testers at once, 10,000 external after Beta App Review" | TestFlight page; DPLA 7.4 | PARTLY | Internal testers must be team members holding a role; "at once" is not Apple's wording; the cell omits that TestFlight is licensed only for testing | https://developer.apple.com/testflight/ |
| 38 | 96 | Whether TestFlight counts as a customer install for data access is undocumented | approvedWithDataAccess, activityData, FamilyActivityData docs | CONFIRMED | None of the three pages mentions TestFlight (final web search not run, usage limit) | as #11 |
| 39 | 98 | The sketch typechecks against the iOS 27.2 SDK at iOS 26.4 and has not been run | Own typecheck | CONFIRMED | Exit 0 in Swift 5 and 6, no diagnostics (see below) | local |
| 40 | 101 | `import SwiftUI` is needed because segments, categories and apps live in a DeviceActivity+SwiftUI overlay | SDK `.swiftcrossimport`; typecheck without it | CONFIRMED | The cross-import overlay is `_DeviceActivity_SwiftUI`; without SwiftUI, `Date` is also missing | local SDK |
| 41 | 129 | screentime.md is "open-source" and puts file export "behind a subscription" | `gh api`; README | PARTLY | Public repo but **no licence file** (GitHub licence: null). Pro is yearly, weekly **or lifetime**; the first Markdown note is free | https://github.com/CodyBontecou/screentime.md |
| 42 | 129 | screentime.md is EU-only, iOS 26.4+, exports MD/JSON/CSV, and awaits Apple's entitlement approval | README "Before release" | CONFIRMED | Lists approval of both Family Controls entitlements as pending; EU-only; iOS 26.4 | same |
| 43 | 133 | 3.3.3(P): primary purpose must be parental controls via Family Sharing or "helping individuals manage their own devices" | DPLA LYL262 | PARTLY | Omits "to enable focus and productivity" and the exclusions: other purposes, "in organizational settings", another adult's device | https://developer.apple.com/support/terms/apple-developer-program-license-agreement/ |
| 44 | 133 | Usage data "may only be used for providing family controls, or individual device management" | DPLA | CONFIRMED | Exact wording | same |
| 45 | 133 | It may not be shared beyond the family controls provided or the individual and their device | DPLA | CONFIRMED | Accurate paraphrase; the clause also bans advertising use and data brokers | same |
| 46 | 133 | The clause has no EU exception | DPLA, including Attachment 14 (EU terms) | CONFIRMED | "Family Controls" appears only in the definition and 3.3.3(P); no EU carve-out | same |
| 47 | 133 | A developer question on whether 3.3.3(P) covers the EU export API is unanswered | 857037 listing | CONFIRMED | 0 replies, about 3 weeks old; the poster says Apple's DMA and Developer Support teams referred them to the forums | https://developer.apple.com/forums/thread/857037 |
| 48 | 133 | Guideline 4.10: Screen Time APIs may not be monetised | Review Guidelines | CONFIRMED | 4.10 names "Screen Time APIs" among capabilities that may not be monetised | https://developer.apple.com/app-store/review/guidelines/ |
| 49 | 133 | 5.1.1: every app must link a privacy policy inside the app | Guidelines 5.1.1(i) | CONFIRMED | Link required in App Store Connect metadata "and within the app" | same |
| 50 | 133 | 5.1.2: personal data may not be transmitted "without explicit prior permission" | Guidelines 5.1.2(i) | PARTLY | Prior **permission** for any use, transmission or sharing; "explicit" applies to sharing with third parties | same |
| 51 | 135 | Visitors would need a customer install; development builds run only on registered devices | DPLA 2.1, 7.3 | CONFIRMED | Profiles only on one's own registered devices; Ad Hoc only to affiliated individuals | as #43 |
| 52 | 135 | Customer installs reach data access only on EU devices with EU accounts, and through TestFlight perhaps not at all | Docs (#15, #38) | CONFIRMED | Correctly hedged | as #11 |
| 53 | 135 | Each visitor would install TestFlight, then the app, then grant access with Face ID | TestFlight page; DPLA 7.4; Guideline 2.2 | PARTLY | Mechanically right, but TestFlight is licensed only for testing and evaluation; demo distribution is prohibited | as #43, #37 |
| 54 | 135 | Needs Apple's distribution approval; history may start at installation; a visitor's other data-access app would lose access | Requesting doc; 730624; approvedWithDataAccess | CONFIRMED | Each part matches its source and is hedged | as #35, #21, #11 |
| 55 | 135 | Sending visitors' usage to a big screen or team database is sharing beyond the individual and their device; the licence forbids it; approval unlikely | DPLA 3.3.3(P) | CONFIRMED | Supported by the use and sharing limits; no consent exception exists. Labelled as the report's reading | as #43 |
| 56 | 135 | Legitimate use 1: a development build on Aaron's own iPhone to measure how far back `activityData` reaches | DPLA 2.1, 3.3.3(P) | PARTLY | Well supported as development and testing on his own device, with the data staying with him. "Legitimate" is stronger than the licence says; frame it as a personal viewer | as #43 |
| 57 | 135 | Legitimate use 2: a personal app that plays the "unwrapped" story "on the visitor's own phone" | DPLA 3.3.3(P), 7.4; Requesting doc | PARTLY | Compatible with the sharing rule only if distributed through the App Store with Family Controls approval and a real self-management purpose; not feasible at a stand; contradicts table line 264 | as #43 |
| 58 | 3 | Summary: paid ADP 99 USD; export since iOS 26.4; customer installs only on EU devices with EU accounts; licence limits; exhibit "cannot legitimately" collect visitors' usage | All of the above | CONFIRMED | Consistent with the section. Optional: add "on this report's reading" | — |
| 59 | 24 | Table: third-party apps display only, "except EU apps using the iOS 26.4 data-access API" | Docs | CONFIRMED | Consistent | — |
| 60 | 26 | Table: "export since iOS 26.4 for EU customers or own development builds; licence limits use" | Docs | PARTLY | "EU customers" drops the device-location condition | — |
| 61 | 264 | Comparison: native companion app, "Apple licence bars sharing", verdict "exhibit on a team phone only" | DPLA 3.3.3(P), 3.3, 7.3; line 135 | PARTLY | The team-phone display is not cleared by the licence and conflicts with line 135 | — |
| 62 | 292 | A native intake app collides with Apple's licence and adds minutes per visitor | DPLA | CONFIRMED | Consistent | — |
| 63 | 328 | The recommended design "needs no developer account" | Section | CONFIRMED | Consistent | — |
| 64 | 66 | Apple's bug-reporting page offers no Screen Time or Family Controls profile | Profiles and Logs page | CONFIRMED | Page lists Battery Life and others; no Screen Time or Family Controls | https://developer.apple.com/bug-reporting/profiles-and-logs/ |

Mentions not rated here (other verifiers' scope, checked only for consistency): line 43 (Shortcuts "with no developer account") and line 51 (sysdiagnose "without a developer account") are consistent with this section. Lines 7, 47 and 64 use "DeviceActivity" for the on-device forensic store under `Library/com.apple.DeviceActivity`. That is not the API, and there is no conflict.

## Typecheck of the Swift sketch (lines 100 to 127)

Copied unchanged to `/private/tmp/claude-501/s/328473737053/scratchpad/verify2/v3/sketch.swift`. Toolchain: Xcode 27.2 (27B52), Apple Swift 6.4.2, iOS 27.2 SDK. Commands and results (log in `/private/tmp/claude-501/s/328473737053/scratchpad/verify2/v3/typecheck_log.txt`):

| Command (all with `-sdk $(xcrun --sdk iphoneos --show-sdk-path)` unless noted) | Result |
|---|---|
| `xcrun --sdk iphoneos swiftc -typecheck -target arm64-apple-ios26.4 -swift-version 5 -warnings-as-errors sketch.swift` | exit 0, no diagnostics |
| same with `-swift-version 6` | exit 0, no diagnostics |
| `-swift-version 6 -default-isolation MainActor -enable-upcoming-feature NonisolatedNonsendingByDefault -enable-upcoming-feature InferIsolatedConformances` | exit 0 |
| Simulator SDK, `-target arm64-apple-ios26.4-simulator -swift-version 6` | exit 0 |
| `-target arm64-apple-ios26.0` (control) | 2 errors: `approvedWithDataAccess` and `activityData` "only available in iOS 26.4 or newer" (as expected) |
| `import SwiftUI` removed (control) | errors: `cannot find type 'Date'`, `AppRow` not Codable. The SwiftUI import is load-bearing |

**Result: no errors, no warnings.** A typecheck says nothing about runtime behaviour. Two semantic caveats, not compiler issues:
- Apple documents real bundle identifiers only for `FamilyActivityData`. The `Application.bundleIdentifier` doc still says the value is `nil` outside the shield extension, so `bundleID` may come back `nil` from `activityData`. The sketch already types it as `String?`.
- `activityData` yields one `DeviceActivityData` per user and device, and `Device.Model` includes `mac`. With Share Across Devices on, rows from several devices are mixed because `AppRow` has no device field. The 28-day window also starts at "now minus 28 days", not at midnight.

An optional variant that adds `data.device.name` and a midnight-aligned start also typechecks cleanly in Swift 5 and 6 (`/private/tmp/claude-501/s/328473737053/scratchpad/verify2/v3/sketch_v2.swift`). The minimal change is to add `let device: String?` to `AppRow` and pass `device: data.device.name`.

## Assessment of the conclusion (line 135 and its echoes)

| Part | Supported? | Basis |
|---|---|---|
| The exhibit cannot legitimately collect visitors' usage | **Yes, well supported** | 3.3.3(P) limits use to family controls or individual device management and bars sharing beyond the individual and their device, with no consent or EU exception. The distribution routes add further barriers: TestFlight is for testing only (7.4), Ad Hoc only for affiliated individuals (7.3), and the app needs App Store approval of Family Controls. Thread 857037 shows Apple has not clarified the EU API. |
| A test build on Aaron's own iPhone is fine | **Yes, with framing** | DPLA 2.1 licenses provisioning profiles on one's own test devices for developing and testing; data stays with the individual. Frame the build as a personal usage viewer rather than a measurement tool for third parties. |
| A personal app on a team phone used as an exhibit is fine (table line 264) | **Overstated** | Registered-device builds must still meet the Program Requirements (DPLA 3.3 intro, 7.3). Showing a team member's usage to the public is display, not "individual device management", and a university exhibition may be an "organizational setting". The data never leaving the phone helps, but it is a grey zone, not a clear permission. |
| A personal app on the visitor's own phone (line 135) | **Overstated for the exhibit** | It fits the sharing rule only as an App Store app with Family Controls approval and a genuine self-management purpose. Not reachable at a walk-up stand. |

## Exact replacements for every non-CONFIRMED claim

**#8, line 74**, replace from "so the only free option" to the end of the sentence:
> so the only free routes are institutional: an invitation to a TU Wien team that already exists (the HCI group or IT services might have one), or a new TU Wien membership under the fee waiver Apple offers accredited educational institutions; either way the institution's Account Holder, not Aaron, files any distribution request ([Apple: fee waivers](https://developer.apple.com/help/account/membership/fee-waivers/)).

**#10, line 78**, replace "; Apple's support engineers called this "a fundamental, deliberate architectural decision" in June 2026 ([thread 834794](https://developer.apple.com/forums/thread/834794))" with:
> ; a reply in a June 2026 forum thread calls it "a fundamental, deliberate architectural decision", though who wrote it could not be checked because Apple's forum pages sit behind a human-verification step ([thread 834794](https://developer.apple.com/forums/thread/834794))

**#21, line 80**, replace "and an unanswered 2023 forum post says report data begins at installation ([thread 730624](…))" with:
> and a 2023 forum question, with two replies but no accepted answer, reports that in testing the report extension saw data only from its installation onward ([thread 730624](https://developer.apple.com/forums/thread/730624))

**#25, line 80**, replace the SensorKit sentence with:
> SensorKit's device-usage report needs a per-study research entitlement ([Apple Health Research](https://healthresearch.apple.com/resources/accessing-sensorkit-data/)) and shows third-party apps only as pseudonyms ([SensorKit: bundleIdentifier](https://developer.apple.com/documentation/sensorkit/srdeviceusagereport/applicationusage/bundleidentifier)).

**#34, line 94 (step 7)**:
> | 7 | Run on a physical iPhone with Developer Mode on ([Apple](https://developer.apple.com/documentation/xcode/enabling-developer-mode-on-a-device)) and, presumably, Screen Time with App & Website Activity on (no source states this) | Authorization never completes in the Simulator (single source: [DEV](https://dev.to/twillywill/the-ios-screen-time-api-in-2026-what-apples-docs-dont-tell-you-151e)) |

**#35, line 95 (step 8)**:
> | 8 | For any TestFlight, Ad Hoc or App Store build (development builds on devices registered to the account do not need it): the Account Holder requests **Family Controls (Distribution)** for the app and each extension via Apple's form and waits for "Assigned" | No published waiting time or criteria ([Apple: requesting the entitlement](https://developer.apple.com/documentation/familycontrols/requesting-the-family-controls-entitlement)); whether **App and Website Usage** needs its own approval is undocumented, and screentime.md lists both entitlements as awaiting Apple ([README](https://github.com/CodyBontecou/screentime.md)) |

**#37, line 96 (step 9)**:
> | 9 | TestFlight: up to 100 internal testers, who must be team members with an App Store Connect role, and up to 10,000 external testers once the first build passes TestFlight App Review ([TestFlight](https://developer.apple.com/testflight/)) | Licensed only for testing and evaluating a pre-release, not for continuous demo distribution (DPLA 7.4); whether TestFlight counts as a customer install for data access is undocumented |

**#41, line 129**:
> An early app on this path whose source is public but carries no licence file, screentime.md (EU-only, iOS 26.4+), exports Markdown, JSON or CSV, but still awaits Apple's approval of both Family Controls entitlements and puts everything beyond a first Markdown note behind a paid Pro tier, sold as a subscription or a lifetime purchase ([screentime.md](https://github.com/CodyBontecou/screentime.md)).

**#43, line 133**, replace the first sentence up to "beyond the individual and their device." with:
> Section 3.3.3(P) of the [Apple Developer Program License Agreement](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/) (version of 29 October 2026) binds every app using Family Controls. Its primary purpose must be family controls for parents and guardians through Family Sharing, or helping individuals manage their own devices for focus and productivity (focus controls, timers, task management, personal device-usage management). The framework may not be used for other purposes, "in organizational settings", or to manage another adult's device. Usage data "may only be used for providing family controls, or individual device management", and may not be shared beyond the family controls provided or beyond the individual and their device.

**#50, line 133**, replace "and that personal data may not be transmitted without explicit prior permission (5.1.2)" with:
> and that personal data may not be used, transmitted or shared without the person's prior permission, with explicit permission before any sharing with third parties (5.1.2(i)); collecting usage data also needs consent that can easily be withdrawn (5.1.1(ii))

**#53, line 135**, after "…reached only 60% completion online." insert:
> TestFlight is not a legitimate channel for this anyway: Apple licenses it only for testers' testing and evaluation of a pre-release and prohibits continuous distribution of demo versions (DPLA 7.4; App Review Guideline 2.2).

**#56 and #57, line 135**, replace the sentence beginning "Two uses remain legitimate:" with:
> One use is clearly within the licence: a development build on Aaron's own iPhone, written as a personal usage viewer, to test how far back `activityData` reaches, since the licence covers developing and testing on one's own registered devices (DPLA 2.1) and the data stays with him. A self-management app in the spirit of the Pokey Case that plays the "unwrapped" story on its owner's phone and keeps the data there would also fit, but only as an App Store app with Apple's Family Controls approval, which a walk-up stand cannot use. Running such a build on a team member's phone as the exhibit keeps the data on the device, but showing it to the public at a university exhibition is not obviously "individual device management" and may count as an organizational setting, so treat it as a licence grey zone and check it before relying on it.

**#60, line 26 (table)**:
> | Developer API | Paid account; view-only worldwide; export since iOS 26.4, for customer installs only on EU devices with EU accounts (own development builds in any region); licence limits use and sharing | UsageStatsManager after a Settings toggle; free; any region |

**#61, line 264 (table)**, replace the last two cells:
> | Apple licence limits purpose, bars sharing and excludes organizational settings; Play disclosure | iPhone: only a personal app whose data stays on its owner's phone (a team-phone display is a licence grey zone); Android: exhibit on a team phone |

Optional (CONFIRMED, but would match the section's hedge), **line 3**: "…so, on this report's reading of the licence, the group's exhibit cannot legitimately use it to collect visitors' usage."

## Consistency with the rest of the report

| Place | Finding | Fix |
|---|---|---|
| Line 3 (summary) | Consistent with the section and sources | Optional hedge above |
| Lines 24, 26 (route table) | Line 24 consistent; line 26 says "EU customers" | Fix #60 |
| Line 264 (comparison table) | "exhibit on a team phone only" contradicts line 135 ("on the visitor's own phone") and skips the licence grey zone | Fix #61 |
| Line 292 (what stays out) | Consistent | None |
| Corrections table (about lines 306 to 318) | No licence row. The pre-verification companion report (backup `2026-12-09_0411`, line 146) called uploading "an intended use" and named 4.10 as the only rule | Optional row: `Apple licence | "Uploading is an intended use"; 4.10 the only rule | DPLA 3.3.3(P) limits use and sharing; visitors' usage cannot legitimately be collected` |
| Companion report, line 160 vs this report, line 133 | The companion keeps the exclusions (other purposes, organisational settings, another adult's device); this merged report lost them | Fix #43 |
| Conclusion (lines 326, 328) | "needs no developer account" is consistent | None |

## Crucial omissions (what a student should know before paying 99 USD)

1. **What 99 USD buys for certain is only development builds on one's own registered devices.** Anything that reaches other people needs Apple's Family Controls (Distribution) approval. Apple publishes no criteria or timeline; managed capabilities require that the app "meet specific criteria" ([Capability requests](https://developer.apple.com/help/account/capabilities/capability-requests)). By the report's own licence reading, an exhibit data collector would not qualify.
2. **TestFlight and Ad Hoc are not exhibit channels.** External TestFlight is for testing and evaluation only (DPLA 7.4; Guideline 2.2). Ad Hoc is for individuals within one's own organisation or group on registered devices (DPLA 7.3). Both still require compliance with the Program Requirements, including 3.3.3(P) (DPLA 3.3) ([DPLA](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/)).
3. **The "organizational settings" exclusion in 3.3.3(P)** bears directly on a team-phone exhibit at a university event ([DPLA](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/)).
4. **Enrolment conditions.** An individual needs an Apple Account with two-factor authentication, must be of the legal age of majority, and must use their legal name. The fee is per membership year and charged in local currency where Apple sets one ([Enroll](https://developer.apple.com/programs/enroll/)). Organisations (not government) need a D-U-N-S number.
5. **The institutional route.** An accredited educational institution can enrol fee-waived (legal entity; no paid apps or in-app purchases) ([Fee waivers](https://developer.apple.com/help/account/membership/fee-waivers/)). On someone else's team, only that team's Account Holder can request distribution entitlements.
6. **App and Website Usage approval is undocumented.** It is absent from Apple's capability table, and screentime.md lists both entitlements as awaiting Apple ([README](https://github.com/CodyBontecou/screentime.md)).
7. **Real bundle IDs from `activityData` are not documented.** Apple's `Application.bundleIdentifier` page still says `nil` outside the shield extension; `FamilyActivityData` is the documented source ([bundleIdentifier](https://developer.apple.com/documentation/managedsettings/application/bundleidentifier); [FamilyActivityData](https://developer.apple.com/documentation/familycontrols/familyactivitydata)). Test this on a device before relying on per-app rows.
8. **App Review consent rules beyond 5.1.1(i) and 5.1.2(i).** Collecting usage data needs consent with an easy way to withdraw it (5.1.1(ii)), only data needed for the task (5.1.1(iii)), and no repurposing without further consent (5.1.2(ii)) ([Guidelines](https://developer.apple.com/app-store/review/guidelines/)).

Scratch files for this check (not part of the deliverable): `/private/tmp/claude-501/s/328473737053/scratchpad/verify2/v3/` (fetched pages in `web/`, sketches, typecheck log).
