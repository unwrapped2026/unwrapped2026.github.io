# Verification round 2, part 6: guided typing, screenshots, Shortcut, comparison table

Report checked: `reports/Screen time collection methods compared.md`, lines 206 to 237 ("Guided typing yields the most complete checked numbers", "Screenshots read well by machine, but only the headline is reliable", "A shared Shortcut can hand over exact numbers, if visitors trust it"), lines 250 to 271 ("How the methods compare"), and the related statements in the summary (line 3), lines 33, 135, 274, 287 and 321, and the conclusion (line 328).

Checked on 9 December 2026. Every source below was reopened in this session; the research notes were used only to find sources. Nothing in the report, the notes or `tools/` was edited. The OCR scoring was re-run on a copy in `/private/tmp/claude-501/s/328473737053/scratchpad/verify2/v6/`.

## Verdict counts

Body and summary claims (67):

| Verdict | Count |
| --- | --- |
| CONFIRMED | 45 |
| PARTLY (wording fix) | 19 |
| NOT SUPPORTED | 0 |
| CONTRADICTED | 1 |
| UNVERIFIABLE | 2 |

Comparison table (17 rows, checked for consistency with the report body): 9 consistent, 5 partly consistent, 3 inconsistent (one cell has no support anywhere in the report).

## Most serious problems

1. **Quick Share to Windows is not x64-only** (line 232). Google's help page: "ARM-based devices require Windows 11 and up." CONTRADICTED.
2. **"Most Android phones cannot AirDrop" is out of date** (line 232). Since June 2026, Quick Share works with AirDrop on Pixel 8a, 9 and 10, Galaxy S24 to S26, the Z6 and Z7 foldables, and some OnePlus, Xiaomi, OPPO, vivo and HONOR flagships. Google says more makers follow in 2026.
3. **The comparison table contradicts the body in three cells.** "Battery, data counters: battery %, bytes ... no (not time)" ignores the body's Samsung and Pixel per-app time. "Human tally: observation beats self-report" has no source anywhere in the report. "Camera counter: 89.5% to 96%" uses a 96% figure (a roadside driver detector, AP10) that the body never mentions.
4. **The headline typing-versus-screenshot comparison drops numbers that matter for a one-number exhibit.** Asensio et al. report that only 28.6% of the screenshot group gave a valid *total* screen time, and that 37.8% of screenshot starters uploaded complete but invalid images. Their times (10.0 vs 7.0 min) are for completers of a 30-value task. The authors say screenshot time was mostly spent reading instructions.
5. **The summary over-generalises** (line 3). "Typing the number Screen Time shows" was a 30-question task, and "the one to three minutes a walk-up visitor gives an exhibit" is the report's own budget, not a sourced figure.
6. **Smaller factual slips:**
   - Chen et al. 2026's 6.1 h is a mean ± SD, not a median.
   - "The two public parsers" is wrong: at least four more unlicensed public parsers exist.
   - Maineri et al. call their anchoring results "inconclusive", which the report omits.
   - The OCR figures cite `headline_table.txt`, which holds neither the field percentages nor the timings.

## Claims table

Verdicts: CONFIRMED, PARTLY (wording fix), NOT SUPPORTED, CONTRADICTED, UNVERIFIABLE. Evidence is a quote under 15 words or a paraphrase.

### Guided typing (lines 208 to 224)

