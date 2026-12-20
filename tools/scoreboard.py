#!/usr/bin/env python3
"""Weekly scoreboard for OPERATING_PLAN.md.

Reads the four files in tracking/ and prints one week (Monday to Sunday) against the targets:
deep hours, days logged, start delay, unbroken blocks, interruptions, on-time deliverables,
interview consistency, the best start hour, and the level-up or deload call.

    python tools/scoreboard.py                     # the week that contains today
    python tools/scoreboard.py --week 2026-12-21   # any date inside the week you want
    python tools/scoreboard.py --root other/folder # a folder that holds a tracking/ folder
"""
import argparse
import csv
import datetime as dt
import pathlib
import statistics

ROOT = pathlib.Path(__file__).resolve().parent.parent
TARGET_HOURS = 20
TARGET_WEEKDAY_HOURS = 16
TARGET_DELAY = 10
TARGET_ON_TIME = 0.9
DAY = dt.timedelta(days=1)


def read(path):
    if not path.exists():
        return []
    with open(path, newline="") as f:
        return [r for r in csv.DictReader(f) if any((v or "").strip() for v in r.values())]


def date(s):
    return dt.date.fromisoformat(s.strip())


def num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return 0.0


def clock(hhmm):
    h, m = hhmm.strip().split(":")
    return int(h) * 60 + int(m)


def week_of(d):
    start = d - dt.timedelta(days=d.weekday())
    return start, start + 6 * DAY


def week_deep(log, start, end):
    rows = [r for r in log if start <= date(r["date"]) <= end]
    total = sum(num(r["deep_minutes"]) for r in rows) / 60
    weekday = sum(num(r["deep_minutes"]) for r in rows if date(r["date"]).weekday() < 5) / 60
    return rows, total, weekday


def on_time(deliverables, start, end, today):
    due = [r for r in deliverables if r.get("due", "").strip() and start <= date(r["due"]) <= min(end, today)]
    ok = [r for r in due if r.get("done", "").strip() and date(r["done"]) <= date(r["due"])]
    late = [r for r in due if r.get("done", "").strip() and date(r["done"]) > date(r["due"])]
    missing = [r for r in due if not r.get("done", "").strip()]
    rate = len(ok) / len(due) if due else None
    return rate, ok, late, missing


def consistency(bank, attempts, end):
    """A question is consistent when its last 3 attempt days (up to `end`) all scored 2 or 3."""
    ids = [q["id"].strip() for q in bank if q.get("date_added", "").strip() and date(q["date_added"]) <= end]
    by_q = {}
    for a in attempts:
        if date(a["date"]) <= end:
            by_q.setdefault(a["question_id"].strip(), {})[date(a["date"])] = num(a["score"])  # last attempt of the day wins
    good = []
    for q in ids:
        days = sorted(by_q.get(q, {}).items())[-3:]
        if len(days) == 3 and all(score >= 2 for _, score in days):
            good.append(q)
    return good, ids


def compute(root, any_day, today):
    t = pathlib.Path(root) / "tracking"
    log = read(t / "deep_work_log.csv")
    deliverables = read(t / "deliverables.csv")
    bank = read(t / "interview_bank.csv")
    attempts = read(t / "interview_log.csv")
    start, end = week_of(any_day)
    rows, total, weekday = week_deep(log, start, end)
    per_day = {}
    for r in log:
        per_day[date(r["date"])] = per_day.get(date(r["date"]), 0) + num(r["deep_minutes"])
    first = min(per_day) if per_day else None

    days = []
    for i in range(7):
        d = start + i * DAY
        blocks = [r for r in rows if date(r["date"]) == d]
        focus = [num(r["focus"]) for r in blocks if r.get("focus", "").strip()]
        days.append(dict(day=d, deep=sum(num(r["deep_minutes"]) for r in blocks), blocks=len(blocks),
                         focus=statistics.mean(focus) if focus else None,
                         work=sorted({r["work"].strip() for r in blocks if r.get("work", "").strip()})))

    # never miss twice: two empty days in a row, counted from the first logged day, up to today
    missed = []
    if first:
        last = today if per_day.get(today, 0) > 0 else today - DAY  # today counts once it has a log
        d = max(start, first + DAY)
        while d <= min(end, last):
            if per_day.get(d, 0) <= 0 and per_day.get(d - DAY, 0) <= 0 and d - DAY >= first:
                missed.append(d)
            d += DAY
    streak, d = 0, min(end, today)
    while per_day.get(d, 0) > 0:
        streak, d = streak + 1, d - DAY

    delays = [clock(r["actual_start"]) - clock(r["planned_start"]) for r in rows
              if r.get("actual_start", "").strip() and r.get("planned_start", "").strip()]
    unbroken = [num(r["deep_minutes"]) for r in rows if r.get("interruptions", "").strip() and num(r["interruptions"]) == 0]
    interruptions = sum(num(r["interruptions"]) for r in rows)
    with_output = [r for r in rows if num(r["deep_minutes"]) > 0 and r.get("output", "").strip()]
    deep_blocks = [r for r in rows if num(r["deep_minutes"]) > 0]

    rate, ok, late, missing = on_time(deliverables, start, end, today)
    overdue = [r for r in deliverables if r.get("due", "").strip() and not r.get("done", "").strip()
               and date(r["due"]) < min(start, today)]
    good, ids = consistency(bank, attempts, end)
    week_attempts = [a for a in attempts if start <= date(a["date"]) <= end]
    added = [q for q in bank if q.get("date_added", "").strip() and start <= date(q["date_added"]) <= end]

    # best start hour over the 28 days that end with this week
    peak = {}
    for r in log:
        d = date(r["date"])
        if end - 27 * DAY <= d <= end and r.get("actual_start", "").strip() and r.get("focus", "").strip():
            h = clock(r["actual_start"]) // 60
            p = peak.setdefault(h, dict(focus=[], deep=0.0, minutes=0.0))
            p["focus"].append(num(r["focus"]))
            p["deep"] += num(r["deep_minutes"])
            p["minutes"] += num(r["block_minutes"])

    # level-up or deload: this week and the one before, both complete and both on or after the first log
    def full_week_ok(s):
        e = s + 6 * DAY
        if first is None or s < first or e >= today:
            return None  # partial first week, or a week not finished yet
        _, h, _ = week_deep(log, s, e)
        r, *_ = on_time(deliverables, s, e, today)
        return h >= TARGET_HOURS and (r is None or r >= TARGET_ON_TIME), h < TARGET_HOURS

    this, prev = full_week_ok(start), full_week_ok(start - 7 * DAY)
    if end >= today:
        verdict = "Week in progress: call it at the Sunday review."
    elif this is None or prev is None:
        verdict = "Hold: the call needs two full weeks of logs."
    elif this[0] and prev[0]:
        verdict = "Level up: two weeks at target. Raise one lever by one step (OPERATING_PLAN.md)."
    elif this[1] and prev[1]:
        verdict = "Deload: two weeks under 20 hours. Add no hours; cut the lowest-value item and fix the biggest leak."
    else:
        verdict = "Hold: keep the plan as it is."

    return dict(start=start, end=end, total=total, weekday=weekday, days=days, missed=missed, streak=streak,
                delay=statistics.median(delays) if delays else None, unbroken=max(unbroken) if unbroken else None,
                per_hour=interruptions / total if total else None, outputs=(len(with_output), len(deep_blocks)),
                rate=rate, ok=ok, late=late, missing=missing, overdue=overdue,
                consistent=(len(good), len(ids)), attempts=week_attempts, added=added,
                mean_score=statistics.mean(num(a["score"]) for a in week_attempts) if week_attempts else None,
                peak=peak, verdict=verdict)


