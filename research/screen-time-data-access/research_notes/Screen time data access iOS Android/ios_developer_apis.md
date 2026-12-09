# iOS developer route to Screen Time and device-usage data (state: 9 Dec 2026)

Labels used throughout:
- **[Verified]**: I opened the primary source: Apple documentation (read through Apple's documentation JSON endpoint `developer.apple.com/tutorials/data/documentation/...json`, which serves the same text as the HTML page), the Swift interface files of the iOS 27.2 SDK installed on this Mac, Xcode's own templates, or the Apple Developer help pages.
- **[Forum report]**: from one forum thread or one developer post (number of independent reporters given where it matters).
- **[Inference]**: my own conclusion from the cited material.

Local primary sources used (Xcode 27.2, build 27B52, installed at `/Applications/Xcode.app`; `xcodebuild -showsdks` lists iOS 27.2, iOS Simulator 27.2, macOS 27.2 SDKs; the Mac runs macOS 27.2.1):
- SDK-FC = [FamilyControls.swiftinterface, iOS 27.2 SDK](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/FamilyControls.framework/Modules/FamilyControls.swiftmodule/arm64e-apple-ios.swiftinterface)
- SDK-DA = [DeviceActivity.swiftinterface, iOS 27.2 SDK](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/DeviceActivity.framework/Modules/DeviceActivity.swiftmodule/arm64e-apple-ios.swiftinterface)
- SDK-DAUI = [_DeviceActivity_SwiftUI.swiftinterface, iOS 27.2 SDK](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/_DeviceActivity_SwiftUI.framework/Modules/_DeviceActivity_SwiftUI.swiftmodule/arm64e-apple-ios.swiftinterface)
- SDK-MS = [ManagedSettings.swiftinterface, iOS 27.2 SDK](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/ManagedSettings.framework/Modules/ManagedSettings.swiftmodule/arm64e-apple-ios.swiftinterface)
- XC-TPL = [Xcode 27.2 iOS Application Extension templates folder](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/Library/Xcode/Templates/Project%20Templates/iOS/Application%20Extension/)

---

## Q1. What usage data can a third-party iOS app read on iOS 26/27, at what granularity, and can it leave the device?

### Takeaway
There are now **two tiers**. (a) Worldwide, with plain `.approved` authorization, usage data (per-app/category/web-domain durations, pickups, notifications, hourly/daily/weekly segments) is only visible **inside a sandboxed DeviceActivityReport extension that renders a SwiftUI view**; Apple DTS says the sandbox is deliberate and the numbers cannot be exported to the app, an App Group, or the network. (b) Since **iOS 26.4**, an app with the new `com.apple.developer.family-controls.app-and-website-usage` entitlement can reach `.approvedWithDataAccess` and call `DeviceActivityData.activityData(filteredBy:using:)` from the app itself, which Apple's docs explicitly describe as a way "to export family activity data, for use in another app or platform"; for customer installs this only works on devices **located in the EU and signed in with an EU Apple Account** (see Q2).

### Cited Findings
**Data model (identical for the report extension and the 26.4 export API)**
- [Verified] `DeviceActivityData` has `user` (`appleID: String?`, `nameComponents`, `role` individual/child), `device` (`name: String?`, `model` = iPhone/iPod/iPad/mac), `segmentInterval`, `lastUpdatedDate` — [SDK-DA](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/DeviceActivity.framework/Modules/DeviceActivity.swiftmodule/arm64e-apple-ios.swiftinterface)
- [Verified] Hierarchy: `DeviceActivityData.activitySegments` → `ActivitySegment` { `dateInterval`, `totalActivityDuration`, `longestActivity: DateInterval?`, `firstPickup: Date?`, `totalPickupsWithoutApplicationActivity: Int` } → `.categories` → `CategoryActivity` { `category: ActivityCategory`, `totalActivityDuration` } → `.applications` → `ApplicationActivity` { `application: Application`, `totalActivityDuration`, `numberOfPickups`, `numberOfNotifications` } and `.webDomains` → `WebDomainActivity` { `webDomain`, `totalActivityDuration` }. The child sequences are `DeviceActivityResults<…>` AsyncSequences declared in the `_DeviceActivity_SwiftUI` overlay — [SDK-DA](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/DeviceActivity.framework/Modules/DeviceActivity.swiftmodule/arm64e-apple-ios.swiftinterface); [SDK-DAUI](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/_DeviceActivity_SwiftUI.framework/Modules/_DeviceActivity_SwiftUI.swiftmodule/arm64e-apple-ios.swiftinterface)
- [Verified] Pickups and notifications exist only per app (`numberOfPickups`, `numberOfNotifications`) plus `totalPickupsWithoutApplicationActivity` and `firstPickup` per segment; there is no screen-unlock count or "screen on" event stream — [SDK-DA](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/DeviceActivity.framework/Modules/DeviceActivity.swiftmodule/arm64e-apple-ios.swiftinterface)
- [Verified] Granularity: `DeviceActivityFilter.SegmentInterval` is `.hourly(during:)` (default: start of today until now), `.daily(during:)`, `.weekly(during:)`; filters by `users` (`.all`, `.children`), `devices` (set of models), and sets of application/category/web-domain tokens — [SDK-DA](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/DeviceActivity.framework/Modules/DeviceActivity.swiftmodule/arm64e-apple-ios.swiftinterface)

**Report extension sandbox (worldwide path)**
- [Verified] Apple: "To protect the user's privacy, your extension runs in a sandbox. This sandbox prevents your extension from making network requests or moving sensitive content outside the extension's address space." Extension point `com.apple.deviceactivityui.report-extension`; data is only provided if the user authorized the app for Family Controls — [DeviceActivityReport docs](https://developer.apple.com/documentation/deviceactivity/deviceactivityreport)
- [Verified] The extension implements `DeviceActivityReportScene.makeConfiguration(representing: DeviceActivityResults<DeviceActivityData>) async -> Configuration` and returns a SwiftUI `content` view; the host app only embeds `DeviceActivityReport(context, filter:)` as a view — [SDK-DAUI](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/_DeviceActivity_SwiftUI.framework/Modules/_DeviceActivity_SwiftUI.swiftmodule/arm64e-apple-ios.swiftinterface)
- [Verified, Apple DTS, Mar 2026] Asked whether Screen Time is "trapped inside DeviceActivityReport on purpose": "Yes. Some app extensions handle extremely sensitive data that shouldn't leave the device. The system runs such appexen in a read-only sandbox" — [Forum thread 817516](https://developer.apple.com/forums/thread/817516)
- [Verified, Apple DTS, Mar 2026] Developer tried App Group UserDefaults, App Group file, writing in `makeConfiguration`; DTS: the extension is intentionally sandboxed so data cannot be exported to the containing app — [Forum thread 818174](https://developer.apple.com/forums/thread/818174)
- [Verified, Apple DTS, Jun 2026, iOS 26.4.1] App Group write from the report extension fails with "setting preferences outside an application's container requires user-preference-write or file-write-data sandbox access"; DTS: "Detailed usage data is legally and technically treated as highly sensitive, and the framework intentionally forces that data to remain on the device where it was generated" and "not a missing feature; it is a fundamental, deliberate architectural decision." Also: a parent device's report with `users: .children` showed the parent's own data — [Forum thread 834794](https://developer.apple.com/forums/thread/834794)
- [Forum report, Feb 2026] One developer reports every persistence route from the report extension fails with EPERM (Core Data, JSON, App Group UserDefaults, Keychain, POSIX, SQLite, iCloud KV) and claims DeviceActivityMonitor has the same restriction — [Forum thread 809823](https://developer.apple.com/forums/thread/809823); contradicted for the monitor extension by [Forum thread 834794](https://developer.apple.com/forums/thread/834794), where the poster's working setup is a DeviceActivityMonitor extension writing aggregate totals to an App Group and the host app syncing them via CloudKit.
- [Forum report, Dec 2025] A developer said the host app could reconstruct raw activity data from the report and that Apple Security closed the report as "expected behavior"; technique not disclosed; another developer (Quappi) calls it "most likely a misunderstanding" and advises not building on it — [Forum thread 809823](https://developer.apple.com/forums/thread/809823)

**Opaque tokens outside the extension**
- [Verified] `ManagedSettings.Application` has `bundleIdentifier: String?`, `token: ApplicationToken?`, `localizedDisplayName: String?`; Apple: "When you access this property outside that extension, the value is `nil`" (refers to the shield-configuration extension) — [Application.bundleIdentifier docs](https://developer.apple.com/documentation/managedsettings/application/bundleidentifier); [SDK-MS](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/ManagedSettings.framework/Modules/ManagedSettings.swiftmodule/arm64e-apple-ios.swiftinterface)
- [Verified] Tokens can only be shown via `Label(applicationToken)` / `FamilyActivityTitleView` / `FamilyActivityIconView` (system-rendered views) — [SDK-FC](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/FamilyControls.framework/Modules/FamilyControls.swiftmodule/arm64e-apple-ios.swiftinterface)
- [Verified] New in iOS 26.5: `ManagedSettingsStore.TokenExpiryMessage` ("posted … when ManagedSettingsStore tokens are expired. Use these messages to refresh tokens in your database") and `ManagedSettingsStore.refresh(_:)` for application/category/web-domain tokens, so stored tokens can expire — [TokenExpiryMessage docs](https://developer.apple.com/documentation/managedsettings/managedsettingsstore/tokenexpirymessage); [SDK-MS](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/ManagedSettings.framework/Modules/ManagedSettings.swiftmodule/arm64e-apple-ios.swiftinterface)

**History depth**
- [Forum report, May 2023, unanswered] "data only becomes accessible once the extension has been installed (so the extension isn't reading the screentime data already collected on device)"; no Apple answer on how far back queries reach — [Forum thread 730624](https://developer.apple.com/forums/thread/730624)

**App Review**
- [Verified] Guideline 4.10: "You may not monetize built-in capabilities … such as … Screen Time APIs." No other guideline mentions Screen Time — [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)

### Inferences
- [Inference] For the "Your 2026, unwrapped" exhibit, the worldwide path can show a visitor's numbers on their own phone (rendered by the report extension), but cannot send them to Supabase. Only the EU 26.4 path (Q2) lets the app read and upload numbers legitimately.
- [Inference] Because the main app never sees report numbers on the worldwide path, any "workaround" that leaks them (screenshots/OCR of the report view, side channels) contradicts Apple's stated intent in threads 817516/818174/834794 and is an App Review risk; I found no App Review statement endorsing one.
- [Inference] A full-year "Wrapped" is unlikely: thread 730624 suggests data is only available from install onwards, and Apple documents no retention period. Treat anything older than a few weeks as unverified until tested on a device.

### Gaps
- Apple documents no retention window for DeviceActivityData (how far back `.daily(during:)` can reach). Needs an on-device test.
- The doc comment that Quinn says explains the sandbox more clearly (thread 817516) is not on the public web page I read.

---

## Q2. The EU change in iOS 26.4: what exactly was added, for whom, and can data leave the device?

### Takeaway
**Verified in Apple's docs and in the installed SDK:** iOS 26.4 added `AuthorizationStatus.approvedWithDataAccess`, `FamilyActivityData` (real bundle IDs, domains, category names), `DeviceActivityData.activityData(filteredBy:using:)` with `.cached`/`.live` policies, new error types, and the entitlement `com.apple.developer.family-controls.app-and-website-usage`. Development builds work in **any region**; **customer installs** work only on devices **located in the EU and signed in with an Apple Account whose country/region is in the EU**; **only one app per device** can hold the status. Apple's own docs describe `activityData` as being for export "for use in another app or platform", so upload/CSV from the main app is the intended use. I found **no Apple DMA announcement** naming this feature.

### Cited Findings
- [Verified] `approvedWithDataAccess` (iOS/iPadOS 26.4): "The person, parent, or guardian approved the request for authorization with access to non-tokenized family activity data." It "grants everything that approved allows, and additionally lets your app use FamilyActivityData to fetch the actual bundle identifiers of installed applications, domain names of visited websites, and display names of activity categories … It also grants access to activityData(filteredBy:using:)." — [approvedWithDataAccess docs](https://developer.apple.com/documentation/familycontrols/authorizationstatus/approvedwithdataaccess)
- [Verified] Same page: "Only one app at a time can hold this authorization status on a given device. If a person grants data access to a different app, your app's status reverts to `.notDetermined`." — [approvedWithDataAccess docs](https://developer.apple.com/documentation/familycontrols/authorizationstatus/approvedwithdataaccess)
- [Verified] Same page: "You may develop and test an app that achieves this status on devices in all regions by using an Apple-provided provisioning profile. Customer installations of your app can only achieve this status on devices located in the EU that are signed in with an Apple Account with an EU country or region. On devices outside the EU, authorizationStatus never returns approvedWithDataAccess, and any attempt to access FamilyActivityData properties fails with unavailable." — [approvedWithDataAccess docs](https://developer.apple.com/documentation/familycontrols/authorizationstatus/approvedwithdataaccess)
- [Verified] `activityData(filteredBy:using:)` (iOS 26.4): `static func activityData(filteredBy filter: DeviceActivityFilter = .init(), using policy: DeviceActivityData.Policy = .cached) -> some AsyncSequence<DeviceActivityData, any Error>`. Discussion: "Use this method to export family activity data, for use in another app or platform." Requires status `approvedWithDataAccess` and the app-and-website-usage entitlement; customer installs only in the EU with an EU Apple Account, "Otherwise, it throws an error." — [activityData docs](https://developer.apple.com/documentation/deviceactivity/deviceactivitydata/activitydata(filteredby:using:)); declaration confirmed in [SDK-DA](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/DeviceActivity.framework/Modules/DeviceActivity.swiftmodule/arm64e-apple-ios.swiftinterface)
- [Verified] `DeviceActivityData.Policy`: `.cached` ("fetches device activity data from the cache") and `.live` ("A request to fetch live data may return cached data if the system updated the cache recently"). `DeviceActivityData.Error`: `.unavailable` ("the person must be in a region that supports data access"), `.unauthorized`, `.missingData` ("If fetching cached data returns this error, fetching live data may resolve the issue") — [Policy docs](https://developer.apple.com/documentation/deviceactivity/deviceactivitydata/policy); [Policy.live](https://developer.apple.com/documentation/deviceactivity/deviceactivitydata/policy/live); [Error.unavailable](https://developer.apple.com/documentation/deviceactivity/deviceactivitydata/error/unavailable); [Error.missingData](https://developer.apple.com/documentation/deviceactivity/deviceactivitydata/error/missingdata)
- [Verified] `FamilyActivityData.shared` (iOS 26.4) exposes `installedApplications: [Application]` ("Each application contains both a bundleIdentifier and a token"), `visitedWebDomains: [WebDomain]` ("Each web domain contains both a domain and a token"), `activityCategories: Set<ActivityCategory>`; all `get async throws` — [FamilyActivityData docs](https://developer.apple.com/documentation/familycontrols/familyactivitydata); [installedApplications](https://developer.apple.com/documentation/familycontrols/familyactivitydata/installedapplications); [visitedWebDomains](https://developer.apple.com/documentation/familycontrols/familyactivitydata/visitedwebdomains); [SDK-FC](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/FamilyControls.framework/Modules/FamilyControls.swiftmodule/arm64e-apple-ios.swiftinterface)
- [Verified] Entitlement page "Family Controls App and Website Usage" (iOS 26.4): "A Boolean value that indicates whether the app may, with the person's permission, access app and website usage information from the current device." Add it "by enabling the Family Controls App And Website Usage on your target in Xcode." — [Entitlement docs](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.family-controls.app-and-website-usage)
- [Verified] Also new in 26.4: `FamilyControlsError.unauthorized` ("The calling app must be authorized to provide parental controls and access data"); all these symbols are `@available(macOS, unavailable)` — [FamilyControlsError.unauthorized](https://developer.apple.com/documentation/familycontrols/familycontrolserror/unauthorized); [SDK-FC](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/FamilyControls.framework/Modules/FamilyControls.swiftmodule/arm64e-apple-ios.swiftinterface)
- [Verified] There is no separate "request data access" method: the only request call is still `requestAuthorization(for: FamilyControlsMember) async throws` — [SDK-FC](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/FamilyControls.framework/Modules/FamilyControls.swiftmodule/arm64e-apple-ios.swiftinterface)
- [Forum report, Mar 2026, 0 replies] Once the app-and-website-usage capability is added, "anyone on iOS 26.4 and above can either only approve full access or no access at all"; plain `.approved` becomes impossible to obtain — [Forum thread 820283](https://developer.apple.com/forums/thread/820283)
- [Forum report, Sep 2026] Development build reaches `.approvedWithDataAccess`; the App Store build (entitlements confirmed with `codesign`) returns `.approved` on the same device; the accepted (community, not Apple) answer: "approvedWithDataAccess is accessible only in the eu … it works on dev devices everywhere" — [Forum thread 844541](https://developer.apple.com/forums/thread/844541)
- [Verified, third-party repo] The screentime.md app (GitHub) states: "The iPhone app is for EU users only: outside the EU, iOS approves Screen Time without data access", needs iOS 26.4 as "the first version that lets apps read Screen Time data", and exports Markdown/JSON/CSV or POSTs to a user endpoint; its README lists Apple's approval of the Family Controls entitlements as a pending pre-release step — [screentime.md README](https://github.com/CodyBontecou/screentime.md); its issue #68 (4 Dec 2026) adds a demo mode because App Review devices are usually outside the EU and see empty screens (2.1/4.2 rejection risk) — [screentime.md issue #68](https://github.com/CodyBontecou/screentime.md/issues/68)
- [Verified, absence] A web search for an Apple or European Commission announcement tying this API to the DMA returned only general DMA interoperability material (case DMA.100203), nothing naming Screen Time data access — [EC case summary DMA.100203](https://ec.europa.eu/competition/digital_markets_act/cases/20253/DMA_100203_1283.pdf)

### Inferences
- [Inference] Austria is in the EU, so a visitor in Vienna with an Austrian (or other EU) Apple Account on iOS 26.4+ meets the region rule. A visitor with e.g. a US or Swiss Apple Account, or a device "located" outside the EU, gets only `.approved`.
- [Inference] The data the export API returns is the same `DeviceActivityData` struct as Q1, so the main app can get raw per-app seconds, per-app pickups and notifications, real bundle IDs (via `Application.bundleIdentifier` under data access and `FamilyActivityData`), per-domain seconds, and hourly/daily/weekly segments, then upload it (Supabase) or write CSV. Apple's wording "for use in another app or platform" supports this.
- [Inference] The "Apple-provided provisioning profile" for any-region testing is most likely the normal Xcode-managed development profile; this means Aaron can test the full data path on his own iPhone with a paid account regardless of where Apple thinks the device is.
- [Inference] The "only one app per device" rule matters for an exhibition: if a visitor already uses another data-access app (e.g. a future screentime.md), granting it to the exhibition app reverts the other one.
- [Inference] It is very likely this was added for DMA compliance (EU-only, interoperability framing "for use in another app or platform"), but I found no primary source saying so.

### Gaps
- How iOS decides a device is "located in the EU" (storefront, region setting, GPS/IP?) is not documented.
- Whether TestFlight builds count as "customer installations" (EU-only) or as development (all regions) is not documented; thread 844541 covers App Store builds only. Needs a test.
- Whether the app-and-website-usage entitlement needs its own Apple approval for distribution (beyond the Family Controls distribution request) is not stated anywhere I could read. It is absent from Apple's "Supported capabilities (iOS)" table.
- Whether `activityData` can reach back further than the report extension (history depth) is not documented.
- The exact wording of the new system permission sheet is not documented (thread 820283 says it mentions seeing usage).

---

## Q3. DeviceActivityMonitor: schedules, thresholds, limits, the iOS 26/27 misfire bugs, and whether thresholds can rebuild a usage log

### Takeaway
DeviceActivityMonitor gives callbacks (interval start/end, threshold reached, warnings), not data. Apple documents a "too many activities / too tightly scheduled" error but **no number**; the "20 activities" figure is **not verified**; the ~6 MB monitor memory limit is community-reported. The **premature `eventDidReachThreshold` bug is real and long-running**: reported since iOS 26 beta 1 (June 2025), Apple DTS called it "a known issue that is currently being investigated" (Jan 2026), a fix hoped for in 26.5 did not hold, and a developer still saw it on **iOS 26.6 and iOS 27 in Aug 2026**. Reconstructing a usage log from many small thresholds is possible in principle but unreliable and coarse.

### Cited Findings
- [Verified] API: `DeviceActivityCenter.startMonitoring(_:during:events:)`, `stopMonitoring(_:)`, `activities`, `schedule(for:)`, `events(for:)`; `DeviceActivitySchedule(intervalStart:intervalEnd:repeats:warningTime:)`; `DeviceActivityEvent(applications:categories:webDomains:threshold:includesPastActivity:)` (the last parameter since iOS 17.4); `MonitoringError` = `excessiveActivities`, `intervalTooLong`, `intervalTooShort`, `invalidDateComponents`, `unauthorized`; monitor callbacks `intervalDidStart/End`, `eventDidReachThreshold`, `intervalWillStartWarning`, `intervalWillEndWarning`, `eventWillReachThresholdWarning` — [SDK-DA](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/DeviceActivity.framework/Modules/DeviceActivity.swiftmodule/arm64e-apple-ios.swiftinterface)
- [Verified] Apple: "Attempting to monitor too many activities or activities that are too tightly scheduled can cause this method to throw an error … To avoid errors, reduce the number of unique, tightly-scheduled activities." No number given. The time zone at `nextInterval.start` is used for the whole interval — [startMonitoring docs](https://developer.apple.com/documentation/deviceactivity/deviceactivitycenter/startmonitoring(_:during:events:))
- [Verified] `includesPastActivity`: if true and the schedule does not start on a round hour, usage from the nearest round hour is included — [includesPastActivity docs](https://developer.apple.com/documentation/deviceactivity/deviceactivityevent/includespastactivity)
- [Forum report] No source found confirming a hard limit of 20 activities; developers note the docs don't identify the conditions for `excessiveActivities` — search results pointing to [Forum thread 710915](https://developer.apple.com/forums/thread/710915) (could not open: rate-limited) and [Forum thread 681955](https://developer.apple.com/forums/thread/681955)
- [Forum report, Oct 2026 blog] "schedules shorter than 15 minutes are rejected" (`intervalTooShort`); one threshold event per 15 s of usage was used; on iOS 26 later sub-minute thresholds "were coalesced or dropped" under intermittent use; `stopMonitoring`/restart triggers `intervalDidEnd`; a non-repeating schedule starting "now" is booked for the next day — [DEV: The iOS Screen Time API in 2026](https://dev.to/twillywill/the-ios-screen-time-api-in-2026-what-apples-docs-dont-tell-you-151e)
- [Forum reports, several] Monitor extension memory limit "limit=6 MB" (EXC_RESOURCE high watermark), no known way to raise it; a report extension thread cites ~100 MB — [Forum thread 735454](https://developer.apple.com/forums/thread/735454); [Forum thread 823431](https://developer.apple.com/forums/thread/823431); [Forum thread 756959](https://developer.apple.com/forums/thread/756959) (via search snippets; not opened)
- [Verified thread content] Thread 808470 "iOS 26 regression: DeviceActivityEvent: eventDidReachThreshold called immediately" (Nov 2025; 29 replies, 18k views): fires "after a couple of seconds" with `includesPastActivity` false; FB18061981, FB18927456, FB20817853. Apr 2026: Screen Time team said "most likely resolved in iOS 26.5 beta"; May 2026: reproduced on public 26.5, analytics "a couple hundred times per day"; Jun 2026 Apple: tracking FB18061981, no public updates; **Aug 2026 (Quappi): "still an issue we're seeing on iOS 26.6 and iOS 27."** Workaround: revoke and re-grant Screen Time permission (holds ~2 weeks) — [Forum thread 808470](https://developer.apple.com/forums/thread/808470)
- [Verified thread content] Thread 809410 "iOS 26.2 RC DeviceActivityMonitor.eventDidReachThreshold regression?" (Dec 2025; 31 replies): thresholds fire with 0 minutes of use, often on first pickup or when plugged into power (FB21267341, FB21450954); **Apple DTS (Jan 2026, accepted): "This is a known issue that is currently being investigated."** Reporter says it also affects Apple's own App Limits; still present in 26.3 RC and 26.4 final; Apr 2026 "so far so good" on 26.5 — [Forum thread 809410](https://developer.apple.com/forums/thread/809410)
- [Forum report] Same symptom threads: [811743](https://developer.apple.com/forums/thread/811743) (iOS 26.2), [812472](https://developer.apple.com/forums/thread/812472) (26.2 & 26.3, "hundreds of users affected") — via search results
- [Verified thread content, 0 replies] Thread 840907 (Aug 2026): early fire after ~5 min for a 10-min threshold; workaround treats the callback "only as a wake-up signal", validates against locally tracked time, re-arms a new monitor for the remaining time; author: "a defensive workaround, not a fix", "cannot correct Screen Time's internal activity data" — [Forum thread 840907](https://developer.apple.com/forums/thread/840907)
- [Forum report, older] Overcounting on iOS 17.6.1 — [Forum thread 763542](https://developer.apple.com/forums/thread/763542) (title only, via search)

### Inferences
- [Inference] A "threshold ladder" (events at 1, 2, 3 … minutes for "all activity" or per token, logged with timestamps into an App Group from the monitor extension) can yield an approximate cumulative-usage curve, and the main app may upload it (the monitor extension is not the read-only report sandbox, per the working setup in thread 834794). Limits: undocumented per-activity event and activity caps, 15-min minimum schedule, 6 MB extension memory, dropped/coalesced sub-minute events, and the open premature-fire bug that produces false readings. It only records from the moment monitoring starts, never past usage, and per-app attribution needs one event per app token.
- [Inference] For an exhibition it is not a substitute for real yearly data; it only makes sense for a multi-day field study, and even then the EU `activityData` path (Q2) is simpler and more accurate.
- [Inference] The iOS 27.2 SDK shows no new DeviceActivity API after 26.4 (no 27.x availability annotations in DeviceActivity or FamilyControls; ManagedSettings tops out at 26.5), so iOS 27 brought no Screen Time API changes for developers that could fix these limits — based on [SDK-DA](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/DeviceActivity.framework/Modules/DeviceActivity.swiftmodule/arm64e-apple-ios.swiftinterface) and [SDK-MS](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/ManagedSettings.framework/Modules/ManagedSettings.swiftmodule/arm64e-apple-ios.swiftinterface)

### Gaps
- No primary source for the "20 activities" limit or for a per-activity event limit.
- No report yet on whether the misfire persists on iOS 27.1/27.2 (latest dated report: Aug 2026, iOS 27 beta era).
- Apple publishes no memory limit for the monitor or report extension.

---

## Q4. Family Controls authorization modes: `.individual` vs `.child`

### Takeaway
`.individual` lets the device owner authorize the app for themselves with Face ID/Touch ID; `.child` needs a parent/guardian in the same Family Sharing group and adds anti-circumvention protections. For a self-tracking study or exhibition, `.individual` is the right mode.

### Cited Findings
- [Verified] `FamilyControlsMember` cases: `.child`, `.individual` (iOS 16+); `requestAuthorization(for:)` "With this function you can authorize parental controls for a child that's signed into the iCloud account on the device or a individual. A parent or guardian must authenticate a child's account, while individuals can authenticate their own account." — [requestAuthorization(for:) docs](https://developer.apple.com/documentation/familycontrols/authorizationcenter/requestauthorization(for:))
- [Verified] For `.individual`: "the device tries to authorize that individual using Face ID or Touch ID"; after authorization "the system removes any restrictions that prevent the user from bypassing parental controls so the user can delete an authorized app or sign out of iCloud as needed." — [requestAuthorization(for:) docs](https://developer.apple.com/documentation/familycontrols/authorizationcenter/requestauthorization(for:))
- [Verified] For children: "authorizing an app prevents the child user from deleting the app that provides parental controls. In addition, while a device has at least one app authorized for parental controls by a parent or guardian, the user can't sign out of iCloud." In visionOS-compatible iPhone apps, authorization always fails — [FamilyControls overview](https://developer.apple.com/documentation/familycontrols)
- [Verified] `DeviceActivityFilter.Users` has `.all` and `.children`; `DeviceActivityData.User.role` is `.individual` or `.child` — [SDK-DA](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/DeviceActivity.framework/Modules/DeviceActivity.swiftmodule/arm64e-apple-ios.swiftinterface)
- [Verified, Apple DTS] Cross-device child data to a third-party app on the parent's phone is not exposed — [Forum thread 834794](https://developer.apple.com/forums/thread/834794)

### Inferences
- [Inference] Data access (`approvedWithDataAccess`) is described for "the person, parent, or guardian", so it likely also works in `.child` mode on the child's device; irrelevant for the exhibit, which should use `.individual`.

### Gaps
- None material for this project.

---

## Q5. Is a developer account required, which kind, and which entitlements need extra Apple approval?

### Takeaway
**Yes, a paid Apple Developer Program membership (99 USD/year) is required** even just to run a Family Controls app on your own iPhone: the free Personal Team does not support the Family Controls (Development) capability, and neither does the Enterprise program. Distribution (TestFlight/App Store) additionally needs Apple's approval of **Family Controls (Distribution)**, requested **separately for the app and every Screen Time extension bundle ID**. The Developer University Program ended in May 2024; the free alternatives are joining TU Wien's own team (if it has one) or an institutional fee waiver (organizations only, not individuals).

### Cited Findings
- [Verified] Apple "Supported capabilities (iOS)" table: **Family Controls (development)** is marked for ADP only, not ADEP and not "Apple Developer" (free); footnote "*: Development only". App Groups, Background modes, HealthKit, Keychain sharing are available to free accounts; iCloud and Push notifications are not. Family Controls (Distribution), Family Controls App and Website Usage, and SensorKit are not in the table at all — [Supported capabilities (iOS)](https://developer.apple.com/help/account/reference/supported-capabilities-ios) (parsed from the page HTML: check-mark icons per column)
- [Verified] Column definitions: "Apple Developer: Apple Account holders who have agreed to the Apple Developer Agreement … No cost … and developers can't distribute apps." — [Supported capabilities (iOS)](https://developer.apple.com/help/account/reference/supported-capabilities-ios)
- [Verified, Apple DTS, Oct 2025] Xcode error with a free team: "Personal development teams, including "My Name", do not support the Family Controls (Development) capability." DTS: the free column "shows all the capabilities available to folks using free provisioning, aka a Personal Team. There's no supported way to use capabilities that aren't listed there … That doesn't help you with Family Controls, alas )-:" and "Many educational institutions have their own developer team … if you can blag an invite to said team, then that's a good way around these limitations." — [Forum thread 803362](https://developer.apple.com/forums/thread/803362)
- [Verified] Price: "The Apple Developer Program is 99 USD per membership year, or in local currency where available." — [What's included](https://developer.apple.com/programs/whats-included/)
- [Verified] Free provisioning limits: "You can register up to 10 App IDs, which expire after 7 days", "up to 3 devices, which expire after 7 days", "up to 3 apps per device. Provisioning profiles … will expire 7 days from issuance." — [Compare memberships](https://developer.apple.com/support/compare-memberships/)
- [Verified] Fee waiver: for "a nonprofit organization, accredited educational institution, or government entity"; must "Not be an individual, sole proprietor, or single-person business" — [Membership fee waiver](https://developer.apple.com/support/membership-fee-waiver/)
- [Verified via news + search] iOS Developer University Program discontinued as of 15 May 2024 — [MacRumors, 16 May 2024](https://www.macrumors.com/2024/05/16/apple-ends-ios-developer-university-program/); Apple's old program URL `developer.apple.com/programs/universities/` now returns a "page not found" page (checked with curl, Dec 2026).
- [Verified] Base entitlement: "Before submitting your app to the App Store, you must request permission to use the entitlement" (link: https://developer.apple.com/contact/request/family-controls-distribution) — [com.apple.developer.family-controls docs](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.family-controls); [FamilyControls overview](https://developer.apple.com/documentation/familycontrols)
- [Verified] "your Apple Developer Account Holder must request permission … If your app includes a Screen Time API app extension such as Device Activity Monitor, Device Activity Report, Shield Action, or Shield Configuration, submit the same request for the extension." Apple adds it "using managed capabilities"; status appears as "Assigned" in the Capability Requests tab; check "Provisioning Support lists all the distribution methods you need"; with automatic signing Xcode switches to the distribution capability automatically — [Requesting the Family Controls entitlement](https://developer.apple.com/documentation/familycontrols/requesting-the-family-controls-entitlement)
- [Verified] Managed capabilities: "app services that need an entitlement assigned to your account by Apple"; request via Certificates, Identifiers & Profiles → Identifiers → App ID → Capability Requests tab → Request; for organizations the Account Holder must submit — [Capability requests help](https://developer.apple.com/help/account/capabilities/capability-requests)
- [Forum report, Oct 2026] "approved per bundle ID": app + 3 extensions = 4 requests; "Approvals aren't instant", file on day one; no wait time stated — [DEV: The iOS Screen Time API in 2026](https://dev.to/twillywill/the-ios-screen-time-api-in-2026-what-apples-docs-dont-tell-you-151e)

### Inferences
- [Inference] Minimum for Aaron: an individual ADP membership (99 USD) to build and run on his own iPhone with real data (development build works in any region per Q2). For visitors' phones he additionally needs TestFlight or App Store, which requires the approved Family Controls (Distribution) entitlement for each bundle ID.
- [Inference] For a pure exhibition demo on Aaron's own or a lab iPhone, distribution approval is not needed: development builds can be installed on up to the program's registered devices.
- [Inference] Asking TU Wien (e.g. the HCI group or ZID) whether an institutional Apple Developer team exists is the only route to avoid the fee.

### Gaps
- Apple publishes no approval criteria or typical waiting time for the Family Controls distribution request.
- No source says whether the app-and-website-usage entitlement requires its own request.

---

## Q6. Step-by-step setup once Aaron has a paid account (Xcode 27.2, iOS 27.2 SDK)

### Takeaway
Create an iOS SwiftUI app, add **Family Controls** + **App Groups** (+ **Family Controls App and Website Usage** for the EU export path), add the Xcode templates **Device Activity Report Extension** (and optionally **Device Activity Monitor Extension**), authorize with `.individual`, then either render a `DeviceActivityReport` (worldwide) or call `DeviceActivityData.activityData(...)` and upload (EU). Test on a real iPhone; request distribution entitlements per bundle ID before TestFlight.

### Cited Findings
- [Verified] Xcode 27.2 ships templates "Device Activity Report Extension", "Device Activity Monitor Extension", "Shield Action Extension", "Shield Configuration Extension"; the report template sets `EXExtensionPointIdentifier` = `com.apple.deviceactivityui.report-extension` and contains `DeviceActivityReportExtension.swift`, `TotalActivityReport.swift`, `TotalActivityView.swift`; the monitor template uses `NSExtensionPointIdentifier` = `com.apple.deviceactivity.monitor-extension`; both template entitlements files set `com.apple.developer.family-controls` = true — [XC-TPL](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/Library/Xcode/Templates/Project%20Templates/iOS/Application%20Extension/)
- [Verified] Family Controls capability must be added before calling `requestAuthorization(for:)`; "Call this method when your app first launches." — [FamilyControls overview](https://developer.apple.com/documentation/familycontrols); [requestAuthorization(for:)](https://developer.apple.com/documentation/familycontrols/authorizationcenter/requestauthorization(for:))
- [Verified] Report usage example: `DeviceActivityReport(context, filter: DeviceActivityFilter(segment: .daily(during: …), users: .children, devices: .init([.iPhone, .iPad]), applications:…, categories:…, webDomains:…))` — [DeviceActivityReport docs](https://developer.apple.com/documentation/deviceactivity/deviceactivityreport)
- [Verified] The 26.4 export call and its requirements (status, entitlement, EU) — [activityData docs](https://developer.apple.com/documentation/deviceactivity/deviceactivitydata/activitydata(filteredby:using:))
- [Forum report] "the context must be defined in both the main app and the report extension"; naming issues and "extension not discovered at runtime (ClientError Code=2)" are common setup failures — [Forum thread 708444](https://developer.apple.com/forums/thread/708444); [Forum thread 823944](https://developer.apple.com/forums/thread/823944) (via search snippets)
- [Forum report, Oct 2026] All targets need the capability on their App ID and one shared App Group; TestFlight testers have no console, so surface authorization errors in an alert — [DEV: The iOS Screen Time API in 2026](https://dev.to/twillywill/the-ios-screen-time-api-in-2026-what-apples-docs-dont-tell-you-151e)
- [Verified] TestFlight: up to 100 internal testers (team members with Account Holder/Admin/App Manager/Developer/Marketing role); up to 10,000 external testers, which requires the first build "approved by App Review for TestFlight" — [TestFlight](https://developer.apple.com/testflight/)
- [Verified] Since 28 Apr 2026 uploads must be built "with Xcode 26 or later using an SDK for iOS 26"; since 9 Sep 2026 apps must target iOS 13 or later — [Upcoming requirements](https://developer.apple.com/news/upcoming-requirements/)

Concrete procedure (steps are assembled from the sources above; items without a source are marked [Inference]):
1. Enroll in the Apple Developer Program (individual, 99 USD/yr) or get invited to an institutional team. [Verified requirement, Q5]
2. Xcode 27.2 → New Project → iOS App (SwiftUI). Set Team and a bundle ID (e.g. `at.example.unwrapped`). [Inference: standard Xcode flow]
3. App target → Signing & Capabilities → + **Family Controls**; + **App Groups** (`group.at.example.unwrapped`); for the EU export path also + **Family Controls App and Website Usage** (iOS 26.4+; note thread 820283: after adding it, users can no longer grant plain `.approved`). Set deployment target iOS 26.4 if you rely on `activityData`. [Verified capability names; deployment target is Inference]
4. File → New → Target → **Device Activity Report Extension** (embed in app). Give it Family Controls + the same App Group. Define the same `DeviceActivityReport.Context` values in app and extension. [Verified template; context rule is Forum report]
5. Optional: File → New → Target → **Device Activity Monitor Extension** for threshold callbacks; keep it under ~6 MB memory. [Verified template; memory is Forum report]
6. In the app: `try await AuthorizationCenter.shared.requestAuthorization(for: .individual)`; then branch on `AuthorizationCenter.shared.authorizationStatus`:
   - `.approvedWithDataAccess` (EU customers, or any dev build): `for try await data in DeviceActivityData.activityData(filteredBy: DeviceActivityFilter(segment: .daily(during: interval)), using: .live) { for await seg in data.activitySegments { … for await cat in seg.categories { for await app in cat.applications { … } } } }`, map to JSON, upload to Supabase from the main app. [Verified API shapes; upload is Inference supported by Apple's "for use in another app or platform"]
   - `.approved` (everyone else): show `DeviceActivityReport(.yourContext, filter: …)` as a view; the numbers stay inside the extension. [Verified]
7. Run on a physical iPhone via USB/Wi-Fi (Developer Mode must be on in Settings → Privacy & Security on iOS 16+) and make sure Screen Time is enabled on the phone. [Inference: general iOS dev requirement; not re-verified here]
8. For visitors' phones: Account Holder requests Family Controls (Distribution) at https://developer.apple.com/contact/request/family-controls-distribution (or the Capability Requests tab) **once per bundle ID** (app + each extension); wait for "Assigned"; then Product → Archive → upload → TestFlight (internal immediately; external after Beta App Review). [Verified]
9. Provide App Review / beta review with a note and a demo path because reviewers outside the EU will only see `.approved`. [Forum/third-party report: screentime.md issue #68]

### Inferences
- [Inference] For the exhibition, the most robust design is: EU visitors install via TestFlight (or a QR code to a public TestFlight link), grant `.individual` + data access, the app computes "your 2026" aggregates locally and uploads only aggregates to Supabase; non-EU visitors fall back to manual entry.
- [Inference] A privacy notice and consent screen are needed before upload (GDPR; Apple calls this data highly sensitive in thread 834794).

### Gaps
- Whether Developer Mode/Screen Time prerequisites changed in iOS 27 was not re-checked.
- Apple publishes no official sample project for the Screen Time API.

---

## Q7. SensorKit (`SRSensor.deviceUsageReport`): what it gives and whether it is realistic for a student study

### Takeaway
SensorKit's device-usage sensor gives per-category app usage, screen wakes, unlocks, unlock duration, notification and web usage per category, but **third-party apps are pseudonymous** (real bundle IDs only for Apple apps). It requires a **research-only entitlement** granted per study after an Apple proposal review and IRB/ethics approval, the app must be published under the researcher's/institution's own developer account, and only **recorded-from-now data** (7 days of prior recorded data, newly recorded data held back for 24 h) is available. Not realistic for a semester exhibition.

### Cited Findings
- [Verified] `SRDeviceUsageReport`: "The frequency and relative duration that the user uses their device, particular Apple apps, or websites." Properties: `duration`, `totalScreenWakes`, `totalUnlocks`, `totalUnlockDuration`, `applicationUsageByCategory`, `notificationUsageByCategory`, `webUsageByCategory`, `version` — [SRDeviceUsageReport docs](https://developer.apple.com/documentation/sensorkit/srdeviceusagereport)
- [Verified] `ApplicationUsage.bundleIdentifier`: "The framework sets a value for this property only if the bundle identifier corresponds to an Apple app. Otherwise, you can correlate the app by using the reportApplicationIdentifier property." `reportApplicationIdentifier`: "A pseudonymn for a real application identifier." Also `usageTime`, `relativeStartTime`, `textInputSessions`, `supplementalCategories` — [bundleIdentifier docs](https://developer.apple.com/documentation/sensorkit/srdeviceusagereport/applicationusage/bundleidentifier); [reportApplicationIdentifier docs](https://developer.apple.com/documentation/sensorkit/srdeviceusagereport/applicationusage/reportapplicationidentifier); [ApplicationUsage docs](https://developer.apple.com/documentation/sensorkit/srdeviceusagereport/applicationusage)
- [Verified] "Apple only grants the entitlement for approved research studies … submit a research proposal and request the entitlement"; the entitlement `com.apple.developer.sensorkit.reader.allow` is an array including `device-usage`; needs a manual provisioning profile with an explicit App ID; Info.plist needs `NSSensorKitUsageDescription`, `NSSensorKitPrivacyPolicyURL`, `NSSensorKitUsageDetail` — [Configuring your project for sensor reading](https://developer.apple.com/documentation/sensorkit/configuring-your-project-for-sensor-reading)
- [Verified] "An app has access to 7 days of prior recorded data for an active sensor"; recording starts with `startRecording()` — [SRSensorReader docs](https://developer.apple.com/documentation/sensorkit/srsensorreader)
- [Verified] Apple Research page: access "limited to research uses", private entitlement reviewed per study; email the proposal form to sensorkitrequest@apple.com; development entitlement first, distribution entitlement "Once you have IRB (or comparable ethics board) approval"; the app must be submitted under the researcher's/institution's developer account; sensors include device usage — [Apple Health Research: Accessing SensorKit Data](https://healthresearch.apple.com/resources/accessing-sensorkit-data/)
- [Forum/search report] SensorKit holds newly recorded data for 24 hours before apps can fetch it, so users can delete it — search summary of Apple docs and [Forum thread 810406](https://developer.apple.com/forums/thread/810406) (not opened)
- [Verified] SensorKit `SRSensorDeviceUsageReport` is iOS 14+ and unavailable on macOS/watchOS — [SensorKit headers, iOS 27.2 SDK](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/SensorKit.framework/Headers/)

### Inferences
- [Inference] For "Your 2026, unwrapped" SensorKit is a dead end: no past-year data, pseudonymous app IDs, institutional account + IRB + Apple review lead time. It could suit a formal TU Wien field study run by a research group with its own Apple account.

### Gaps
- Apple states no review time for SensorKit proposals and no explicit rule on student-led studies.

---

## Q8. Other routes: MDM / Apple Business Manager / Configurator, HealthKit, Mac Screen Time

### Takeaway
None of these expose per-app usage time to a developer. HealthKit has no screen-time data type (only Time in Daylight). On macOS 27, the Family Controls/DeviceActivity APIs for authorization, reports, monitoring and export are **unavailable to native Mac apps**; the macOS ScreenTime framework only lets browsers report or clear their own web usage. MDM is a restricted capability and I found no usage-duration query in it.

### Cited Findings
- [Verified] In the macOS 27.2 SDK, `AuthorizationCenter`, `FamilyActivityData`, `DeviceActivityReport`, `DeviceActivityCenter` and `activityData(...)` are all `@available(macOS, unavailable)`; only `FamilyControlsError` (macOS 13) and `DeviceActivityAuthorization` (macOS 14) are available — [macOS FamilyControls.swiftinterface](file:///Applications/Xcode.app/Contents/Developer/Platforms/MacOSX.platform/Developer/SDKs/MacOSX27.2.sdk/System/Library/Frameworks/FamilyControls.framework/Versions/A/Modules/FamilyControls.swiftmodule/arm64e-apple-macos.swiftinterface); [macOS DeviceActivity.swiftinterface](file:///Applications/Xcode.app/Contents/Developer/Platforms/MacOSX.platform/Developer/SDKs/MacOSX27.2.sdk/System/Library/Frameworks/DeviceActivity.framework/Versions/A/Modules/DeviceActivity.swiftmodule/arm64e-apple-macos.swiftinterface)
- [Verified] macOS/iOS `ScreenTime` framework: `STScreenTimeConfiguration.enforcesChildRestrictions`, `STWebHistory` (fetch/delete history for a bundle/profile, macOS 15.4/iOS 18.4), `STWebpageController` (a browser reports the URL being viewed, `suppressUsageRecording`, `URLIsBlocked`). No read API for usage durations — [ScreenTime.framework headers, macOS 27.2 SDK](file:///Applications/Xcode.app/Contents/Developer/Platforms/MacOSX.platform/Developer/SDKs/MacOSX27.2.sdk/System/Library/Frameworks/ScreenTime.framework/Headers/)
- [Verified] `DeviceActivityData.Device.Model` includes `.mac`, so an iOS report/export may include Mac usage synced to the iPhone — [SDK-DA](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/DeviceActivity.framework/Modules/DeviceActivity.swiftmodule/arm64e-apple-ios.swiftinterface)
- [Verified] HealthKit type identifiers in the iOS 27.2 SDK contain no screen-time type; the only related one is `HKQuantityTypeIdentifierTimeInDaylight` (iOS 17) — [HKTypeIdentifiers.h, iOS 27.2 SDK](file:///Applications/Xcode.app/Contents/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS27.2.sdk/System/Library/Frameworks/HealthKit.framework/Headers/HKTypeIdentifiers.h)
- [Verified] App Review 5.5: MDM apps "must request this capability from Apple", only for commercial enterprises, educational institutions, government agencies, and in limited cases parental-control/device-security companies; may not disclose data to third parties — [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Verified] iOS 27 consumer Screen Time changes (redesign, weekly summaries, Time Allowances, Ask to Browse) are parental-control features; the article mentions no developer API — [9to5Mac, 14 Sep 2026](https://9to5mac.com/2026/09/14/heres-whats-new-with-parental-control-features-in-ios-27-ipados-27-and-macos-27/)

### Inferences
- [Inference] Whether the Mac's usage appears in an iOS export depends on the user's "Share Across Devices" setting; not documented, test needed.
- [Inference] MDM / Apple Configurator / Business Manager supervise devices (install apps, restrictions, inventory of installed apps) but I know of no MDM command returning usage time; and they are inappropriate for visitors' private phones.

### Gaps
- I did not open Apple's MDM protocol reference to confirm the absence of any usage query.

---

## Q9. Practical: Xcode version, Simulator, free-account limits

### Takeaway
Aaron's Mac already has **Xcode 27.2 with the iOS 27.2 SDK**, which is current and satisfies App Store Connect's "Xcode 26+ / iOS 26 SDK" rule. Screen Time APIs must be tested **on a real iPhone**; the Simulator shows the picker/prompt but authorization and extensions do not work (community reports). Free Apple ID builds are capped at 7 days / 3 devices / 3 apps per device and cannot use Family Controls at all.

### Cited Findings
- [Verified] `xcodebuild -version` → Xcode 27.2, build 27B52; SDKs: iOS 27.2, iOS Simulator 27.2, macOS 27.2 (local command output, 9 Dec 2026); `sw_vers` → macOS 27.2.1 (26B131).
- [Verified] App Store Connect: since 28 Apr 2026 builds need Xcode 26+ and the iOS 26 SDK — [Upcoming requirements](https://developer.apple.com/news/upcoming-requirements/)
- [Forum report, Oct 2026] "On iOS 26 simulators, the prompt and picker appear, but authorization never completes, the picker has no apps, and the monitor extension never runs." — [DEV: The iOS Screen Time API in 2026](https://dev.to/twillywill/the-ios-screen-time-api-in-2026-what-apples-docs-dont-tell-you-151e); poster in [Forum thread 834794](https://developer.apple.com/forums/thread/834794) lists "Simulator use" among things ruled out (tested on physical devices).
- [Verified] Free provisioning: 10 App IDs, 3 devices, 3 apps per device, profiles and registrations expire after 7 days — [Compare memberships](https://developer.apple.com/support/compare-memberships/)
- [Verified] Capabilities blocked for free accounts include Family Controls (development), iCloud/CloudKit, Push notifications, Associated domains, App Attest, Sign in with Apple, In-App Purchase, Game Center, Apple Pay, Network extensions; allowed include App Groups, Background modes, HealthKit, HomeKit, Keychain sharing, Maps — [Supported capabilities (iOS)](https://developer.apple.com/help/account/reference/supported-capabilities-ios)

### Inferences
- [Inference] Aaron needs at least one iPhone on iOS 26.4+ (ideally 27.x) with Screen Time enabled and some days of usage history to test realistically.

### Gaps
- No official Apple statement on Simulator support for FamilyControls/DeviceActivity.

---

## Q10. Existing apps and open-source samples: do any get the numbers out?

### Takeaway
Classic Screen Time apps (Opal and similar) **display** stats via the report extension but say the data cannot be exported or stored; their leaderboards use other signals (app-session data). The first apps built on the 26.4 EU export path (e.g. **screentime.md**, exporting Markdown/JSON/CSV/endpoint) are EU-only and, per its README, still awaiting Apple's entitlement approval as of Dec 2026.

### Cited Findings
- [Forum report, Opal community] Opal staff: screen time data is "sandboxed" in an Apple-owned extension; "Screen time data can not be exported, or even saved locally or on a server"; leaderboard uses session data instead — [Opal community: Export usage / Opal data](https://community.opalapp.com/t/export-usage-opal-data/707) (via search snippet; not opened)
- [Forum report] Developers ask how Opal shows lifetime and age-group averages; unanswered — [Forum thread 730624](https://developer.apple.com/forums/thread/730624); one developer claims Jomo reports an estimate — search snippet referencing [Forum thread 807504](https://developer.apple.com/forums/thread/807504) (not opened)
- [Verified] screentime.md: EU-only iPhone app on iOS 26.4+, exports Markdown/JSON/CSV or POST to a user endpoint, "Hours with no records are unknown, never zero"; release blocked on Apple approving Family Controls entitlements — [screentime.md README](https://github.com/CodyBontecou/screentime.md); demo mode for non-EU App Review — [issue #68](https://github.com/CodyBontecou/screentime.md/issues/68)
- [Forum report] Community GitHub repos referenced in forum threads (not checked): ethanmichel0 minimal repro, PedroSomensi/DeviceActivity — via search on [Forum thread 812783](https://developer.apple.com/forums/thread/812783) and [Forum thread 780620](https://developer.apple.com/forums/thread/780620)
- [Verified] Apple's main videos: WWDC22 "What's new in Screen Time API" (session 110336) — [WWDC22 110336](https://developer.apple.com/videos/play/wwdc2022/110336/); WWDC21 "Meet the Screen Time API" — [WWDC21 10123](https://developer.apple.com/videos/play/wwdc2021/10123/) (URL from memory, not opened)

### Inferences
- [Inference] one sec, ScreenZen and Brick are blockers/interventions built on ManagedSettings shields and DeviceActivity monitoring; I found no evidence that any of them exports Screen Time numbers.

### Gaps
- I did not verify how ScreenZen, one sec or Brick present stats, nor find a maintained open-source sample using `activityData(filteredBy:using:)`.

---

## Q11. Re-verification of Aaron's 26 Nov 2026 planning note

### Takeaway
All three claims hold, with corrections: (1) "Family Controls needs a paid account" is **verified**; (2) "thresholds misfire on iOS 26/27" is **verified as a widely reported, Apple-acknowledged bug**, last reported on iOS 26.6 and iOS 27 in Aug 2026; (3) "EU-only usage data since 26.4" is **verified but incomplete**: dev builds work worldwide, customer installs need device in the EU **and** an EU Apple Account, a separate entitlement, and only one app per device. Thread **834794 does not concern the EU path**; it is about cross-device child data and the report sandbox.

### Cited Findings
- [Verified] developer.apple.com/documentation/familycontrols/authorizationstatus/approvedwithdataaccess exists, iOS 26.4, content as in Q2 — [approvedWithDataAccess docs](https://developer.apple.com/documentation/familycontrols/authorizationstatus/approvedwithdataaccess)
- [Verified] developer.apple.com/documentation/deviceactivity/deviceactivitydata/activitydata(filteredby:using:) exists, iOS 26.4, content as in Q2 — [activityData docs](https://developer.apple.com/documentation/deviceactivity/deviceactivitydata/activitydata(filteredby:using:))
- [Verified] Thread 803362 (Oct 2025): free Personal Team cannot use Family Controls; DTS accepted answer — [Forum thread 803362](https://developer.apple.com/forums/thread/803362)
- [Verified] Thread 808470 (Nov 2025 to Aug 2026): immediate `eventDidReachThreshold`; still on iOS 26.6 and 27 — [Forum thread 808470](https://developer.apple.com/forums/thread/808470)
- [Verified] Thread 809410 (Dec 2025 to Apr 2026): misfire on 26.2+, DTS "known issue … being investigated" — [Forum thread 809410](https://developer.apple.com/forums/thread/809410)
- [Verified] Thread 834794 (Jun 2026, iOS 26.4.1): DTS says detailed usage data is kept on the generating device; report extension cannot write to App Group; no mention of approvedWithDataAccess, EU or activityData — [Forum thread 834794](https://developer.apple.com/forums/thread/834794)

### Inferences
- [Inference] Net answer to Aaron's question: **Yes, he needs the paid Apple Developer Program** (99 USD/yr, or an institutional team). With it, the realistic path for the exhibit is an iOS 26.4+ companion app using `.individual` authorization plus the EU data-access entitlement, reading `activityData` in the main app and uploading aggregates to Supabase; test on his own iPhone first (works in any region with a dev build), then request Family Controls (Distribution) for the app and each extension and ship via TestFlight to EU visitors. Non-EU visitors keep the manual-entry path.

### Gaps
- Not tested on a device here; the notes rely on Apple docs, the installed SDK, and forum reports.
