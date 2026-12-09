"""Render SYNTHETIC Screen-Time-like / Digital-Wellbeing-like screenshots (no real data).
Layouts are approximations drawn from memory of the UI style, not pixel copies.
Writes PNGs + ground truth JSON into ./img/."""
import json, math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

OUT = os.path.join(os.path.dirname(__file__), "img"); os.makedirs(OUT, exist_ok=True)
SF = "/System/Library/Fonts/SFNS.ttf"
ARIAL = "/System/Library/Fonts/Supplemental/Arial.ttf"
ARIALB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
W, H = 1206, 2622  # iPhone 16 Pro screenshot, @3x

def sf(size, weight="Regular"):
    f = ImageFont.truetype(SF, size)
    f.set_variation_by_name(weight)
    return f

APPS = [("Instagram", 432, (225, 48, 108)), ("YouTube", 303, (255, 0, 0)), ("WhatsApp", 187, (37, 211, 102)),
        ("Safari", 121, (0, 122, 255)), ("TikTok", 96, (20, 20, 20)), ("Spotify", 58, (30, 215, 96))]
DAYS_MIN = [212, 301, 248, 276, 199, 344, 205]  # per-day minutes, week view
AVG = round(sum(DAYS_MIN) / 7)  # 255 -> 4h 15m
TOTAL = sum(DAYS_MIN)          # 1785 -> 29h 45m
PICKUPS, NOTIFS = 87, 112

def fmt(m, style):
    h, mm = divmod(m, 60)
    if style == "en_ios":   # Apple en_US abbreviated
        return f"{h}h {mm}m" if h else f"{mm}m"
    if style == "de_short":  # Apple de_DE .short / Duration .abbreviated
        return f"{h} Std., {mm} Min." if h else f"{mm} Min."
    if style == "de_abbr":   # Apple de_DE .abbreviated
        return f"{h}h {mm}min" if h else f"{mm}min"
    if style == "en_android":
        return f"{h} hr {mm} min" if h else f"{mm} min"
    if style == "de_android":
        return f"{h} Std. {mm} Min." if h else f"{mm} Min."
    raise ValueError(style)