| # | Line | Claim | Source | Verdict | Evidence | URL |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | 210 | Asensio, Bosch & Roberts is "the only randomized comparison of donation methods" | Consensus searches (2 queries, 35 records), ICS paper | PARTLY | No other randomized typing-vs-screenshot experiment found; absence cannot be proven, so say "found" | https://doi.org/10.1080/1369118X.2025.2570738 |
| C2 | 210 | It "assigned 872 members of a Swiss probability panel" to three arms | ICS PDF, sections 3.1 and 3.2 | PARTLY | 872 were *invited*; those who started were randomised; 539 non-Huawei analysed | https://researchonline.lse.ac.uk/id/eprint/130038/1/What_is_the_best_way_of_collecting_data_donations_An_experiment_assessing_the_feasibility_of_different_data_donation_approaches_to_measure_mobile_and.pdf |
| C3 | 210 | Enhanced recall = consult Screen Time or Wellbeing and type the values | ICS PDF p. 6 | CONFIRMED | "consulting the iOS Screen Time or Android Wellbeing tools and manually reporting" | same |
| C4 | 210 | Percentages refer to the 539 who reached the task | ICS Table 2 (n = 182/177/180) | CONFIRMED | 539 = 569 who reached the donation section minus 30 Huawei users; 16.4% uses the 171 who started the task | same |
| C5 | 210 | Completion 60.0% vs 36.3% for screenshots | ICS Table 2 | CONFIRMED | Complier, Screen Time: 36.3 / 24.9 / 60.0 | same |
| C6 | 210 | Break-off after task introduction 5.0% vs 21.4% | ICS Table 3 | CONFIRMED | Introduction broke-off 21.4 / 24.3 / 5.0 | same |
| C7 | 210 | Quote: "could not validate whether they consulted their iOS Screen Time or Android Wellbeing" | ICS p. 7 | CONFIRMED | Verbatim | same |
| C8 | 210 | 30 questions: top 5 apps, total that day and past five days, five named apps both periods, unlocks | ICS p. 6 and Table 1 | CONFIRMED | "This resulted in a total of 30 questions." | same |
| C9 | 210 | Typing 10.0 min vs 7.0 for screenshots | SocArXiv preprint q8v35 (DOI 10.31235/osf.io/q8v35, posted 18 Apr 2024), Table 6 | CONFIRMED | Screen Time completion minutes 7.0 / 6.8 / 10.0 (n = 66 / 61 / 109 completers) | https://osf.io/download/66200a65e65c6070507d9bd4/ |
| C10 | 210 | Authors call the time relation roughly linear in the number of values | Preprint section 6 | CONFIRMED | Relationship "seems to be linear for Enhanced Recall" | same |
| C11 | 210 | "About 20 to 25 seconds per looked-up value, so an exhibit can afford one to three values" | Own arithmetic on preprint Table 6 | PARTLY | 600 s / 30 = 20 s; 126 s / 5 = 25 s; both include instruction reading and cover completers only. Should be labelled inference | same |
| C12 | 210 | 16.4% of typists skipped some fields | ICS Table 3 | CONFIRMED | Partially complied 7.7 / 9.0 / 16.4 (base: 171 who started); "costs completions" is inference | ICS PDF |
| C13 | 210 | Ernala et al.: 49,934 people vs Facebook logs; recommend reading a tracking tool and reporting that value | CHI 2020 PDF | CONFIRMED | "researchers can ask participants to report that value"; names Apple Screen Time | https://sindhu-kiranmai.github.io/papers/CHI2020.pdf |
| C14 | 210 | One day of Screen Time data gives ICC about 0.7; 2 to 3 days give ≥ 0.80 for the weekly average | Culverhouse et al. 2026, JMIR mHealth uHealth abstract | CONFIRMED | ICC 0.69 Android / 0.71 iOS; 2 days point estimate, 3 days conservative. Sample is US caregivers of preschoolers; "best single field" is the report's inference | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.2196/82846&resultType=core&format=json |
| C15 | 212 | Self-reports correlated 0.23 to 0.42 with logs | Ernala PDF, Results | CONFIRMED | "ranged from 0.23 to 0.42" (Facebook time, not total screen time) | Ernala PDF |
| C16 | 212 | Open answers overestimated by 112 min a day | Ernala PDF | CONFIRMED | "over-estimated their time spent by 112 minutes per day" | Ernala PDF |
| C17 | 212 | Liu & Conrad: defaults pull answers toward themselves on fine-grained scales | SSCR abstract (4 experiments) | CONFIRMED | 101-point sliders: more respondents choose the default; no consistent effect on 21- and 7-point scales | https://consensus.app/papers/details/w:caf9bf15-3faf-4d7c-b878-f60b75aa7346/ |
| C18 | 212 | Maineri et al.: smartphone respondents more sensitive to starting position; numeric feedback increases rounding | SSCR 2019 abstract | PARTLY | Both true, but smartphone respondents rounded *less* with labels, and "outcomes on anchoring were inconclusive" | https://consensus.app/papers/details/w:7d3866b7-3a83-41f6-88b7-ccb8b0990c16/ |
| C19 | 212 | Brucks et al. 2025: dragging yields answers closer to the start than clicking | JCR abstract | CONFIRMED | Six studies; only when participants physically drag the slider | https://consensus.app/papers/details/w:7b982512-6a31-416d-83ed-22e398e58b1d/ |
| C20 | 212 | The prototype slider (pre-set 4 h, live "4 h" label) is "exactly the configuration these studies warn about" | Repo `join.html` lines 87, 88 and 162 (read-only); Liu & Conrad | PARTLY | Repo facts confirmed (min 0.5, max 12, step 0.25, value 4). It has 47 positions, between Liu's null 21-point and effect-showing 101-point cases | local repo |
| C21 | 212 | 4 h is below "recent logged medians of 6.1 to 6.7 h" | Zhang et al. 2026 (SSRN preprint); Chen et al. 2026 (Sci Rep) | PARTLY | Zhang: median 6.70 h (23,077 Chinese civil-aviation adults). Chen: "6.1 ± 2.8 h/day" is a mean (100 Singapore undergraduates) | https://consensus.app/papers/details/w:f5c1eed5-d9b7-4bc6-a3d5-eb39092c4b2f/ ; https://consensus.app/papers/details/w:e3b34d17-1a48-4bd7-a870-ab87d29317b8/ |
| C22 | 212 | Bhat et al. CHI 2026 (N = 25): 10% improvement in positive affect | CHI 2026 abstract | CONFIRMED | "10% improvement in positive affect"; two-week formative study with no control group | https://consensus.app/papers/details/w:17242181-e3cc-474a-99ff-0c97423abb98/ |
| C23 | 212 | Muench et al. 2022: accuracy feedback did not change motivation to cut use | LNCS abstract | CONFIRMED | "did not affect limitation motivation but (partially) well-being" | https://consensus.app/papers/details/w:1df0e300-bcdc-48fa-bfda-1c2f51b973d2/ |
| C24 | 212 | Kwon et al. 2026: weekly-total framing raised perceived severity | BIT abstract | CONFIRMED | Effect "driven by an increased perception of the severity" | https://consensus.app/papers/details/w:02a1b180-7996-44ee-b8eb-c8713e4ed241/ |
| C25 | 212 | Culverhouse et al. warn against extending a 7-day average to habitual behaviour | Abstract conclusion | CONFIRMED | "avoiding the extension of these estimates to longer-term habitual smartphone behavior" | Europe PMC link above |
| C26 | 220 | An iPhone total can combine iPhone, iPad and Mac | Apple iPhone-Benutzerhandbuch iOS 27 (DE) | CONFIRMED | Combined Screen Time activity across devices can be shown | https://support.apple.com/de-de/guide/iphone/iphbfa595995/ios/27 |

