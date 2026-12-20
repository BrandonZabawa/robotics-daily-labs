"""Kaiju pack for P01. This file is a grader: read kaiju/REQUIREMENTS.md for the conditions instead.

Conventions from the lab: a planar 2-link arm with l1 = 0.3 and l2 = 0.25; fk(q) returns [x, y];
ik(x, y, elbow_up) returns (q1, q2) or None; elbow up means q2 < 0; dls_step(q, target, lam) returns the next q.
"""
import numpy as np

from roboprep.kaiju import Pack

PACK = Pack("P01")
req = PACK.req
L1, L2 = 0.3, 0.25
RMAX, RMIN = L1 + L2, L1 - L2


def _q(rng):
    return rng.uniform(-np.pi, np.pi, 2)


def _target(rng, lo, hi):
    r, a = rng.uniform(lo, hi), rng.uniform(-np.pi, np.pi)
    return np.array([r * np.cos(a), r * np.sin(a)])


@req("P01-01", 1, "fk([0, 0]) = [0.55, 0] and fk([pi/2, -pi/2]) = [0.25, 0.30], as an array of 2 numbers", 1, ["fk"])
def _(f, rng, i):
    a, b = np.asarray(f.fk([0, 0]), float), np.asarray(f.fk([np.pi / 2, -np.pi / 2]), float)
    assert a.shape == (2,), "fk must return 2 numbers, got shape %s" % (a.shape,)
    assert np.allclose(a, [0.55, 0]) and np.allclose(b, [0.25, 0.30]), "fk gave %s and %s" % (a, b)


@req("P01-02", 1, "every fk(q) lies in the ring 0.05 <= |p| <= 0.55", 500, ["fk"])
def _(f, rng, i):
    r = np.linalg.norm(f.fk(_q(rng)))
    assert RMIN - 1e-12 <= r <= RMAX + 1e-12, "|fk(q)| = %.6f" % r


@req("P01-03", 1, "|fk(q)|^2 = l1^2 + l2^2 + 2 l1 l2 cos(q2) (law of cosines)", 500, ["fk"])
def _(f, rng, i):
    q = _q(rng)
    lhs = float(np.sum(np.square(f.fk(q))))
    assert abs(lhs - (L1 ** 2 + L2 ** 2 + 2 * L1 * L2 * np.cos(q[1]))) < 1e-12, "q = %s" % np.round(q, 3)


@req("P01-04", 2, "fk is 2 pi periodic in each joint", 200, ["fk"])
def _(f, rng, i):
    q = _q(rng)
    k = rng.integers(-3, 4, 2)
    assert np.allclose(f.fk(q + 2 * np.pi * k), f.fk(q), atol=1e-12), "fk(q + 2 pi k) differs"


@req("P01-05", 1, "jacobian(q) matches central differences of fk within 1e-6", 500, ["fk", "jacobian"])
def _(f, rng, i):
    q = _q(rng)
    J = np.asarray(f.jacobian(q), float)
    assert J.shape == (2, 2), "shape %s" % (J.shape,)
    h = 1e-6
    Jn = np.column_stack([(np.asarray(f.fk(q + d), float) - np.asarray(f.fk(q - d), float)) / (2 * h) for d in np.eye(2) * h])
    assert np.allclose(J, Jn, atol=1e-6), "column error %.2e" % np.abs(J - Jn).max()


@req("P01-06", 1, "det J = l1 l2 sin(q2): singular exactly when the arm is straight or folded", 300, ["jacobian"])
def _(f, rng, i):
    q = _q(rng)
    if i % 10 == 0:
        q[1] = rng.choice([0.0, np.pi, -np.pi])
    assert abs(np.linalg.det(f.jacobian(q)) - L1 * L2 * np.sin(q[1])) < 1e-12, "det J at q = %s" % np.round(q, 3)


@req("P01-07", 1, "for reachable targets both ik solutions land on the target within 1e-9", 500, ["fk", "ik"])
def _(f, rng, i):
    p = _target(rng, 0.06, 0.54)
    for up in (True, False):
        q = f.ik(p[0], p[1], elbow_up=up)
        assert q is not None, "ik returned None for reachable %s" % np.round(p, 4)
        assert np.allclose(f.fk(np.asarray(q, float)), p, atol=1e-9), "elbow_up=%s misses %s" % (up, np.round(p, 4))


@req("P01-08", 1, "elbow up gives q2 < 0 and elbow down gives q2 > 0 inside the workspace", 300, ["ik"])
def _(f, rng, i):
    p = _target(rng, 0.06, 0.54)
    up, down = f.ik(p[0], p[1], elbow_up=True), f.ik(p[0], p[1], elbow_up=False)
    assert up[1] < 0 < down[1], "q2 up %.3f, down %.3f" % (up[1], down[1])


