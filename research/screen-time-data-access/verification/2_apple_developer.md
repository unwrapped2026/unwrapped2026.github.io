# Verification 2: Apple's developer route (report lines 64 to 147)

Checked on 9 December 2026 against: the report `reports/Screen time data access iOS Android.md` (lines 64 to 147, plus the summary on lines 1 to 23 and the conclusion), Apple's documentation JSON (`developer.apple.com/tutorials/data/documentation/<path>.json`), Apple's developer help and program pages, the App Review Guidelines, the Apple Developer Program License Agreement (DPLA), the iOS 27.2 and macOS 27.2 SDK Swift interfaces in the local Xcode, `xcodebuild -version`, `swiftc -typecheck` runs in a scratch folder, GitHub (`gh api`), and web search.

**Apple Developer Forums:** every thread URL (803362, 817516, 820283, 834794, 844541, 730624, 809410, 808470) redirected to Apple's `forums/verify-human` page. I did not try to get around that check, including the `origin-devforums` mirror that search results list. Forum claims were checked against search-engine snippets only, and the table marks this as "(snippet)". Where no snippet carried the claim, the verdict is UNVERIFIABLE.

The report has no numbered source list at the end; all citations are inline links, so each claim was checked against its inline link.

## Summary of verdicts

| Verdict | Count |
|---|---|
| CONFIRMED | 49 |
| PARTLY | 14 |
| NOT SUPPORTED | 1 |
| CONTRADICTED | 1 |
| UNVERIFIABLE | 2 |
| **Total claims** | **67** |

Plus the Swift sketch: **it does not compile as written** (2 compiler errors, both fixed by one added `import SwiftUI`). Details are in the Swift sketch section below.

The most serious problems:

1. **CONTRADICTED, line 146:** "One rule still applies: App Review guideline 4.10". The DPLA, §3.3.3(P) "Family Controls Framework", also applies. It limits usage data to family controls or individual device management and forbids sharing it "beyond … the individual and their device". This also affects the exhibition plan on line 284, which is outside my part.
2. **Swift sketch:** it fails to typecheck. `DateInterval` is not in scope, and `activitySegments` is not found, because the segment, category and app accessors live in the DeviceActivity + SwiftUI cross-import overlay.
3. **Internal inconsistency in the conclusion (line 292):** "Regulation has opened the iPhone's door" contradicts line 80, which says no source ties the feature to the DMA. "Only after Apple approves the entitlement" contradicts line 119: a development build for Aaron's own phone needs no approval.
4. **Step 8 is incomplete:** whether the separate "Family Controls App and Website Usage" entitlement needs its own distribution approval is undocumented. screentime.md lists both entitlements as awaiting Apple's approval.
5. **Two forum claims could not be re-checked:** the June 2026 "not a missing feature" quote (thread 834794), and the threshold bug "still on iOS 26.6 and iOS 27" (thread 808470).

Not in lines 64 to 147, so not rated: free-account 7-day/3-device limits (the report does not mention them), SensorKit 24-hour hold-back, and the MDM statement.

## Claim table