### Screenshots and OCR (lines 226 to 232)

| # | Line | Claim | Source | Verdict | Evidence | URL |
| --- | --- | --- | --- | --- | --- | --- |
| C27 | 228 | 20 synthetic screenshots (EN/DE, light/dark, iOS/Android-like; clean, compressed, webcam) | `gen.py`, `res/*.json` | CONFIRMED | 10 clean + 4 half-size JPEG + 6 webcam = 20. Line 306 contradicts this ("20 ... and their degraded copies") | local |
| C28 | 228 | Vision read 88% of fields on clean images; Tesseract 57% to 78% | Re-scored saved OCR output (strict parser) | CONFIRMED | Vision accurate with correction 51/58 = 87.9%; Tesseract 56.9 / 69.0 / 72.4 / 77.6% | local |
| C29 | 228 | Both read the headline in 5 of 6 clean and 4 of 4 compressed images | Re-score | CONFIRMED | True for Vision accurate and Tesseract raw psm 3 and 11; preprocessed Tesseract 3/4 JPEG; Vision fast 4/6 and 1/4 | local |
| C30 | 228 | Tesseract's one failure was silent ("4h 15min" read as "Ah 15min", parsed as 15 min) | `tesseract.json`, `headline_table.txt` | CONFIRMED | Line after "Durchschnitt/Tag" is "Ah 15min". All six Tesseract headline failures across configs are this same silent 15-min error | local |
| C31 | 228 | Vision's failure was a garbled label ("Durchschnitt/lag") | `vision_acc_corr.json` | CONFIRMED | Label "Durchschnitt/lag", then "4h 15min" | local |
| C32 | 228 | Webcam: Vision 3/3 good, 0/3 bad; Tesseract none | Re-score | CONFIRMED | Exactly as stated | local |
| C33 | 228 | Median about 170 ms (Vision) vs about 320 ms (Tesseract) per image | Re-score (timings in saved JSON) | CONFIRMED | Clean set: Vision 171 ms; Tesseract psm 3 320 ms (CLI including process start; other configs 278 to 543 ms) | local |
| C34 | 228 | These figures come from `res/headline_table.txt` (the citation) | `res/` contents | PARTLY | `headline_table.txt` holds only headline values; field shares and timings exist only as `score.py` output. Saved `errors.json` is the *tolerant* run | local |
| C35 | 228 | Apple's formatter renders German 4 h 15 min as "4h 15min" or "4 Std., 15 Min." | Re-ran `fmt.swift` (macOS 27.2) | CONFIRMED | de_DE/de_AT: "4h 15min", "4 Std., 15 Min.", plus "4Std. 15Min." and "4 Std. 15 Min." | local |
| C37 | 230 | Tesseract.js 7.0.0, December 2025, Apache-2.0, 15% to 35% faster than v6 | npm registry; GitHub release v7.0.0 | CONFIRMED | Published 15 Dec 2025; still latest; "reduces runtimes by ~15-35%", most on latest Intel CPUs | https://github.com/naptha/tesseract.js/releases/tag/v7.0.0 |
| C38 | 230 | eng 2.95 MB, deu 1.33 MB, engine 1.12 MB compressed, about 5.5 MB | jsDelivr HEAD requests (9 Dec 2026) | CONFIRMED | 2,952,873 + 1,333,102 + 1,121,440 (Brotli) bytes + about 36 KB JS = 5.44 MB. With gzip (1.46 MB engine) about 5.8 MB; English only about 4.1 to 4.4 MB. The citation links only the eng file | https://cdn.jsdelivr.net/npm/@tesseract.js-data/eng@1.0.0/4.0.0_best_int/eng.traineddata.gz |
| C39 | 230 | Chrome TextDetector still behind a flag | chromestatus API | CONFIRMED | "In developer trial (Behind a flag)", updated 30 Sep 2026 | https://chromestatus.com/feature/5644087665360896 |
| C40 | 230 | PaddleOCR needs about 21 MB of models | Hugging Face API | CONFIRMED | PP-OCRv5 mobile det 4.83 MB + rec 16.53 MB; onnxruntime-web not included | https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_onnx |
| C41 | 230 | Small VLMs need 180 to 360 MB per visitor | Hugging Face API | CONFIRMED | SmolVLM-256M q4 ≈ 179 MB (q4f16 ≈ 160); Florence-2-base ≈ 184 to 357 MB depending on dtypes | https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct/tree/main/onnx |
| C42 | 230 | "No phone benchmark for any of them exists" | none | UNVERIFIABLE | Absence claim; no benchmark search run in this pass, and the notes report only "not found" | n/a |
| C43 | 230 | About 4,000 image tokens at 0.10 USD per million on Claude Haiku 5.5, well under a cent | Claude pricing and vision docs | CONFIRMED | Haiku 5.5 $0.10/MTok input (prompts ≤ 100k). High-res tier: 1206x2622 → 43 × 92 = 3,956 tokens ≈ $0.0004 | https://platform.claude.com/docs/en/about-claude/pricing |
| C44 | 230 | Anthropic's API offers only global or US inference | Claude data residency docs | CONFIRMED | "Only "us" and "global" are available"; workspace geo "us" only. Partner clouds have own regional endpoints (omission) | https://platform.claude.com/docs/en/manage-claude/data-residency |
| C45 | 230 | Gemini free tier uses content to improve products | Google AI Studio pricing | CONFIRMED | Free: "Content used to improve our products"; Paid: not used | https://aistudio.google.com/docs/pricing |
| C46 | 230 | No published study validates any LLM on Screen Time screenshots | Consensus search | PARTLY | None found; Zhang et al. 2026 (preprint) report 99.0% for an unspecified "AI-based image recognition algorithm" | https://consensus.app/papers/details/w:f5c1eed5-d9b7-4bc6-a3d5-eb39092c4b2f/ |
| C47 | 230 | The image carries the visitor's "whole app list" | Report's own synthetic layout; Apple guide | PARTLY | One screenshot shows the most-used apps, not the whole list; scrolling needed for more | n/a |
| C48 | 230 | Liu et al. 2024: Tesseract pipeline 96% on 6,819 screenshots, recommend pre-upload checks | LNCS abstract; OpenAlex (DOI 10.1007/978-3-031-72241-7_8) | CONFIRMED | "96% average accuracy rate"; "implementing pre-upload image checks" | https://consensus.app/papers/details/w:3c560e6f-5caf-4d99-baf6-477da6363c4a/ |
| C49 | 230 | "The two public parsers carry no licence" | GitHub API | PARTLY | Arcascope and Gabryxx7 have no licence. At least four more public parsers exist, also unlicensed | https://github.com/Arcascope/screen-scrape |
| C50 | 232 | AirDrop to a Mac needs an AirDrop code for every sender not in contacts (26.2+) | Apple Mac Help; 9to5Mac (second source) | CONFIRMED | "they're not in your contacts, they must use an AirDrop code"; then 30 days without a code | https://support.apple.com/en-us/guide/mac-help/mh35868/mac |
| C51 | 232 | "Most Android phones cannot AirDrop" | MacRumors 2 Jun 2026; 9to5Google 12 May 2026 | PARTLY | Since June 2026, many Samsung, Pixel, OnePlus, Xiaomi, OPPO, vivo and HONOR flagships can; Apple side must accept from Everyone | https://macrumors.com/2026/06/02/google-airdrop-support-more-android-phones |
| C52 | 232 | Quick Share to Windows "needs Google's x64 app" | Google Help 13801258 | CONTRADICTED | "ARM-based devices require Windows 11 and up" (64-bit Windows 10+ otherwise) | https://support.google.com/android/answer/13801258?hl=en |
| C53 | 232 | Quick Share needs the same network and approval per file | Google Help 13801258 | CONFIRMED | "Connect to the same network"; approval for files from others (own-account transfers auto-accept) | same |
| C54 | 232 | "In every booth variant the team receives the whole screenshot" | Report's own webcam variant | PARTLY | True for AirDrop and Quick Share; a webcam captures frames that can stay in memory | n/a |
| C55 | 232 | "A webcam works only with a fixed phone stand, controlled light and Vision-class OCR" | Synthetic test only | PARTLY | Supported only by 6 synthetic frames; should be framed as a test result | local |

