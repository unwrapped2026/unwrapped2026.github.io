# Verification round 2, part 5: EU law and alternative data sources

Checked on 9 December 2026 against `reports/Screen time collection methods compared.md`: lines 190 to 205 (EU law), 238 to 249 (in-app dashboards, platform downloads, off-phone methods), the comparison table (lines 252 to 270), and related statements in the summary (line 3), the route table (line 25), line 47, the priority table (line 289), the corrections table (line 322) and the conclusion (line 326). Every source was reopened for this check. The research notes were used only to find sources.

**Access notes.** EUR-Lex refused automated access (HTTP 202 with an empty body). The Data Act and DMA texts were therefore read from the EU Publications Office's official cellar copies: Data Act via `http://publications.europa.eu/resource/celex/32023R2854` and DMA via `http://publications.europa.eu/resource/celex/32022R1925`. The `eu-data-act.com` mirror the report cites matches the official text on every passage checked. WebFetch hit a usage limit partway through, so the rest was read with `curl` and local text extraction, and no paywall or sign-in wall was bypassed. No data request was submitted.

## Verdict counts

| Verdict | Count |
| --- | --- |
| CONFIRMED | 58 |
| PARTLY (wording fix) | 25 |
| NOT SUPPORTED | 1 |
| CONTRADICTED | 2 |
| UNVERIFIABLE | 0 |
| **Total claims** | **86** |

## Most serious problems

1. **Line 194, Screen Time under the Data Act (NOT SUPPORTED).** The report says encrypted Screen Time falls on the wrong side of the Recital 20 / FAQ Q5a line, which covers data that is never stored or sent off the device. Screen Time is sent off the device: it syncs through iCloud with end-to-end encryption, and syncing is on by default (Apple Platform Security). The FAQ also says obligations apply if data "was at any point accessible or externally transmittable" (Q5a), and that encryption "does not automatically exempt data holders" (Q13a). Apple's position is defensible on another ground, FAQ Q21: there is no data holder if the manufacturer cannot access the data. But that reading is untested, and the report presents the opposite case as settled.
2. **Line 244, "Only two common downloads contain real durations" (CONTRADICTED).** Apple's privacy.apple.com copy of Apple Media Services data includes `Apple Music Play Activity.csv` with a `Play Duration Milliseconds` column. Several open-source importers parse that column, one with a 2026 schema. For iPhone visitors this is a third year-long duration source next to Spotify and Netflix.
3. **Line 240, "the app counters see only one app on one device" (CONTRADICTED).** TikTok's own help page (archived 2023) says its dashboard "includes usage across all devices". YouTube's Time watched also counts computers, which Google says it reports incorrectly.
4. **Line 198, Samsung Customization Service (PARTLY).** The Austrian notice says Samsung collects frequency, time and duration "mithilfe von Online-Datenbanken oder Verzeichnissen" (using online databases or directories), within the section on third-party apps the user lets the service connect to. The notice took effect on 20 April 2023. This is weaker and more conditional than "records ... the app's usage". Calling it "the one vendor-held app-usage dataset" also clashes with the report's own Google rows (line 198: "How often you use your apps"; line 188: app-open timestamps).
5. **"Placed on the market" written as "sold" or "bought" (lines 194, 204, 326).** Art. 3(1) applies to individual units first placed on the EU market after 12 September 2026 (Art. 50; FAQ Q8). A phone bought this autumn may have entered the distribution chain earlier.
6. **Smaller drift.** The YouTube decision "Google can still appeal" (line 202) is out of date: the four-week window ended in 2025. "A quarter of phone use happens while moving" (line 248) overstates Culverhouse et al., whose 25.9% median is non-sedentary time, of which 52.1% was inactive. Snapchat now has a parent-facing time dashboard (line 240). The Pixel "since last full charge" claim cites a Google page that does not say it (line 240).

## Claims table

Evidence is a short quote (under 15 words) or a paraphrase. "Inference" marks a claim that is the report's own reasoning on top of the source.

