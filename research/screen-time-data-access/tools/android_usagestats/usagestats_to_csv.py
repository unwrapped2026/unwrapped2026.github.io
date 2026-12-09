#!/usr/bin/env python3
"""Turn Android `dumpsys usagestats` text into CSV tables (stdlib only, Python 3.9+).

Accepted input (format of AOSP UserUsageStatsService.printIntervalStats, Android 10-17):
  adb shell dumpsys -t 120 usagestats file 0 daily   > daily.txt   (raw epoch-ms times, events included)
  adb shell dumpsys -t 120 usagestats file 0         > all.txt     (all intervals; has interval= lines)
  adb shell dumpsys usagestats --checkin                          (same layout, daily only; HAS SIDE EFFECTS)
  adb shell dumpsys usagestats -c                                 ("Last 24 hour events" in epoch ms)
Pretty default output (dates in quotes) is NOT supported: use `file` or `-c`.

Usage: python3 -I usagestats_to_csv.py INPUT.txt OUTDIR [--tz Europe/Vienna] [--user 0]

Writes: events.csv, package_totals.csv, event_aggregations.csv, daily_apps.csv, daily_device.csv
Daily tables are computed from raw events (local calendar days in --tz):
  fg_minutes   = union of ACTIVITY_RESUMED..PAUSED/STOPPED intervals per package,
                 force-closed at SCREEN_NON_INTERACTIVE / END_OF_DAY; sessions still open at
                 DEVICE_SHUTDOWN are dropped (Android docs: closing time unknown)
  opens        = ACTIVITY_RESUMED where the package differs from the last paused package
                 (same rule AOSP uses for appLaunchCount)
  notifications= NOTIFICATION_INTERRUPTION events (interruptive notifications only)
  screen_on_minutes / screen_on_count = SCREEN_INTERACTIVE..SCREEN_NON_INTERACTIVE
  unlocks      = KEYGUARD_HIDDEN events (approximate)
"""
import argparse, csv, os, re, sys
from collections import defaultdict
from datetime import datetime, timedelta
try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    sys.exit("Python 3.9+ needed (zoneinfo)")

KV = re.compile(r'(?:(?<=\s)|^)([A-Za-z]+)=(\S*)')
AGG = re.compile(r'^(screen-interactive|screen-non-interactive|keyguard-shown|keyguard-hidden): (\d+)x for (\d+)')
EVENT_KEYS = ["time", "type", "package", "class", "instanceId", "taskRootPackage",
              "taskRootClass", "channelId", "shortcutId", "standbyBucket", "reason", "config"]
PKG_KEYS = ["package", "totalTimeUsed", "lastTimeUsed", "totalTimeVisible", "lastTimeVisible",
            "lastTimeComponentUsed", "totalTimeFS", "lastTimeFS", "appLaunchCount"]
LAUNCHERS = {"com.google.android.apps.nexuslauncher", "com.android.launcher3",
             "com.sec.android.app.launcher", "com.miui.home", "com.mi.android.globallauncher",
             "net.oneplus.launcher", "com.oppo.launcher", "com.huawei.android.launcher",
             "com.motorola.launcher3", "com.nothing.launcher", "com.android.systemui"}