def ios(lang, dark, style, name):
    bg = (0, 0, 0) if dark else (242, 242, 247)
    card = (28, 28, 30) if dark else (255, 255, 255)
    ink = (255, 255, 255) if dark else (0, 0, 0)
    grey = (142, 142, 147)
    blue = (10, 132, 255) if dark else (0, 122, 255)
    L = dict(en=dict(back="Screen Time", week="Week", day="Day", hdr="SCREEN TIME", avg="Daily Average",
                     delta="12% from last week", total="Total Screen Time", upd="Updated today at 09:41",
                     most="MOST USED", showcat="Show Categories", pick="PICKUPS", notif="NOTIFICATIONS",
                     davg="Daily Average", days=list("SMTWTFS"), dev="iPhone"),
             de=dict(back="Bildschirmzeit", week="Woche", day="Tag", hdr="BILDSCHIRMZEIT", avg="Durchschnitt/Tag",
                     delta="12 % mehr als letzte Woche", total="Bildschirmzeit gesamt", upd="Heute um 09:41 aktualisiert",
                     most="MEISTGENUTZT", showcat="Kategorien einblenden", pick="AKTIVIERUNGEN", notif="MITTEILUNGEN",
                     davg="Durchschnitt/Tag", days=list("MDMDFSS"), dev="iPhone"))[lang]
    im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
    d.text((90, 50), "9:41", font=sf(52, "Semibold"), fill=ink)
    d.rounded_rectangle((1010, 62, 1110, 104), 12, outline=ink, width=4)
    d.text((40, 190), "‹ " + L["back"], font=sf(52), fill=blue)
    d.text((W - 240, 190), L["dev"], font=sf(52), fill=blue)
    # segmented control
    d.rounded_rectangle((48, 300, W - 48, 390), 26, fill=(44, 44, 46) if dark else (227, 227, 232))
    d.rounded_rectangle((54, 306, W // 2, 384), 22, fill=(99, 99, 102) if dark else (255, 255, 255))
    d.text((W // 4, 345), L["week"], font=sf(44, "Semibold"), fill=ink, anchor="mm")
    d.text((3 * W // 4, 345), L["day"], font=sf(44), fill=ink, anchor="mm")
    d.text((60, 450), L["hdr"], font=sf(38), fill=grey)
    d.rounded_rectangle((48, 510, W - 48, 1420), 36, fill=card)
    d.text((96, 550), L["avg"], font=sf(42), fill=grey)
    d.text((96, 600), fmt(AVG, style), font=sf(104, "Bold"), fill=ink)
    d.text((96, 716), "↑ " + L["delta"], font=sf(34), fill=grey)
    # bar chart
    x0, yb, bw, gap = 120, 1180, 88, 52
    mx = 360
    for i, m in enumerate(DAYS_MIN):
        x = x0 + i * (bw + gap); hgt = int(m / mx * 420)
        d.rounded_rectangle((x, yb - hgt, x + bw, yb), 10, fill=(0, 122, 255))
        d.rectangle((x, yb - int(hgt * .35), x + bw, yb), fill=(52, 199, 89))  # category colour split
        d.text((x + bw // 2, yb + 20), L["days"][i], font=sf(36), fill=grey, anchor="ma")
    for frac, lab in [(1.0, "6h" if lang == "en" else "6 Std."), (0.5, "3h" if lang == "en" else "3 Std.")]:
        y = yb - int(frac * 6 * 60 / mx * 420)
        d.line((x0, y, x0 + 7 * (bw + gap), y), fill=grey, width=2)
        d.text((x0 + 7 * (bw + gap) + 6, y - 20), lab, font=sf(30), fill=grey)
    yavg = yb - int(AVG / mx * 420)
    for xx in range(x0, x0 + 7 * (bw + gap), 24):
        d.line((xx, yavg, xx + 12, yavg), fill=(52, 199, 89), width=4)
    d.line((96, 1290, W - 96, 1290), fill=(56, 56, 58) if dark else (220, 220, 225), width=2)
    d.text((96, 1320), L["total"], font=sf(42), fill=ink)
    d.text((W - 96, 1320), fmt(TOTAL, style), font=sf(42), fill=grey, anchor="ra")
    d.text((60, 1440), L["upd"], font=sf(34), fill=grey)
    # most used
    d.text((60, 1520), L["most"], font=sf(38), fill=grey)
    d.text((W - 60, 1520), L["showcat"], font=sf(38), fill=blue, anchor="ra")
    d.rounded_rectangle((48, 1580, W - 48, 1580 + 150 * len(APPS)), 36, fill=card)
    for i, (a, m, col) in enumerate(APPS):
        y = 1580 + 150 * i
        d.rounded_rectangle((90, y + 30, 180, y + 120), 20, fill=col)
        d.text((210, y + 28), a, font=sf(44), fill=ink)
        d.rounded_rectangle((210, y + 92, 210 + int(m / 432 * 560), y + 108), 8, fill=(0, 122, 255))
        d.text((210 + int(m / 432 * 560) + 20, y + 80), fmt(m, style), font=sf(34), fill=grey)
        d.text((W - 90, y + 60), "›", font=sf(52), fill=grey, anchor="rm")
    im.save(os.path.join(OUT, name + ".png"))
    # page 2 (after scrolling): pickups + notifications
    im2 = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im2)
    d.text((90, 50), "9:41", font=sf(52, "Semibold"), fill=ink)
    d.text((40, 190), "‹ " + L["back"], font=sf(52), fill=blue)
    y = 400
    d.text((60, y), L["pick"], font=sf(38), fill=grey)
    d.rounded_rectangle((48, y + 60, W - 48, y + 260), 36, fill=card)
    d.text((96, y + 90), L["davg"], font=sf(36), fill=grey)
    d.text((96, y + 130), str(PICKUPS), font=sf(72, "Bold"), fill=ink)
    y2 = y + 340
    d.text((60, y2), L["notif"], font=sf(38), fill=grey)
    d.rounded_rectangle((48, y2 + 60, W - 48, y2 + 260), 36, fill=card)
    d.text((96, y2 + 90), L["davg"], font=sf(36), fill=grey)
    d.text((96, y2 + 130), str(NOTIFS), font=sf(72, "Bold"), fill=ink)
    im2.save(os.path.join(OUT, name + "_p2.png"))
    json.dump(dict(kind="ios_week_p2", lang=lang, dark=dark, pickups=PICKUPS, notifications=NOTIFS, duration_strings=[]),
              open(os.path.join(OUT, name + "_p2.json"), "w"))
    gt = dict(kind="ios_week", lang=lang, dark=dark, style=style, daily_avg_min=AVG, total_min=TOTAL,
              apps={a: m for a, m, _ in APPS},
              duration_strings=[fmt(AVG, style), fmt(TOTAL, style)] + [fmt(m, style) for _, m, _ in APPS])
    json.dump(gt, open(os.path.join(OUT, name + ".json"), "w"), ensure_ascii=False)

def android(lang, dark, style, name):
    Wa, Ha = 1080, 2400
    bg = (18, 18, 20) if dark else (247, 242, 250)
    ink = (230, 225, 229) if dark else (28, 27, 31)
    grey = (160, 156, 165) if dark else (96, 93, 102)
    F = lambda s, b=False: ImageFont.truetype(ARIALB if b else ARIAL, s)
    L = dict(en=dict(title="Digital Wellbeing & parental controls", today="Today", st="Screen time",
                     unl="Unlocks", notif="Notifications", dash="Dashboard"),
             de=dict(title="Digital Wellbeing & Jugendschutz", today="Heute", st="Bildschirmzeit",
                     unl="Entsperrungen", notif="Benachrichtigungen", dash="Dashboard"))[lang]
    today = 238; apps = [("Instagram", 72), ("YouTube", 55), ("WhatsApp", 41), ("Chrome", 33), ("TikTok", 21), ("Gmail", 16)]
    im = Image.new("RGB", (Wa, Ha), bg); d = ImageDraw.Draw(im)
    d.text((60, 40), "10:24", font=F(40), fill=ink)
    d.text((60, 200), L["title"], font=F(64), fill=ink)
    cx, cy, r = Wa // 2, 820, 330
    cols = [(225, 48, 108), (255, 0, 0), (37, 211, 102), (66, 133, 244), (90, 90, 90), (234, 67, 53)]
    a0 = -90
    for (a, m), c in zip(apps, cols):
        a1 = a0 + m / today * 360
        d.arc((cx - r, cy - r, cx + r, cy + r), a0, a1 - 1.5, fill=c, width=48); a0 = a1
    d.arc((cx - r, cy - r, cx + r, cy + r), a0, 270, fill=(70, 70, 75) if dark else (200, 200, 205), width=48)
    d.text((cx, cy - 50), L["today"], font=F(44), fill=grey, anchor="mm")
    d.text((cx, cy + 30), fmt(today, style), font=F(80, True), fill=ink, anchor="mm")
    d.text((90, 1220), "64", font=F(56, True), fill=ink); d.text((90, 1290), L["unl"], font=F(38), fill=grey)
    d.text((570, 1220), "143", font=F(56, True), fill=ink); d.text((570, 1290), L["notif"], font=F(38), fill=grey)
    d.text((90, 1400), L["dash"], font=F(46, True), fill=ink)
    for i, (a, m) in enumerate(apps):
        yy = 1490 + i * 140
        d.ellipse((90, yy, 180, yy + 90), fill=cols[i])
        d.text((220, yy + 4), a, font=F(46), fill=ink)
        d.text((220, yy + 58), fmt(m, style), font=F(36), fill=grey)
    gt = dict(kind="android_day", lang=lang, dark=dark, style=style, today_min=today, apps=dict(apps),
              unlocks=64, notifications=143, duration_strings=[fmt(today, style)] + [fmt(m, style) for _, m in apps])
    im.save(os.path.join(OUT, name + ".png")); json.dump(gt, open(os.path.join(OUT, name + ".json"), "w"), ensure_ascii=False)

def degrade_jpeg(name, scale=0.5, q=55):
    im = Image.open(os.path.join(OUT, name + ".png"))
    im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    im.save(os.path.join(OUT, name + "__jpeg.jpg"), quality=q)
    gt = json.load(open(os.path.join(OUT, name + ".json"))); json.dump(gt, open(os.path.join(OUT, name + "__jpeg.json"), "w"), ensure_ascii=False)

def degrade_camera(name, seed=1, phone_frac=0.55, blur=1.6, glare=0.35, moire=0.10, out_w=1920, out_h=1080, tag="cam"):
    """Simulate a webcam frame of a phone held up: brightness boost, moire, perspective, blur, glare, noise."""
    rnd = random.Random(seed)
    src = Image.open(os.path.join(OUT, name + ".png")).convert("RGB")
    a = np.asarray(src).astype(np.float32)
    # emissive display look + moire (sub-pixel beat pattern)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    pattern = np.sin((xx * 0.93 + yy * 0.37) * 0.9) * np.sin((xx * 0.21 - yy * 0.88) * 0.75)
    a = a * (1 - moire / 2) + moire * 127 * (pattern[..., None] + 1) / 2 * 1.0
    a = np.clip(a * 0.92 + 10, 0, 255)
    phone = Image.fromarray(a.astype(np.uint8))
    # place in frame with perspective (phone tilted)
    ph = int(out_h * phone_frac * 1.6); pw = int(ph * src.width / src.height)
    phone = phone.resize((pw, ph), Image.LANCZOS)
    frame = Image.new("RGB", (out_w, out_h), (rnd.randint(60, 90),) * 3)
    # perspective: map phone corners to a slightly skewed quad
    ox, oy = (out_w - pw) // 2, (out_h - ph) // 2
    dx = int(pw * 0.06)
    quad = [(ox + dx, oy), (ox + pw - dx // 3, oy + int(ph * 0.03)), (ox + pw, oy + ph), (ox, oy + ph - int(ph * 0.02))]
    def coeffs(pa, pb):
        A = []
        for (x, y), (X, Y) in zip(pa, pb):
            A.append([x, y, 1, 0, 0, 0, -X * x, -X * y]); A.append([0, 0, 0, x, y, 1, -Y * x, -Y * y])
        A = np.array(A, dtype=float); B = np.array(pb, dtype=float).reshape(8)
        return np.linalg.solve(A, B)
    src_quad = [(0, 0), (pw, 0), (pw, ph), (0, ph)]
    c = coeffs([(x - 0, y - 0) for x, y in quad], src_quad)
    big = phone.transform((out_w, out_h), Image.PERSPECTIVE, tuple(c), Image.BICUBIC)
    mask = Image.new("L", phone.size, 255).transform((out_w, out_h), Image.PERSPECTIVE, tuple(c), Image.BICUBIC)
    frame.paste(big, (0, 0), mask)
    frame = frame.filter(ImageFilter.GaussianBlur(blur))
    f = np.asarray(frame).astype(np.float32)
    # glare blob
    gy, gx = np.mgrid[0:out_h, 0:out_w]
    cxg, cyg = out_w * 0.58, out_h * 0.35
    g = np.exp(-(((gx - cxg) / (out_w * 0.12)) ** 2 + ((gy - cyg) / (out_h * 0.18)) ** 2))
    f = f + glare * 255 * g[..., None]
    f = f + np.random.default_rng(seed).normal(0, 6, f.shape)
    out = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))
    out.save(os.path.join(OUT, f"{name}__{tag}.jpg"), quality=80)
    gt = json.load(open(os.path.join(OUT, name + ".json"))); json.dump(gt, open(os.path.join(OUT, f"{name}__{tag}.json"), "w"), ensure_ascii=False)

if __name__ == "__main__":
    ios("en", False, "en_ios", "ios_en_light")
    ios("en", True, "en_ios", "ios_en_dark")
    ios("de", False, "de_short", "ios_de_light_short")
    ios("de", True, "de_abbr", "ios_de_dark_abbr")
    android("en", False, "en_android", "android_en_light")
    android("de", True, "de_android", "android_de_dark")
    for n in ["ios_en_light", "ios_de_light_short", "ios_de_dark_abbr", "android_de_dark"]:
        degrade_jpeg(n)
    for n in ["ios_en_light", "ios_de_dark_abbr", "android_de_dark"]:
        degrade_camera(n, tag="cam_good", phone_frac=0.62, blur=1.0, glare=0.15, moire=0.06)
        degrade_camera(n, tag="cam_bad", phone_frac=0.42, blur=2.2, glare=0.45, moire=0.14, seed=7)
    print(sorted(os.listdir(OUT)))
