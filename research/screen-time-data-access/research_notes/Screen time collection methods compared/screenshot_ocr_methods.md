# Screenshot capture of screen time and automatic reading of the numbers, for the walk-up exhibit "Your 2026, unwrapped" (iOS 26/27, Android 15 to 17, as of 9 December 2026)

Labels: **[verified]** = I opened the source (page, PDF, API or registry data) and read the passage; **[verified, own test]** = measured by me on this Mac (macOS 27.2.1, Tesseract 5.5.4, Apple Vision), scripts and raw results in `/private/tmp/claude-501/s/328473737053/scratchpad/ocr/` (scratch folder, may be cleared on reboot; all numbers are copied below); **[single report]** = one person, one vendor, or a search-engine summary of a page I did not open (marked "snippet"); **[abstract]** = paper abstract only; **[inference]** = my own conclusion. Earlier notes this builds on: `research_notes/Screen time data access iOS Android/data_donation_methods_and_context.md` and `verification/4_data_donation_research_gdpr.md`. Repo read read-only: `~/Developer/university_related/unwrapped2026.github.io` (`join.html`, `config.js`).

## 1. Which numbers and labels appear on the Screen Time / Digital Wellbeing screens (EN and DE), and how many screenshots give a full picture?

### Takeaway
On iOS 27, Apple's own guide now sends users to **Settings > Screen Time > Daily Average** (German: „Bildschirmzeit" > „Durchschnitt/Tag"), then Week or Day; Pickups („Aktivierungen") and Notifications („Mitteilungen") sit further down the same report, so a full iPhone picture needs 2 to 3 screenshots. One screenshot of the Week view's top area is enough for the exhibit's single number. Android differs by maker: Google's Digital Wellbeing documents only a "today" chart with three metrics, while Samsung adds a Weekly report with a daily average. The exact German duration strings on screen (e.g. "4 Std., 15 Min." vs "4h 15min") are not documented anywhere I could find, so a parser must accept several spellings.

