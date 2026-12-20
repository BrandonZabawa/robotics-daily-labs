"""Kaiju runner: thousands of pass or fail conditions per lab, live progress, and a log of every run.

In a lab notebook, after your functions are defined:

    from roboprep import kaiju
    kaiju.run("E01", globals())                    # every requirement, levels 1 to 3
    kaiju.run("E01", globals(), level=1)           # levels up to 1 only
    kaiju.run("E01", globals(), only="E01-07")     # one requirement
    kaiju.run("E01", globals(), only="E01-07", trial=113)   # replay one failing condition

Levels: 1 = what the lab asks, at volume. 2 = contracts and edge cases. 3 = beyond the lab
(singular cases, rounding, size). Packs: roboprep/kaiju_packs/<lab>.py; your own requirements
go in kaiju/mine/<LAB>.py and run with the built-in ones. The plain-language list of every
condition is kaiju/REQUIREMENTS.md (python tools/kaiju_list.py rebuilds it).

Logs (in your work folder): work/<LAB>/kaiju_runs.csv, one row per requirement per run, and
work/kaiju_history.csv, one row per run, which is what the climb chart at the end reads.
"""
import csv
import datetime as dt
import importlib
import importlib.util
import signal
import time
import types
import zlib

import numpy as np

from .core import IN_COLAB, ROOT

TRIAL_SECONDS = 10  # a single condition that runs longer than this counts as a failure (infinite loops)


class Pack:
    """A list of requirements for one lab. Each requirement is a function f(impl, rng, i)."""

    def __init__(self, lab):
        self.lab = lab.upper()
        self.reqs = []

    def req(self, rid, level, text, trials=1, needs=()):
        def deco(fn):
            self.reqs.append(dict(id=rid, level=level, text=text, trials=trials, needs=tuple(needs), fn=fn))
            return fn
        return deco


def _work():
    base = (ROOT / "work") if not IN_COLAB else __import__("pathlib").Path("/content/work")
    base.mkdir(parents=True, exist_ok=True)
    return base


def load(lab):
    """Built-in pack plus kaiju/mine/<LAB>.py when it exists."""
    lab = lab.upper()
    reqs = []
    try:
        reqs += importlib.import_module("roboprep.kaiju_packs.%s" % lab.lower()).PACK.reqs
    except ModuleNotFoundError:
        pass
    mine = ROOT / "kaiju" / "mine" / ("%s.py" % lab)
    if mine.exists():
        spec = importlib.util.spec_from_file_location("kaiju_mine_%s" % lab, mine)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        reqs += mod.PACK.reqs
    ids = [r["id"] for r in reqs]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        raise ValueError("requirement ids used twice: %s" % sorted(dup))
    if not reqs:
        raise ValueError("no Kaiju pack for %s yet: write kaiju/mine/%s.py (see kaiju/mine/TEMPLATE.py)" % (lab, lab))
    return reqs


class _Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise _Timeout()


def _one(req, f, seed, i):
    rng = np.random.default_rng([seed, zlib.crc32(req["id"].encode()), i])
    use_alarm = hasattr(signal, "SIGALRM")
    if use_alarm:
        try:
            old = signal.signal(signal.SIGALRM, _alarm)
            signal.setitimer(signal.ITIMER_REAL, TRIAL_SECONDS)
        except ValueError:  # not on the main thread: run without the time limit
            use_alarm = False
    try:
        req["fn"](f, rng, i)
        return None
    except NotImplementedError:
        return "not implemented yet"
    except AssertionError as e:
        return str(e) or "condition failed"
    except _Timeout:
        return "took longer than %d seconds" % TRIAL_SECONDS
    except Exception as e:  # any crash is a failure too
        return "%s: %s" % (type(e).__name__, e)
    finally:
        if use_alarm:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, old)


