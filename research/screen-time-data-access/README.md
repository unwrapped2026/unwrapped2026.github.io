# Screen time data access on iOS and Android

Research for Group 3's provocative requisite "Your 2026, unwrapped" (TU Wien, 187.B09 Design Thinking: Ideation, winter term 2026/27). The question: how much screen-time data, ideally raw logs, can people get out of an iPhone or an Android phone, and what does that mean for the exhibit? Researched and checked on 9 and 10 December 2026. Platform facts can go stale after that date.

## Start here

- **[`reports/Screen time collection methods compared.md`](reports/Screen%20time%20collection%20methods%20compared.md)** is the current report. Read "Direct answers" and "Save your own data now" first. The section "What 'Your 2026, unwrapped' should change" lists the suggested changes to this site.
- `reports/Screen time data access iOS Android.md` is the first report, kept for reference and marked as superseded.

## Main findings

- **No export button** exists on iOS 27 or Android 17. No GDPR, Data Act or DMA request has been shown to return screen time.
- **Detail expires quickly.** The iPhone keeps at least about four weeks (median about five weeks in one forensic study). Android keeps ten days of raw events, plus coarser weekly, monthly and yearly totals.
- **The richest free routes are technical:**
  - iPhone: a Mac on macOS 27 with a Screen Time exporter, the Shortcuts action "Get App & Website Activity" (untested on a phone), or a sysdiagnose read with iLEAPP.
  - Android: `adb shell dumpsys usagestats file` (untested on a retail phone).
- **A paid Apple developer account is not needed for your own data.** It does not make collecting visitors' iPhone usage for the exhibit allowed either. On the report's reading of Apple's licence (DPLA 3.3.3(P), not legal advice), it very likely isn't.
- **For the exhibit**, the evidence favours:
  - a guess first, then one value typed in off the phone;
  - an age check (14+);
  - a complete privacy notice;
  - a database that the public cannot read.

## What is in this folder

| Path | Contents |
| --- | --- |
| `reports/` | The current report and the superseded first report |
| `research_notes/` | Source notes from both research rounds, one file per topic. Claims are labelled as verified, from an abstract, or inference |
| `verification/` | Round 1: five independent fact-check passes on the first report, plus `CHANGELOG.md` |
| `verification_round2/` | Round 2: nine passes on the current report, including a link check and a completeness review, plus `CHANGELOG.md` |
| `tools/android_usagestats/` | Parser that turns an Android `dumpsys usagestats` dump into CSV tables, with synthetic test dumps |
| `tools/ocr_synthetic_test/` | Test of Tesseract and Apple Vision reading Screen-Time-style screenshots, on synthetic images |

## How it was verified

| Round | Passes | Claims | Confirmed | Partly | Not supported | Contradicted | Unverifiable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (first report) | 5 | 314 | 210 | 82 | 4 | 15 | 3 |
| 2 (current report) | 9 | 514 | 369 | 128 | 4 | 7 | 6 |

- Every claim that was not confirmed has been corrected or explicitly hedged. The two `CHANGELOG.md` files list each edit.
- Round 2 also checked 202 unique link targets and found none dead.

## Still to test on a real phone

- What the Shortcuts action returns, and how far back it reaches.
- `dumpsys usagestats file` on a retail Samsung and a Pixel.
- How many days a real iOS 26/27 sysdiagnose covers.
- How far back Apple's `activityData` reaches. This needs a paid membership.
- The OCR test on 20 to 40 real screenshots, and the parser on one real dump. Both need the owner's consent.

## Tools

Both tools were tested on synthetic data only. No real personal data is in this folder.

```bash
python3 -I tools/android_usagestats/usagestats_to_csv.py dump.txt out --tz Europe/Vienna --user 0
```

Make the input with `adb shell dumpsys -t 120 usagestats file 0 daily > dump.txt`. Avoid `--checkin`, which changes state on the phone. The script header lists every accepted format and output table.

For the OCR test:

- **Images are not in git.** That covers both the synthetic screenshots and the preprocessed copies in `res/pre/`.
- **To regenerate them**, run `gen.py` (writes `img/`, needs Pillow and numpy), then `run_tess.py` (needs the Tesseract CLI; writes `res/pre/`).
- **Apple Vision** runs through `vision_ocr.swift` and needs macOS.
- **Scoring:** `score.py` scores the results.

## Notes

- **The report's notes on this site describe commit `2d894b7` (8 Dec 2026).** Status on `main` at `822ecbd` (9 Dec, 15:41):
  - *Fixed:* the screen-time input now accepts up to 16 h, matching the database. The fix came in `099fd3c`, which added exact hour and minute boxes.
  - *Still open:*
    - The `entries` read policy is `using (true)` and anon may select `books` and `feel`, so anyone with the public key can read waiting visitors' answers.
    - The iPhone help shows only the iOS 26 path ("See All App & Website Activity").
    - There is no 14+ age check.
    - The privacy text is incomplete.
- This folder lives on the branch `research/screen-time`, not on `main`. GitHub Pages builds the live site from `main`, so merging this branch would publish these Markdown files at unwrapped2026.github.io.
- Generative AI was used: the research, writing and fact-checking were done with Claude Code (Anthropic) at Aaron's request. List it in the course's "Overview of Generative AI Tools Used".
