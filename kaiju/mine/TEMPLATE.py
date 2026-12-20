"""Template for your own Kaiju requirements. Copy it to kaiju/mine/<LAB>.py (for example kaiju/mine/E01.py).

kaiju.run("<LAB>", globals()) runs your requirements together with the built-in pack.

Each requirement is a function (f, rng, i):
  f    holds your lab functions by name (f.make_T, f.astar, ...)
  rng  a seeded numpy random generator, different for every trial, the same on every run
  i    the trial number (use it to walk a list of cases, as the built-in packs do)
A requirement passes when the function returns, and fails on an AssertionError or any crash.
Give your requirements their own ids, <LAB>-M01, <LAB>-M02, ..., so they never clash with built-in ones.
Write the condition text first, as one sentence that is either true or false.
"""
from roboprep.kaiju import Pack

PACK = Pack("LAB")  # the lab id, for example "E01"
req = PACK.req


@req("LAB-M01", 2, "clamp(x, lo, hi) always lands inside [lo, hi] and leaves values already inside unchanged", trials=500, needs=["clamp"])
def _(f, rng, i):
    lo, hi = rng.uniform(-10, 0), rng.uniform(0, 10)
    x = rng.uniform(-100, 100)
    y = f.clamp(x, lo, hi)
    assert lo <= y <= hi, "clamp(%.3f, %.3f, %.3f) = %.3f" % (x, lo, hi, y)
    if lo <= x <= hi:
        assert y == x, "a value inside the range was changed"