def run(lab, impl, level=3, only=None, trial=None, seed=0, show=5):
    """Run the pack against your functions. impl: globals() or a dict of name -> function."""
    lab = lab.upper()
    funcs = impl if isinstance(impl, dict) else vars(impl)
    f = types.SimpleNamespace(**{k: v for k, v in funcs.items() if callable(v) and not k.startswith("_")})
    reqs = [r for r in load(lab) if r["level"] <= level and (only is None or r["id"] == only)]
    if not reqs:
        raise ValueError("nothing selected: check level and only")
    total = sum(1 if trial is not None else r["trials"] for r in reqs)
    print("Kaiju %s: %d requirements, %s conditions, seed %d" % (lab, len(reqs), format(total, ","), seed), flush=True)
    t0, done, stamp = time.time(), 0, dt.datetime.now().isoformat(timespec="seconds")
    results = []
    for r in reqs:
        missing = [n for n in r["needs"] if not hasattr(f, n)]
        trials = [trial] if trial is not None else range(r["trials"])
        passed, first = 0, None
        if missing:
            first = (0, "define %s first" % ", ".join(missing))
        else:
            for i in trials:
                err = _one(r, f, seed, i)
                if err is None:
                    passed += 1
                elif first is None:
                    first = (i, err)
                    if err == "not implemented yet":
                        break
        n = len(trials)
        done += n
        results.append((r, passed, n, first))
        mark = "PASS" if passed == n else "FAIL"
        line = "[%6s/%s] %s %s L%d %4d/%-4d %s" % (format(done, ","), format(total, ","), mark, r["id"], r["level"], passed, n, r["text"][:70])
        print(line, flush=True)
        if first and passed < n:
            print("            first failure, trial %d: %s" % (first[0], first[1][:300]), flush=True)
    _report(lab, results, stamp, level, only, seed, time.time() - t0, show)
    return results


def _report(lab, results, stamp, level, only, seed, seconds, show):
    p = sum(x[1] for x in results)
    n = sum(x[2] for x in results)
    print("")
    by = {}
    for r, ok, cnt, _ in results:
        a = by.setdefault(r["level"], [0, 0])
        a[0] += ok
        a[1] += cnt
    for lv in sorted(by):
        print("Level %d: %s of %s conditions (%.1f%%)" % (lv, format(by[lv][0], ","), format(by[lv][1], ","), 100.0 * by[lv][0] / by[lv][1]))
    print("Total:   %s of %s (%.1f%%) in %.1f seconds" % (format(p, ","), format(n, ","), 100.0 * p / n, seconds))
    fails = [(r, first) for r, ok, cnt, first in results if ok < cnt]
    if fails:
        print("Fix first: " + ", ".join(r["id"] for r, _ in fails[:show]))
        if fails[0][1]:
            print("Replay: kaiju.run(%r, globals(), only=%r, trial=%d)" % (lab, fails[0][0]["id"], fails[0][1][0]))
    work = _work()
    run_id = stamp.replace(":", "").replace("-", "")
    lab_dir = work / lab
    lab_dir.mkdir(parents=True, exist_ok=True)
    runs = lab_dir / "kaiju_runs.csv"
    new = not runs.exists()
    with open(runs, "a", newline="") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["timestamp", "run", "requirement", "level", "conditions", "passed", "first_failure"])
        for r, ok, cnt, first in results:
            w.writerow([stamp, run_id, r["id"], r["level"], cnt, ok, "" if ok == cnt or not first else "trial %d: %s" % first])
    if only is None:  # full or level runs go in the history; replays do not
        hist = work / "kaiju_history.csv"
        new = not hist.exists()
        with open(hist, "a", newline="") as fh:
            w = csv.writer(fh)
            if new:
                w.writerow(["timestamp", "lab", "level_limit", "seed", "passed", "conditions", "percent"])
            w.writerow([stamp, lab, level, seed, p, n, "%.1f" % (100.0 * p / n)])
        climb(lab)


def climb(lab, last=10):
    """Print the last runs for a lab as a bar chart: the climb."""
    hist = _work() / "kaiju_history.csv"
    if not hist.exists():
        return
    rows = [r for r in csv.DictReader(open(hist)) if r["lab"] == lab.upper()][-last:]
    if len(rows) < 2:
        return
    print("")
    print("Climb (last %d full runs of %s)" % (len(rows), lab.upper()))
    for r in rows:
        pct = float(r["percent"])
        print("  %s  L<=%s  %5.1f%%  %s" % (r["timestamp"][5:16].replace("T", " "), r["level_limit"], pct, "#" * int(round(pct / 2.5))))