def parse(path, want_user):
    events, pkgs, aggs = [], [], []
    user, interval, fname, section = None, None, None, None
    begin = end = None
    n_users = set()
    data = open(path, "rb").read()
    # Windows PowerShell 5.1 `>` writes UTF-16 with BOM; adb itself writes UTF-8
    enc = "utf-16" if data[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
    for raw in data.decode(enc, errors="replace").splitlines():
        line = raw.strip()
        if not line:
            continue
        m = re.match(r'^user=(\d+)', line)
        if m:
            user = int(m.group(1)); n_users.add(user); continue
        if line.startswith("interval="):
            interval = line.split("=", 1)[1].strip(); continue
        if line.startswith("file="):
            fname = line.split("=", 1)[1].strip(); continue
        if line.startswith("beginTime=") or line.startswith("Last 24 hour events"):
            kv = dict(KV.findall(line.replace("(", " ").replace(")", " ")))
            begin, end = kv.get("beginTime"), kv.get("endTime")
            section = "events" if line.startswith("Last 24") else None
            continue
        if line in ("packages", "ChooserCounts", "configurations", "event aggregations", "events"):
            section = line; continue
        if line.startswith("In-memory "):
            section = None; continue   # in-memory blocks in -c output carry no events
        if want_user is not None and user is not None and user != want_user:
            continue
        ctx = {"user": user if user is not None else want_user, "interval": interval or "",
               "file": fname or "", "beginTime": begin or "", "endTime": end or ""}
        if section == "events" and line.startswith("time="):
            kv = dict(KV.findall(line))
            if not kv.get("time", "").isdigit():
                sys.exit("Event times are not epoch ms: use `dumpsys usagestats file ...` or `-c`.")
            row = dict(ctx); row.update({k: kv.get(k, "") for k in EVENT_KEYS})
            events.append(row)
        elif section == "packages" and line.startswith("package="):
            kv = dict(KV.findall(line))
            row = dict(ctx); row.update({k: kv.get(k, "") for k in PKG_KEYS})
            pkgs.append(row)
        elif section == "event aggregations":
            m = AGG.match(line)
            if m:
                row = dict(ctx); row.update({"name": m.group(1), "count": m.group(2), "duration_ms": m.group(3)})
                aggs.append(row)
    # de-duplicate events (the same daily file can appear twice if two dumps were concatenated)
    seen, uniq = set(), []
    for e in events:
        k = (e["user"], e["time"], e["type"], e["package"], e["class"], e["instanceId"])
        if k not in seen:
            seen.add(k); uniq.append(e)
    uniq.sort(key=lambda e: int(e["time"]))
    return uniq, pkgs, aggs, n_users


def split_by_day(start, end, tz, add):
    """Distribute [start,end) ms over local calendar days via add(date_str, ms)."""
    while start < end:
        d = datetime.fromtimestamp(start / 1000, tz)
        nxt = int((datetime(d.year, d.month, d.day) + timedelta(days=1)).replace(tzinfo=tz).timestamp() * 1000)
        stop = min(end, nxt)
        add(d.strftime("%Y-%m-%d"), stop - start)
        start = stop


def union_ms(intervals):
    out = []
    for s, e in sorted(intervals):
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out


def compute(events, tz):
    open_act = {}                       # (pkg, instanceId or class) -> start ms
    app_iv = defaultdict(list)          # pkg -> [(s,e)]
    screen_iv, screen_start = [], None
    opens = defaultdict(int); notifs = defaultdict(int); unlocks = defaultdict(int)
    screen_cnt = defaultdict(int); dropped = 0; last_bg = None
    rolled = set()                      # packages closed by END_OF_DAY (next RESUMED continues, not an open)
    last_t = int(events[-1]["time"]) if events else 0
    day = lambda t: datetime.fromtimestamp(t / 1000, tz).strftime("%Y-%m-%d")

    def close_all(t, keep=True):
        nonlocal dropped
        for (pkg, _), s in list(open_act.items()):
            if keep and t > s:
                app_iv[pkg].append((s, t))
            elif not keep:
                dropped += 1
        open_act.clear()

    for e in events:
        t, typ, pkg = int(e["time"]), e["type"], e["package"]
        key = (pkg, e["instanceId"] or e["class"])
        if typ == "ACTIVITY_RESUMED":
            if pkg in rolled:
                rolled.discard(pkg)
            elif pkg != last_bg:
                opens[(day(t), pkg)] += 1
            open_act.setdefault(key, t)
        elif typ in ("ACTIVITY_PAUSED", "ACTIVITY_STOPPED"):
            if typ == "ACTIVITY_PAUSED":
                last_bg = pkg
            s = open_act.pop(key, None)
            if s is not None and t > s:
                app_iv[pkg].append((s, t))
        elif typ == "END_OF_DAY":
            rolled.add(pkg)
            for k in [k for k in open_act if k[0] == pkg]:
                s = open_act.pop(k)
                if t > s:
                    app_iv[pkg].append((s, t))
        elif typ == "SCREEN_INTERACTIVE":
            screen_start = t; screen_cnt[day(t)] += 1
        elif typ == "SCREEN_NON_INTERACTIVE":
            if screen_start is not None and t > screen_start:
                screen_iv.append((screen_start, t))
            screen_start = None
            close_all(t, keep=True)
        elif typ == "DEVICE_SHUTDOWN":
            screen_start = None
            close_all(t, keep=False)
        elif typ == "KEYGUARD_HIDDEN":
            unlocks[day(t)] += 1
        elif typ == "NOTIFICATION_INTERRUPTION":
            notifs[(day(t), pkg)] += 1
    # still open at end of data: close at last event time (conservative)
    close_all(last_t, keep=True)
    if screen_start is not None and last_t > screen_start:
        screen_iv.append((screen_start, last_t))

    fg = defaultdict(int)
    for pkg, ivs in app_iv.items():
        for s, e in union_ms(ivs):
            split_by_day(s, e, tz, lambda d, ms, p=pkg: fg.__setitem__((d, p), fg[(d, p)] + ms))
    scr = defaultdict(int)
    for s, e in union_ms(screen_iv):
        split_by_day(s, e, tz, lambda d, ms: scr.__setitem__(d, scr[d] + ms))
    return fg, opens, notifs, scr, screen_cnt, unlocks, dropped


def write(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=header, extrasaction="ignore")
        w.writeheader(); w.writerows(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input"); ap.add_argument("outdir")
    ap.add_argument("--tz", default=None, help="IANA zone of the phone, e.g. Europe/Vienna (default: this computer's)")
    ap.add_argument("--user", type=int, default=0, help="Android user id to keep (default 0; work/clone profiles are other ids)")
    a = ap.parse_args()
    tz = ZoneInfo(a.tz) if a.tz else datetime.now().astimezone().tzinfo
    events, pkgs, aggs, users = parse(a.input, a.user)
    os.makedirs(a.outdir, exist_ok=True)
    ctx = ["user", "interval", "file", "beginTime", "endTime"]
    for e in events:
        e["local_time"] = datetime.fromtimestamp(int(e["time"]) / 1000, tz).isoformat(timespec="seconds")
    write(os.path.join(a.outdir, "events.csv"), ctx + ["local_time"] + EVENT_KEYS, events)
    write(os.path.join(a.outdir, "package_totals.csv"), ctx + PKG_KEYS, pkgs)
    write(os.path.join(a.outdir, "event_aggregations.csv"), ctx + ["name", "count", "duration_ms"], aggs)
    fg, opens, notifs, scr, scnt, unl, dropped = compute(events, tz)
    keys = sorted(set(fg) | set(opens) | set(notifs))
    write(os.path.join(a.outdir, "daily_apps.csv"),
          ["date", "package", "fg_minutes", "opens", "notifications", "launcher_or_systemui"],
          [{"date": d, "package": p, "fg_minutes": round(fg.get((d, p), 0) / 60000, 2),
            "opens": opens.get((d, p), 0), "notifications": notifs.get((d, p), 0),
            "launcher_or_systemui": "yes" if p in LAUNCHERS else "no"} for d, p in keys])
    days = sorted(set(scr) | set(scnt) | set(unl) | {d for d, _ in keys})
    write(os.path.join(a.outdir, "daily_device.csv"),
          ["date", "screen_on_minutes", "screen_on_count", "unlocks", "notifications", "app_fg_minutes_excl_launcher"],
          [{"date": d, "screen_on_minutes": round(scr.get(d, 0) / 60000, 2), "screen_on_count": scnt.get(d, 0),
            "unlocks": unl.get(d, 0), "notifications": sum(v for (dd, _), v in notifs.items() if dd == d),
            "app_fg_minutes_excl_launcher": round(sum(v for (dd, p), v in fg.items() if dd == d and p not in LAUNCHERS) / 60000, 2)}
           for d in days])
    print(f"events={len(events)} package_rows={len(pkgs)} aggregation_rows={len(aggs)} "
          f"users_seen={sorted(users) or ['(none listed)']} kept_user={a.user} dropped_open_at_shutdown={dropped}")
    if events:
        print(f"event range: {events[0]['local_time']} .. {events[-1]['local_time']}")


if __name__ == "__main__":
    main()