def mark(ok):
    return "PASS" if ok else "MISS"


def render(s):
    out = []
    w = out.append
    w(f"Week {s['start']:%a %b %d} to {s['end']:%a %b %d, %Y}")
    w("")
    w("Day         Deep min  Blocks  Focus  Work")
    for d in s["days"]:
        focus = f"{d['focus']:.1f}" if d["focus"] is not None else "-"
        w(f"{d['day']:%a %b %d}  {d['deep']:8.0f}  {d['blocks']:6d}  {focus:>5}  {', '.join(d['work'])}")
    w("")
    w(f"{mark(s['total'] >= TARGET_HOURS)}  True deep hours: {s['total']:.1f} (target {TARGET_HOURS})")
    w(f"{mark(s['weekday'] >= TARGET_WEEKDAY_HOURS)}  Weekday deep hours: {s['weekday']:.1f} (target {TARGET_WEEKDAY_HOURS})")
    if s["missed"]:
        w("MISS  Two empty days in a row, ending " + ", ".join(f"{d:%a %b %d}" for d in s["missed"]))
    else:
        w("PASS  Never missed twice")
    w(f"      Current streak: {s['streak']} days")
    if s["delay"] is not None:
        w(f"{mark(s['delay'] <= TARGET_DELAY)}  Median start delay: {s['delay']:.0f} minutes (target {TARGET_DELAY} or less)")
    if s["unbroken"] is not None:
        w(f"      Longest block with no interruption: {s['unbroken']:.0f} deep minutes")
    if s["per_hour"] is not None:
        w(f"      Interruptions per deep hour: {s['per_hour']:.2f}")
    w(f"      Deep blocks with a written output: {s['outputs'][0]} of {s['outputs'][1]}")
    if s["rate"] is None:
        w("      On-time deliverables: none due yet this week")
    else:
        n = len(s["ok"]) + len(s["late"]) + len(s["missing"])
        w(f"{mark(s['rate'] >= TARGET_ON_TIME)}  On-time deliverables: {len(s['ok'])} of {n} ({100 * s['rate']:.0f}%, target 90%)")
    for r in s["late"]:
        w(f"        late:    {r['id']} {r['deliverable']} (due {r['due']}, done {r['done']})")
    for r in s["missing"]:
        w(f"        missing: {r['id']} {r['deliverable']} (due {r['due']})")
    for r in s["overdue"]:
        w(f"        overdue from an earlier week: {r['id']} {r['deliverable']} (due {r['due']})")
    c, n = s["consistent"]
    pct = f" ({100 * c / n:.0f}%)" if n else ""
    w(f"      Interview: {len(s['added'])} questions added, {len(s['attempts'])} attempts"
      + (f", mean score {s['mean_score']:.2f} of 3" if s["mean_score"] is not None else ""))
    w(f"      Interview consistency: {c} of {n} questions{pct}")
    if s["peak"]:
        w("")
        w("Start hour  Blocks  Mean focus  Deep share   (last 28 days)")
        for h in sorted(s["peak"]):
            p = s["peak"][h]
            share = p["deep"] / p["minutes"] if p["minutes"] else 0
            w(f"{h:02d}:00       {len(p['focus']):6d}  {statistics.mean(p['focus']):10.1f}  {100 * share:9.0f}%")
    w("")
    w(s["verdict"])
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--week", help="any date inside the week, YYYY-MM-DD (default: today)")
    ap.add_argument("--root", default=str(ROOT), help="folder that holds tracking/")
    a = ap.parse_args()
    today = dt.date.today()
    print(render(compute(a.root, date(a.week) if a.week else today, today)))


if __name__ == "__main__":
    main()
