#!/usr/bin/env python3
"""Build synthetic `dumpsys usagestats file 0 daily` text in the exact AOSP 17 layout
(UserUsageStatsService.dumpFileDetails/printIntervalStats/printEvent, IndentingPrintWriter "  ",
printPair = 'key=value ', printHexPair = 'flags=0x0 ').  Times: Europe/Vienna, Dec 2026 (UTC+1)."""
import sys
from datetime import datetime
from zoneinfo import ZoneInfo
TZ = ZoneInfo("Europe/Vienna")
def ms(s):  # 'YYYY-MM-DD HH:MM:SS' local
    return int(datetime.strptime(s, "%Y-%m-%d %H:%M:%S").replace(tzinfo=TZ).timestamp() * 1000)
IND = "  "
def ev(t, typ, pkg, cls=None, inst=None, troot=None, chan=None, extras=None):
    s = f"time={ms(t)} type={typ} package={pkg} "
    if cls: s += f"class={cls} "
    if inst is not None: s += f"instanceId={inst} "
    if troot: s += f"taskRootPackage={troot} taskRootClass={troot}.Main "
    if chan: s += f"channelId={chan} "
    if extras: s += extras          # Bundle.toString(), no trailing space (as in AOSP)
    s += "flags=0x0 "
    return s
def file_block(begin, end, pkgs, aggs, events, lvl=0):
    out = [IND*lvl + f"file={ms(begin)}"]
    out.append(IND*(lvl+1) + f"beginTime={ms(begin)} endTime={ms(end)} ")
    out.append(IND*(lvl+2) + "packages")
    for p, used, launches in pkgs:
        out.append(IND*(lvl+3) + f"package={p} totalTimeUsed={used} lastTimeUsed={ms(end)-5000} totalTimeVisible={used+1000} "
                   f"lastTimeVisible={ms(end)-5000} lastTimeComponentUsed=0 totalTimeFS=0 lastTimeFS=0 appLaunchCount={launches} ")
    out.append("")
    out.append(IND*(lvl+2) + "ChooserCounts")
    for p, _, _ in pkgs:
        out.append(IND*(lvl+3) + f"package={p} ")
    out.append(IND*(lvl+2) + "configurations")
    out.append(IND*(lvl+3) + "config=en-rAT-ldltr-sw411dp-w411dp-h842dp-normal-long-notround-lowdr-nowidecg-port-notnight-420dpi-finger-keysexposed-qwerty-navhidden-nonav-v37 totalTime=3600000 lastTime=0 count=1 ")
    out.append(IND*(lvl+2) + "event aggregations")
    for a in aggs:
        out.append(IND*(lvl+3) + a)
    out.append(IND*(lvl+2) + "events")
    for e in events:
        out.append(IND*(lvl+3) + e)
    out.append("")
    return out