### Shortcut handover (lines 234 to 236)

| # | Line | Claim | Source | Verdict | Evidence | URL |
| --- | --- | --- | --- | --- | --- | --- |
| C56 | 236 | Shortcut runs "Get App & Website Activity" for a period, a device and Apps only | macOS 27.2 system metadata (`extract.actionsdata`, read-only) | CONFIRMED | Intent `CalculateAppUsageIntent`; parameters during, Device, Type, Start/End Date; iOS 26.0+; enum values not re-read | local system file |
| C57 | 236 | Numbers in a URL query string leak through logs and history even over HTTPS | OWASP | CONFIRMED | "Simply using HTTPS does not resolve this vulnerability." | https://community.owasp.org/vulnerabilities/Information_exposure_through_query_strings_in_url |
| C58 | 236 | 60 to 120 seconds including installation | none (labelled estimate) | UNVERIFIABLE | No measurement exists; the report already labels it "estimated" and untested | n/a |
| C59 | 236 | BarcodeDetector missing on Windows, Firefox and Safari, so the booth decodes with a JS library | MDN browser-compat-data (GitHub, Dec 2026) | PARTLY | Data correct: Chrome desktop "ChromeOS and macOS only", no Firefox, Safari only behind a flag. But "On the phone side" mislabels a booth-side step | https://github.com/mdn/browser-compat-data/blob/main/api/BarcodeDetector.json |
| C60 | 236 | Web Share Target works only for installed web apps in Chromium on Android, never on iOS | MDN browser-compat-data | PARTLY | Also supported in desktop Chrome 89+, Edge and Opera; not Safari/iOS, Firefox or WebView | https://github.com/mdn/browser-compat-data/blob/main/manifests/webapp/share_target.json |
| C61 | 236 | Tasker App Info and Automate App usage read per-app seconds but need Usage Access | Tasker and Automate docs; Android UsageStatsManager | PARTLY | Seconds confirmed; neither doc names Usage Access. Android's API requires PACKAGE_USAGE_STATS granted in Settings | https://developer.android.com/reference/android/app/usage/UsageStatsManager |