@req("P01-09", 1, "targets outside the ring (farther than 0.55 or closer than 0.05) return None", 300, ["ik"])
def _(f, rng, i):
    p = _target(rng, RMAX + 1e-6, 2.0) if i % 2 else _target(rng, 0.0, RMIN - 1e-6)
    assert f.ik(p[0], p[1]) is None and f.ik(p[0], p[1], elbow_up=False) is None, "|p| = %.6f should be unreachable" % np.linalg.norm(p)


@req("P01-10", 3, "targets on or within 1e-9 of the ring's edges give finite angles that reach them within 1e-6", 200, ["fk", "ik"])
def _(f, rng, i):
    u = 0.0 if i % 4 < 2 else rng.uniform(0, 1e-9)  # half the trials sit exactly on an edge
    r = (RMAX - u) if i % 2 else (RMIN + u)
    a = rng.uniform(-np.pi, np.pi)
    p = np.array([r * np.cos(a), r * np.sin(a)])
    q = f.ik(p[0], p[1])
    assert q is not None and np.all(np.isfinite(np.asarray(q, float))), "ik gave %s at |p| = %.12f" % (q, r)
    assert np.allclose(f.fk(np.asarray(q, float)), p, atol=1e-6), "misses the edge target"


@req("P01-11", 2, "ik accepts Python floats, numpy floats and ints, and returns two finite numbers", 100, ["ik"])
def _(f, rng, i):
    p = _target(rng, 0.06, 0.54)
    for x, y in ((float(p[0]), float(p[1])), (np.float32(p[0]), np.float32(p[1])), (np.float64(p[0]), np.float64(p[1]))):
        q = np.asarray(f.ik(x, y), float)
        assert q.shape == (2,) and np.all(np.isfinite(q)), "ik(%r, %r) gave %s" % (x, y, q)
    assert f.ik(0, 0) is None, "ik(0, 0) is inside the hole and must return None"


@req("P01-12", 1, "a damped step never moves the joints more than |e| / (2 lambda)", 500, ["fk", "dls_step"])
def _(f, rng, i):
    q, t, lam = _q(rng), _target(rng, 0.0, 0.8), rng.uniform(0.01, 0.5)
    e = np.linalg.norm(t - np.asarray(f.fk(q), float))
    dq = np.linalg.norm(np.asarray(f.dls_step(q.copy(), t, lam), float) - q)
    assert dq <= e / (2 * lam) + 1e-9, "step %.4f exceeds the bound %.4f" % (dq, e / (2 * lam))


@req("P01-13", 1, "zero error means zero step: dls_step(q, fk(q)) returns q", 200, ["fk", "dls_step"])
def _(f, rng, i):
    q = _q(rng)
    assert np.allclose(f.dls_step(q.copy(), np.asarray(f.fk(q), float), 0.05), q, atol=1e-12), "moved with zero error"


@req("P01-14", 1, "starting within 0.4 rad per joint of a solution, 300 damped steps (lambda 0.05) reach targets with 0.1 <= |p| <= 0.5 within 1e-4", 200, ["fk", "dls_step"])
def _(f, rng, i):
    goal = np.array([rng.uniform(-np.pi, np.pi), rng.choice([-1, 1]) * rng.uniform(0.9, 2.8)])
    t = np.asarray(f.fk(goal), float)
    q = goal + rng.uniform(-0.4, 0.4, 2)
    for _ in range(300):
        q = np.asarray(f.dls_step(q, t, 0.05), float)
    err = np.linalg.norm(np.asarray(f.fk(q), float) - t)
    assert err < 1e-4, "error %.2e after 300 steps" % err


@req("P01-15", 2, "dls_step never modifies q or target in place", 100, ["dls_step"])
def _(f, rng, i):
    q, t = _q(rng), _target(rng, 0.1, 0.5)
    q0, t0 = q.copy(), t.copy()
    f.dls_step(q, t, 0.05)
    assert np.array_equal(q, q0) and np.array_equal(t, t0), "an input was modified"


@req("P01-16", 3, "toward an unreachable target 0.6 to 0.7 away, 300 steps (lambda 0.1) stretch the arm to within 1e-3 of the nearest reachable point", 100, ["fk", "dls_step"])
def _(f, rng, i):
    q = _q(rng)
    q[1] = rng.choice([-1, 1]) * rng.uniform(0.3, np.pi - 0.3)
    a = rng.uniform(-np.pi, np.pi)
    u = np.array([np.cos(a), np.sin(a)])
    t = rng.uniform(0.6, 0.7) * u
    for _ in range(300):
        q = np.asarray(f.dls_step(q, t, 0.1), float)
    p = np.asarray(f.fk(q), float)
    assert np.linalg.norm(p - RMAX * u) < 1e-3, "ended %.4f from the nearest reachable point" % np.linalg.norm(p - RMAX * u)
