"""Parse OCR output with a label-anchored, EN+DE tolerant parser and score against ground truth."""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))

HU = r"(?:h|hr|hrs|hours?|S[tli1I][dao]\.?|Stunden?)"          # tolerant: Std./Sid/Sta
MU = r"(?:m|min|mins|minutes?|M[il1I]n\.?|Minuten?)"
DUR = re.compile(rf"(?<![\d])(\d{{1,2}})\s*{HU}\s*[.,]?\s*(?:und\s*)?(\d{{1,2}})\s*{MU}(?![a-zA-Z])"
                 rf"|(?<![\d])(\d{{1,2}})\s*{MU}(?![a-zA-Z])"
                 rf"|(?<![\d])(\d{{1,2}})\s*{HU}(?![a-zA-Z])")
LBL_AVG = re.compile(r"Daily Average|Durchschnitt\s*/\s*Tag|Tagesdurchschnitt|Today|Heute\b(?! um)" + (r"|Durchschnitt|Daily Av" if os.environ.get("PARSER") == "tolerant" else ""), re.I)
LBL_TOT = re.compile(r"Total Screen Time|gesamt", re.I)
LBL_PICK = re.compile(r"PICKUPS|AKTIVIERUNGEN", re.I)
LBL_NOTI = re.compile(r"NOTIFICATIONS|MITTEILUNGEN", re.I)
LBL_UNL = re.compile(r"Unlocks|Entsperrungen", re.I)

TOLERANT = os.environ.get("PARSER", "strict") == "tolerant"
def norm(s):
    if not TOLERANT: return s
    s = re.sub(r"(?<![\w])[IlT|\]](?=\s?(?:h|Std|Sid|Sta)\b)", "1", s)   # 1h read as Ih/|h/Th
    s = re.sub(r"(?<![\w])A(?=\s?h\b)", "4", s)                          # 4h read as Ah
    s = re.sub(r"(\d) (\d)(?=\s?(?:m|min|Min))", r"\1\2", s)               # '3 6m' -> '36m'
    s = re.sub(r"\bm[iIl1|]{1,2}n?\b", "min", s)                          # 'mI', 'mil', 'mi' -> min
    return s

def durs(s):
    s = norm(s)
    out = []
    for m in DUR.finditer(s):
        if m.group(1): out.append(int(m.group(1)) * 60 + int(m.group(2)))
        elif m.group(3): out.append(int(m.group(3)))
        else: out.append(int(m.group(4)) * 60)
    return out

def first_dur(lines, i, span=2):
    for j in range(i, min(len(lines), i + span + 1)):
        d = durs(lines[j] if j > i else LBL_SPLIT(lines[j]))
        if d: return d[0]
    return None

def LBL_SPLIT(line):  # text after the label on the same line
    m = LBL_AVG.search(line) or LBL_TOT.search(line)
    return line[m.end():] if m else line

def parse(lines, gt):
    r = {}
    for i, l in enumerate(lines):
        if "headline" not in r and LBL_AVG.search(l): r["headline"] = first_dur(lines, i)
        if "total" not in r and LBL_TOT.search(l): r["total"] = first_dur(lines, i)
    names = list(gt.get("apps", {}))
    for a in names:
        for i, l in enumerate(lines):
            if a.lower() in l.lower():
                seg = l[l.lower().index(a.lower()) + len(a):]
                cand = durs(seg)
                j = i + 1
                while not cand and j < min(len(lines), i + 3) and not any(b.lower() in lines[j].lower() for b in names):
                    cand = durs(lines[j]); j += 1
                r["app:" + a] = cand[0] if cand else None
                break
        else:
            r["app:" + a] = None
    ints = lambda s: [int(x) for x in re.findall(r"(?<![\d:.,])(\d{1,4})(?![\d:.,%]|\s*(?:h|m|Std|Min))", s)]
    for key, lab in (("pickups", LBL_PICK), ("notifications", LBL_NOTI)):
        for i, l in enumerate(lines):
            if lab.search(l):
                for j in range(i + 1, min(len(lines), i + 4)):
                    v = ints(lines[j])
                    if v: r[key] = v[0]; break
                break
    if gt["kind"] == "android_day":
        for i, l in enumerate(lines):
            if LBL_UNL.search(l):
                v = [x for k in range(max(0, i - 2), i + 1) for x in ints(lines[k])]
                v = [x for x in v if x not in (10, 24)]
                if v: r["unlocks"] = v[0]
                if len(v) > 1: r["notifications"] = v[1]
                break
    return r