| # | Report line | Claim | Source checked | Verdict | Evidence | URL |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 194 | A smartphone is a "connected product"; the Commission FAQ (v1.4, 22 Jan 2026) names smartphones | Data Act Art. 2(5) (official text); FAQ v1.4 Q7 and cover | CONFIRMED | FAQ Q7: "...medical devices, smartphones, and TVs (cf. Recital 14)". Cover dated 22 January 2026, version 1.4. The FAQ is non-binding, and Recital 14 itself does not name smartphones. | https://cdn.lawreportgroup.com/acuris/files/Law-Report-Group-Files-New/FAQs_Data_Act_y6CNIhysdFESA1wcWyAFSnkao_108144.pdf ; official listing: https://digital-strategy.ec.europa.eu/en/library/commission-publishes-frequently-asked-questions-about-data-act |
| 2 | 194 | Usage data generated through the phone's interface or embedded apps "is product data"; Recital 15 includes "data recorded by embedded applications" | Recital 15 and Art. 2(15), official text | PARTLY | The Recital 15 quote is exact. Art. 2(15) adds a condition: product data is data the manufacturer "designed to be retrievable", so "is product data" is inference. | http://publications.europa.eu/resource/celex/32023R2854 |
| 3 | 194 | The FAQ "treats 'usage patterns' as in scope" | FAQ v1.4 Q6 | PARTLY | The phrase is in the FAQ's digital camera example ("usage patterns, battery charging levels"), not in a statement about phones. | FAQ PDF as above |
| 4 | 194 | Art. 4 "in force since 12 September 2025" | Art. 50 | PARTLY | Art. 50: "It shall apply from 12 September 2025". The Regulation entered into force in January 2024. | http://publications.europa.eu/resource/celex/32023R2854 |
| 5 | 194 | Art. 4 reaches only "readily available data" a holder "can lawfully obtain … without disproportionate effort" | Art. 2(17), Art. 4(1) | CONFIRMED | Art. 2(17) wording matches word for word. | same |
| 6 | 194 | Recital 20 excludes data whose design "does not provide for such data being stored or transmitted outside" | Recital 20 | CONFIRMED | Matches word for word. | same |
| 7 | 194 | FAQ: processing "exclusively locally without any external transmission" does not in principle trigger Chapter II | FAQ Q5a | CONFIRMED | "Chapter II obligations are in principle not triggered." | FAQ PDF |
| 8 | 194 | FAQ: data from before 12 Sep 2025 is out of scope | FAQ Q4 table | CONFIRMED | "Only data generated/collected after the entry into application". | FAQ PDF |
| 9 | 194 | "Encrypted Screen Time ... fall[s] on the wrong side of that line" | FAQ Q5a, Q13a, Q21; Apple Platform Security | NOT SUPPORTED | Q5a: "Obligations apply if raw or pre-processed data was at any point ... externally transmittable." Apple syncs Screen Time with CloudKit end-to-end encryption, on by default. | FAQ PDF; https://support.apple.com/guide/security/secd8831e732/web |
| 10 | 194 | On-device Digital Wellbeing falls outside Art. 4 | Recital 20; FAQ Q5a, Q21 | CONFIRMED (inference) | Consistent with Recital 20 and Q21 ("there is no data holder"). | FAQ PDF |
| 11 | 194 | Art. 3(1) wording "directly accessible to the user", "where relevant and technically feasible" | Art. 3(1) | CONFIRMED | Matches word for word. | official text |
| 12 | 194 | Art. 3(1) binds only units placed on the EU market after 12 Sep 2026 | Art. 50; FAQ Q8 | CONFIRMED | Art. 50: "placed on the market after 12 September 2026". Q8: "each individual product". | official text; FAQ PDF |
| 13 | 194 | "An iPhone or Pixel bought in Austria this autumn is probably such a unit" | FAQ Q8 | PARTLY | What counts is when the individual unit was placed on the EU market, not the retail sale date. | FAQ PDF |
| 14 | 194 | No on-device export button exists for Screen Time | Apple Platform Security; report line 33 sources | CONFIRMED | No export path documented. | https://support.apple.com/guide/security/secd8831e732/web |
| 15 | 198 | Apple Data Act notice, English V3, 11 Sep 2026 | regulatoryinfo.apple.com JSON list | CONFIRMED | English V3 file, modifiedTime 2026-09-11T17:46. | https://regulatoryinfo.apple.com/cwt/api/ext/euDataAct |
| 16 | 198 | Notice: raw sensor data "usually deleted immediately"; "inferred or highly processed data" "not subject to the EU Data Act"; most use data deleted "typically within 24 hours" | Apple English V3 PDF | CONFIRMED | All three quotes appear verbatim in paragraphs (3) and (4). | https://regulatoryinfo.apple.com/cwt/api/ext/file?fileId=euDataAct%2FEU%20Data%20Act%20Regulatory%20Page%20Text_P%26C%20%28English%29_2026_V3_1789148802599.pdf |
| 17 | 198 | Notice points to Analytics Data, the Health export and eudataact@apple.com | same | CONFIRMED | Paragraphs (7) and (11). | same |
| 18 | 198 | Notice never mentions Screen Time | English and German V3 PDFs | CONFIRMED | No "Screen Time" or "Bildschirmzeit" in either version (second source: German V3). | same; German V3 `..._German_2026_V3_1789134587910.pdf` |
| 19 | 198 | Apple's Analytics file docs list no per-app usage metric | developer.apple.com Analytics JSON | CONFIRMED | Only a GPS-session `bundleId`, and third-party apps are not named. | https://developer.apple.com/documentation/dataformats/analytics |
| 20 | 198 | privacy.apple.com code has a single Data Act category, `data-act-find-my` | gdprWeb JS bundle | CONFIRMED | `DATA_ACT_FIND_MY="data-act-find-my"` is the only data-act ID. | https://privacy.apple.com/ |
| 21 | 198 | Pixel EUDA data: battery health, charge cycles, capacity, temperature; JSON; about 55 days; data access form until Takeout | Pixel Help 14116441 | CONFIRMED | "stored on Google's servers for approximately 55 days". | https://support.google.com/googlepixeltablet/answer/14116441?hl=en |
| 22 | 198 | Same page: usage & diagnostics sends "How often you use your apps", not listed as EUDA data | same | CONFIRMED | Listed under usage & diagnostics, not under EUDA Data. | same |
| 23 | 198 | Samsung portal lists only the "General Diagnostic Dataset" for phones, about 1.8 KB a day | Amazon-hosted notice (EN); second retailer copy (DE) | CONFIRMED | Phones: "General Diagnostic Dataset". "Mobile Product Operation Data 1.8 KB". The German copy adds 2-year retention. | https://m.media-amazon.com/images/I/91vAulFDzkL.pdf ; https://cdn-images.otto-office.com/oode/b2b/deu/mediadatacat/sheets_step/PRA_145736494.pdf |
| 24 | 198 | Samsung Customization Service AT notice records "die Häufigkeit, Zeit und Dauer der Nutzung der App" | Samsung AT notice | PARTLY | Collected "mithilfe von Online-Datenbanken oder Verzeichnissen", under the third-party-app connection setting. Effective 20 Apr 2023. | https://terms.account.samsung.com/contents/legal/aut/deu/customizedservicecontent.html |
| 25 | 198 | The notice grants access and machine-readable portability; applies only to users who had the service on | same | CONFIRMED | "Recht auf Datenübertragbarkeit ... in einem maschinenlesbaren Format". | same |
| 26 | 198 | "The one vendor-held app-usage dataset found is Samsung's Customization Service" | Report lines 188 and 198 | PARTLY | Google's "How often you use your apps" and My Activity app-open timestamps are also vendor-held app-usage data. | report |
| 27 | 202 | GDPR access covers "activity logs" and "data processed by connected objects" | EDPB Guidelines 01/2022 v2.1 para 97 | CONFIRMED | Para 97: "data processed by connected objects, ... activity logs". | https://www.edpb.europa.eu/system/files/2023-04/edpb_guidelines_202201_data_subject_rights_access_v2_en.pdf |
| 28 | 202 | One month, extendable by two | same | CONFIRMED | "within one month ... extended by two further months". | same |
| 29 | 202 | Austrian DSB, August 2025: answer in full, not a referral to self-service tools | noyb release 29 Aug 2025; noyb Annual Report 2025 | CONFIRMED | Referring the requester to download tools was unlawful. The annual report says "late August 2025"; trend.at gives 7 Aug. | https://noyb.eu/node/1568 ; https://noyb.eu/sites/default/files/2026-08/annual_report_2025_en.pdf |
| 30 | 202 | "a decision Google can still appeal" | noyb release | PARTLY | Appealability was stated in Aug 2025. The four-week window has passed, and the appeal status is not public. | https://noyb.eu/node/1568 |
| 31 | 202 | No public report of anyone receiving Screen Time or Digital Wellbeing data through a request | Web searches (absence) | CONFIRMED | Nothing found. GDPR access-request studies do not mention either. | searches only |
| 32 | 202 | DMA Art. 6(9) quotes "continuous and real-time access", "generated through the activity of the end user" | DMA official text | CONFIRMED | Matches word for word. | http://publications.europa.eu/resource/celex/32022R1925 |
| 33 | 202 | iOS is a designated core platform service | Commission gatekeepers page | CONFIRMED | "iOS / Case DMA.100025". | https://digital-markets-act.ec.europa.eu/gatekeepers_en |
| 34 | 202 | Neither Apple nor the May 2026 factsheet links Art. 6(9) to the iOS 26.4 data access | Commission factsheet 11 May 2026; searches | CONFIRMED | The factsheet does not mention Screen Time or usage data. No Apple statement found. | https://digital-markets-act.ec.europa.eu/factsheet-how-dma-making-smartphones-better-interoperability-and-data-portability-case-studies-2026-05-11_en |
| 35 | 204 | "Art. 3(1) for a phone first sold after 12 September 2026" | Art. 50; FAQ Q8 | PARTLY | The test is "placed on the market", not "sold". | official text |
| 36 | 204 | Samsung GDPR reply "within one to three months" | EDPB 01/2022 | CONFIRMED | One month, extendable by two. | EDPB PDF |
| 37 | 204 | DSB handles personal-data aspects of the Data Act; cross-border cases go through the one-stop-shop | Data Act Art. 37(3) | CONFIRMED | GDPR authorities competent; GDPR "Chapters VI and VII ... apply mutatis mutandis". | official text |
| 38 | 47 | EU users can schedule "app installation and push notification activity" downloads, daily for 30 days or weekly for 180 days | Apple Support 102208 (11 Sep 2026) | CONFIRMED | "either daily for 30 days or weekly for 180 days". This also applies in the UK and Japan. | https://support.apple.com/en-ie/102208 |
| 39 | 240 | YouTube Time watched: today, yesterday, past 7 days, daily average | YouTube Help 9052667 | CONFIRMED | Path Time management > Time watched. | https://support.google.com/youtube/answer/9052667?hl=en |
| 40 | 240 | Instagram Your activity > Time spent: seven-day daily average | SlashGear, 16 Jan 2024 | CONFIRMED (2024 source) | "daily average over the last seven days". | https://www.slashgear.com/1492780/heck-time-spent-on-instagram-app/ |
| 41 | 240 | TikTok moved its dashboard to "Time and Well-being" in Nov 2025 | TikTok Newsroom, 20 Nov 2025 | CONFIRMED | "It replaces the previous screen time management page." | https://newsroom.tiktok.com/news-time-and-wellbeing |
| 42 | 240 | Older TikTok help: current and three previous weeks (marked single report) | Archived TikTok help, July 2023 (official) | CONFIRMED | "choose from the previous 3 weeks only". Can be upgraded from single report. | https://web.archive.org/web/20230725182119/https://support.tiktok.com/en/account-and-privacy/account-information/screen-time |
| 43 | 240 | No time dashboard found for Snapchat, X or Reddit | Snap Newsroom, 22 Jan 2026 | PARTLY | Snapchat Family Center shows linked parents a teen's daily average over the previous week. | https://newsroom.snap.com/deeper-insights-with-family-center |
| 44 | 240 | Pixel battery screen shows usage since the last full charge (cites Pixel Help 6090612) | Pixel Help 6090612; Pixel Help 2819525 | PARTLY | 6090612 gives no time range. 2819525: "chart displays the battery level since the last full charge". | https://support.google.com/pixelphone/answer/2819525?hl=en |
| 45 | 240 | Samsung battery: per-app usage plus screen-on and screen-off time | Samsung ANS10002534 | CONFIRMED | "app usage, along with Screen on time and Screen off time". | https://www.samsung.com/us/support/answer/ANS10002534 |
| 46 | 240 | None reaches beyond about four weeks; none exports | Sources 39 to 45 | CONFIRMED | Longest is TikTok, at four weeks; no export is offered. | as above |
| 47 | 240 | "the app counters see only one app on one device" | Archived TikTok help; YouTube Help | CONTRADICTED | TikTok: "This data includes usage across all devices." YouTube counts computer time, which Google says is reported incorrectly. | URLs of 42 and 39 |
| 48 | 244 | "Only two common downloads contain real durations" (Spotify, Netflix) | Open-source Apple Music export importers (GitHub) | CONTRADICTED | `Apple Music Play Activity.csv` has a `Play Duration Milliseconds` column (schema "2026.2"). Apple's own file guide was not checked. | https://github.com/SamTheGeek/apple-music-history/blob/main/src/data/schema/playActivity.js |
| 49 | 244 | Spotify extended history: account lifetime with ms played; basic package: past year | Spotify "Understanding your data" | CONFIRMED | "during the lifetime of your account"; "in the past year". | https://support.spotify.com/us/article/understanding-your-data/ |
| 50 | 244 | Netflix `ViewingActivity.csv` has Start Time and Duration | Dataquest (updated 6 Feb 2026) | CONFIRMED | Columns include Start Time and Duration. Netflix's own help does not name the file. | https://dataquest.io/blog/python-tutorial-analyze-personal-netflix-data |
| 51 | 244 | "both can take up to 30 days" | Netflix Help 100624; Spotify help pages | PARTLY | Netflix: "may take up to 30 days". Spotify's official pages give no delivery time. | https://help.netflix.com/en/node/100624 ; https://freeyourmusic.com/blog/spotify-extended-streaming-history |
| 52 | 244 | TikTok file: one timestamp per watched video, no duration | Yang et al. 2025 | CONFIRMED | "only contains the URL to the video and the timestamp". | https://arxiv.org/abs/2501.15539 |
| 53 | 244 | TikTok gives only about 180 days of browsing history | Yang et al. 2025; Takeout Day guide | PARTLY | Yang: "last 180 days of an account". A third-party 2026 guide claims the export reaches back to account creation. | https://arxiv.org/abs/2501.15539 ; https://takeoutday.org/services/tiktok |
| 54 | 244 | Gap cut-offs of 105 s (median about 27 min a day, 347 donors) and 181 s | Zannettou et al., CHI '24; Yang et al. | CONFIRMED | "threshold of 105 seconds"; "1,622 seconds per day (27 minutes)"; "181 seconds". | https://arxiv.org/html/2301.04945v2 ; https://arxiv.org/abs/2501.15539 |
| 55 | 244 | YouTube Takeout: timestamps, no durations; usually ready the same day | My Activity schema; Google Help 3024190 | CONFIRMED | No duration field among 13 fields. "Most people get the link ... the same day." | https://developers.google.com/data-portability/schema-reference/my_activity ; https://support.google.com/accounts/answer/3024190?hl=en |
| 56 | 244 | Snapchat's export lists no usage category | Snapchat Support | CONFIRMED | Eleven categories; none covers time spent. | https://help.snapchat.com/hc/en-us/articles/7012305371156-How-do-I-download-my-data-from-Snapchat |
| 57 | 244 | "All of these are ZIPs of JSON or CSV" | Takeout guides; Yang et al.; Meta guides (notes) | PARTLY | Formats depend on the user's choice: HTML for YouTube and Meta, TXT for TikTok. Yang: 32 participants "had requested TXT". | https://arxiv.org/abs/2501.15539 |
| 58 | 244 | D3I tools cover Instagram, YouTube, TikTok, Netflix and X | d3i-infra/data-donation-task README | CONFIRMED | Lists those platforms plus others; no Spotify or Snapchat. | https://github.com/d3i-infra/data-donation-task |
| 59 | 244 | Spotify analysers that "never leave your computer" | piebro/spotify-statistics | PARTLY | The exact README wording is "never leaves your computer". | https://github.com/piebro/spotify-statistics |
| 60 | 244 | "only a Takeout of YouTube history alone is realistic within one visit" | Google Help 3024190; Netflix Help 101917 | PARTLY | Takeout takes "a few minutes to a few days". Netflix's per-profile "Download all" CSV is instant. | https://help.netflix.com/en/node/101917 |
| 61 | 248 | HandSense: four capacitive sensors, six grasps, >80%, "on table" and "in pocket" | Wimmer & Boring, TEI 2009 | CONFIRMED | "correctly classify over 80 percent of all touches". The on-table and in-pocket heuristics were tuned by trial and error, not evaluated. | https://www.medien.ifi.lmu.de/pubdb/publications/pub/wimmer2009handSense/wimmer2009handSense.pdf |
| 62 | 248 | FocuShift (TEI '26): flap, 39.7% and about 56 min, 8 Android users, 24 h per condition, an app detects use | FocuShift PDF | CONFIRMED | "39.7% drop in distracting app usage"; "56 minute drop". | https://www.axlab.cs.uchicago.edu/_files/ugd/bef049_9701dd73aaa14f2fb08d3ace8638ca97.pdf |
| 63 | 248 | XIAO nRF52840 Sense: six-axis IMU and BLE | Seeed wiki | CONFIRMED | "Onboard 6-axis LSM6DS3TR-C IMU". The wiki gives BLE 5.0 and 5.4 inconsistently. | https://wiki.seeedstudio.com/XIAO_BLE/ |
| 64 | 248 | Unpluq NFC tag and kSafe sense nothing; statistics come from apps | unpluq.com; kSafe FAQ | CONFIRMED | Unpluq: "Your Tag is your key". kSafe FAQ: timer memory only. | https://www.unpluq.com/ ; https://www.thekitchensafe.com/pages/faq |
| 65 | 248 | Smartwatches recognise hand activities at about 95% | CMU news, May 2019 | CONFIRMED | "25 different hand activities at around 95 percent accuracy". None of them is phone use. | https://www.cmu.edu/news/stories/archives/2019/may/smartwatches-sense-hand-activity.html |
| 66 | 248 | No validated watch-only detector of everyday phone use exists | off_phone_measurement notes (driving studies) | PARTLY | This is an absence claim. Wrist-worn texting-while-driving detectors exist (not everyday use). | notes line 52 sources |
| 67 | 248 | "a quarter of phone use happens while moving" | Culverhouse et al. 2026 abstract (Europe PMC) | PARTLY | Median 25.9% during "non-sedentary behaviour"; of that, 52.1% was inactive. | https://doi.org/10.1186/s44167-026-00109-y |
| 68 | 248 | FPI-Det: 92.4% AP@50, 89.5% use classification; holding vs using unsolved | FPI-Det arXiv | CONFIRMED | "AP@50 of 92.4%"; "highest accuracy (89.5%)"; "passive holding and active usage". | https://arxiv.org/html/2509.09111v1 |
| 69 | 248 | DSB assesses camera processing under Art. 6(1)(f) GDPR, not DSG §§ 12 and 13 | DSB Newsletter 1/2020 | CONFIRMED | "im Regelfall wird nur lit. f". This is a provisional position from 2020. | https://dsb.gv.at/sites/site0344/media/downloads/newsletter_dsb_1_2020.pdf |
| 70 | 248 | Counting without unique identification does not trigger Art. 9; first-layer sign | EDPB Guidelines 3/2019, paras 80 and 112 to 115 | CONFIRMED | "not to uniquely identify anyone the processing does not fall under Article 9". | https://www.edpb.europa.eu/sites/default/files/files/file1/edpb_guidelines_201903_video_devices_en_0.pdf |
| 71 | 248 | FRITZ!Box time budget runs down whenever a device is on Wi-Fi | PCWelt, 30 Apr 2019 | CONFIRMED | "sobald es per WLAN mit dem Router verbunden ist". The box normally logs off idle devices. | https://www.pcwelt.de/article/1177146/fritzbox-problem-zeitbudget-verfaellt-ohne-internetzugang.html |
| 72 | 248 | DNS logs are bypassed by iCloud Private Relay unless it is blocked | Pi-hole FTL docs | CONFIRMED | NXDOMAIN for mask.icloud.com "to prevent Apple devices from bypassing Pi-hole". On by default. | https://docs.pi-hole.net/ftldns/configfile/ |
| 73 | 248 | Screenomics: a screenshot every 5 s, Android only, "iPhones are currently not supported" | Reeves et al. (2019 PDF) | CONFIRMED | Both quotes are present. The statement dates from 2019. | https://clgiles.ist.psu.edu/pubs/HCI2019.pdf |
| 74 | 248 | Parry et al.: 106 effect sizes, only moderate agreement | Europe PMC abstract | CONFIRMED | "Based on 106 effect sizes ... correlates only moderately". | https://www.nature.com/articles/s41562-021-01117-5.pdf |
| 75 | 248 | Verbeij et al.: within-person r = .32 | OpenAlex abstract | CONFIRMED | "within-person convergent validity ... unacceptable (r = .32)". This is social-media time. | https://doi.org/10.1016/j.chbr.2021.100090 |
| 76 | 248 | Andrews et al. 2015: estimates of number of uses did not correlate | Europe PMC abstract | CONFIRMED | "number of times ... did not correlate with actual smartphone use". | https://doi.org/10.1371/journal.pone.0139004 |
| 77 | 260 | Table: in-app dashboard = "one app, 7 days" | Sources 39 to 42 | PARTLY | TikTok offers up to 4 weeks and counts all devices. | as above |
| 78 | 261 | Table: battery and data counters = "battery %, bytes", "not time" | Samsung ANS10002534; report line 20 | PARTLY | Samsung's battery screen shows screen-on time and per-app usage. | https://www.samsung.com/us/support/answer/ANS10002534 |
| 79 | 262 | Table: platform download = "one app, months to a year"; "exact for Spotify, Netflix"; "days to 30 days wait" | Sources 48 to 55 | PARTLY | Spotify and Netflix cover the account's lifetime. Apple Music is missing. YouTube Takeout usually arrives the same day. | as above |
| 80 | 267 | Table: camera counter "89.5% to 96% only with dedicated training" | FPI-Det; Carrell & Atapour-Abarghouei 2021 | PARTLY | 96% is "AP10" for roadside driver cameras, not a use-classification accuracy. | https://arxiv.org/abs/2109.02119 |
| 81 | 3 | No GDPR, Data Act or DMA request has been shown to return Screen Time | Searches; Apple 102208; Apple Platform Security | CONFIRMED | Apple excludes data "stored in an end-to-end encrypted format that Apple cannot decrypt". | https://support.apple.com/en-ie/102208 |
| 82 | 25 | Route table: "Pixel Data Act data: battery only; Samsung: Customization Service records only" | Pixel Help 14116441; Samsung EUDA notice | PARTLY | Pixel examples include device temperature. Samsung's portal offers the diagnostic dataset. | URLs of 21 and 23 |
| 83 | 326 | Conclusion: "on-device design makes the user the only holder" | Apple Platform Security | PARTLY | Apple stores Screen Time sync data encrypted. The user is the only one who can read it, not the only holder. | https://support.apple.com/guide/security/secd8831e732/web |
| 84 | 326 | Conclusion: design duty "applies only to phones sold since September 2026" | Art. 50 | PARTLY | The test is "placed on the market after 12 September 2026". | official text |
| 85 | 289 | Priority table: Spotify or YouTube Takeout as the "Only route to a real year for single apps" | My Activity schema | PARTLY | YouTube Takeout has no durations, so it gives counts, not time. Apple Music is missing. | https://developers.google.com/data-portability/schema-reference/my_activity |
| 86 | 322 | Corrections table: Apple Data Act page read, no Screen Time, points to Analytics Data and the Health export | Apple English V3 PDF | CONFIRMED | Same as claims 16 to 18. | URL of 16 |

## Exact replacements for every non-CONFIRMED claim

Each replacement gives the current text and the text to put in its place. Links stay as in the report unless a new URL is given.

**Claims 2 and 3 (line 194).** Replace
> By law, a smartphone is a "connected product" and usage data generated through its interface or embedded applications is product data: Recital 15 includes "data recorded by embedded applications" ([Data Act recitals 11 to 20](...)), and the Commission's FAQ names smartphones explicitly and treats "usage patterns" as in scope ([Commission Data Act FAQ v1.4](...)).

with
> A smartphone is a "connected product" (Art. 2(5)), and the Commission's FAQ names smartphones explicitly ([Commission Data Act FAQ v1.4](...), Q7). Usage data generated through its interface or embedded applications counts as product data if the manufacturer designed it to be retrievable (Art. 2(15)): Recital 15 includes "data recorded by embedded applications" ([Data Act recitals 11 to 20](...)), and the FAQ's camera example lists "usage patterns" among the data to be shared (Q6).

**Claim 4 (line 194).** Replace "The on-request right of Art. 4, in force since 12 September 2025," with "The on-request right of Art. 4, applicable since 12 September 2025,".

**Claim 9 (line 194).** Replace
> Encrypted Screen Time and on-device Digital Wellbeing fall on the wrong side of that line.

with
> On-device Digital Wellbeing falls on the wrong side of that line. Screen Time fits it less neatly: it syncs through iCloud, end-to-end encrypted and on by default ([Apple Platform Security](https://support.apple.com/guide/security/secd8831e732/web)). The FAQ says obligations apply if data "was at any point accessible or externally transmittable" and that encryption "does not automatically exempt data holders" (Q5a, Q13a). Apple's position therefore rests on holding nothing it can read, a case the FAQ treats as having no data holder (Q21). No authority or court has yet decided which reading applies.

**Claim 13 (line 194).** Replace
> An iPhone or Pixel bought in Austria this autumn is probably such a unit;

with
> An iPhone or Pixel bought in Austria this autumn is such a unit only if that individual phone was first supplied to the EU market after 12 September 2026, which the purchase date does not show (FAQ Q8);

**Claim 24 (line 198).** Replace
> The one vendor-held app-usage dataset found is Samsung's Customization Service, whose Austrian notice records "die Häufigkeit, Zeit und Dauer der Nutzung der App" and grants access and machine-readable portability ([Samsung Customization Service, AT](...)), but only for users who had the service on.

with
> The only vendor-held dataset found that mentions app-usage duration is Samsung's Customization Service. Its Austrian notice (in force since 20 April 2023) says that, for third-party apps the user lets the service connect to, Samsung collects information such as "die Häufigkeit, Zeit und Dauer der Nutzung der App" "mithilfe von Online-Datenbanken oder Verzeichnissen", and it grants access and machine-readable portability ([Samsung Customization Service, AT](...)). This covers only users who switched the service on, and what Samsung actually keeps is untested.

(This also fixes **claim 26**.)

**Claim 30 (line 202).** Replace "a decision Google can still appeal ([noyb](https://noyb.eu/node/1568))" with "a decision Google could appeal; whether it did has not been made public ([noyb](https://noyb.eu/node/1568))".

**Claim 35 (line 204).** Replace "(and Art. 3(1) for a phone first sold after 12 September 2026)" with "(and Art. 3(1) for a phone first placed on the EU market after 12 September 2026)".

**Claim 43 (line 240).** Replace "No time dashboard was found for Snapchat, X or Reddit." with
> No self-view time dashboard was found for Snapchat, X or Reddit; since January 2026 Snapchat shows a supervised teen's daily average over the previous week to a linked parent in Family Center ([Snap Newsroom](https://newsroom.snap.com/deeper-insights-with-family-center)).

**Claim 44 (line 240).** Replace
> Android battery screens show usage since the last full charge on Pixel ([Pixel Help](https://support.google.com/pixelphone/answer/6090612?hl=en-GB))

with
> Android battery screens show battery use since the last full charge on Pixel ([Pixel Help 2819525](https://support.google.com/pixelphone/answer/2819525?hl=en))

**Claim 47 (line 240).** Replace "and the app counters see only one app on one device;" with
> and each app counter sees only its own app (TikTok's 2023 help said its dashboard counts all devices, and YouTube's includes computer viewing, which Google says is reported incorrectly);

**Claim 48 (line 244).** Replace
> Only two common downloads contain real durations.

with
> Three common downloads contain real durations.

Then add after the Netflix sentence:
> Apple's privacy.apple.com copy of Apple Media Services data includes `Apple Music Play Activity.csv` with a `Play Duration Milliseconds` column for each play, according to several open-source importers ([apple-music-history schema](https://github.com/SamTheGeek/apple-music-history/blob/main/src/data/schema/playActivity.js)); Apple's own file guide was not checked.

**Claim 51 (line 244).** Replace "and both can take up to 30 days ([Netflix Help 100624](...); [Dataquest](...))" with
> and Netflix's full download can take up to 30 days ([Netflix Help 100624](...); [Dataquest](...)); Spotify's help pages give no delivery time, and a third-party guide reports about 5 days for the basic package and up to 30 for the extended history ([FreeYourMusic](https://freeyourmusic.com/blog/spotify-extended-streaming-history))

**Claim 53 (line 244).** Replace "and only about **180 days** of browsing history," with
> and, according to Yang and colleagues, only the last **180 days** of browsing history (one 2026 third-party guide claims the export reaches back to account creation),

**Claim 57 (line 244).** Replace "All of these are ZIPs of JSON or CSV that a browser can parse locally," with
> All of these are ZIPs that a browser can parse locally if the user picks JSON or CSV where offered (YouTube history and Meta also offer HTML, TikTok also TXT),

**Claim 59 (line 244).** Replace `Spotify analysers that "never leave your computer"` with `Spotify analysers whose data "never leaves your computer"`.

**Claim 60 (line 244).** Replace
> The catch is the wait: only a Takeout of YouTube history alone is realistic within one visit, so a genuine year story needs an "at home" track.

with
> The catch is the wait: a Takeout of YouTube history alone usually arrives the same day but can take days, and Netflix's per-profile viewing-activity CSV downloads at once but its help page lists no duration column ([Netflix Help 101917](https://help.netflix.com/en/node/101917)), so a genuine year story needs an "at home" track.

**Claim 66 (line 248).** Replace "but no validated watch-only detector of everyday phone use exists," with
> but no validated watch-only detector of everyday phone use was found (wrist-worn detectors exist for texting while driving),

**Claim 67 (line 248).** Replace "and a quarter of phone use happens while moving ([Culverhouse et al. 2026](...))" with
> and in one study a median quarter of phone use fell in non-sedentary periods, about half of them physically active ([Culverhouse et al. 2026](https://doi.org/10.1186/s44167-026-00109-y))

**Claim 77 (line 260).** Change the "What it measures" cell of "In-app dashboard look-up" from "one app, 7 days" to "one app, 1 to 4 weeks (TikTok counts all devices)".

**Claim 78 (line 261).** Replace the row with
> | Battery, data counters | battery % (iPhone, Pixel), screen-on time and per-app usage (Samsung), bytes | proxy only | ~30 s | minimal | no (not comparable across phones) |

**Claim 79 (line 262).** Replace the row with
> | Platform data download | one app, months to the account's lifetime | exact for Spotify, Netflix, Apple Music; estimate for TikTok; counts only for YouTube | same day (YouTube Takeout) to 30 days | very high if uploaded; parse locally | "at home" track only |

**Claim 80 (line 267).** Change the "Accuracy evidence" cell of "Camera phone-check counter" from "89.5% to 96% only with dedicated training" to "89.5% use classification, 92.4% AP@50 phone detection (FPI-Det), only with dedicated training".

**Claim 82 (line 25).** Replace the Android cell with
> Takeout and Data Portability API: no Digital Wellbeing; Pixel Data Act data: battery and temperature examples; Samsung Data Act portal: a diagnostic dataset; app-usage timing only in Customization Service records, if enabled

**Claim 83 (line 326).** Replace "because its access rights attach to whoever holds data, and on-device design makes the user the only holder;" with
> because its access rights attach to whoever holds readable data, and on-device or end-to-end encrypted design leaves the user as the only one who can read it;

**Claim 84 (line 326).** Replace "the Data Act's design duty applies only to phones sold since September 2026," with "the Data Act's design duty applies only to phones placed on the EU market after 12 September 2026,".

**Claim 85 (line 289).** Replace the "Why" cell "Only route to a real year for single apps" with
> Only route to a real year for single apps (durations from Spotify, Netflix or Apple Music; YouTube Takeout gives view counts, not time)

## Crucial omissions

1. **The FAQ's counter-arguments on encrypted and transmitted data.** Q5a: "Obligations apply if raw or pre-processed data was at any point accessible or externally transmittable." Q13a: encryption "does not automatically exempt data holders", and users "should be given a reasonable chance ... to obtain a copy ... before data are ... encrypted". Q21 is the counterweight: a product with no data holder if only the user can access the data. A fair section names both sides. Source: FAQ v1.4 PDF (above). The official Commission listing is at https://digital-strategy.ec.europa.eu/en/library/commission-publishes-frequently-asked-questions-about-data-act (seen in a search summary; cite it instead of the law-publisher copy). No later FAQ version was found.
2. **FAQ Q22 on products already on the market.** It says that by 12 September 2025 "products already on the market and new products ... must allow for data to be accessed by the user", directly or indirectly. So the absence of Art. 3(1) direct access for older phones does not end the Data Act question. Source: FAQ v1.4 PDF.
3. **Apple Music play durations via privacy.apple.com** (claim 48). This is a duration-bearing year source for iPhone visitors who use Apple Music. Source: https://github.com/SamTheGeek/apple-music-history/blob/main/src/data/schema/playActivity.js and other importers (`gh search code "Play Duration Milliseconds"`).
4. **No Austrian Data Act authority.** Austria had not designated a Data Act competent authority as of 20 May 2026 (Nationalrat motion 886/A(E): "In Österreich fehlt diese Behördenstruktur aber noch immer"). This explains why the DSB is the only realistic complaint body, and only for personal-data aspects. Status in December 2026 was not confirmed. Source: https://www.parlament.gv.at/dokument/XXVIII/A/886/imfname_1758563.pdf
5. **Pending Data Act amendments.** The Digital Omnibus data and GDPR file (2025/0360(COD)) had only a Council mandate, of 21 October 2026, with no final deal found. Chapter II stands as quoted, but this should be noted as "subject to change". This rests on a search summary only: https://www.europarl.europa.eu/legislative-train/spotlight-JD26/file-digital-package
6. **Samsung keeps phone operation data for two years.** Per the German retailer copy of Samsung's EUDA notice, "Betriebsdaten mobiler Produkte" are kept for 2 years. That makes a request for "since 12 September 2025" meaningful for the diagnostic dataset (battery time, CPU/GPU, touch speed), a possible proxy for active use. Source: https://cdn-images.otto-office.com/oode/b2b/deu/mediadatacat/sheets_step/PRA_145736494.pdf
7. **Google EUDA retention caps the request.** Google keeps EUDA data for about 55 days, so a Pixel request for "since 12 September 2025" can return at most about eight weeks. Source: Pixel Help 14116441.
8. **Snapchat Family Center time insights (January 2026).** This is relevant to the in-app look-up row and to the under-14 discussion. Source: https://newsroom.snap.com/deeper-insights-with-family-center
9. **Better citations.** The report cites a mirror for the Data Act and DMA (fine, it matches) and consensus.app for Culverhouse. The official ELI or DOI would be stronger: Data Act https://eur-lex.europa.eu/eli/reg/2023/2854/oj ; DMA https://eur-lex.europa.eu/eli/reg/2022/1925/oj ; Culverhouse https://doi.org/10.1186/s44167-026-00109-y