| # | Line | Claim | Cited source | Verdict | Evidence |
|---|---|---|---|---|---|
| 1 | 64 | Heading: route "exports data only for EU accounts" | (section) | PARTLY | Apple requires an EU **device location** and an EU account for customer installs; development builds work in all regions ([approvedWithDataAccess](https://developer.apple.com/documentation/familycontrols/authorizationstatus/approvedwithdataaccess)). "EU accounts" drops both points. |
| 2 | 66, 68 | A paid membership is required even for your own iPhone | 803362; capability table | CONFIRMED | Capability table: "Family Controls (development)" ticked only in the ADP column, not ADEP, not free ([Supported capabilities](https://developer.apple.com/help/account/reference/supported-capabilities-ios)). Second Apple source: [Configuring Family Controls](https://developer.apple.com/documentation/xcode/configuring-family-controls) says you access the entitlement "through the Apple Developer Program during development". |
| 3 | 68 | Free Apple ID: Xcode error "Personal development teams … do not support the Family Controls (Development) capability" | [803362](https://developer.apple.com/forums/thread/803362) | CONFIRMED (snippet) | Search snippets show this error text, quoted in a forum post. The thread page is behind human verification. |
| 4 | 68 | DTS: "no supported way" around this | 803362 | CONFIRMED (snippet) | Snippet: no supported way to use capabilities not listed in the free column. |
| 5 | 68 | Capability table lists FC (Development) for the paid program only | [Supported capabilities](https://developer.apple.com/help/account/reference/supported-capabilities-ios) | CONFIRMED | Parsed the table's HTML: ADP has a check mark; ADEP and "Apple Developer" (free) have none; footnote "* Development only". |
| 6 | 68 | 99 USD per membership year | [What's included](https://developer.apple.com/programs/whats-included/) | CONFIRMED | "99 USD per membership year, or in local currency where available." |
| 7 | 68 | University Program ended May 2024 | [MacRumors](https://www.macrumors.com/2024/05/16/apple-ends-ios-developer-university-program/) | CONFIRMED | "discontinued the iOS Developer University Program as of May 15". |
| 8 | 68 | Fee waiver excludes individuals | [Fee waiver](https://developer.apple.com/support/membership-fee-waiver/) | CONFIRMED | Must "Not be an individual, sole proprietor, or single-person business". |
| 9 | 68 | DTS suggested joining an institution's team; "the only free option" | 803362 | PARTLY | A snippet confirms the institutional-team suggestion; one snippet places it in the networking part of the reply. "Only free option" is the report's inference, from claims 7 and 8. Label it as an inference. |
| 10 | 72 | Outside the EU, usage data appears only inside a DeviceActivityReport extension that draws a SwiftUI view | [DeviceActivityReport](https://developer.apple.com/documentation/deviceactivity/deviceactivityreport) | CONFIRMED | Doc: the extension provides "a View representing the user's device activity". SDK: `makeConfiguration(representing:)` returns view content. |
| 11 | 72 | Sandbox "prevents your extension from making network requests or moving sensitive content…" | DeviceActivityReport | CONFIRMED | Exact text in the doc's Overview. |
| 12 | 72 | DTS, March 2026: "Some app extensions handle extremely sensitive data that shouldn't leave the device" | [817516](https://developer.apple.com/forums/thread/817516) | CONFIRMED (snippet) | Search on this phrase returns the thread; the accepted answer is "Yes." plus a "read-only sandbox" explanation. The month cannot be checked, but it fits the thread number. |
| 13 | 72 | June 2026: "not a missing feature; it is a fundamental, deliberate architectural decision" | [834794](https://developer.apple.com/forums/thread/834794) | UNVERIFIABLE | Page behind human verification; an exact-phrase search found nothing. A snippet does carry other wording from the thread: data is "legally and technically treated as highly sensitive". |
| 14 | 72 | Opal: data "can not be exported, or even saved locally or on a server" | [Opal community](https://community.opalapp.com/t/export-usage-opal-data/707) | CONFIRMED | Exact quote from Opal staff, 10 Jan 2023 (before iOS 26.4). |
| 15 | 74 | iOS 26.4 added `approvedWithDataAccess`; quoted text about bundle IDs, domains, category names | [approvedWithDataAccess](https://developer.apple.com/documentation/familycontrols/authorizationstatus/approvedwithdataaccess) | CONFIRMED | Quote matches the doc word for word; iOS/iPadOS 26.4. SDK: `@available(iOS 26.4, *) case approvedWithDataAccess`. |
| 16 | 74 | It unlocks `DeviceActivityData.activityData(filteredBy:using:)` | same | CONFIRMED | "It also grants access to activityData(filteredBy:using:)." |
| 17 | 74 | "Use this method to export family activity data, for use in another app or platform" | [activityData](https://developer.apple.com/documentation/deviceactivity/deviceactivitydata/activitydata%28filteredby:using:%29) | CONFIRMED | Exact text in the doc's Discussion. |
| 18 | 74 | Separate entitlement "Family Controls App and Website Usage" (`com.apple.developer.family-controls.app-and-website-usage`) | [entitlement](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.family-controls.app-and-website-usage) | CONFIRMED | Doc title "Family Controls App and Website Usage", iOS 26.4; required before using the data. |
| 19 | 76 | Development builds reach the status "on devices in all regions" | approvedWithDataAccess | PARTLY | The quote is exact, but Apple adds a condition: "by using an Apple-provided provisioning profile". That this means an ordinary Xcode development profile is supported by forum reports (844541; [856132](https://developer.apple.com/forums/thread/856132): a development test in Switzerland worked), not by Apple. |
| 20 | 77 | Customer installs only "on devices located in the EU that are signed in with an Apple Account with an EU country or region" | approvedWithDataAccess | CONFIRMED | Exact text. Same rule on the [activityData](https://developer.apple.com/documentation/deviceactivity/deviceactivitydata/activitydata%28filteredby:using:%29) and [FamilyActivityData](https://developer.apple.com/documentation/familycontrols/familyactivitydata) pages. Independent: threads 844541, 849296, 856132 and the screentime.md README agree. No 2026 source contradicts it. |
| 21 | 78 | One app per device; granting a second app "silently resets the first" | approvedWithDataAccess | PARTLY | Doc: "your app's status reverts to `.notDetermined`". "Silently" is not in the source. A search snippet reports that the consent sheet shows a "Limited Access" warning about one-app-at-a-time access. |
| 22 | 80 | Once the capability is added, users can grant only full access or none | [820283](https://developer.apple.com/forums/thread/820283) | CONFIRMED (snippet) | Thread title: "No way for users to only approve Screen Time without data access?" One developer's report; no Apple reply found. |
| 23 | 80 | An App Store build on a non-EU device falls back to `.approved` | [844541](https://developer.apple.com/forums/thread/844541) | CONFIRMED (snippet) | Development build got `.approvedWithDataAccess`, App Store build `.approved`. The accepted answer is from the community and says EU-only. Consistent with Apple's doc. |
| 24 | 80 | No Apple or EC announcement ties the feature to the DMA | (absence) | CONFIRMED | Searches found only general DMA pages. Developer thread [857037](https://developer.apple.com/forums/thread/857037) asks whether it is DMA-driven and has no Apple answer. |
| 25 | 80 | For Aaron (Austrian account, phone in Vienna) every condition is met | inference | CONFIRMED | Austria is an EU member and the doc's conditions are device location plus account region. |
| 26 | 82 | "The first app built on this path" is screentime.md | [screentime.md](https://github.com/CodyBontecou/screentime.md) | NOT SUPPORTED | No source says "first". The repo was created 28 Nov 2026 (`gh api`) and has 0 stars. The research notes say "e.g.", not "first". |
| 27 | 82 | screentime.md: EU-only, iOS 26.4+, exports MD/JSON/CSV or POSTs to an endpoint, "unknown, never zero", Apple approval still pending | README | CONFIRMED | README: "for EU users only"; "requires iOS 26.4 or later"; "Hours with no records are unknown, never zero"; approval is listed under "Before release". |
| 28 | 82 | Demo mode added "because App Review devices sit outside the EU and see empty screens" | [issue #68](https://github.com/CodyBontecou/screentime.md/issues/68) | PARTLY | Issue: "App Review usually runs outside the EU". The issue says "usually", not always. Opened and closed 4 Dec 2026 by the owner. |
| 29 | 82 | "If it ships, an EU iPhone user gets file export without writing any code" | README | PARTLY | Omits the price: "A free download with a hard paywall: there is no free tier." JSON, CSV, endpoint and scheduled exports need Pro. |
| 30 | 86 | The EU export returns the same data structure as the report extension | [DeviceActivity.swiftinterface](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/DeviceActivity.framework/Modules/DeviceActivity.swiftmodule/arm64e-apple-ios.swiftinterface) | CONFIRMED | Both yield `DeviceActivityData`: `activityData` returns `some AsyncSequence<DeviceActivityData, any Error>`, and `makeConfiguration` receives `DeviceActivityResults<DeviceActivityData>`. The child accessors are declared in `_DeviceActivity_SwiftUI.swiftinterface`; cite it too. |
| 31 | 90 | Report level: user (Apple ID, name, role), device (name; model iPhone, iPad or Mac), segment interval, last-updated date | SDK | PARTLY | All present, but `Device.Model` also has `iPod`: cases `iPhone, iPod, iPad, mac`. |
| 32 | 91, 92, 94 | Segment: total duration, longest activity, first pickup, pickups without app activity; Category: category and duration; Web domain: domain and duration | SDK | CONFIRMED | `ActivitySegment {dateInterval, totalActivityDuration, longestActivity, firstPickup, totalPickupsWithoutApplicationActivity}`; `CategoryActivity`; `WebDomainActivity`. |
| 33 | 93 | App: real bundle ID under data access, duration, pickups, notifications | SDK; approvedWithDataAccess | PARTLY | Duration, `numberOfPickups` and `numberOfNotifications` are confirmed. But Apple documents real bundle IDs only for `FamilyActivityData`. The [Application.bundleIdentifier](https://developer.apple.com/documentation/managedsettings/application/bundleidentifier) doc still says the value is `nil` outside the shield extension. A non-nil value in `activityData` output is a likely inference, not documented. |
| 34 | 96 | The finest grain is the hour | SDK | CONFIRMED | `SegmentInterval` has only `.hourly(during:)`, `.daily(during:)` and `.weekly(during:)`. |
| 35 | 96 | "No per-session timestamps, no unlock count and no screen-on events" | SDK | PARTLY | No unlock or screen-on fields: true. But each segment has `longestActivity: DateInterval?` (start and end of one session) and `firstPickup: Date?`. So some timestamps exist, just no per-session log. |
| 36 | 96 | How far back `activityData` can reach is undocumented | activityData doc | CONFIRMED | Neither the doc nor the SDK states a retention window; searches found none. |
| 37 | 96 | An unanswered 2023 forum post: report data only from the moment the extension is installed | [730624](https://developer.apple.com/forums/thread/730624) | CONFIRMED (snippet) | Thread "How long is DeviceActivityData accessible in DeviceActivityReport?". Snippet: data "only becomes accessible once the extension has been installed". No accepted answer. One developer's observation. |
| 38 | 100 | DeviceActivityMonitor delivers threshold callbacks, not data | SDK | CONFIRMED | `DeviceActivityMonitor` has only `intervalDidStart/End`, `eventDidReachThreshold` and warning callbacks. |
| 39 | 100 | DTS: "a known issue that is currently being investigated" | [809410](https://developer.apple.com/forums/thread/809410) | CONFIRMED (snippet) | A snippet of the Apple staff reply carries this wording. Related threads 812472, 814559 and 838510 (26.5.2) show the bug persisted. |
| 40 | 100 | A developer still saw it on iOS 26.6 and iOS 27 in August 2026 | [808470](https://developer.apple.com/forums/thread/808470) | UNVERIFIABLE | Page behind human verification. Snippets show reports up to public 26.5 (808470) and 26.5.2 ([838510](https://developer.apple.com/forums/thread/838510)), with nothing on 26.6 or 27. |
| 41 | 101 | SensorKit: unlocks and screen wakes; third-party apps only as pseudonyms | [bundleIdentifier](https://developer.apple.com/documentation/sensorkit/srdeviceusagereport/applicationusage/bundleidentifier) | CONFIRMED | Set "only if the bundle identifier corresponds to an Apple app"; otherwise use `reportApplicationIdentifier`. `SRDeviceUsageReport` has `totalUnlocks` and `totalScreenWakes`. |
| 42 | 101 | Per-study research entitlement, ethics approval, app published under the researcher's own account | [Apple Health Research](https://healthresearch.apple.com/resources/accessing-sensorkit-data/) | CONFIRMED | "private entitlement, which is reviewed separately for each study"; IRB approval is needed before the distribution entitlement; "published under your developer account". |
| 43 | 101 | Only seven days of prior recorded data | [SRSensorReader](https://developer.apple.com/documentation/sensorkit/srsensorreader) | CONFIRMED | "An app has access to 7 days of prior recorded data for an active sensor." |
| 44 | 102 | On macOS, FamilyControls and DeviceActivity are unavailable to native apps | none cited | CONFIRMED | macOS 27.2 SDK: `AuthorizationCenter`, `FamilyActivityData`, `DeviceActivityData`, `DeviceActivityCenter` and `DeviceActivityFilter` are all `@available(macOS, unavailable)`. Only `FamilyControlsError` and `DeviceActivityAuthorization` are available. Add a citation. |
| 45 | 102 | HealthKit has no screen-time type | none cited | CONFIRMED | iOS 27.2 `HKTypeIdentifiers.h`: no screen-time identifier; the nearest is `TimeInDaylight`. Add a citation. |
| 46 | 103 | The iOS 27.2 SDK shows no new DeviceActivity API after 26.4 | SDK | CONFIRMED | Highest availability: DeviceActivity iOS 26.4, FamilyControls 26.4, `_DeviceActivity_SwiftUI` 18.0. (ManagedSettings has 26.5 additions.) |
| 47 | 109 | Step 1: enroll as an individual (99 USD) or join an institutional team | What's included; 803362 | CONFIRMED | See claims 2, 6 and 9. |
| 48 | 109 | Only the Account Holder can request distribution entitlements | [Capability requests](https://developer.apple.com/help/account/capabilities/capability-requests) | CONFIRMED | "Required role: Account Holder." The [Requesting](https://developer.apple.com/documentation/familycontrols/requesting-the-family-controls-entitlement) page agrees. |
| 49 | 110 | Step 2: Aaron's Mac has Xcode 27.2 with the iOS 27.2 SDK, meeting the "Xcode 26 or later" rule | [Upcoming requirements](https://developer.apple.com/news/upcoming-requirements/) | CONFIRMED | `xcodebuild -version`: Xcode 27.2, build 27B52; `-showsdks`: iOS 27.2. Apple: since 28 Apr 2026, "built with Xcode 26 or later". |
| 50 | 110 | Set the deployment target to iOS 26.4 | SDK | CONFIRMED | Typecheck at iOS 26.0 fails: "'approvedWithDataAccess' is only available in iOS 26.4 or newer". |
| 51 | 111 | Step 3: capabilities Family Controls, App Groups, Family Controls App and Website Usage | entitlement doc | CONFIRMED | Doc: enable "the Family Controls App And Website Usage" capability on the target. App Groups is available on all tiers (capability table). |
| 52 | 111 | Adding the last one removes plain `.approved` as a user choice | 820283 | PARTLY | A single unanswered developer report (claim 22), stated in the table as fact. Attribute it. |
| 53 | 112 | Step 4: Device Activity Report Extension template in Xcode 27.2; same `DeviceActivityReport.Context` in app and extension | local Xcode | CONFIRMED | The template folder exists. `TotalActivityReport.swift` comment: if your app initializes a report "with this context", the extension's scene renders it. Apple: the template enables Family Controls automatically. |
| 54 | 113 | Step 5: Monitor extension optional; community-reported 6 MB limit; threshold bug | none cited | CONFIRMED | Template exists. "limit=6 MB" is reported in threads [735454](https://developer.apple.com/forums/thread/735454) and [823431](https://developer.apple.com/forums/thread/823431) (snippets). Add a citation. |
| 55 | 114 | Step 6: `requestAuthorization(for: .individual)` uses Face ID or Touch ID | [requestAuthorization](https://developer.apple.com/documentation/familycontrols/authorizationcenter/requestauthorization%28for:%29) | CONFIRMED | "the device tries to authorize that individual using Face ID or Touch ID". |
| 56 | 115 | Step 7: physical iPhone with Developer Mode | none cited | CONFIRMED | Apple: turn on Developer Mode "to run your app on the device through Xcode" ([doc](https://developer.apple.com/documentation/xcode/enabling-developer-mode-on-a-device)). Add the citation. |
| 57 | 115 | In the Simulator, authorization never completes | [DEV](https://dev.to/twillywill/the-ios-screen-time-api-in-2026-what-apples-docs-dont-tell-you-151e) | CONFIRMED | Article: on iOS 26 simulators "authorization never completes". A single third-party source. |
| 58 | 115 | Screen Time must be turned on | none | PARTLY | No source found. Plausible, but it is an assumption; label it. |
| 59 | 116 | Step 8: request Family Controls (Distribution) once per bundle ID via Apple's form, wait for "Assigned"; form URL | [Requesting the entitlement](https://developer.apple.com/documentation/familycontrols/requesting-the-family-controls-entitlement) | CONFIRMED | "submit the same request for the extension"; status "Assigned". The doc's link target is exactly `https://developer.apple.com/contact/request/family-controls-distribution`, which redirects to Apple sign-in. |
| 60 | 116 | "Apple states no waiting time; file on day one ([Apple])" | Requesting page | PARTLY | Apple states no waiting time (true). "File on day one" is the DEV blog's advice ("file all four requests on the first day"), not Apple's. |
| 61 | 116 | Step 8 lists only Family Controls (Distribution) | Requesting page | PARTLY | Apple does not say whether the App and Website Usage entitlement needs its own approval. The screentime.md README says Apple must approve both entitlements; thread 844623 (snippet) asks the same. Mention it. |
| 62 | 117 | Step 9: up to 100 internal testers right away, 10,000 external after Beta App Review | [TestFlight](https://developer.apple.com/testflight/) | CONFIRMED | "up to 100 members of your development team"; "up to 10,000 external testers", with the first build "approved by App Review for TestFlight". Internal testers must hold a team role. |
| 63 | 117 | Reviewers outside the EU see only `.approved` | approvedWithDataAccess; issue #68 | CONFIRMED | Outside the EU, `authorizationStatus` "never returns `approvedWithDataAccess`". Phrased conditionally, so correct. |
| 64 | 119 | For Aaron's own data steps 1 to 7 suffice; a development build reaches data access in any region; no distribution approval needed | approvedWithDataAccess | CONFIRMED | Apple: develop and test "on devices in all regions". Distribution approval is needed only "to distribute" ([Configuring](https://developer.apple.com/documentation/xcode/configuring-family-controls)). Forum threads 844541 and 856132 report working development builds. |
| 65 | 146 | "Uploading is an intended use under Apple's 'for use in another app or platform' wording" | activityData doc | PARTLY | The doc says "export … for use in another app or platform", not upload. DPLA §3.3.3(P) (claim 66) restricts sharing, and developer thread 857037 asks whether the clause applies to this API, unanswered. |
| 66 | 146 | "One rule still applies: App Review guideline 4.10 forbids monetizing Screen Time APIs" | [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) | CONTRADICTED | [DPLA §3.3.3(P)](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/): usage data "may only be used for providing family controls, or individual device management", and may not be shared "beyond … the individual and their device". The primary purpose must be family controls or individual focus/productivity. No EU exception exists in the DPLA. |
| 67 | 146 | Guideline 4.10 forbids monetizing Screen Time APIs | App Review Guidelines | CONFIRMED | 4.10: "You may not monetize built-in capabilities … such as … Screen Time APIs." |

## The Swift sketch (lines 121 to 144)

**Method:** I copied the sketch unchanged into `main.swift` in the scratch folder, so top-level `await` is allowed, and ran:

```bash
xcrun swiftc -typecheck -sdk "$(xcrun --sdk iphoneos --show-sdk-path)" -target arm64-apple-ios26.4 main.swift
```

The run used Xcode 27.2 (27B52), Swift 6.4.2, and the iOS 27.2 SDK. A typecheck says nothing about runtime behaviour, and nothing was run on a device.

**Result: it does not compile as written.** Two errors:

1. `main.swift:8:22: error: cannot find 'DateInterval' in scope`. `DateInterval` is a Foundation type. The sketch imports only FamilyControls and DeviceActivity, and their own `import Foundation` is not re-exported.
2. After adding `import Foundation`: `error: value of type 'DeviceActivityData' has no member 'activitySegments'`. In the iOS 27.2 SDK, `activitySegments`, `ActivitySegment.categories`, `CategoryActivity.applications` and `.webDomains`, and `DeviceActivityResults` are declared in `_DeviceActivity_SwiftUI.swiftinterface`. That is a cross-import overlay (`DeviceActivity.framework/Modules/DeviceActivity.swiftcrossimport/SwiftUI.swiftoverlay`), which loads only when the file imports **both** DeviceActivity and SwiftUI. Xcode's own report template imports SwiftUI for this reason.

**Fix:** add `import SwiftUI`. It also brings Foundation, so it fixes both errors. With that one line, the sketch typechecks with no errors (one "unused `app`" warning).

**Everything else matches the SDK as written:**
- `AuthorizationCenter.shared` exists.
- `requestAuthorization(for: FamilyControlsMember) async throws` (iOS 16+) and `.individual` exist.
- `authorizationStatus == .approvedWithDataAccess` works: the case is iOS 26.4+ and the type is Equatable.
- `DeviceActivityFilter(segment:)` resolves to the second initializer (`devices` defaults to nil). `.daily(during:)` and `.hourly(during:)` exist.
- `DeviceActivityData.activityData(filteredBy:using:)` is `@available(iOS 26.4, *)` and returns `some AsyncSequence<DeviceActivityData, any Error>`, so `for try await` is correct. `.live` exists.
- `segment.dateInterval`, `app.application.bundleIdentifier` (`String?`), `app.totalActivityDuration`, `app.numberOfPickups`, `app.numberOfNotifications` all exist.
- `DeviceActivityReport(_:filter:)` exists for the else branch.
- The sketch's open question ("check whether these inner loops need `try`") has an answer: **they do not**. `DeviceActivityResults.Iterator.next()` is `async`, not `throws`, and its Failure type is `Never`, so `for await` is correct.

**Availability:** with a deployment target below iOS 26.4, the compiler rejects `approvedWithDataAccess` and `activityData`, which is consistent with step 2. Top-level `try await` only works in `main.swift` or a script; in an app the code must sit in an `async` function.

**Proposed replacement code.** It typechecks with no errors or warnings in Swift 5 mode, and in Swift 6 mode with `-default-isolation MainActor` (the new-project default), against both the iOS 27.2 device SDK and the Simulator SDK, deployment target 26.4:

```swift
import SwiftUI          // also brings Foundation; needed for activitySegments/categories/applications (DeviceActivity+SwiftUI overlay)
import FamilyControls
import DeviceActivity

struct AppRow: Codable { let start: Date; let bundleID: String?; let seconds: Double; let pickups: Int; let notifications: Int }

func exportLast4Weeks() async throws -> [AppRow] {             // untested on a device
    let center = AuthorizationCenter.shared
    try await center.requestAuthorization(for: .individual)        // Face ID / Touch ID
    guard center.authorizationStatus == .approvedWithDataAccess else {
        return []   // .approved only: embed DeviceActivityReport(context, filter:) and let the extension draw the numbers
    }
    let last4Weeks = DateInterval(start: .now.addingTimeInterval(-28 * 86_400), end: .now)
    let filter = DeviceActivityFilter(segment: .daily(during: last4Weeks))   // .hourly(during:) for hours
    var rows: [AppRow] = []
    for try await data in DeviceActivityData.activityData(filteredBy: filter, using: .live) {
        for await segment in data.activitySegments {               // inner sequences never throw
            for await category in segment.categories {
                for await app in category.applications {
                    rows.append(AppRow(start: segment.dateInterval.start,
                                       bundleID: app.application.bundleIdentifier,
                                       seconds: app.totalActivityDuration,
                                       pickups: app.numberOfPickups,
                                       notifications: app.numberOfNotifications))
                }
            }
        }
    }
    return rows
}
```

The minimal alternative keeps the report's sketch as is and adds `import SwiftUI` after `import DeviceActivity`. The comment on line 132 then becomes `// no try needed: these sequences never throw`.

## Proposed replacements for every non-CONFIRMED claim

Line numbers refer to the current report.

- **#1, line 64 (heading):** `## Apple's developer route costs 99 USD, and customer installs can export data only on EU devices with an EU Apple Account`
- **#9, line 68:** `The DTS engineer's suggestion is to get invited to an institution's existing developer team; with the University Program gone and fee waivers limited to organisations, that is the only free option this research found.`
- **#13, line 72:** `In June 2026 a reply in another thread said detailed usage data is "legally and technically treated as highly sensitive" and stays on the device that generated it ([thread 834794](https://developer.apple.com/forums/thread/834794)).` (This version uses only snippet-verified wording. If the original quote stays, mark it as taken from the research notes, not re-checked: the forum page sits behind Apple's human-verification check.)
- **#19, line 76:** `- **Development builds** reach the status "on devices in all regions" when signed "by using an Apple-provided provisioning profile"; forum reports show this works with ordinary Xcode development builds ([thread 844541](https://developer.apple.com/forums/thread/844541)).`
- **#21, line 78:** `- **Only one app per device** can hold the status at a time. If a person grants data access to a second app, the first app's status reverts to .notDetermined ([approvedWithDataAccess](https://developer.apple.com/documentation/familycontrols/authorizationstatus/approvedwithdataaccess)).`
- **#26, line 82:** `An early open-source app built on this path, **screentime.md** (repository created on 28 November 2026), is EU-only on iOS 26.4+.`
- **#28, line 82:** `Its maintainer added a demo mode because App Review usually runs outside the EU, where reviewers see empty screens ([issue #68](https://github.com/CodyBontecou/screentime.md/issues/68)).`
- **#29, line 82:** `If it ships, an EU iPhone user gets file export without writing any code, but behind a hard paywall: JSON, CSV, endpoint and scheduled exports need a Pro subscription ([screentime.md](https://github.com/CodyBontecou/screentime.md)).`
- **#31, line 90 (table row):** `| Report | user (Apple ID, name, role individual or child), device (name; model iPhone, iPod, iPad or Mac), segment interval, last-updated date |`
- **#33, line 93 (table row):** `| App | app (an Application whose bundle ID should be readable under data access; Apple documents real bundle IDs only for FamilyActivityData, so test this), duration, **pickups, notifications** |`
- **#35, line 96:** `The finest grain is the **hour**. The API has no per-session log: each segment carries only its longest activity (start and end) and the time of the first pickup, and there is no unlock count and no screen-on event.`
- **#40, line 100:** `DTS called it "a known issue that is currently being investigated" ([thread 809410](https://developer.apple.com/forums/thread/809410)), and developers still reported it on iOS 26.5.2 ([thread 838510](https://developer.apple.com/forums/thread/838510)); a later report of it on iOS 26.6 and iOS 27 ([thread 808470](https://developer.apple.com/forums/thread/808470)) could not be re-checked.`
- **#52, line 111 (step 3 notes):** `According to one unanswered forum report, adding the last one removes plain .approved as a user choice ([thread 820283](https://developer.apple.com/forums/thread/820283))`
- **#58, line 115 (step 7):** `Run on a **physical iPhone** with Developer Mode on ([Apple](https://developer.apple.com/documentation/xcode/enabling-developer-mode-on-a-device)) and, presumably, Screen Time turned on`
- **#60 and #61, line 116 (step 8 notes):** `Apple states no waiting time ([Apple](https://developer.apple.com/documentation/familycontrols/requesting-the-family-controls-entitlement)); a developer blog advises filing every request on day one ([DEV](https://dev.to/twillywill/the-ios-screen-time-api-in-2026-what-apples-docs-dont-tell-you-151e)). Apple does not say whether the App and Website Usage entitlement needs its own approval; screentime.md lists both entitlements as awaiting Apple ([README](https://github.com/CodyBontecou/screentime.md)).`
- **#65 and #66, line 146:** `The results can then be written to a JSON or CSV file and shared via the share sheet. Apple's documentation presents the method as a way "to export family activity data, for use in another app or platform", but the Developer Program License Agreement (§3.3.3(P)) still restricts Family Controls usage data to family controls or individual device management and forbids sharing it "beyond … the individual and their device" ([DPLA](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/)). Whether that clause applies unchanged to the EU export API is an open question with no Apple answer ([thread 857037](https://developer.apple.com/forums/thread/857037)). App Review guideline 4.10 also forbids monetizing Screen Time APIs ([App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)).`
- **Uncited but confirmed (#44, #45, #54, #56):** add citations. For #44 and #45: `(checked in the macOS 27.2 and iOS 27.2 SDKs)`. For #54: [thread 735454](https://developer.apple.com/forums/thread/735454). For #56: Apple's Developer Mode page.
- **Line 86 citation:** cite `_DeviceActivity_SwiftUI.swiftinterface` alongside `DeviceActivity.swiftinterface`. The segment, category and app sequences are declared only there.

## Internal consistency with the summary (lines 1 to 23) and the conclusion

| Place | Issue | Proposed fix |
|---|---|---|
| Line 3 (summary) | "requires the paid Apple Developer Program (99 USD a year) …" and "in customers' hands only on devices in the EU signed in with an EU Apple Account": consistent with lines 64 to 147 and with Apple's docs. | None. |
| Line 18 (table) | "except EU apps using the iOS 26.4 data-access API": consistent. | None. |
| Line 21 (table) | "export only in the EU since iOS 26.4" omits the any-region development builds (lines 76, 119). It is the same simplification as the line 64 heading. | `paid account; view-only worldwide; export for customers only on EU devices with EU accounts since iOS 26.4 (development builds in any region)` |
| Line 292 (conclusion) | "Regulation has opened the iPhone's door" contradicts line 80 ("no source confirms" a DMA link). "For EU accounts" omits device location. "Only after Apple approves the entitlement" contradicts line 119 (own development build needs no approval). | `Apple has opened the iPhone's door only partway, and only in the EU (probably for regulatory reasons, though no source says so): for customer installs on EU devices with EU accounts, for one app per device, and for distribution only after Apple approves the entitlement.` |
| Line 284 (exhibition, outside my part) | Running Aaron's development build on a team member's phone and showing its numbers to visitors conflicts with DPLA §3.3.3(P): its purpose limit and its ban on sharing "beyond … the individual and their device". The section should at least name this licence risk. | Add: `Showing a phone's usage data to other people may fall outside the purposes the Developer Program License Agreement allows for Family Controls data (§3.3.3(P)); check this before building the exhibit.` |
| Line 294 | "whether 99 USD buys enough for a single demo phone": consistent with the step table. | None. |