### Related statements elsewhere in the report

| # | Line | Claim | Source | Verdict | Evidence | URL |
| --- | --- | --- | --- | --- | --- | --- |
| C62 | 3 | "Typing the number Screen Time shows was completed 60% ... against 36% ... in the only randomized comparison" | ICS Table 2 | PARTLY | Numbers right; the task was 30 typed values, and "only" should be "only one found" | ICS PDF |
| C63 | 3 | Typing "fits the one to three minutes a walk-up visitor gives an exhibit" | Serrell 2010; Ma et al. 2019 | PARTLY | Neither source gives 1 to 3 minutes per exhibit; it is the report's own budget | https://informalscience.org/paying-more-attention-paying-attention/ |
| C64 | 274 | Average visit about 20 min; about a quarter of visitors stop at more than half the elements; complex visualization takes about 45 to 55 s | Serrell 2010; Ma et al. 2019 (TVCG abstract) | CONFIRMED | "average %DV is 26"; Ma: 43 s to decode, 54 s to first correct reading (better as "43 to 54 seconds") | https://consensus.app/papers/details/w:efa7467c-951a-434f-b4f2-b949e90ec36c/ |
| C65 | 287 | "Asensio shows many prefer typing" | Preprint Table 6 | PARTLY | Between-subject design, so no one chose a method. 76.6% of typists would keep their method vs 52.2 to 66.4% for the others | preprint |
| C66 | 321 | Corrections table: 30 questions; 10.0 vs 7.0 min | ICS; preprint | CONFIRMED | As C8 and C9 | ICS PDF; preprint |
| C67 | 135 | "even typing values off the screen reached only 60% completion online" | ICS Table 2 | CONFIRMED | 60.0% | ICS PDF |
| C68 | 33 | iOS 27 German labels "Durchschnitt/Tag", "Woche", "Tag", "Aktivierungen", "Mitteilungen" | Apple iPhone-Benutzerhandbuch iOS 27 | CONFIRMED | All five labels in the report steps. Image alt text calls the chart "Tagesdurchschnitt" | https://support.apple.com/de-de/guide/iphone/iphbfa595995/ios/27 |