### Cited Findings
**iOS (Apple iPhone User Guide, both languages)**
- iOS 27 guide (EN): "Go to the Settings app on your iPhone. Tap Screen Time, then tap Daily Average. Tap Week to show a summary of weekly use, or tap Day to show a summary of daily use. You can also scroll down to view a report of your Pickups and Notifications ... You can swipe left and right on your summaries to view your history." It also mentions a "Screen Time Weekly Report notification" [verified] — [Apple, iOS 27 EN](https://support.apple.com/en-us/guide/iphone/iphbfa595995/ios/27)
- iOS 27 guide (DE): „Tippe auf „Bildschirmzeit" und tippe dann auf „Durchschnitt/Tag". Tippe auf „Woche" ... „Tag" ... nach unten scrollen, um einen Bericht zu „Aktivierungen" und „Mitteilungen" anzuzeigen". The German intro speaks of „deine meistgenutzten Apps", and the weekly notification is a „Wochenbericht" [verified] — [Apple, iOS 27 DE](https://support.apple.com/de-de/guide/iphone/iphbfa595995/ios/27)
- The iOS 18 guide instead says "Tap See All App & Website Activity, then tap Devices ... Tap Week ... or tap Day" (DE: „Alle App- & Website-Aktivitäten anzeigen"). The iOS 26 guide still uses that wording in its child section [verified] — [Apple iOS 18 EN](https://support.apple.com/en-us/guide/iphone/iphbfa595995/ios/18); [Apple iOS 26 EN](https://support.apple.com/en-us/guide/iphone/iphbfa595995/ios/26); [Apple iOS 18 DE](https://support.apple.com/de-de/guide/iphone/iphbfa595995/ios/18)
- `join.html` currently tells iPhone users: Settings > Screen Time > **See All App & Website Activity** > Week, "daily average at the top" [verified, repo]. Per Apple's iOS 27 guide that path name is outdated for iOS 27, though it matches iOS 18/26 wording [inference from the two guide versions].
- iOS 27's Screen Time redesign is described by Apple and the press as parent-focused ("at-a-glance view of their kids' average device usage and most used apps"); it requires all Family Sharing devices on version 27 [single report, snippet] — [Apple Newsroom June 2026](https://apple.com/newsroom/2026/06/apple-previews-new-child-safety-features); [9to5Mac](https://9to5mac.com/2026/06/10/apple-is-giving-screen-time-and-parental-controls-a-long-overdue-upgrade-in-ios-27/)
- An Austrian university study guide (Donau-Universität Krems) tells participants to take a week screenshot via „Alle App- und Websiteaktivitäten anzeigen" [single report, snippet] — [Donau-Uni Krems PDF](https://www.donau-uni.ac.at/dam/jcr:5057e95e-4d4e-42e0-9517-d8f0db517b56/Upload%20von%20Screenshots%20bei%20iPhones.pdf)
- Duration formatting by Apple's Foundation (shared with iOS) on macOS 27.2.1, for 4 h 15 min: en_US abbreviated "4h 15m", brief "4hr 15min", short "4 hr, 15 min"; de_DE and de_AT abbreviated "**4h 15min**", brief "4Std. 15Min.", short "**4 Std., 15 Min.**", `Duration` condensedAbbreviated "4 Std. 15 Min.", full "4 Stunden und 15 Minuten" [verified, own test: `fmt.swift`]. Which of these Screen Time uses in German is not documented (see Gaps).

**Android (Google / Pixel)**
- Google help (EN): "Open your device's Settings app. Tap Digital Wellbeing. The chart shows your device use today. For more info, tap the chart." Metrics: "Screen time", "Times opened" (unlocks and app opens), "Notifications received". Only "today" is described [verified] — [Google Android Help EN](https://support.google.com/android/answer/9346420?hl=en)
- Google help (DE): „Tippe auf Digital Wellbeing", chart shows „wie lange du dein Gerät heute verwendet hast"; metrics „Bildschirmzeit", „Wie oft geöffnet?", „Erhaltene Benachrichtigungen" [verified] — [Google Android Hilfe DE](https://support.google.com/android/answer/9346420?hl=de)
- A "Dashboard" view with day-to-day comparison is described by third-party guides, not by the Google page above [single report, snippet] — [Android Authority](https://androidauthority.com/how-to-check-screen-time-on-android-1193997)

**Samsung (One UI)**
- Samsung US: Settings > Digital Wellbeing and parental controls > **Weekly report** icon (four vertical lines, top right) shows "your daily average screen time, as well as the apps you've used most frequently during the week" plus notifications received and unlock count; individual days via the goal tracker [verified in earlier notes] — [Samsung US ANS00085547](https://www.samsung.com/us/support/answer/ANS00085547)
- German labels: menu „Digitales Wohlbefinden und Kindersicherung"; Wochenbericht shows Bildschirmzeit, Entsperrungen and Benachrichtigungen over recent days [single report, snippet, third-party] — [netzwelt.de](https://www.netzwelt.de/anleitung/212832-samsung-galaxy-so-deaktiviert-android-wochenbericht.html); [blau.de](https://www.blau.de/guide/tipps/bildschirmzeit-samsung/). Samsung's own German support page did not return the article text [verified attempt] — [Samsung DE](https://www.samsung.com/de/support/mobile-devices/digitales-wohlbefinden-einrichten)
- One UI 8 specifics (layout changes, labels): not found.

**Xiaomi (HyperOS)**
- Xiaomi's FAQ for the Xiaomi 14T: Settings > Digital Wellbeing & parental controls to check and schedule screen-on time per day [single report, snippet; the page returned HTTP 403 to me] — [Mi.com KA-508096](https://www.mi.com/global/support/faq/details/KA-508096/)
- HyperOS 2 also has an "App limits" dashboard with per-app screen time [single report, snippet] — [HuaweiCentral](https://www.huaweicentral.com/hyperos-2-0-offers-balanced-digital-lifestyle-with-app-limits-feature/amp/)

### Inferences
- Numbers a visitor can show, per platform [inference from the guides above]:

| Platform | Headline number | Other numbers on screen | Screenshots for a full picture |
|---|---|---|---|
| iOS 27 (and 26) Week view | Daily average („Durchschnitt/Tag"), 7-day bars, weekly total | Most-used apps with minutes; Pickups and Notifications (daily average) further down | 1 for the headline; 2 to 3 with apps, pickups, notifications |
| iOS Day view | Today's total, hourly bars | Apps, pickups, notifications for that day | same, but only one day (less reliable, see Culverhouse 2026 in earlier notes) |
| Pixel / Google DW | Today's screen time (donut) | Times opened, notifications, per-app list | 1 per day; a weekly average needs several days or the Dashboard |
| Samsung DW | Today; Weekly report daily average | Most used apps, notifications, unlocks | 1 to 2 (Weekly report top + scroll) |
| Xiaomi HyperOS | Today's screen time (Google DW or Xiaomi's own view, model-dependent) | unclear | unknown |

- For the exhibit, one screenshot (iOS Week view top / Samsung Weekly report top) gives the daily average. Pickups and notifications are a second, optional screenshot.
- Parser labels to accept: EN "Daily Average", "Today", "Total Screen Time"; DE „Durchschnitt/Tag", „Tagesdurchschnitt", „Heute", „Bildschirmzeit"; pickups/unlocks „Aktivierungen", „Entsperrungen", "Times opened"/„Wie oft geöffnet?"; notifications „Mitteilungen" (iOS), „Benachrichtigungen" (Android). Durations: h/hr/hrs/Std./Stunden and m/min/mins/Min./Minuten, with or without comma and space.
- `join.html` help text should name both paths: iOS 27 "Screen Time > Daily Average > Week" and iOS 26 or older "See All App & Website Activity > Week".

### Gaps
- No official source shows the German on-screen duration string in iOS Screen Time or in Pixel/Samsung Digital Wellbeing. Foundation's de_DE output (own test) suggests "4h 15min" or "4 Std., 15 Min.", but this needs one German-language iPhone and one German Android phone.
- iOS 27's own-device report layout (does the Week view still show Pickups and Notifications for adults?) is described in Apple's guide text only, with no screenshots. Labels such as "Most Used"/„Meistgenutzt" and "Total Screen Time" come from memory of older iOS, not from a 2026 source.
- One UI 8 and HyperOS screens: no official layout documentation found; Xiaomi's page blocked automated access.

## 2. Can OCR run in the visitor's own browser (Tesseract.js, TextDetector, PaddleOCR/ONNX, small vision-language models), and how does the image get in?

### Takeaway
Tesseract.js v7 is the only practical in-browser option for a walk-up page: about 5.5 MB to download on first use (English + German models + engine), cached afterwards, Apache-2.0, no special server headers. The built-in TextDetector is still behind a flag in Chrome and absent from MDN's compatibility data, so it cannot be relied on. PaddleOCR in the browser works but needs about 21 MB of models plus ONNX Runtime and, for speed, cross-origin isolation headers that GitHub Pages cannot send. Small vision-language models (SmolVLM-256M, Florence-2-base) need about 180 to 360 MB of weights per visitor and have no published phone benchmarks, so they are not viable at a stand.

### Cited Findings
**Tesseract.js**
- Latest version is **7.0.0 (15 Dec 2025)** on npm and GitHub; licence Apache-2.0; repo last pushed May 2026 [verified] — [npm registry](https://www.npmjs.com/package/tesseract.js); [GitHub release v7.0.0](https://github.com/naptha/tesseract.js/releases/tag/v7.0.0)
- v7: new `relaxedsimd` build; "Upgrading from v6 to v7 reduces runtimes by ~15-35% (depending on device and use-case)" [verified] — [release v7.0.0](https://github.com/naptha/tesseract.js/releases/tag/v7.0.0); core upgraded to Emscripten 4.0.15 [verified] — [tesseract.js-core v7.0.0](https://github.com/naptha/tesseract.js-core/releases/tag/v7.0.0)
- v6.0.0 (Jan 2025) "Fixed memory leaks ... memory would rise over time, eventually leading to a crash" and reduced runtime and memory by changing default output formats (only `text` on by default; `blocks` with bounding boxes must be requested) [verified] — [release v6.0.0](https://github.com/naptha/tesseract.js/releases/tag/v6.0.0)
- If `langPath` is not set, language data is fetched from jsDelivr (`@tesseract.js-data/<lang>/4.0.0_best_int` for the LSTM-only build); the worker script also defaults to jsDelivr [verified, source code] — [worker-script/index.js](https://github.com/naptha/tesseract.js/blob/master/src/worker-script/index.js); the FAQ says these files are integerised `tessdata_best` and "should be equivalent" to the standard `tessdata` LSTM files [verified] — [FAQ](https://github.com/naptha/tesseract.js/blob/master/docs/faq.md)
- Download sizes (HTTP Content-Length from jsDelivr, 9 Dec 2026): eng best_int 2.95 MB (gzipped), deu best_int 1.33 MB, engine `tesseract-core-simd-lstm.wasm.js` 3.90 MB raw / 1.12 MB with Brotli, `worker.min.js` 111 KB, `tesseract.min.js` 63 KB; full-quality (non-int) eng is 10.9 MB [verified, own measurement] — [jsDelivr eng](https://cdn.jsdelivr.net/npm/@tesseract.js-data/eng@1.0.0/4.0.0_best_int/eng.traineddata.gz); [jsDelivr deu](https://cdn.jsdelivr.net/npm/@tesseract.js-data/deu@1.0.0/4.0.0_best_int/deu.traineddata.gz); [core](https://cdn.jsdelivr.net/npm/tesseract.js-core@7.0.0/)
- Issue 783 (iPhone images failing) was caused by orientation metadata, fixed in v4.1.1 (June 2023), not by Display-P3 [verified in earlier verification notes] — [issue 783](https://github.com/naptha/tesseract.js/issues/783)
- An iOS 17 Safari runtime error was reported; a maintainer recommended upgrading and another user could not reproduce it [single report, snippet] — [issue 804](https://github.com/naptha/tesseract.js/issues/804)
- No published seconds-per-image or memory benchmark for Tesseract.js on phones was found [verified absence in my searches] — e.g. [tesseract.js performance doc](https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/docs/performance.md) gives no device numbers.
- iOS Safari caps per-tab memory below physical RAM and kills heavy WASM pages [single report, snippet] — [WebKit bug 227636](https://bugs.webkit.org/show_bug.cgi?id=227636)

**Shape Detection API / TextDetector**
- Chrome Platform Status: "Text Detection API: In developer trial (Behind a flag)", entry updated 30 Sep 2026 [verified, API] — [chromestatus 5644087665360896](https://chromestatus.com/feature/5644087665360896)
- MDN browser-compat-data 8.1.12 (3 Dec 2026) has **no TextDetector entry**; for the related BarcodeDetector it lists Safari/iOS Safari 17 only behind the "Shape Detection API" preference flag [verified, own query] — [@mdn/browser-compat-data](https://unpkg.com/@mdn/browser-compat-data/data.json)
- Chrome's docs say feature detection by constructor existence "doesn't suffice" [single report, snippet] — [Chrome shape detection](https://developer.chrome.com/docs/capabilities/shape-detection)

**PaddleOCR in the browser**
- Official `@paddleocr/paddleocr-js` 0.4.2 (June 2026, Apache-2.0) [verified, npm registry]; it runs PP-OCR in the browser, can use a Web Worker, and the host must set COOP/COEP headers for threaded WASM or WebGPU [single report, snippet] — [PaddleOCR browser docs](https://www.paddleocr.ai/v3.7.0/en/version3.x/inference_deployment/cross_platform/browser.html); community `ppu-paddle-ocr` uses onnxruntime-web with automatic WebGPU [single report, snippet] — [ppu-paddle-ocr](https://github.com/PT-Perkasa-Pilar-Utama/ppu-paddle-ocr)
- PP-OCRv5 mobile ONNX sizes: detector 4.8 MB, recogniser 16.5 MB; Latin recogniser (Paddle format) 8.0 MB [verified, Hugging Face API] — [PP-OCRv5_mobile_det_onnx](https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_onnx); [PP-OCRv5_mobile_rec_onnx](https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_rec_onnx); [latin_PP-OCRv5_mobile_rec](https://huggingface.co/PaddlePaddle/latin_PP-OCRv5_mobile_rec)

**Small vision-language models (transformers.js, WebGPU)**
- WebGPU: Safari and iOS Safari 26, Chrome Android 121, Samsung Internet 25 [verified, MDN BCD 8.1.12] — [@mdn/browser-compat-data](https://unpkg.com/@mdn/browser-compat-data/data.json)
- Florence-2-base-ft ONNX files: vision encoder q4 81 MB (fp16 184 MB), embed tokens fp16 79 MB (int8 39 MB), encoder q4 30 MB, merged decoder q4 64 MB, i.e. about 215 to 360 MB per configuration [verified, Hugging Face API] — [onnx-community/Florence-2-base-ft](https://huggingface.co/onnx-community/Florence-2-base-ft/tree/main/onnx); transformers.js docs show a WebGPU config with fp16 vision encoder and q4 decoder [single report, snippet] — [transformers.js dtypes guide](https://huggingface.co/docs/transformers.js/en/guides/dtypes)
- SmolVLM-256M-Instruct ONNX: vision q4 64 MB, embed int8 28 MB, decoder q4 87 MB, about 180 MB [verified, Hugging Face API] — [HuggingFaceTB/SmolVLM-256M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct/tree/main/onnx); Qwen2-VL-2B needs several GB [verified] — [onnx-community/Qwen2-VL-2B-Instruct](https://huggingface.co/onnx-community/Qwen2-VL-2B-Instruct/tree/main/onnx)
- A WebKit bug reports Llama-3.2-1B in transformers.js crashing Safari through rising memory (about 29 tokens/s before the crash vs 42.7 in Chrome) [single report, snippet] — [WebKit bug 311598](https://bugs.webkit.org/show_bug.cgi?id=311598)
- No phone benchmark for SmolVLM, Florence-2 or Moondream in the browser was found [verified absence in my searches].

**Getting the image into the page**
- iOS Safari file inputs can transcode images depending on the `accept` list: listing `image/heic` can rename/convert files; narrow lists convert to the first listed type; reports up to Dec 2025 [single report, snippets] — [Apple Developer Forums 743049](https://developer.apple.com/forums/thread/743049); [WebKit bug 303803](https://bugs.webkit.org/show_bug.cgi?id=303803)

### Inferences
- Recommended in-browser stack: Tesseract.js 7 LSTM build, `eng` only or `eng+deu` (German data adds 1.3 MB; numbers and labels such as "Std." and "Min." are ASCII, and the English model read them correctly in my test, see section 6), lazy-loaded only when the visitor taps "Scan", in a Web Worker, assets self-hosted in the GitHub Pages repo so no request goes to jsDelivr (avoids sending visitor IPs to a third-party CDN and avoids venue-network CDN failures).
- Expected speed on phones: my native CLI runs took 0.25 to 0.35 s per full screenshot on an M1 Max; WASM on a mid-range phone is plausibly 3 to 10 times slower, so about 1 to 4 s per cropped screenshot plus a one-time 5 to 6 MB download. This is an estimate, not measured on a phone.
- Use `<input type="file" accept="image/*">` (no `image/heic`), draw the file onto a canvas (`createImageBitmap`) and OCR the canvas. That avoids format and orientation problems, keeps the image in memory, and lets the page crop and invert before OCR.
- TextDetector and VLMs: drop them. PaddleOCR is a fallback only if Tesseract.js proves too weak on real screenshots; GitHub Pages cannot set COOP/COEP headers (known platform limit, not re-verified here), so it would run single-threaded.

### Gaps
- No measured Tesseract.js load time, recognition time or peak memory on iPhone Safari (iOS 26/27) or Android Chrome. This needs a 30-minute test on 2 to 3 real phones.
- PaddleOCR.js total download including onnxruntime-web WASM not measured.

## 3. Booth-side variants: webcam reading of the phone, AirDrop to a booth Mac with Apple Vision, Quick Share to a Windows PC

### Takeaway
All three work technically, but each adds friction a walk-up visitor does not have with the phone-browser path. A webcam only reads well when the phone fills most of the frame with little glare (my synthetic test: Apple Vision read the headline in 3 of 3 good frames and 0 of 3 bad frames; Tesseract 0 of 6). AirDrop to a booth Mac now needs an **AirDrop code** for every visitor who is not in the Mac's contacts (iOS/macOS 26.2+), and Android phones (except Pixel 10 via Quick Share interop) cannot AirDrop. Quick Share to Windows needs Google's x64-only app, the same network, and per-transfer approval. In every booth variant the booth receives the whole screenshot, so the team becomes responsible for deleting it.

### Cited Findings
**Apple Vision on the booth Mac**
- On macOS 27.2.1, `VNRecognizeTextRequest` accurate level supports 33 languages including de-DE and en-US; fast level supports en-US, fr-FR, it-IT, de-DE, es-ES, pt-BR [verified, own test: `vision_ocr.swift`]. The newer Swift `RecognizeTextRequest` exposes `supportedRecognitionLanguages` asynchronously (macOS 15/iOS 18+) [single report, snippet] — [Apple RecognizeTextRequest](https://developer.apple.com/documentation/vision/recognizetextrequest)
- Vision runs fully on-device; timing on M1 Max: accurate about 110 to 300 ms per image (median 155 ms), fast about 16 to 126 ms (median 36 ms). The very first accurate call in the session took 56 s (one-off model load, single observation) [verified, own test]

**AirDrop to a booth Mac**
- "With iOS 26.2, iPadOS 26.2, macOS 26.2, or later, if someone tries to send you an item with AirDrop and they're not in your contacts, they must use an AirDrop code. If you choose to receive the item, select Continue. The AirDrop code appears on your device. After you share the code with the sender and they enter it on their device, the item is shared." The pair can then share for 30 days without a new code [verified] — [Apple Mac Help mh35868](https://support.apple.com/en-us/guide/mac-help/mh35868/mac); [Apple iPhone guide](https://support.apple.com/en-us/guide/iphone/iphcd8b9f0af/ios)
- Mac receiving options are "Contacts Only or Everyone" (no 10-minute timer mentioned for Mac); on iPhone/iPad "Everyone for 10 Minutes" reverts to Contacts Only (signed in) or Receiving Off since iOS 16.2 [verified] — [Apple Mac Help](https://support.apple.com/en-us/guide/mac-help/mh35868/mac); [Apple 119857](https://support.apple.com/en-us/119857)
- On a Mac "some items are automatically saved in the Downloads folder"; recipients "can accept or decline each transfer" unless both devices share one Apple Account [verified] — [Apple Mac Help](https://support.apple.com/en-us/guide/mac-help/mh35868/mac)
- AirDrop codes drew user complaints about extra steps [single report, snippet] — [9to5Mac](https://9to5mac.com/2025/12/12/ios-26-2-adds-new-airdrop-codes-feature-heres-how-it-works/); [Apple Community DE](https://communities.apple.com/de/thread/256243465)

**Android to booth**
- Since Nov 2025, Quick Share on the Pixel 10 family works with AirDrop on iPhone, iPad and Mac, only when the Apple device is set to "Everyone for 10 Minutes" [single report, snippets] — [9to5Google](https://9to5google.com/2025/11/20/android-quick-share-airdrop-pixel-10/); [Google Store](https://store.google.com/intl/en_au/ideas/articles/pixel-quick-share-iphone/)
- Quick Share for Windows: 64-bit Windows 10+, ARM not supported, Bluetooth and Wi-Fi on, same network, about 5 m range, download from Google (not Microsoft Store), Samsung PCs use Samsung's app, PC visibility setting, approval for each incoming file [single report, snippet of Google help] — [Google Help 13801258](https://support.google.com/android/answer/13801258?hl=en)

**Webcam**
- My synthetic camera frames (phone screen with moiré, perspective, blur, glare and noise in a 1920x1080 frame; see section 6): Apple Vision accurate extracted 19 to 21 of 25 fields and the headline in 3 of 3 "good" frames (phone fills the frame height, mild glare), 0 of 25 fields in "bad" frames (phone about two thirds of frame height but only about 17% of frame width, strong glare, more blur), although it still found the big headline text in 2 of 3 bad frames without its label. Tesseract read 0 of 6 headlines on camera frames [verified, own test]

### Inferences
- Comparison of booth variants [inference]:

| Variant | Visitor steps | Works for | Accuracy (own synthetic test) | Privacy | Build effort |
|---|---|---|---|---|---|
| Webcam + Vision (native Mac app) | open Screen Time, hold phone in a stand | all phones | good only with a fixed phone rest and controlled light | booth camera sees the screen (and possibly faces); frames can stay in RAM | 2 to 4 days (AVFoundation + Vision + linking to queue entry) |
| AirDrop to Mac + Vision folder watcher | screenshot, share, AirDrop, read code from booth screen, type it, wait for accept | iPhones (+ Pixel 10) | as clean screenshots (best) | booth receives the full image incl. all apps; must delete | 1 to 2 days + operator at the Mac |
| Quick Share to Windows | screenshot, share, Quick Share, PC accepts | Android (x64 PC) | as clean screenshots if Windows OCR or Tesseract is used | as AirDrop | 1 to 2 days + second machine |
| Phone browser (section 2) | screenshot, tap "Scan", pick image, confirm | all phones | see section 6 | image never leaves the phone | 3 to 4 days |

- Any booth variant also needs a way to attach the result to the right queue entry (e.g. booth shows the queue number, operator confirms), which the phone-browser path gets for free because the phone already holds the entry.
- An iPad running Apple's Live Text camera scanner could replace the webcam, but I did not verify which APIs (VisionKit DataScanner) apply on the current iPadOS.

### Gaps
- Whether a Pixel 10 sender also hits the AirDrop-code step on macOS 26.2+ is not documented.
- No real-world webcam test with real phones (OLED moiré, auto-brightness, reflections under exhibition lights).
- ChromeOS Quick Share receiving at a booth not checked.

## 4. Cloud vision LLMs (Claude, GPT, Gemini) for extraction: accuracy, cost, GDPR

### Takeaway
Cost is negligible (well under 1 cent per screenshot) and accuracy is probably high, but I found no published validation on Screen Time screenshots, and the GDPR and architecture costs are large: a static GitHub Pages site would need a server-side proxy to hide the API key, visitors' full screenshots (all app names) would go to a US provider, and Anthropic's first-party API offers no EU-only processing. On-device OCR keeps the "your screenshot never leaves your phone" promise and avoids all of this.

### Cited Findings
- Accuracy: no study validating GPT, Claude or Gemini on Screen Time screenshots found (Consensus search of 400M papers, plus web) [verified absence in my searches]; Zhang et al. 2026 report 99.0% for an unspecified "AI image-recognition algorithm" (preprint) [abstract, earlier notes] — [Zhang et al. 2026](https://consensus.app/papers/details/w:f5c1eed5-d9b7-4bc6-a3d5-eb39092c4b2f/?utm_source=claude_desktop); a hackathon project ("screentime estimator") uses the Gemini API to read app names and times from screenshots [single report, snippet] — [Devpost](https://devpost.com/software/screentime-estimator)
- Claude prices (per million tokens): Haiku 5.5 $0.10 input / $0.50 output (prompts up to 100k tokens); Sonnet 5.5 $2 / $10 [verified] — [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Claude image cost: `⌈width/28⌉ × ⌈height/28⌉` visual tokens; Claude 4.7 and later models use a high-resolution tier (long edge 2,576 px, max 4,784 tokens) [verified] — [Claude vision docs](https://platform.claude.com/docs/en/build-with-claude/vision). For a 1206x2622 iPhone screenshot that is about 1184x2576 px = 43 × 92 = 3,956 tokens, i.e. about $0.0004 per screenshot on Haiku 5.5 and about $0.008 on Sonnet 5.5 [inference, my arithmetic]
- Claude data residency: `inference_geo` values are only `"global"` (default) and `"us"`; "Workspace geo: Only "us" is currently available" (storage at rest) [verified] — [Claude data residency](https://platform.claude.com/docs/en/manage-claude/data-residency)
- Gemini paid tier: gemini-2.5-flash-lite $0.10 input / $0.40 output per million; gemini-3.1-flash-lite $0.25 / $1.50; the Free tier's content is "Used to improve our products" [verified] — [Google AI Studio pricing](https://aistudio.google.com/docs/pricing)
- OpenAI: GPT-5 nano $0.05 input / $0.40 output and GPT-5 mini $0.25 / $2.00 per million, image input supported [single report, snippet of OpenAI model pages] — [GPT-5 nano](https://developers.openai.com/api/docs/models/gpt-5-nano); [GPT-5 mini](https://developers.openai.com/api/docs/models/gpt-5-mini). OpenAI offers EU data residency per project (`eu.api.openai.com`, Responses and Chat Completions with image input), zero data retention needs OpenAI's prior approval, and image inputs may in rare cases be kept for abuse monitoring [single report, snippets] — [OpenAI data residency](https://developers.openai.com/api/docs/guides/data-residency); [OpenAI "Your data"](https://developers.openai.com/api/docs/guides/your-data)
- EU-US Data Privacy Framework: upheld by the EU General Court on 3 Sep 2025 (Latombe, T-553/23); appeal pending at the Court of Justice as C-703/25 P (filed 31 Oct 2025); no ruling found as of my search [single report, snippets] — [IAPP](https://iapp.org/news/a/european-general-court-dismisses-latombe-challenge-upholds-eu-us-data-privacy-framework); [EUR-Lex C/2025/6610](https://eur-lex.europa.eu/eli/C/2025/6610/oj)
- App lists can reveal traits (gender predicted at 82.3% from apps used in a month; Malmi & Weber 2016) [verified in earlier verification notes] — [arXiv 1603.00059](https://arxiv.org/pdf/1603.00059.pdf)

### Inferences
- Sending a screenshot means sending the visitor's full app list and usage, which is more personal data than the one number the exhibit needs; this conflicts with data minimisation (Art. 5(1)(c) GDPR) when an on-device method gives the same number.
- A cloud call from `join.html` would need a Supabase Edge Function (or similar) holding the API key, a data processing agreement, a transfer basis (DPF certification or SCCs), consent text, and deletion settings. For a student prototype that is far more work than client-side OCR.
- If a cloud model is ever used (e.g. for an offline research analysis of donated screenshots), OpenAI's EU residency or Gemini on an EU region are the closer fits; never the Gemini free tier.

### Gaps
- No accuracy numbers for current LLMs on Screen Time screenshots (EN or DE).
- Gemini image token formula for tall screenshots and Vertex AI EU-region availability for current Flash models not checked.
- Whether Supabase Edge Functions can be pinned to the EU was not checked.

## 5. Existing parsers and research pipelines, and validation steps

### Takeaway
There is no maintained, licensed, reusable parser for Screen Time screenshots. The two GitHub tools have no licence (so their code cannot legally be copied) and target server-side Python. The research pipelines (Liu 2024, Zhang 2026, Baumgartner 2022) report high accuracy but are not published as reusable code for the browser. The valuable lessons are their checks: pre-upload image checks, wrong-screen and wrong-day detection, and human confirmation.

### Cited Findings
- Arcascope/screen-scrape: "Open source script for scraping screen time from screenshots of iPhones"; **no licence**; 1 star; releases 1.0.0 (Oct 2024) to 1.3.0 (18 Nov 2025: total time under plot and bars); 1.2.0 preserves dark grey in dark mode; 1.1.0 added date extraction [verified, GitHub API] — [Arcascope/screen-scrape](https://github.com/Arcascope/screen-scrape). It reads the 24-hour bar grid and OCRs title and date with pytesseract, iPhone only [verified in earlier notes].
- Gabryxx7/screenshot-ocr: iOS and Android exploration (pytesseract + regex, position-based classification, YOLOv4); **no licence**; last push 7 Dec 2021 [verified, GitHub API] — [Gabryxx7/screenshot-ocr](https://github.com/Gabryxx7/screenshot-ocr)
- nichtlegacy/screentime reads Apple's on-Mac databases, not screenshots [single report, snippet] — [nichtlegacy/screentime](https://github.com/nichtlegacy/screentime)
- Liu et al. 2024: 374 Swiss adolescents, 6,819 screenshots (total + app time, pickups, notifications), Tesseract pipeline 96% average accuracy; 25% sent none, 14% incorrect or incomplete; recommend pre-upload image checks [abstract, earlier notes] — [Liu et al. 2024](https://consensus.app/papers/details/w:3c560e6f-5caf-4d99-baf6-477da6363c4a/?utm_source=claude_desktop)
- Zhang et al. 2026 (preprint): 23,077 adults, AI extraction 99.0% in manual validation [abstract] — [Zhang et al. 2026](https://consensus.app/papers/details/w:f5c1eed5-d9b7-4bc6-a3d5-eb39092c4b2f/?utm_source=claude_desktop)
- Baumgartner et al. 2022: Python script processes iOS Battery screen video recordings; accurate data and high compliance in a 7-day diary study of 93 students [abstract] — [Baumgartner et al. 2022](https://consensus.app/papers/details/w:4dd59bb1-f6a8-4094-9643-86b886756cd4/?utm_source=claude_desktop)
- Asensio et al. 2025 (randomised): typed values 60.0% complete vs screenshot upload 36.3%; total-only valid screenshots 28.6%; invalid uploads mostly from fitting four apps in one screenshot [verified in earlier notes] — [Asensio, Bosch & Roberts 2025](https://researchonline.lse.ac.uk/id/eprint/130038/1/What_is_the_best_way_of_collecting_data_donations_An_experiment_assessing_the_feasibility_of_different_data_donation_approaches_to_measure_mobile_and.pdf)
- Ohme et al. 2021: iOS Screen Time screenshots, Dutch sample; strong underreporting in self-reports [abstract, earlier notes] — [Ohme et al. 2021](https://journals.sagepub.com/doi/10.1177/2050157920959106)
- Older baselines: OpenCV + Tesseract LSTM 74% character accuracy on arbitrary smartphone screenshots (Chiatti et al. 2017) [abstract] — [Chiatti et al. 2017](https://consensus.app/papers/details/w:2f707ddc-92db-4626-bb51-60983db97f3a/?utm_source=claude_desktop); EasyOCR 92.3% UI-text accuracy on 340 screenshots (on-device, 2026) [abstract] — [Mehta et al. 2026](https://consensus.app/papers/details/w:58685339-ee77-4297-a193-7b6fcb3f132c/?utm_source=claude_desktop); iOS Battery-screenshot uploads by 12 to 15-year-olds: 55.2% had complete data (Gower 2018) [abstract] — [Gower et al. 2018](https://consensus.app/papers/details/w:bb9d2677-8d05-4794-b1cc-9726c3d014df/?utm_source=claude_desktop)
- A personal project improved Tesseract on Screen Time screenshots with greyscale, black-and-white conversion and masking out the bar charts [single report, earlier notes] — [karendavis.io](https://karendavis.io/posts/01_screentime_analytics/)

### Inferences
- Validation steps for the exhibit's scanner (all on the phone) [inference, partly from Liu 2024 and Asensio 2025]:
  1. Wrong screen: reject if no anchor label ("Daily Average", „Durchschnitt/Tag", "Today", „Heute", "Screen time", „Bildschirmzeit") and no duration is found; show "This doesn't look like the Screen Time page" with the help text.
  2. Day vs week: if the anchor is "Today"/„Heute" (or a weekday), label the value as one day and suggest the Week view or let the visitor adjust.
  3. Plausibility: 0.25 to 18 h; durations above 59 min must contain an hour token; reject a value that comes only from a minute token when a larger headline text exists (my test produced one silent error of 15 min instead of 4 h 15 min, see section 6).
  4. Cross-checks when available: weekly total ≈ 7 × daily average; sum of listed app times ≤ total.
  5. Human confirmation: pre-fill the slider with the read value and ask "We read 4 h 15 min. Correct?"; the visitor can drag it. Only the confirmed number is sent.
- Arcascope's bar-grid approach could extract per-day values from the Week chart, but without a licence it can only serve as inspiration; a simple own parser is less work.

### Gaps
- Liu 2024 and Zhang 2026 full texts (which layouts, which errors) were not opened; their code is not public as far as I found.

## 6. Hands-on test on this Mac: do Tesseract and Apple Vision read synthetic Screen-Time-like screenshots correctly (EN and DE)?

### Takeaway
On clean synthetic screenshots both engines read the big headline number well (5 of 6 each with a strict parser, 6 of 6 with an OCR-tolerant parser), but Tesseract missed or garbled many small grey app times next to coloured bars and in dark mode (69% of all fields vs 88% for Vision). Apple Vision was faster (about 155 ms vs 250 to 350 ms) and was the only engine that worked on simulated webcam frames, and only good ones. The errors are typical OCR confusions ("Std." read as "Sta.", "4h" as "Ah", "min" as "mI"), so a tolerant parser plus visitor confirmation is needed whichever engine is used.

### Cited Findings
**Setup** [verified, own test, scripts `gen.py`, `run_tess.py`, `vision_ocr.swift`, `score.py` in `/private/tmp/claude-501/s/328473737053/scratchpad/ocr/`]
- 20 SYNTHETIC images, no real data: iOS-like Week view (1206x2622 px, SF Pro font, daily average 4h 15m, 7 bars, total 29h 45m, 6 apps with blue bars) in EN light, EN dark, DE light with "4 Std., 15 Min." format, DE dark with "4h 15min" format; matching second pages with Pickups 87 / Notifications 112; Android-like Digital Wellbeing day screen (1080x2400, Arial, 3 hr 58 min, 6 apps, unlocks 64, notifications 143) in EN light and DE dark ("3 Std. 58 Min."). Degraded copies: half-size JPEG q55 (messenger-like), and simulated webcam frames ("good": phone fills frame height, blur 1.0, mild glare; "bad": phone about two thirds of frame height and 17% of frame width, blur 2.2, strong glare, stronger moiré). German labels in the images (e.g. „Bildschirmzeit gesamt", „Meistgenutzt") are my guesses, not verified UI strings.
- Engines: Tesseract 5.5.4 (leptonica 1.87), `eng` LSTM model only (`--oem 1`; German model not installed and not downloaded), configs psm 3 raw, psm 11 raw, psm 11 with greyscale/invert/autocontrast, psm 11 with colour-masking + binarise ("pre2", the karendavis tip); Apple Vision `VNRecognizeTextRequest` accurate with and without language correction, and fast, languages de-DE + en-US. Same parser for all engines: label-anchored regex for EN/DE durations; "tolerant" variant adds OCR-confusion fixes (I/l/|/T before "h" to 1, A before "h" to 4, "mI"/"mil" to "min", digit-space-digit merge, label "Durchschnitt" alone). Caution: the tolerant rules were written after seeing these errors, so its scores are optimistic.

**Results, share of fields correct (headline, total, 6 app times, pickups, notifications, unlocks)** [verified, own test]

| Engine / config | Clean PNG (58 fields) | Half-size JPEG (33) | Webcam good (25) | Webcam bad (25) | Median time per image |
|---|---|---|---|---|---|
| Tesseract psm 3 raw | 69.0% (tolerant 70.7%) | 66.7% | 16.0% | 0% | 320 ms |
| Tesseract psm 11 raw | 72.4% (75.9%) | 63.6% | 16.0% | 0% | 346 ms |
| Tesseract greyscale/invert | 56.9% (60.3%) | 69.7% (75.8%) | 4.0% | 0% | 278 ms |
| Tesseract colour-mask + binarise | 77.6% (79.3%) | 75.8% (78.8%) | 32.0% | 0% | 543 ms |
| Vision accurate + correction | 87.9% (91.4%) | 100% | 76.0% (84.0%) | 0% | 171 ms |
| Vision accurate, no correction | 86.2% (87.9%) | 100% | 76.0% (80.0%) | 0% | 169 ms |
| Vision fast | 82.8% (87.9%) | 45.5% (48.5%) | 0% | 0% | 50 ms |

**Headline only (the exhibit's number), strict parser** [verified, own test]
- Tesseract psm 3: clean 5/6, JPEG 4/4, webcam 0/6. The one clean failure was **silent**: "4h 15min" (DE, dark) was read as "Ah 15min" and parsed as 15 minutes.
- Vision accurate: clean 5/6, JPEG 4/4, webcam good 3/3, bad 0/3. The failure was the label „Durchschnitt/Tag" read as "Durchschnitt/lag", so the anchor was not found (the value itself was read correctly).
- Vision fast: clean 4/6, JPEG 1/4, webcam 0/6.
- Picking the duration with the largest text box (Vision bounding boxes) instead of a label found the headline in 15 of 16 non-second-page images with Vision accurate, including 2 of 3 bad webcam frames [verified, own test].
- Pickups/notifications pages: Tesseract raw and Vision read 87/112 correctly on all 4; Tesseract with binarisation read "87" as "8" on 2 of 4 [verified, own test].

**Typical errors seen** [verified, own test]
- Tesseract: small grey times next to blue bars dropped or garbled ("eum 3 Sid, 7 Min.", "92 Sid. 1 Min." for 2 Std., 1 Min., "|} Sid. 36 Min."), dark-mode small text missing entirely, "A1 Min." for 41 Min. on the JPEG. English model handled "Std." and "Min." fine where text was large enough.
- Vision: headline "4 Std., 15 Min." read as "**4 Sta., 15 Min.**" (with language correction), Android "55 min" read as "55 mI"/"33 mil", "WhatsApp" as "WhatsApr", "1h 36m" as "1h 3 6m" or "Th 36min" on camera frames.
- Layout artefact found and fixed in my generator: when the headline overlapped the "↑ 12% ..." text, Vision skipped the headline line entirely.

### Inferences
- For the exhibit's one number, both engines are good enough on real screenshots taken with the phone's screenshot function, provided the parser is tolerant and the visitor confirms. App-level minutes and Android small text are where Tesseract (and so Tesseract.js) is weak; masking coloured bars before OCR helped Tesseract by about 8 points on clean images.
- Cropping to the top area (headline) before OCR should make Tesseract.js faster and avoid the small-text problems entirely for the main use case.
- Webcam capture is only viable with Vision-class OCR and a fixed phone stand; the browser-side Tesseract.js path should not be used for camera frames.

### Gaps (limitations of a synthetic test)
- Fonts, sizes, colours and layout are approximations; real iOS uses SF Pro at different optical sizes, real Android uses Google Sans/Roboto-family fonts (I used Arial). Real screenshots have status-bar icons, Dynamic Island, and app icons with detail.
- No real phone camera optics (OLED sub-pixels, rolling shutter, auto-exposure); my moiré and glare are crude models.
- German strings and duration formats are unverified guesses (section 1), and Tesseract ran without the German model.
- Tesseract CLI (native, includes process start) is a proxy for Tesseract.js (same engine compiled to WASM, same LSTM data per the FAQ); browser speed and memory on phones remain unmeasured.
- 20 images is a small sample; percentages are indicative, not statistically meaningful.

## 7. Build effort for an optional "scan my screenshot" in join.html, and recommended pipeline

### Takeaway
Recommended: keep the slider as the default and add an optional "Scan a screenshot instead" button that runs Tesseract.js 7 in the visitor's browser on a cropped copy of the image, pre-fills the slider and asks for confirmation; the image is never uploaded and only the confirmed number goes to the existing Supabase `daily` field. Because `join.html` is a single static file with plain JavaScript and no build step, this is about 3 to 4 person-days including testing on real phones. Booth-side and cloud variants cost more and weaken the privacy story.

### Cited Findings
- `join.html` structure: one static HTML file with inline CSS and one inline `<script>` block (vanilla JS, no framework, no build step, no CSP meta tag); `config.js` holds the Supabase URL and publishable key; entries are posted with `fetch` to `/rest/v1/entries` with `{name, daily, app, books, feel}`; the screen time slider is `<input type="range" id="hr" min="0.5" max="12" step="0.25">` with a "Where do I find this?" `<details>` block for iPhone/Android [verified, repo read-only] — `~/Developer/university_related/unwrapped2026.github.io/join.html`
- The earlier notes report that the database check already allows up to 16 h while the slider stops at 12 h [earlier notes, data_donation_methods_and_context.md]
- Tesseract.js asset sizes and defaults: see section 2 [verified].
- Typed values had the best completion in the only randomised comparison (60.0% vs 36.3% for screenshot uploads) [verified in earlier notes] — [Asensio et al. 2025](https://researchonline.lse.ac.uk/id/eprint/130038/1/What_is_the_best_way_of_collecting_data_donations_An_experiment_assessing_the_feasibility_of_different_data_donation_approaches_to_measure_mobile_and.pdf)

### Inferences
**Recommended pipeline (static GitHub Pages + Supabase EU)** [inference]
1. Under the slider: button "Scan a Screen Time screenshot (optional)" with a short note: "Your screenshot stays on your phone. We only read the number."
2. `<input type="file" accept="image/*">` (no `image/heic`, no `capture`), so iOS/Android open the photo picker where the screenshot is.
3. On first tap, lazy-load `tesseract.min.js`, worker, `tesseract-core-simd-lstm` (and relaxed-SIMD variant) and `eng.traineddata.gz` (optionally `deu`) from the repo itself (`workerPath`, `corePath`, `langPath` pointing to `/ocr/`), not from jsDelivr. About 4.2 MB with eng only, 5.5 MB with eng+deu; cached in IndexedDB.
4. Canvas preprocessing: decode with `createImageBitmap`, crop to the top 40 to 50% (headline area), detect dark mode by mean brightness and invert, paint saturated pixels (bars, icons) as background, scale so text height is about 30 px or more.
5. OCR in a Web Worker with `blocks` output on (v6+ needs it explicitly) to get word boxes; parse with the tolerant EN/DE regex; choose the value next to an anchor label, or else the duration with the tallest box.
6. Validate (section 5): plausibility range, hour token, day vs week label; if anything fails, keep the slider untouched and show the help text.
7. Pre-fill the slider (raise `max` to 16 h to match the database), show "We read 4 h 15 min. Correct?" with the slider still adjustable; release the object URL and terminate the worker; never send the image.
8. Optional, later: read the first app in "Most Used" and pre-select a chip only if it matches the fixed list (Instagram, TikTok, YouTube, Snapchat, X, Reddit); optional `source` column ('slider'/'scan') to measure uptake (needs a small schema and policy change).

**Effort estimate** [inference]
| Task | Effort |
|---|---|
| Scan button, file input, lazy loader, self-hosted OCR assets | 0.5 day |
| Canvas preprocessing, Tesseract.js worker, EN/DE parser, validation | 1 day |
| Confirmation UI, slider pre-fill, error states, privacy text update | 0.5 day |
| Test set of 20 to 40 real screenshots from team members/volunteers with consent (iOS 26/27, EN/DE, light/dark, Pixel, Samsung, Xiaomi); measure and tune | 1 day |
| Device testing (older iPhone for memory, mid-range Android), venue Wi-Fi first-load check | 0.5 day |
| **Total** | **about 3.5 person-days** |

**Overall comparison of the options** [inference, from sections 2 to 6]

| Option | Accuracy for the headline number | Visitor time | Privacy | Build effort | Verdict |
|---|---|---|---|---|---|
| Slider only (current) | self-report error (earlier notes: r about 0.2 to 0.5 with logs) | ~10 s | best | done | keep as default |
| Slider + guided look-up (current help text, fixed for iOS 27) | as typed from screen; 60% completion in Asensio | 30 to 60 s | best | 0.1 day | do now |
| Phone-browser Tesseract.js scan + confirm | high on clean screenshots, weaker on small text (own test) | 30 to 90 s incl. first download | image stays on phone | ~3.5 days | recommended optional upgrade |
| AirDrop/Quick Share to booth + Apple Vision | best OCR (own test) | 1 to 2 min, AirDrop code per visitor | booth holds full screenshot | 1 to 2 days per platform + operator | only with staff, iPhone-heavy crowd |
| Webcam at booth + Vision | good only with stand and controlled light | 30 s | camera sees screen | 2 to 4 days | not recommended |
| Cloud LLM via proxy | likely high, unvalidated | 10 to 20 s | full screenshot to US/EU provider | 2 to 3 days + DPA/consent | not recommended |

### Gaps
- Effort figures are estimates for one developer familiar with the repo; real-phone OCR quality, especially Android and German, is the main risk and can only be settled with real screenshots.
- Whether visitors at a stand will actually take a screenshot and use the picker (vs typing) is untested; Asensio's online results suggest many will prefer typing, which is why the scan should stay optional.
