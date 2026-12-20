"""Kaiju pack for ROS03. This file is a grader: read kaiju/REQUIREMENTS.md for the conditions instead.

Conventions from the lab: compatible(pub, sub) takes two dicts with "reliability" ("reliable" or
"best_effort"), "durability" ("volatile" or "transient_local") and "deadline" (seconds or None) and returns
(ok, failing), where failing lists the policy names that do not match.
"""
import copy
import itertools

from roboprep.kaiju import Pack

PACK = Pack("ROS03")
req = PACK.req

SIDES = [dict(reliability=r, durability=d, deadline=dl)
         for r, d, dl in itertools.product(("reliable", "best_effort"), ("volatile", "transient_local"), (None, 0.05, 0.1, 0.2))]
PAIRS = list(itertools.product(SIDES, SIDES))  # 256


def _expected(pub, sub):
    bad = set()
    if pub["reliability"] == "best_effort" and sub["reliability"] == "reliable":
        bad.add("reliability")
    if pub["durability"] == "volatile" and sub["durability"] == "transient_local":
        bad.add("durability")
    if sub["deadline"] is not None and (pub["deadline"] is None or pub["deadline"] > sub["deadline"]):
        bad.add("deadline")
    return bad


@req("ROS03-01", 1, "all 256 publisher and subscriber pairs: ok is True exactly when nothing fails, and failing names every mismatched policy", len(PAIRS), ["compatible"])
def _(f, rng, i):
    pub, sub = PAIRS[i]
    ok, failing = f.compatible(dict(pub), dict(sub))
    exp = _expected(pub, sub)
    assert set(failing) == exp, "pub %s, sub %s: failing %s, expected %s" % (pub, sub, sorted(failing), sorted(exp))
    assert bool(ok) == (not exp), "ok is %s but failing is %s" % (ok, sorted(failing))


@req("ROS03-02", 2, "the result is a pair (bool, list) and the list has no repeated names", len(PAIRS), ["compatible"])
def _(f, rng, i):
    pub, sub = PAIRS[i]
    out = f.compatible(dict(pub), dict(sub))
    assert isinstance(out, tuple) and len(out) == 2, "return (ok, failing)"
    assert isinstance(out[0], bool) and isinstance(out[1], list), "got (%s, %s)" % (type(out[0]).__name__, type(out[1]).__name__)
    assert len(out[1]) == len(set(out[1])), "repeated names: %s" % out[1]


@req("ROS03-03", 2, "compatible never modifies the dicts it is given", 50, ["compatible"])
def _(f, rng, i):
    pub, sub = PAIRS[int(rng.integers(len(PAIRS)))]
    a, b = copy.deepcopy(pub), copy.deepcopy(sub)
    f.compatible(a, b)
    assert a == pub and b == sub, "an input dict was modified"
