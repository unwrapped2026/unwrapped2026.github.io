# Places other than Screen Time / Digital Wellbeing that show phone and app usage (as of 9 December 2026)

Scope: battery screens, mobile-data counters, in-app time dashboards, platform data downloads (GDPR "download your information"), and a few other on-phone counters. This file does not repeat the earlier notes in `../Screen time data access iOS Android/`: iOS Screen Time retention, Android UsageStats, Takeout "My Activity > Android" app opens, Port/Feldspar/DDM in general, and consumer tracker apps are all covered there.

Labels used on every claim:
- **[verified]**: I opened the source page and the claim is on it.
- **[single report]**: one secondary source, a forum post or a search-result snippet; the page itself was not opened or could not be loaded. Treat as unconfirmed.
- **[inference]**: my own reasoning from the cited facts.
- **[recollection]**: from prior knowledge and not confirmed in this session. Recollections appear only in Inferences or Gaps.

Many help centres (Meta, X, Reddit, TikTok's new support site, MacRumors forums) returned 403 errors or empty JavaScript pages to the fetch tool. For those platforms, claims rest on secondary sources and are labelled accordingly.

## 1. Battery screens: iOS 26/27 Settings > Battery, Pixel and Samsung battery usage. Do they show per-app screen time, and how far back?

### Takeaway
iOS 26 replaced the old "Last 24 Hours / Last 10 Days" battery screen, which had per-app on-screen and background minutes. The new screen has a Daily Usage chart, a "View All Battery Usage" history of eight days, and per-app values that Apple documents only as **battery percentages**. Apple's pages no longer mention per-app minutes, so the battery screen is at best a one-week cross-check, not a history source. On Android, Samsung's battery "View details" screen shows per-app usage plus screen-on and screen-off time, and Pixel shows usage since the last full charge. Neither reaches back more than about a week.

### Cited Findings
**iOS 26 / 27**
- [verified] Apple (published 22 Oct 2026): "The Daily Usage chart summarizes today's battery usage as compared with your usage over the last seven days." Below it, "App and System Activity Usage" lists the three apps that used the most battery today. Tapping an app shows "a chart showing today's battery usage for that app". "View All Battery Usage" plus tapping a day's bar shows that day's details. Usage-type labels are "Background Activity", "No Mobile Coverage and Low Signal", "Notifications" and "Connected to Charger". The Daily Usage chart needs "iOS 26 or later". — [Apple Support 120745](https://support.apple.com/120745)
- [verified] Apple (published 25 Mar 2026): path Settings > Battery. "Tap View All Battery Usage to view the battery usage percentage over the last eight days." The page shows per-app usage only as a percentage. It does not use the words "Activity", "Screen Active", "Screen Idle" or "Background", and gives no minutes. — [Apple Support 102432](https://support.apple.com/en-us/102432)
- [verified] German wording on Apple's page: "Einstellungen" > "Batterie" > "Gesamte Batterienutzung anzeigen" (battery percentage over "den letzten acht Tagen"), plus the "Tägliche Nutzung" chart. The words "Bildschirm", "Hintergrund" and "Minuten" do not appear. — [Apple Support DE 102432](https://support.apple.com/de-de/102432)
- [verified] Apple Community (DE, July 2026): an iPhone 13 user on iOS 26 could no longer find per-app consumption. The answers point to "Gesamte Batterienutzung anzeigen" > "Batterienutzung pro App", where apps are sorted by energy use. Nobody mentions minutes. — [Apple Community DE thread 256321351](https://communities.apple.com/de/thread/256321351)
- [verified] MacRumors guide: iOS 26 shows "a weekly view of average use, replacing the older 24-hour and 10-day views". You can step back through the previous 7 days, with **active use and screen-idle use broken out for each day**, plus when and how long you charged. Per-app details say whether "an app ran in the background longer, was on your screen longer" or sent more notifications than normal. The article does not say whether per-app minutes are shown. — [MacRumors iOS 26 battery guide](https://www.macrumors.com/guide/ios-26-battery-improvements/)
- [verified] 9to5Mac (Aug 2025, iOS 26 beta): a graph compares drain to normal usage, apps are listed with percentages, and apps with unusual drain get an orange highlight. Nothing on minutes or history length. — [9to5Mac](https://9to5mac.com/2025/08/01/ios-26s-new-battery-feature-can-help-save-a-draining-iphone/)
- [single report] Pre-iOS 26 behaviour, from Apple's iPhone User Guide for iOS 16: "Information about your battery usage and activity appears for the last 24 hours and up to the last 10 days." Third-party guides describe a "Show Activity" toggle that showed how long each app was on screen or in the background. — [iPhone User Guide iOS 16 (snippet)](https://support.apple.com/en-us/guide/iphone/iphd453d043a/16.0/ios/16.0); [iGeeksBlog (snippet)](https://www.igeeksblog.com/how-to-check-iphone-battery-usage/)
- [single report] Users on iOS 26 report that the per-app chart is missing (all iOS 26 versions, iPhone 14 Pro) and that hourly bars now show battery level, not usage. — [Apple Discussions 256220847 (snippet)](https://discussions.apple.com/thread/256220847); [MacRumors forum (snippet, 403 on fetch)](https://forums.macrumors.com/threads/ios-26s-redesign-of-the-battery-section-of-settings-utterly-useless.2459556)
- [single report] iOS 27: the only description found says the Battery screen still compares the current day with the past week. iOS 27's larger change was to Screen Time (weekly summaries, Time Allowances), not the Battery screen. — [MacObserver (snippet)](https://www.macobserver.com/?p=495529); [9to5Mac, June 2026 (snippet)](https://9to5mac.com/2026/06/10/apple-is-giving-screen-time-and-parental-controls-a-long-overdue-upgrade-in-ios-27/)

**Android: Pixel**
- [verified] Pixel: Settings > Battery > Battery usage. "To get battery usage by app, tap View by apps." You can toggle between apps and systems. The page gives no time range and no per-app screen or background time. — [Pixel Help 6090612](https://support.google.com/pixelphone/answer/6090612?hl=en-GB)
- [single report] Pixel "Battery usage summaries" (Pixel 10 and later, rolling out from Sept 2026): AI text saying which apps used more than usual. "Usual" is computed from the last 14 days. — [9to5Google, 2 Sep 2026 (snippet)](https://9to5google.com/2026/09/02/google-pixel-battery-usage-summaries/); [Android Authority (snippet)](https://androidauthority.com/pixel-battery-summaries-hands-on-3718048/)
- [single report] Android 14 (first developer preview) added a "screen time since last full charge" section to the battery page. Android 12 had switched to a 24-hour view, and a Pixel feature drop moved back to "since last full charge". — [9to5Google (snippet)](https://9to5google.com/?p=552967)

**Android: Samsung**
- [verified] Samsung US: "Open Settings, then swipe to and tap Battery … Tap View details to review information about app usage, along with Screen on time and Screen off time." No time range or One UI version is stated. — [Samsung Support ANS10002534](https://www.samsung.com/us/support/answer/ANS10002534)
- [single report] Carrier guides for current Galaxy models (Z Flip7, S25 FE) say the battery graph can be switched between timeframes "e.g., Last 7 days, Usage since last full charge". In March 2024, Samsung brought back since-unplugged statistics. — [Verizon Z Flip7 guide (snippet)](https://www.verizon.com/support/knowledge-base-310413/); [9to5Google, Mar 2024 (snippet)](https://9to5google.com/2024/03/28/samsung-galaxy-battery-stats-page-update/)
- [single report] A One UI 8.5 beta thread shows users reading per-app durations, for example VLC at about 2 h 40 min, from the battery screen. — [Samsung Community (snippet)](https://r2.community.samsung.com/t5/Discussions/S24-Ultra-Battery-Showdown-on-One-UI-8-Share-Your-Stats/td-p/20367877)

### Inferences
- [inference] For "how much did I use my phone this year", battery screens are useless as history: iOS 26 keeps 7 to 8 days, Pixel shows since last full charge (plus a 14-day baseline that is not displayed), and Samsung shows about 7 days at most. They can only cross-check the last week.
- [inference] Battery statistics are a power-management feature, separate from the Screen Time switch. I found no source saying that turning off Screen Time disables the battery screen, so the battery screen is probably the only built-in per-app view for iPhone users who keep Screen Time off. No source confirms this; it should be checked on a device.
- [recollection] On iOS 17/18 the battery screen had "Last 24 Hours" and "Last 10 Days" tabs and an "Activity" view with "Screen Active" and "Screen Idle" totals. Tapping an app showed "On Screen" and "Background" minutes (German: "Auf dem Bildschirm", "Im Hintergrund"). If iOS 26 no longer shows per-app minutes, visitors on iOS 26/27 cannot use this route for per-app time. The exhibition page should not tell them to look there for minutes.
- [inference] The per-day "active use / screen idle" split in iOS 26 (MacRumors) may still give **device-level** screen-on time per day for the last 7 days, without Screen Time. That would be a usable fallback for a "daily screen time" input, but it is unverified.

### Gaps
- Whether iOS 26/27 shows per-app on-screen or background **minutes** after tapping an app or a day, and the exact English and German labels of the daily active/idle values. Apple's pages show only percentages, and no source opened in this session describes minutes. This needs a 30-second check on an iPhone running iOS 26 or 27.
- Whether the iOS battery screen works with Screen Time off (no source either way).
- Pixel on Android 15/16/17: does tapping an app in Battery usage show "screen time" and "background time" per app? Google's help page does not say, and only an Android 14 preview report mentions a screen-time section.
- Samsung One UI 8/8.5: official confirmation of the "Last 7 days" range and of per-app screen time inside View details.

## 2. Mobile-data counters: iOS Mobile Data / Cellular "Current Period", Android App data usage. How far back, and are they useful as a proxy?

### Takeaway
iPhone lists cellular data per app for a "current period" that runs from the last manual "Reset Statistics", not from the billing cycle. On a phone that was never reset it can therefore span many months or years. Android lists per-app mobile data for a selectable period. Both count **cellular bytes only**, so they mostly measure what a person did away from Wi-Fi. Video apps dominate by volume. They are weak proxies for time, but they do reach back further than Screen Time.

### Cited Findings
- [verified] Apple: Settings > Cellular (or "Mobile Data"). You can view "the data-usage statistics for an app from a current period" and "Scroll down to find which apps are using cellular data". You can also see data used while roaming, and reset with "Reset Statistics". "To get the most accurate cellular data usage from a current period, contact your carrier." Published 14 Sep 2026. — [Apple Support 109323](https://support.apple.com/en-euro/109323)
- [single report] Apple Community answers: the Current Period counts from the last time the statistics were reset, not from the billing cycle. The "Last Reset" date at the bottom of the Cellular page marks its start. Some carriers show "This Billing Period / Last Billing Period" instead. Reset Statistics also clears the call-time counter. Figures include cellular data only, not Wi-Fi. — [Apple Discussions 254948074 (snippet)](https://discussions.apple.com/thread/254948074); [Apple Discussions 252882241 (snippet)](https://discussions.apple.com/thread/252882241); [Apple Discussions 251742536 (snippet)](https://discussions.apple.com/thread/251742536)
- [verified] Pixel: Settings > Network & internet > SIMs > App data usage. Tap the down arrow to pick a time period, and per-app usage appears below the graph. The page states no history length. — [Pixel Help 2819524](https://support.google.com/pixelphone/answer/2819524?hl=en)
- [single report] On Pixel, the usage-cycle reset day is set under SIMs > Data warning & limit > Mobile data usage cycle. The phone's measurement may differ from the carrier's. — [Verizon Pixel guide (snippet)](https://www.verizon.com/support/knowledge-base-310749/); [Pixel Help 2819524 (snippet)](https://support.google.com/pixelphone/answer/2819524)

### Inferences
- [inference] For the exhibition, the iPhone Cellular page could support a "since <Last Reset date>, TikTok used X GB of mobile data" fact. That figure says something about relative app weight away from Wi-Fi, not about hours. A rough conversion such as "1 GB ≈ x hours of short video" would need a stated assumption and would mislead for Wi-Fi-heavy users.
- [inference] Caveats to show visitors: Wi-Fi traffic is not counted; streaming quality settings change bytes per minute by an order of magnitude; downloads for offline use inflate counts; texting and social apps use little data per minute; the period start differs per person.
- [recollection] Android also keeps per-app **Wi-Fi** usage (Pixel: Network & internet > Internet > Non-carrier data usage). Combined with mobile data, that would give total traffic per app for past cycles. Not verified this session.

### Gaps
- Maximum length of the iOS Current Period and whether it survives device restore or migration to a new iPhone. No official statement found; the thread titled "How long is the iPhone Cellular Data Current Period?" could not be read.
- How many past cycles Android keeps in App data usage (months? one year?). No source found.

## 3. In-app time dashboards in 2026 (Instagram, Facebook, TikTok, YouTube, Snapchat, X, Reddit, Pinterest, Netflix)

### Takeaway
The apps that still show time are **Instagram** (Your activity > Time spent, 7 days), **Facebook** (Your Time on Facebook, 7 days, last confirmed long ago), **TikTok** (Screen time dashboard, now inside the "Time and Well-being" hub; current week plus 3 previous weeks according to older docs) and **YouTube** (Time management > Time watched: today, yesterday, past 7 days, daily average). YouTube's dashboard **still exists** per Google's current help page. I found no time dashboard for Snapchat, X, Reddit, Pinterest or Netflix. None of these dashboards goes beyond about 4 weeks, and none can be exported.

### Cited Findings
- [verified] YouTube: "Tap your profile picture" > "Tap Time management" > "Tap Time watched". Shows average daily watch time and time watched today, yesterday and over the past 7 days. It excludes videos removed from watch history and private-window viewing, is unavailable when watch history is paused, excludes YouTube Music and YouTube TV, and time on computers is reported incorrectly due to a known issue. — [YouTube Help 9052667](https://support.google.com/youtube/answer/9052667?hl=en)
- [verified] Instagram (SlashGear, 16 Jan 2024): profile > ☰ > Your activity > "How you use Instagram" > Time spent. "The first number up top is your daily average over the last seven days." Per-day bars; "the log only goes back seven days". — [SlashGear](https://www.slashgear.com/1492780/heck-time-spent-on-instagram-app/)
- [single report] Facebook (2018 launch): Settings & privacy > "Your Time on Facebook" shows the last seven days and the daily average, **for the app on that device only**; web use is not counted. A 2021 Meta document lists a weekly update about time spent. No 2025/2026 source confirms the current path. — [Meta newsroom 2018 (snippet)](https://about.fb.com/news/2018/08/manage-your-time/); [Meta time-management PDF 2021 (snippet)](https://about.fb.com/wp-content/uploads/2021/11/Time-Management-Tools-on-FB_IG-1.pdf)
- [verified] TikTok (newsroom, 20 Nov 2025): the new "Time and Well-being" space "replaces the previous screen time management page" and "is accessible from the Account Settings page". A Well-being Mission "prompts people to check their weekly screen time report". The post gives no stats or history length. — [TikTok Newsroom](https://newsroom.tiktok.com/news-time-and-wellbeing)
- [single report] TikTok's archived help page (July 2023): Profile > Menu > Settings and privacy > Screen time shows a weekly dashboard; "Use the date filter to switch to a different week. You'll have the option to choose from the previous 3 weeks only". Optional weekly screen time updates compare with the previous week. A 2026 third-party guide repeats "current week and the previous 3 weeks only". — [TikTok help, Wayback (snippet; archive fetch failed)](https://webcf.waybackmachine.org/web/20230725182119/https://support.tiktok.com/en/account-and-privacy/account-information/screen-time); [Lilach Bullock (snippet)](https://www.lilachbullock.com/tiktok-screen-time/)
- [single report] TikTok in-app watch history covers 180 days. — [Takeout Day TikTok guide, updated 28 Sep 2026](https://takeoutday.org/services/tiktok)

### Inferences
- [inference] For the exhibition's top-app question, an Instagram, TikTok or YouTube user can **read a 7-day (TikTok: up to 4-week) figure inside the app** in under 30 seconds. That is a better-grounded number than a guess and independent of the phone's Screen Time setting, but it is still a short window, not a year.
- [inference] Instagram's and Facebook's counters are per device and app only (Facebook explicitly; Instagram's article says timing runs while the app is open), so a person who also uses the web or a second phone will be undercounted.
- [inference] Snapchat, X and Reddit users have no in-app time figure. For them the only routes are OS Screen Time / Digital Wellbeing (earlier notes) or data downloads without durations (section 4).

### Gaps
- Instagram and Facebook 2026 menu paths. The only dated Instagram source is from Jan 2024, and the Facebook sources are from 2018 and 2021; Meta's help centre would not load. Whether Teen Accounts change the Time spent view is also open.
- Current TikTok history range inside "Time and Well-being": the 3-previous-weeks rule comes from 2023 docs and a 2026 secondary guide.
- Absence of dashboards in Snapchat, X, Reddit, Pinterest and Netflix: no source states "none exists". I simply found no dashboard in any search.

## 4. Platform data downloads: request route, waiting time, format, timestamp and duration fields, history depth

### Takeaway
Only **Spotify** (ms played per stream, lifetime in the "Extended streaming history") and **Netflix** (Duration per viewing in ViewingActivity.csv) give real durations, and both can take up to 30 days. **TikTok** gives a timestamp per video watched, but no duration and only about **180 days** of browsing history; researchers estimate watch time from the gaps between timestamps. **YouTube** (Google Takeout) gives timestamps per watched video, no duration, and often years of history. **Instagram** gives viewed-post timestamps with an unclear window. **Snapchat, Reddit and X** give almost nothing that measures time.

### Cited Findings

**Spotify**
- [verified] Two packages from the "Download your data" tool. Account data covers streaming history for the **past year**: stream end time (UTC), creator name, item name and "msPlayed". Extended streaming history covers the **lifetime of the account**: stream end time (UTC), username, platform, milliseconds played, country, IP address, user agent, track/artist/album names, track URI, episode/show names and URI, start and end reasons, shuffle, skipped, offline, and private session. The export includes a "Read Me First - Extended Streaming History" file. — [Spotify: Understanding your data](https://support.spotify.com/us/article/understanding-your-data/)
- [verified] Spotify delivers the data as a ZIP via "Download your data" on the Account Privacy page, or via privacy@spotify.com. The help page gives no waiting times. — [Spotify: Data rights and privacy settings](https://support.spotify.com/us/article/data-rights-and-privacy-settings/)
- [single report] Typical wait for the extended package is "up to 30 days"; the past-year history in the basic package is in `StreamingHistory*.json`. — [FreeYourMusic, Oct 2026 (snippet)](https://freeyourmusic.com/blog/spotify-extended-streaming-history)
- [single report] JSON keys in the extended files: `ts` (stream end, UTC), `ms_played`, `master_metadata_track_name`, `reason_start` (values such as trackdone, clickrow, fwdbtn). Some records have null metadata with ms_played present; one user had more than 7,000 such records. — [scotty Go package (snippet)](https://beta.pkg.go.dev/go.uploadedlobster.com/scotty/internal/backends/spotifyhistory); [Spotify Community (snippet)](https://community.spotify.com/t5/Other-Podcasts-Partners-etc/Extended-Streaming-History-missing-track-metadata/td-p/6269152)

**Netflix**
- [verified] Per profile, instant: Account > Profiles > choose profile > Viewing activity > "Download all" at the bottom gives a CSV. Inactive accounts must request the full copy instead. — [Netflix Help 101917](https://help.netflix.com/en/node/101917)
- [verified] Full personal information: netflix.com/account/getmyinfo. "It may take up to 30 days from the date we verify your request to produce the requested information." Profile users (not owners) email privacy@netflix.com, and the owner is notified. — [Netflix Help 100624](https://help.netflix.com/en/node/100624)
- [verified] Dataquest (updated 6 Feb 2026): ViewingActivity.csv sits in the "Content Interaction" folder of the ZIP. Columns: Profile Name, Start Time (UTC per `Cover sheet.pdf`), Duration (text such as `0:00:02`), Attributes, Title, Supplemental Video Type, Device Type, Bookmark, Latest Bookmark, Country. Auto-played trailers and previews are included (the author's file had more than 27,000 rows), so short views must be filtered. One request arrived within 24 hours and another after several weeks; the download expires after a couple of weeks. — [Dataquest](https://dataquest.io/blog/python-tutorial-analyze-personal-netflix-data)

**TikTok**
- [verified] TikTok's data-portability field list: Watch History has "Date", "Video landing page link", "Post title". Login History has Date, IP, Device Model, Device System, Network Type, Carrier. Searches have Date and Search Term. Like List has Date and link. There is no app-usage or session category and no time range statement. — [TikTok for Developers: Data types](https://developers.tiktok.com/doc/data-portability-data-types)
- [verified] Yang et al. (MPI-SWS, arXiv Jan 2025, 107 donors from 1,590 surveyed): "TikTok only provides video browsing history of the last **180 days** of an account." The study required at least 90 unique days. Of 187 people who returned, 48 had fewer than 90 days and **32 had requested TXT instead of JSON**. The browsing history "only contains the URL to the video and the timestamp at which the user started viewing it". Viewing duration was inferred as the gap to the next video, with a session-break threshold of **181 s** fitted by a two-component Gaussian mixture. — [Yang et al. 2025, arXiv 2501.15539](https://arxiv.org/abs/2501.15539)
- [verified] Zannettou et al. (CHI 2024, 347 donors, 9.2 M views): data requested in the app's settings as JSON or a human-readable format; it "takes a few days". Duration is the time between consecutive views, with a Halfaker-style mixture threshold of **105 s**; the last video of each session is excluded, so totals are lower bounds. Median 89.9 videos/day and about 27 min/day (1,622 s). Anonymisation ran client-side in their "Social Media Donator", and donations with a lifespan under 3 months were rejected. — [Zannettou et al. 2024, arXiv v2](https://arxiv.org/html/2301.04945v2)
- [single report] Route (Sep 2026): app > Profile > menu > Settings and privacy > Privacy and safety > Personalization and data > Download your data (web: tiktok.com/settings/privacy). Choose "All data" and JSON rather than TXT. "A day or four is typical, and TikTok allows up to 30"; the link expires after four days. Files include Your Activity/VideoBrowsingHistory, SearchHistory, Likes, LoginHistory. The guide says the export "goes back to account creation", which **contradicts** Yang et al.'s 180-day statement for browsing history. — [Takeout Day TikTok](https://takeoutday.org/services/tiktok)

**YouTube via Google Takeout**
- [verified] Takeout: creating an archive takes "from a few minutes to a few days", and most people get the link the same day. The archive expires in about 7 days and can be downloaded 5 times. Output is .zip or .tgz, split by a chosen size, and scheduled exports run "every 2 months for one year". — [Google Account Help 3024190](https://support.google.com/accounts/answer/3024190?hl=en)
- [verified] My Activity record schema, which YouTube watch history uses: `header`, `title` (e.g. "Watched …"), `titleUrl`, `subtitles` (channel name and URL), `time` (e.g. `2023-08-23T03:49:28.734Z`), `products`, `details`, `activityControls`. **No duration field.** — [Google Data Portability API: My Activity schema](https://developers.google.com/data-portability/schema-reference/my_activity)
- [verified] Path in the export: `YouTube and YouTube Music/history/watch-history.json`. In Takeout, deselect everything except YouTube > history and choose JSON rather than HTML. — [DEV, Sep 2023](https://dev.to/ubershmekel/what-did-i-watch-most-on-youtube-1ol2)
- [single report] HTML appears to be the default format, and entries for removed videos lack `titleUrl`. — [GitHub gist (snippet)](https://gist.github.com/jam53/b7394d1e4a40b19c689326c198bcc624)
- [single report] Since 2020, YouTube history auto-delete defaults to **36 months** for new accounts or first-time activation; older accounts keep history until changed. — [Google blog 2020 (snippet)](https://blog.google/technology/safety-security/keeping-private-information-private/); [Tom's Guide (snippet)](https://www.tomsguide.com/entertainment/streaming/3-hidden-youtube-settings-you-should-change-right-now-to-protect-your-privacy)

**Instagram / Facebook (Meta Accounts Center)**
- [single report] Meta: "It may take up to 30 days for us to email you a download link." Once ready, "you'll have 4 days to download your information in the Available downloads section of the Export your information tool in Accounts Center". Data logs can take up to 15 days, while other information is "typically ready in a few hours". — [Meta Help: export Meta AI info (snippet)](https://www.meta.com/help/artificial-intelligence/1314808549771571/); [Meta Help: export Meta account info (snippet)](https://www.meta.com/help/quest/874358036446582/); [Meta Help: data logs (snippet)](https://www.meta.com/help/quest/1251415869638954/); [PIRG (snippet)](https://pirg.org/resources/how-to-request-and-download-instagram-data/)
- [single report] Options: "All available information" or "Some of your information", a date range, and HTML or JSON format. The viewed-content files (posts viewed, videos watched) give only author and **timestamp of viewing**, no URLs. — [PIRG (snippet)](https://pirg.org/resources/how-to-request-and-download-instagram-data/); [DTI Portmap: Instagram viewed content (snippet; site unreachable)](https://portmap.dtinit.org/articles/watch-history1.md)
- [single report] Hearsay (third party): Meta usually takes 24 to 72 hours. — [Hearsay help (snippet)](https://intercom.help/hearsay-help-guides/en/articles/12626361-how-to-download-instagram-data-for-collection)

**Snapchat**
- [verified] accounts.snapchat.com (or My Data in app Settings): select data, set a date range or turn it off for all data, confirm the email, then "See exports". Delivered as a ZIP: "We strive to deliver data within 7 days, but large downloads can take longer." Categories include Snap History, Saved Chat History, Memories, Friends, Location, Search History, Bitmoji, Login History and Account Information, and Purchase & Shop History. No time-spent or usage category is listed. — [Snapchat Support](https://help.snapchat.com/hc/en-us/articles/7012305371156-How-do-I-download-my-data-from-Snapchat)

**Reddit**
- [single report] GDPR export as a ZIP of CSVs (one comment says 32 files): ip_logs, messages, message_headers, poll_votes, post_headers, post_votes, posts, and others (Nov 2024). Exports usually take minutes to hours. A full GDPR request beyond the form goes to redditdatarequests@reddit.com. — [r/DataHoarder mirror (snippet)](https://reddit.birdcat.cafe/r/DataHoarder/comments/1gjfxkd/what_do_you_get_after_you_request_your_data_from); [Takeout Day Reddit (snippet)](https://takeoutday.org/guides/how-to-export-reddit-data); [Lemmy comment (snippet)](https://lemmy.ndlug.org/post/53999)

**X**
- [single report] More > Settings and privacy > Your account > Download an archive of your data > confirm password > Request archive. Usually ready within a day or two. One archive generated 3 Mar 2026 expired on 10 Mar 2026 (about 1 week). Format is HTML plus JSON (`data/tweets.js`). — [TechIdea 2026 (snippet)](https://www.techidea.net/download-twitter-archive/); [PageFreezer (snippet)](https://blog.pagefreezer.com/how-to-archive-twitter-account); [X Help (snippet; 403 on fetch)](https://help.twitter.com/articles/20172679)

### Inferences
- [inference] **"Hours in 2026" computable from the file:**
  - Spotify extended history: exact. Sum `ms_played` where `ts` falls in 2026. Account data is also usable, because a request in December covers roughly Dec 2025 to Dec 2026.
  - Netflix full download: near-exact. Sum Duration where Start Time is in 2026, after dropping trailers and previews (Supplemental Video Type non-empty) and views under about 1 minute.
  - TikTok: an estimate. Use the gap method (cap gaps at 105 to 181 s) on about 180 days (roughly June to December 2026), then extrapolate or label it "second half of 2026". This is a lower bound.
  - YouTube: count of videos, top channels and time-of-day only. Hours would need video lengths from the YouTube Data API, which breaks "file never leaves the device" unless only video IDs are sent, or a gap heuristic similar to TikTok's, which works poorly for long videos and background play.
  - Instagram: counts of posts and videos viewed with timestamps; window unknown.
  - Snapchat, Reddit, X: counts of snaps, messages and posts; no time.
- [inference] **Only the per-profile Netflix CSV and a small Google Takeout (YouTube history only) are realistically ready during a single exhibition visit.** Everything else (TikTok: hours to days; Meta: hours up to 30 days; Snapchat: up to 7 days; Spotify extended and Netflix full: up to 30 days) needs a "request at home, upload later" flow, which earlier notes show leads to low donation rates.
- [inference] Practical traps for a parser: TikTok TXT vs JSON (17% of returning donors in Yang et al. sent TXT); Takeout defaulting to HTML; Spotify null-metadata rows; Netflix trailers; TikTok's 180-day cap. A browser parser should check and explain these with clear error messages.
- [recollection] The per-profile Netflix "Download all" CSV has only Title and Date columns, so it supports "episodes watched in 2026" but not hours. Spotify extended files are named `Streaming_History_Audio_<years>_<n>.json` (formerly `endsong_<n>.json`). Meta's viewed-content files sit under `ads_information/ads_and_topics/` (`posts_viewed.json`, `videos_watched.json`) and in practice cover only recent weeks. All unverified.

### Gaps
- Official current waiting times for Spotify (account data vs extended), TikTok and X; the help pages did not load or do not state them.
- How far back Instagram's `posts_viewed` and `videos_watched` reach, and whether Meta exports any "time spent" figure. No source found.
- TikTok history depth: 180 days (Yang et al. 2025) versus "back to account creation" (Takeout Day 2026). Probably the browsing history is capped and other files are not, but this is unconfirmed.
- Whether YouTube Shorts views appear in watch-history.json, and with what URL pattern.
- Snapchat's JSON/HTML option and whether any file carries app-open or session counts (searched; nothing found).
- Reddit official timing and whether vote files carry timestamps.

## 5. Could a client-side (in-browser) parser compute a "2026 on your phone" story without the file leaving the device? Existing tools and data-donation studies

### Takeaway
Yes, technically. All the useful exports are ZIPs of JSON or CSV with ISO or UTC timestamps, which a browser can unzip and aggregate with the File API and a ZIP library. Mature precedents run fully in the browser: Port/Feldspar (D3I/Eyra) with ready-made scripts for Instagram, Facebook, YouTube, TikTok, Netflix, X, Chrome and others, and Spotify analysers such as piebro/spotify-statistics ("only processed in your browser"). The hard parts are waiting time and format mistakes, not parsing.

### Cited Findings
- [verified] D3I's data-donation-task (fork of eyra/feldspar) lists supported platforms "LinkedIn, Instagram, Facebook, YouTube, TikTok, Netflix, ChatGPT, WhatsApp, X, Chrome", each a `FlowBuilder` subclass in `packages/python/port/platforms/`. Snapchat and Spotify are not listed. — [GitHub d3i-infra/data-donation-task](https://github.com/d3i-infra/data-donation-task)
- [verified, earlier notes] Port runs the Python extraction in the participant's browser via Pyodide. — see `../Screen time data access iOS Android/data_donation_methods_and_context.md`, section 2.
- [verified] piebro/spotify-statistics (MIT): "The data is only processed in your browser and never leaves your computer"; uses the Extended streaming history (multiple JSON files of about 10.5 MB each); charts such as "Average hours played per year and month". — [GitHub piebro/spotify-statistics](https://github.com/piebro/spotify-statistics)
- [single report] Another open-source Spotify history explorer states "your data never leaves your browser". — [Show HN (snippet)](https://hn.svelte.dev/item/46285058)
- [verified] Zannettou et al. anonymised TikTok donations client-side and also offered an offline Python script. — [arXiv 2301.04945v2](https://arxiv.org/html/2301.04945v2)
- [single report] TikTok "unwrapped" style viewers exist as web tools (e.g. Redact's TikTok Data Viewer and TikTok Wrapped, and a student project "TikTok Unwrapped"); their privacy handling was not checked. — [Redact TikTok Wrapped (snippet)](https://redact.dev/tools/tiktok-wrapped); [tiktokunwrapped.github.io (snippet)](https://tiktokunwrapped.github.io)

### Inferences
- [inference] A static GitHub Pages site (like the exhibition repo) can do all of this without a server: an `<input type="file">` or drag-and-drop, a ZIP library such as JSZip or fflate, and JSON/CSV parsing in a Web Worker. Show the computed numbers and submit only the aggregates the visitor approves (the Port pattern). Spotify extended histories of 10 to 100 MB and multi-MB TikTok JSON are fine in a modern mobile browser. Takeout archives with videos are not, so instruct visitors to export **only** YouTube > history.
- [inference] Minimal per-platform recipe for a JS parser:
  - Spotify: filter `ts` in 2026, sum `ms_played`, group by artist, count distinct days.
  - Netflix ViewingActivity.csv: parse `Start Time` as UTC, parse `Duration` as H:MM:SS, drop rows with `Supplemental Video Type` set or duration under 60 s, and sum.
  - TikTok JSON: read the Video Browsing History list (Date, Link), keep 2026 dates, sort, sum gaps up to 181 s, and report "≥ X hours since <first date>".
  - YouTube watch-history.json: keep `time` in 2026 and `title` starting with "Watched", count, and take top `subtitles[0].name`.
- [inference] For the exhibition, the most honest long-history story per top-app option is: TikTok, half a year of estimated minutes; YouTube, a year (or years) of video counts; Instagram, view counts with an unknown window; Snapchat, X and Reddit, no time story from the download. Spotify and Netflix are not among the prototype's app options but give the best "year in hours" data.

### Gaps
- Field paths inside the 2026 TikTok JSON (key names such as `Activity` > `Video Browsing History` > `VideoList`) were not checked against a real file; the DTI Portmap documentation site was unreachable. Test with a synthetic or volunteered file before building.
- Whether Port's TikTok and YouTube scripts compute watch time or only extract rows (repo not inspected in depth).

## 6. Other on-phone counters that could enrich an "unwrapped" story without Screen Time

### Takeaway
Some counters a visitor can read on the spot: the **Screenshots** album count in Photos (iOS: Collections > Media Types > Screenshots), year views of **Steps** in Apple Health or Google Fit, and **Time in Daylight**, which needs an Apple Watch and suits a "time outside vs time on phone" contrast only for Watch owners. Notification counts are only visible inside Screen Time or Digital Wellbeing (earlier notes), or Android's short notification history.

### Cited Findings
- [single report] iOS Photos: Collections > Media Types includes Screenshots and Screen Recordings; Screenshots is pinned by default. — [Apple Support 121870 (snippet)](https://support.apple.com/121870); [Apple Discussions 255910506 (snippet)](https://discussions.apple.com/thread/255910506); [MacRumors iOS 18 Photos guide (snippet)](https://macrumors.com/guide/ios-18-photos)
- [single report] Time in Daylight is estimated by the Apple Watch ambient light sensor (watchOS 10+) and shown on iPhone under Health > Browse > Other Data > Time in Daylight. Without a paired Watch it stays at zero. — [Apple Watch User Guide (snippet)](https://support.apple.com/guide/watch/apd3ab22534c/watchos); [Sun Light app listing (snippet)](https://apps.apple.com/app/id6760528131)

### Inferences
- [inference] Screenshot counts for 2026 are a playful, privacy-light number ("you took 1,240 screenshots in 2026"). Visitors can get a rough count by scrolling the Screenshots album to the 2026 boundary. Albums show a total count, but not one per year.
- [recollection] Apple Health Steps has D/W/M/6M/Y views with averages and can hold years of iPhone-measured steps without a Watch; it could serve as a contrast slide. Not verified this session.
- [recollection] Android has Settings > Notifications > Notification history (about the last 24 hours) on Pixel; Digital Wellbeing shows notification counts per day (earlier notes). On iOS, notification counts are only in Screen Time.

### Gaps
- Exact iOS 26 Photos path and whether an album shows its item count, and Android Gallery / Google Photos equivalents. Not checked.
- Apple Health year view of Steps and how far back it goes without a Watch. Not checked.

## 7. Comparison: coverage, history length, effort and waiting time, privacy sensitivity, and fit for "Your 2026, unwrapped"

### Takeaway
No alternative replaces OS screen time for **all apps**. The long-history sources (Spotify, Netflix, YouTube Takeout, and TikTok with 180 days) cover **one app each** and need a request that takes minutes (Takeout) to 30 days (Spotify extended, Netflix full). The instant sources (battery, in-app dashboards) cover about 1 to 4 weeks. The iPhone Cellular counter is the only built-in, all-apps view that may span many months, but it measures mobile bytes, not time.

### Cited Findings
- Facts summarised from sections 1 to 6; see the citations there. Donation rates for data-download packages are low (26% of 388 students for Instagram; 435 of 9,523 for Chrome/YouTube), per the earlier notes citing [Asensio et al. 2025](https://researchonline.lse.ac.uk/id/eprint/130038/1/What_is_the_best_way_of_collecting_data_donations_An_experiment_assessing_the_feasibility_of_different_data_donation_approaches_to_measure_mobile_and.pdf).

| Source | Coverage | History shown | What the number is | Effort / wait | Privacy sensitivity | Year story? | Parse in browser? |
|---|---|---|---|---|---|---|---|
| iOS 26 Settings > Battery | all apps (battery %); device active/idle per day | 7 to 8 days | % battery per app; per-day active/idle (minutes per app unverified) | instant, read only | low | no | n/a (read off screen) |
| Pixel / Samsung battery | all apps | since full charge / about 7 days (Samsung) | % battery; Samsung screen on/off time | instant | low | no | n/a |
| iOS Cellular "Current Period" | all apps | since last Reset Statistics (can be months or years) | bytes over cellular per app | instant | low to medium | partly (proxy only) | n/a |
| Android App data usage | all apps | selectable cycles (depth unverified) | bytes per app per cycle | instant | low to medium | partly | n/a |
| Instagram Time spent | 1 app, 1 device | 7 days | minutes/day, 7-day average | instant | low | no | n/a |
| TikTok Screen time | 1 app | current + 3 weeks (2023 docs) | weekly screen time | instant | low | no | n/a |
| YouTube Time watched | 1 app (no Music) | today, yesterday, 7 days | minutes, daily average | instant | low | no | n/a |
| Spotify Extended history | 1 app | lifetime | ms played per stream | days, up to 30 (single report) | high (IP, user agent) | **yes, exact** | yes (precedent) |
| Spotify Account data | 1 app | past year | msPlayed per stream | days (unverified) | medium | **yes, about 12 months** | yes |
| Netflix full download | 1 app | account lifetime (inference) | Duration per view | up to 30 days | high | **yes, near-exact** | yes |
| Netflix per-profile CSV | 1 profile | full viewing list | title + date (recollection) | instant | medium | counts only | yes |
| TikTok download | 1 app | browsing history about 180 days | timestamp per video | a few days (up to 30, single report) | high (messages, IPs if included) | half-year estimate | yes (precedent: SMD, Port) |
| YouTube via Takeout | 1 app | until auto-delete (36 mo default for new accounts) | timestamp per watched video | minutes to days | high (search history too) | **counts for full year** | yes (Port) |
| Instagram/Meta download | 1 app | unclear for viewed items | timestamp per viewed post/video | hours to 30 days | very high (messages) | counts, window unknown | yes (Port) |
| Snapchat My Data | 1 app | selectable range | snap/chat timestamps, no time spent | up to 7 days | very high | no time | not in Port |
| Reddit / X archives | 1 app | posts and votes | content timestamps, no time spent | minutes to 2 days | medium to high | no | yes (X in Port) |

### Inferences
- [inference] For the walk-up exhibition the realistic upgrade over "type your daily screen time" is a **"look it up" prompt per chosen app**: Instagram > Your activity > Time spent (7-day average); TikTok > Settings > Time and Well-being / Screen time (weekly); YouTube > profile > Time management > Time watched (daily average). OS Screen Time stays the all-apps source; battery screens are not useful on iOS 26.
- [inference] For a **genuine year story**, offer an optional "at home" track: request Spotify extended history or Takeout YouTube history (Takeout is fastest), then drop the ZIP on the page, which parses locally. TikTok's file supports "since June 2026" only. Present results as "at least X hours" where gap-based estimates are used.
- [inference] Privacy ranking for a public setting: on-screen numbers (battery, dashboards) < cellular bytes < Spotify account data < Takeout YouTube history only < Netflix < TikTok/Meta/Snapchat full downloads, which include messages. If downloads are used, tell visitors to request **only** the needed category (TikTok: Activity with browsing history; Takeout: YouTube > history; Meta: activity only, no messages), and never upload the raw file to a server.
- [inference] The prototype's app list (Instagram, TikTok, YouTube, Snapchat, X, Reddit, Other) matches the in-app dashboards for 3 of 6 apps. Only YouTube (Takeout) and TikTok (180 days) have a downloadable long history with usable timestamps. Snapchat, X and Reddit visitors can only use OS screen time.

### Gaps
- No hands-on test of any export in this session, by design: no real data requests were made and no personal data was handled. Field-level details marked [single report] or [recollection] need checking against synthetic samples or a volunteer's own file before implementation.
- iOS 26/27 per-app battery minutes and the iOS Cellular period length are the two device facts most worth checking directly on a phone, since both decide whether those screens can replace Screen Time for iPhone visitors who have it turned off.