(C36, "Tesseract.js is the only practical engine", is a judgement that follows from C39 to C41 and is not counted. Line 328's "no developer account and no screenshots leaving the phone" matches the body and is not counted separately.)

### Claims listed in the brief that do not appear in the report text

- Video recording time 6.8 min: verified in the preprint (Table 6), but not used in the report.
- 28.6% valid total-only screenshots and 37.8% invalid among screenshot starters: verified in the ICS paper (p. 9, Table 3). The report omits both; see Crucial omissions.
- Zimmermann 2021, Sanko et al., Schwärzel et al. 2026 (heaping), and the CHI 2026 study under the name "WellScreen": only Bhat et al. (the WellScreen paper) is in the report. The others appear only in the notes and were not checked here.
- Serrell's "many exhibits under 5%": verified ("26 of the 83 exhibits attracted less than 5% of the audience"), but not in the report.
- Zhang et al. 2026's 99.0% OCR: verified in the abstract, but not in the report.
- Tesseract.js "4.2 MB eng only": not in the report. Measured at about 4.1 to 4.4 MB.
- PaddleOCR cross-origin isolation: not in the report and not re-checked here.
- Gabryxx7/screenshot-ocr unlicensed: confirmed (GitHub API) but not named in the report.
- Pixel 10 AirDrop: superseded by the June 2026 expansion (C51).
- Gemini 2.5 Flash-Lite at $0.10 / $0.40 per million tokens: confirmed on the AI Studio pricing page, but not in the report.
- GPT-5 nano price: not in the report and not re-checked here; a usage limit stopped WebFetch.

## OCR-results check

Method: `tools/ocr_synthetic_test/` was copied to `/private/tmp/claude-501/s/328473737053/scratchpad/verify2/v6/ocr_synthetic_test/`. The `img/` ground-truth JSONs are not stored, and `gen.py` needs PIL, which the default `python3` lacks. They were rebuilt from `gen.py`'s constants (daily average 255 min, total 1,785 min, the six iOS and six Android app minutes, pickups 87, notifications 112, unlocks 64, notifications 143) with a separate script in `scratchpad/verify2/v6/scripts/mkgt.py`. `score.py` was then run unchanged on the saved `res/tesseract.json` and `res/vision_*.json`. No OCR was re-run.

Result: the tolerant-parser run reproduces the saved `res/errors.json` byte for byte. The strict run gives the numbers below, which match the report's line 228 and the notes' table.

| Engine / config (strict parser) | Clean PNG fields | Headline clean | Headline JPEG | Headline webcam good / bad | Median ms (clean) |
| --- | --- | --- | --- | --- | --- |
| Tesseract psm 3 raw | 40/58 = 69.0% | 5/6 | 4/4 | 0/3, 0/3 | 320 |
| Tesseract psm 11 raw | 42/58 = 72.4% | 5/6 | 4/4 | 0/3, 0/3 | 346 |
| Tesseract greyscale/invert | 33/58 = 56.9% | 5/6 | 3/4 | 0/3, 0/3 | 278 |
| Tesseract colour-mask + binarise | 45/58 = 77.6% | 5/6 | 3/4 | 0/3, 0/3 | 543 |
| Vision accurate + correction | 51/58 = 87.9% | 5/6 | 4/4 | 3/3, 0/3 | 171 |
| Vision accurate, no correction | 50/58 = 86.2% | 5/6 | 4/4 | 3/3, 0/3 | 169 |
| Vision fast | 48/58 = 82.8% | 4/6 | 1/4 | 0/3, 0/3 | 50 |

Faithfulness findings:

- "88% of all fields", "57% to 78%", "5 of 6 ... 4 of 4", "3 of 3 good and 0 of 3 bad", "Tesseract in none", "about 170 ms" and "about 320 ms" are all **reported faithfully**.
- "Tesseract's one failure was silent" holds for psm 3. All six Tesseract headline failures in the test (four configs; clean and, for the preprocessed configs, the JPEG copy) are the same silent misreading of `ios_de_dark_abbr` ("Ah 15min" → 15 min). All Vision headline failures return no value rather than a wrong one. This strengthens the report's point that Tesseract errors are the dangerous kind.
- "Depending on preprocessing" is slightly loose: two of the four Tesseract configs differ by page-segmentation mode, not preprocessing.
- **Citation problem (C34):** `headline_table.txt` contains only per-image headline values. The field percentages and timings are not stored in any file in `res/`. The saved `errors.json` comes from the tolerant parser, while the headline counts in the report are strict.
- **Line 306 inconsistency:** "renders the 20 synthetic screenshots and their degraded copies" conflicts with line 228. The 20 already include 10 degraded copies (10 clean pages, of which 6 carry a headline and 4 are pickups/notifications pages).
- German label caveat: Apple's iOS 27 German guide uses "Durchschnitt/Tag" in the steps, but the screenshot's alt text calls the chart "Tagesdurchschnitt". `score.py` already accepts both.

## Table-consistency check (lines 252 to 270)

| Row | Verdict | Problem | Exact replacement for the row |
| --- | --- | --- | --- |
| Unaided guess | consistent | "r 0.2 to 0.4" is Ernala's Facebook-time range. Zhang et al. 2026 give r = 0.20 for phone screen time, so the range holds | none |
| Guided look-up, typed | consistent | "30 to 60 s" is an inference, matching the stand table | none |
| Screenshot read in the visitor's browser | partly | The test used native Tesseract, not Tesseract.js. "30 to 90 s" appears nowhere in the body. "96% in research pipelines" is one pipeline | `\| Screenshot read in the visitor's browser \| the phone's figure \| headline 5 of 6 on synthetic images (native Tesseract); 96% in one research pipeline \| 30 to 90 s (estimate) plus ~5.5 MB first load \| image never leaves the phone \| optional upgrade \|` |
| Screenshot sent to a booth computer | partly | "1 to 2 min" not in the body. AirDrop codes apply per non-contact sender; Android goes via Quick Share | `\| Screenshot sent to a booth computer \| the phone's figure \| best OCR (Vision) \| 1 to 2 min (estimate); AirDrop code per non-contact sender, Quick Share for Android \| team holds full screenshots \| only with staff \|` |
| Cloud LLM reading | partly | "10 to 20 s" not in the body; "full app list" overstated (C47) | `\| Cloud LLM reading \| the phone's figure \| unvalidated \| 10 to 20 s (estimate) \| screenshot with top apps to a provider; DPA, transfer basis \| no \|` |
| Shared iOS Shortcut | consistent | | none |
| In-app dashboard look-up | consistent | TikTok allows up to four weeks (single report); "7 days" is the common case | none |
| Battery, data counters | **inconsistent** | Body lines 25 and 240: Samsung battery shows per-app usage and screen-on time, and Pixel shows usage since the last full charge | `\| Battery, data counters \| battery % (iOS), bytes; per-app time since last charge (Pixel, Samsung) \| proxy only \| ~30 s \| minimal \| no (no weekly screen-time figure) \|` |
| Platform data download | partly | Body line 244: YouTube Takeout "usually ready the same day" | `\| Platform data download \| one app, months to a year \| exact for Spotify, Netflix; estimate for TikTok \| same day (YouTube Takeout) to 30 days wait \| very high if uploaded; parse locally \| "at home" track only \|` |
| Sysdiagnose, ADB, Shizuku dump | partly | Body line 3 and route table: Shizuku needs no computer; sysdiagnose takes about ten minutes | `\| Sysdiagnose, ADB, Shizuku dump \| raw logs \| richest \| about 10 min; a computer for ADB or to read a sysdiagnose, none for Shizuku \| very high \| no, own data only \|` |
| Native companion app | consistent | Body (line 135) also allows a personal app on the visitor's own phone with data staying on it; "team phone only" is narrower but not wrong | none |
| Pokey Case sensor demo | consistent | | none |
| Human tally of phone checks | **inconsistent** | "observation beats self-report" has no source in the report. Body line 292 calls the human tally the *reference* to validate a camera against, not a validated measure | `\| Human tally of phone checks \| observed checks in the room \| unvalidated; counts only visible checks \| none \| none if only totals are noted \| yes \|` |
| Camera phone-check counter | **inconsistent** | Body line 248 gives 92.4% AP@50 and 89.5% use classification (FPI-Det). The 96% (roadside driver detector, AP10) appears only in the notes | `\| Camera phone-check counter \| phone-in-hand events \| 89.5% to 92.4% (FPI-Det) only with dedicated training \| none \| Art. 6(1)(f), signage, no storage \| possible, heavy \|` |
| Router or DNS logs | consistent | | none |
| Screenomics | consistent | | none |
| Diaries, ESM | consistent | | none |

## Exact replacements for non-CONFIRMED claims

Each item quotes the current text, then the replacement.

**C1 + C2 (line 210)**
- Old: "The only randomized comparison of donation methods, Asensio, Bosch and Roberts, assigned 872 members of a Swiss probability panel to screenshots, screen recordings or "Enhanced recall", in which people opened Screen Time or Digital Wellbeing and typed what they saw; percentages refer to the 539 who reached the task."
- New: "The only randomized comparison of donation methods found, by Asensio, Bosch and Roberts, invited 872 members of a Swiss probability-based panel and randomly assigned those who started the survey to screenshots, screen recordings or "Enhanced recall", in which people opened Screen Time or Digital Wellbeing and typed what they saw; percentages refer to the 539 participants (excluding 30 Huawei users) who reached the donation section, and figures within the task to those who started it."

**C11 (line 210)**
- Old: "That works out to about 20 to 25 seconds per looked-up value, so an exhibit can afford one to three values,"
- New: "By this report's own arithmetic (10.0 minutes for 30 values and 2.1 minutes for the five-value unlocks task, both including time to read instructions and measured only for those who finished), that is about 20 to 25 seconds per looked-up value, which suggests an exhibit can afford one to three values,"

**C18 (line 212)**
- Old: "smartphone respondents are more sensitive to the starting position and numeric feedback increases rounding"
- New: "the starting position affected answers and smartphone respondents were more sensitive to it, while numeric feedback increased rounded answers overall but less on smartphones; the authors call the anchoring results inconclusive"

**C20 (line 212)**
- Old: "The prototype's slider, pre-set to 4 h with a live "4 h" label, is exactly the configuration these studies warn about,"
- New: "The prototype's slider, pre-set to 4 h with a live "4 h" label, combines the features these studies link to default and starting-point effects (a pre-set handle, numeric feedback, dragging on a phone), although none tested a 47-step time slider,"

**C21 (line 212)**
- Old: "4 h sits below recent logged medians of 6.1 to 6.7 h a day"
- New: "4 h sits below the logged use of two recent Asian samples, a median of 6.7 h a day among 23,077 Chinese civil-aviation workers (preprint) and a mean of 6.1 h among 100 Singaporean undergraduates"

**C34 (line 228)**
- Old: "([OCR test results, `tools/ocr_synthetic_test/res/headline_table.txt`](../tools/ocr_synthetic_test/res/headline_table.txt))"
- New: "(headline values in [`res/headline_table.txt`](../tools/ocr_synthetic_test/res/headline_table.txt); field shares and timings from `score.py` with the strict parser over the saved `res/*.json`)"
- Also recommended: save the strict `score.py` summary as `res/score_strict.txt` and say in line 306 that `errors.json` lists the tolerant parser's errors.

**C42 (line 230)**
- Old: "No phone benchmark for any of them exists."
- New: "No published phone benchmark for any of them was found."

**C46 (line 230)**
- Old: "no published study validates any LLM on Screen Time screenshots,"
- New: "no published study validating a general-purpose LLM on Screen Time screenshots was found (a 2026 preprint reports 99.0% for an unspecified AI image-recognition algorithm),"

**C47 (line 230)**
- Old: "and the image carries the visitor's whole app list,"
- New: "and the image carries the visitor's most-used apps and their minutes,"

**C49 (line 230)**
- Old: "the two public parsers carry no licence ([Arcascope/screen-scrape](https://github.com/Arcascope/screen-scrape))."
- New: "none of the public parsers found carries a licence ([Arcascope/screen-scrape](https://github.com/Arcascope/screen-scrape); [Gabryxx7/screenshot-ocr](https://github.com/Gabryxx7/screenshot-ocr); [GeoffKlassen/PyTesseract_Screenshot-to-Text](https://github.com/GeoffKlassen/PyTesseract_Screenshot-to-Text); [andreifoldes/screentime-screenshot-annotator](https://github.com/andreifoldes/screentime-screenshot-annotator))."

**C51 + C52 (line 232)**
- Old: "most Android phones cannot AirDrop, Quick Share to Windows needs Google's x64 app, the same network and approval per file ([Google Help](https://support.google.com/android/answer/13801258?hl=en)),"
- New: "Android phones can AirDrop only where Google's Quick Share interoperability has arrived (since June 2026 Pixel 8a, 9 and 10, Galaxy S24 to S26 and recent Z foldables, and some OnePlus, Xiaomi, OPPO, vivo and HONOR flagships) and only to an Apple device set to receive from everyone ([MacRumors](https://macrumors.com/2026/06/02/google-airdrop-support-more-android-phones)); Quick Share to Windows needs Google's app on 64-bit Windows 10 or later (Windows 11 on ARM), both devices on the same network, and approval of each file from another account ([Google Help](https://support.google.com/android/answer/13801258?hl=en)),"

**C54 (line 232)**
- Old: "and in every booth variant the team receives the whole screenshot and becomes responsible for deleting it."
- New: "and in every file-transfer variant the team receives the whole screenshot and becomes responsible for deleting it."

**C55 (line 232)**
- Old: "A webcam works only with a fixed phone stand, controlled light and Vision-class OCR."
- New: "In the synthetic test, webcam frames were read only when the phone filled the frame with mild glare, and only by Apple Vision, so a webcam route would need a fixed phone stand, controlled light and Vision-class OCR."

**C58 (line 236)**: no change; the text already marks the figure as an estimate and says nothing was run on an iPhone.

**C59 (line 236)**
- Old: "On the phone side the booth must decode QR codes with a JavaScript library,"
- New: "For a QR handover, the booth must decode the code with a JavaScript library,"

**C60 (line 236)**
- Old: "and Web Share Target works only for installed web apps in Chromium on Android, never on iOS"
- New: "and Web Share Target works only for installed web apps in Chromium browsers (on phones, only on Android), never in Safari or on iOS"

**C61 (line 236)**
- Old: "read per-app seconds but need Usage Access and an installed automation app ([Tasker](https://tasker.joaoapps.com/userguide/en/help/ah_app_info.html); [Automate](https://llamalab.com/automate/doc/block/app_usage.html)),"
- New: "read per-app seconds ([Tasker](https://tasker.joaoapps.com/userguide/en/help/ah_app_info.html); [Automate](https://llamalab.com/automate/doc/block/app_usage.html)) but need an installed automation app and, like any app using Android's usage API, the Usage access permission granted in Settings ([UsageStatsManager](https://developer.android.com/reference/android/app/usage/UsageStatsManager)),"

**C52 is also covered by the C51 replacement above.**

**C62 + C63 (line 3)**
- Old: "Among the other methods, typing the number Screen Time shows was completed 60% of the time against 36% for screenshot uploads in the only randomized comparison, and it fits the one to three minutes a walk-up visitor gives an exhibit."
- New: "Among the other methods, typing values read off Screen Time or Digital Wellbeing was completed by 60% of participants against 36% for screenshot uploads in the only randomized comparison found (a 30-value online task), and a single typed value plausibly fits the one to three minutes this report budgets for a walk-up visitor."

**C65 (line 287)**
- Old: "Synthetic test reads the headline; Asensio shows many prefer typing, so keep it optional"
- New: "Synthetic test reads the headline; in Asensio's experiment typing was completed far more often than screenshot upload, so keep it optional"

**C64 (line 274), optional precision fix**
- Old: "takes about 45 to 55 seconds"
- New: "takes about 43 to 54 seconds"

## Crucial omissions

1. **Screenshot validity for the total alone.** For a one-number exhibit, the relevant screenshot figure is the 28.6% who supplied a valid *overall* screen time. 37.8% of those who started the screenshot task uploaded complete but invalid images (wrong screen, wrong day, cropped). In-browser OCR with pre-upload checks targets exactly this failure. Source: Asensio et al., ICS, p. 9 and Table 3 (https://doi.org/10.1080/1369118X.2025.2570738).
2. **The time comparison is scoped to completers of a 30-value task.** The authors say screenshot time came mostly "from reading and assimilating the instructions". They expect longer tasks to be faster with screenshots; by the same logic, a one-value task may be faster typed. Video took 6.8 min. Source: preprint Table 6 and section 6 (https://doi.org/10.31235/osf.io/q8v35).
3. **Perceived difficulty.** 44.9% of the screenshot group found the task difficult, against 25.7% of typists. Instructions were clear for 93.4% of typists. This is direct support for the typed default. Source: preprint Table 6.
4. **Liu & Conrad's trade-off for "no pre-set value".** On 101-point sliders without a default handle, missing data rose; on 21- and 7-point scales it stayed low. The report's priority-2 recommendation (slider with no pre-set value) should mention this risk. Source: https://consensus.app/papers/details/w:caf9bf15-3faf-4d7c-b878-f60b75aa7346/
5. **Direct phone screen-time validity data.** Zhang et al. 2026 (SSRN preprint, 23,077 adults) found self-reported and screenshot-extracted screen time correlated only r = 0.20 and were underreported (median 5.0 vs 6.7 h). This is closer to the exhibit's construct than Ernala's Facebook data. Source: https://consensus.app/papers/details/w:f5c1eed5-d9b7-4bc6-a3d5-eb39092c4b2f/
6. **AirDrop interoperability for Android (June 2026)** and **Windows on ARM for Quick Share.** See C51 and C52.
7. **EU processing for Claude is possible only through partner clouds.** Anthropic's pricing page says Bedrock and Google Cloud offer regional endpoints at a 10% premium, unlike the first-party API (https://platform.claude.com/docs/en/about-claude/pricing). Whether an EU region serves Haiku 5.5 was not checked. The report's "no" for cloud reading stands on data minimisation anyway.
8. **Tesseract.js download depends on compression and language choice.** About 4.1 to 4.4 MB with English only; about 5.4 MB with Brotli and about 5.8 MB with gzip for eng+deu. GitHub Pages compression was not tested. Source: jsDelivr HEAD responses, 9 Dec 2026.