def truth(gt):
    t = {}
    if gt["kind"] == "ios_week": t.update(headline=gt["daily_avg_min"], total=gt["total_min"])
    if gt["kind"] == "android_day": t.update(headline=gt["today_min"], unlocks=gt["unlocks"], notifications=gt["notifications"])
    if gt["kind"] == "ios_week_p2": t.update(pickups=gt["pickups"], notifications=gt["notifications"])
    for a, m in gt.get("apps", {}).items(): t["app:" + a] = m
    return t

def vision_lines(entry):
    ls = sorted(entry["lines"], key=lambda l: l["y"])
    rows, cur, cy = [], [], None
    for l in ls:
        if cy is not None and abs(l["y"] - cy) > 0.006:
            rows.append(" ".join(x["t"] for x in sorted(cur, key=lambda x: x["x"]))); cur = []
        cur.append(l); cy = l["y"]
    if cur: rows.append(" ".join(x["t"] for x in sorted(cur, key=lambda x: x["x"])))
    return rows

def main():
    engines = {}
    tj = json.load(open(os.path.join(HERE, "res", "tesseract.json")))
    for cfg in ["raw_psm3", "raw_psm11", "pre_psm11"] + (["pre2_psm11"] if "pre2_psm11" in next(iter(tj.values())) else []):
        engines["tess_" + cfg] = {k: ([x for x in v[cfg]["text"].splitlines() if x.strip()], v[cfg]["ms"]) for k, v in tj.items()}
    for f in ["vision_acc_corr", "vision_acc_nocorr", "vision_fast"]:
        vj = json.load(open(os.path.join(HERE, "res", f + ".json")))
        engines[f] = {k: (vision_lines(v), v["ms"]) for k, v in vj.items()}
    groups = {"clean_png": lambda n: n.endswith(".png"), "jpeg_half": lambda n: "__jpeg" in n,
              "cam_good": lambda n: "__cam_good" in n, "cam_bad": lambda n: "__cam_bad" in n}
    summary, detail = {}, {}
    for eng, data in engines.items():
        for g, sel in groups.items():
            ok = tot = 0; hl_ok = hl_tot = 0; ms = []
            for n, (lines, t) in data.items():
                if not sel(n): continue
                gt = json.load(open(os.path.join(HERE, "img", n.rsplit(".", 1)[0] + ".json")))
                tr, pr = truth(gt), parse(lines, gt)
                for k, v in tr.items():
                    tot += 1; ok += (pr.get(k) == v)
                    if k == "headline": hl_tot += 1; hl_ok += (pr.get(k) == v)
                    if pr.get(k) != v: detail.setdefault(eng, []).append(f"{n} {k}: got {pr.get(k)} want {v}")
                ms.append(t)
            summary[(eng, g)] = (ok, tot, hl_ok, hl_tot, sorted(ms)[len(ms) // 2] if ms else 0)
    print(f"{'engine':22s} {'set':10s} fields_ok   headline_ok  median_ms")
    for (eng, g), (ok, tot, h, ht, m) in summary.items():
        print(f"{eng:22s} {g:10s} {ok:3d}/{tot:<3d} {100*ok/max(tot,1):5.1f}%  {h}/{ht}        {m:6.0f}")
    json.dump(detail, open(os.path.join(HERE, "res", "errors.json"), "w"), indent=1, ensure_ascii=False)

if __name__ == "__main__":
    main()