W, IG, YT, L = "com.whatsapp", "com.instagram.android", "com.google.android.youtube", "com.google.android.apps.nexuslauncher"
f1 = file_block("2026-12-07 00:00:00", "2026-12-08 00:00:00",
    [(W, 600000, 1), (IG, 1200000, 1), (YT, 599999, 1)],
    ["screen-interactive: 2x for 2407000", "keyguard-hidden: 2x for 0"],
    [ev("2026-12-07 08:00:00", "SCREEN_INTERACTIVE", "android"),
     ev("2026-12-07 08:00:02", "KEYGUARD_HIDDEN", "android"),
     ev("2026-12-07 08:00:03", "ACTIVITY_RESUMED", L, L+".NexusLauncherActivity", 7, troot=L),
     ev("2026-12-07 08:00:05", "ACTIVITY_PAUSED", L, L+".NexusLauncherActivity", 7, troot=L),
     ev("2026-12-07 08:00:05", "ACTIVITY_RESUMED", W, W+".HomeActivity", 11, troot=W),
     ev("2026-12-07 08:05:00", "USER_INTERACTION", W, extras="Bundle[{android.app.usage.extra.EVENT_CATEGORY=chat, android.app.usage.extra.EVENT_ACTION=send}]"),
     ev("2026-12-07 08:10:05", "ACTIVITY_PAUSED", W, W+".HomeActivity", 11, troot=W),
     ev("2026-12-07 08:10:05", "ACTIVITY_RESUMED", IG, IG+".MainActivity", 12, troot=IG),
     ev("2026-12-07 08:10:06", "ACTIVITY_STOPPED", W, W+".HomeActivity", 11, troot=W),
     ev("2026-12-07 08:30:05", "ACTIVITY_PAUSED", IG, IG+".MainActivity", 12, troot=IG),
     ev("2026-12-07 08:30:07", "SCREEN_NON_INTERACTIVE", "android"),
     ev("2026-12-07 09:00:00", "NOTIFICATION_INTERRUPTION", W, chan="individual_chat_defaults_3"),
     ev("2026-12-07 09:00:30", "NOTIFICATION_SEEN", W),
     ev("2026-12-07 23:50:00", "SCREEN_INTERACTIVE", "android"),
     ev("2026-12-07 23:50:01", "KEYGUARD_HIDDEN", "android"),
     ev("2026-12-07 23:50:05", "ACTIVITY_RESUMED", YT, YT+".WatchWhileActivity", 13, troot=YT),
     ev("2026-12-07 23:59:59", "END_OF_DAY", YT)])          # QPR2 midnight rollover: END_OF_DAY at midnight-1ms (rounded here)
f2 = file_block("2026-12-08 00:00:00", "2026-12-08 21:00:00",
    [(YT, 1205000, 0), (W, 120000, 1)],
    ["screen-interactive: 2x for 1325000"],
    [ev("2026-12-08 00:00:00", "ACTIVITY_RESUMED", YT, None, 13),   # synthesized resume at midnight
     ev("2026-12-08 00:20:05", "ACTIVITY_PAUSED", YT, YT+".WatchWhileActivity", 13, troot=YT),
     ev("2026-12-08 00:20:10", "SCREEN_NON_INTERACTIVE", "android"),
     ev("2026-12-08 07:00:00", "NOTIFICATION_INTERRUPTION", W, chan="individual_chat_defaults_3"),
     ev("2026-12-08 07:00:01", "NOTIFICATION_INTERRUPTION", IG, chan="ig_direct"),
     ev("2026-12-08 12:00:00", "SCREEN_INTERACTIVE", "android"),
     ev("2026-12-08 12:00:01", "KEYGUARD_HIDDEN", "android"),
     ev("2026-12-08 12:00:02", "ACTIVITY_RESUMED", W, W+".HomeActivity", 21, troot=W),
     ev("2026-12-08 12:02:02", "ACTIVITY_PAUSED", W, W+".HomeActivity", 21, troot=W),
     ev("2026-12-08 12:02:02", "ACTIVITY_RESUMED", IG, IG+".MainActivity", 22, troot=IG),
     ev("2026-12-08 12:05:00", "DEVICE_SHUTDOWN", "android"),      # IG session open -> dropped
     ev("2026-12-08 12:06:00", "DEVICE_STARTUP", "android")])
mode = sys.argv[1] if len(sys.argv) > 1 else "daily"
if mode == "daily":          # adb shell dumpsys usagestats file 0 daily
    print("\n".join(f1 + f2))
elif mode == "all":          # adb shell dumpsys usagestats file   (all users, all intervals)
    out = ["user=0", IND + "interval=daily"] + [IND*2 + l if l else l for l in f1 + f2]
    out += [IND + "interval=weekly"] + [IND*2 + l if l else l for l in file_block("2026-11-30 00:00:00", "2026-12-08 21:00:00", [(W, 720000, 2), (IG, 1200000, 2)], [], [])]
    out += ["user=10", IND + "interval=daily"] + [IND*2 + l if l else l for l in file_block("2026-12-08 00:00:00", "2026-12-08 21:00:00", [("com.work.app", 99, 1)], [], [ev("2026-12-08 10:00:00", "ACTIVITY_RESUMED", "com.work.app", "com.work.app.A", 99), ev("2026-12-08 10:10:00", "ACTIVITY_PAUSED", "com.work.app", "com.work.app.A", 99)])]
    print("\n".join(out))
