"""Kaiju pack for P14. This file is a grader: read kaiju/REQUIREMENTS.md for the conditions instead.

Conventions from the lab: wilson(k, n, z) returns (low, high); mcnemar_p(b, c) is the exact two-sided
p-value on the discordant pairs, capped at 1; trials_needed(p1, p2, z_alpha, z_beta) returns a whole
number of trials per arm.
"""
import math

from roboprep.kaiju import Pack

PACK = Pack("P14")
req = PACK.req

_PAIRS = [(k, n) for n in range(1, 61) for k in range(n + 1)]  # 1,890 pairs


def _exact(b, c):
    n, m = b + c, min(b, c)
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(m + 1)) / 2 ** n)


def _p(rng, lo=0.02, hi=0.98):
    return float(rng.uniform(lo, hi))


@req("P14-01", 1, "every k of n (n = 1 to 60) gives 0 <= low <= k/n <= high <= 1", len(_PAIRS), ["wilson"])
def _(f, rng, i):
    k, n = _PAIRS[i]
    lo, hi = f.wilson(k, n)
    assert 0 - 1e-12 <= lo <= k / n + 1e-12 <= hi + 2e-12 <= 1 + 3e-12, "%d of %d gave (%.6f, %.6f)" % (k, n, lo, hi)


@req("P14-02", 1, "mirror symmetry: wilson(k, n) = (1 - high, 1 - low) of wilson(n - k, n)", 500, ["wilson"])
def _(f, rng, i):
    n = int(rng.integers(1, 501))
    k = int(rng.integers(0, n + 1))
    lo, hi = f.wilson(k, n)
    lo2, hi2 = f.wilson(n - k, n)
    assert abs(lo - (1 - hi2)) < 1e-12 and abs(hi - (1 - lo2)) < 1e-12, "%d of %d is not the mirror of %d of %d" % (k, n, n - k, n)


@req("P14-03", 1, "0 successes give low = 0 and high > 0; n successes give high = 1 and low < 1", 200, ["wilson"])
def _(f, rng, i):
    n = int(rng.integers(1, 2001))
    lo, hi = f.wilson(0, n)
    assert abs(lo) < 1e-12 and hi > 0, "0 of %d gave (%.6g, %.6g)" % (n, lo, hi)
    lo, hi = f.wilson(n, n)
    assert abs(hi - 1) < 1e-12 and lo < 1, "%d of %d gave (%.6g, %.6g)" % (n, n, lo, hi)


@req("P14-04", 2, "more trials at the same success rate give a narrower interval", 300, ["wilson"])
def _(f, rng, i):
    n = int(rng.integers(1, 100))
    k = int(rng.integers(0, n + 1))
    m = int(rng.integers(2, 20))
    lo, hi = f.wilson(k, n)
    lo2, hi2 = f.wilson(k * m, n * m)
    assert hi2 - lo2 < hi - lo, "%d of %d is not narrower than %d of %d" % (k * m, n * m, k, n)


@req("P14-05", 2, "a larger z gives a wider interval that contains the narrower one", 300, ["wilson"])
def _(f, rng, i):
    n = int(rng.integers(1, 300))
    k = int(rng.integers(0, n + 1))
    z1 = float(rng.uniform(0.5, 2.5))
    z2 = z1 + float(rng.uniform(0.1, 1.0))
    lo1, hi1 = f.wilson(k, n, z=z1)
    lo2, hi2 = f.wilson(k, n, z=z2)
    assert lo2 <= lo1 + 1e-12 and hi1 <= hi2 + 1e-12, "z = %.2f does not contain z = %.2f" % (z2, z1)


@req("P14-06", 1, "17 of 20 gives (0.6396, 0.9476) to 4 decimals", 1, ["wilson"])
def _(f, rng, i):
    lo, hi = f.wilson(17, 20)
    assert abs(lo - 0.639582) < 1e-4 and abs(hi - 0.947598) < 1e-4, "got (%.4f, %.4f)" % (lo, hi)


@req("P14-07", 1, "mcnemar_p is symmetric in b and c, lies in [0, 1], and is 1 when b = c", 400, ["mcnemar_p"])
def _(f, rng, i):
    b, c = (int(x) for x in rng.integers(0, 61, 2))
    p = f.mcnemar_p(b, c)
    assert 0 <= p <= 1, "p(%d, %d) = %r" % (b, c, p)
    assert abs(p - f.mcnemar_p(c, b)) < 1e-12, "p(%d, %d) differs from p(%d, %d)" % (b, c, c, b)
    assert abs(f.mcnemar_p(b, b) - 1) < 1e-12, "p(%d, %d) should be 1" % (b, b)


@req("P14-08", 1, "mcnemar_p matches the exact two-sided binomial test on b + c pairs", 400, ["mcnemar_p"])
def _(f, rng, i):
    b, c = (int(x) for x in rng.integers(0, 61, 2))
    assert abs(f.mcnemar_p(b, c) - _exact(b, c)) < 1e-9, "p(%d, %d) = %.6g" % (b, c, f.mcnemar_p(b, c))


@req("P14-09", 2, "with b + c fixed, p falls as |b - c| grows", 300, ["mcnemar_p"])
def _(f, rng, i):
    n = int(rng.integers(2, 120))
    b = int(rng.integers(0, n // 2))
    p_near, p_far = f.mcnemar_p(b + 1, n - b - 1), f.mcnemar_p(b, n - b)
    assert p_far <= p_near + 1e-12, "n = %d: p(%d, %d) = %.4g above p(%d, %d) = %.4g" % (n, b, n - b, p_far, b + 1, n - b - 1, p_near)


@req("P14-10", 3, "large counts (b + c up to 2,000) still give a finite p in [0, 1]", 100, ["mcnemar_p"])
def _(f, rng, i):
    n = int(rng.integers(1000, 2001))
    b = int(rng.integers(0, n + 1))
    p = f.mcnemar_p(b, n - b)
    assert isinstance(p, float) or hasattr(p, "__float__"), "p must be a number"
    assert math.isfinite(float(p)) and 0 <= float(p) <= 1, "p(%d, %d) = %r" % (b, n - b, p)
    assert abs(float(p) - _exact(b, n - b)) < 1e-9, "p(%d, %d) = %.6g" % (b, n - b, float(p))


@req("P14-11", 1, "trials_needed returns a whole number >= 1 and is symmetric in p1 and p2", 300, ["trials_needed"])
def _(f, rng, i):
    p1, p2 = _p(rng), _p(rng)
    if abs(p1 - p2) < 0.02:
        return
    n = f.trials_needed(p1, p2)
    assert int(n) == n and n >= 1, "got %r" % (n,)
    assert n == f.trials_needed(p2, p1), "(%.3f, %.3f) and the swap differ" % (p1, p2)


@req("P14-12", 1, "a smaller gap between p1 and p2 never needs fewer trials", 300, ["trials_needed"])
def _(f, rng, i):
    p1 = _p(rng, 0.05, 0.6)
    g1 = float(rng.uniform(0.03, 0.3))
    g2 = g1 + float(rng.uniform(0.01, 0.1))
    assert f.trials_needed(p1, p1 + g1) >= f.trials_needed(p1, p1 + g2), "p1 = %.3f, gaps %.3f and %.3f" % (p1, g1, g2)


@req("P14-13", 2, "more power (larger z_beta) or a stricter test (larger z_alpha) never needs fewer trials", 300, ["trials_needed"])
def _(f, rng, i):
    p1 = _p(rng, 0.05, 0.6)
    p2 = p1 + float(rng.uniform(0.05, 0.35))
    base = f.trials_needed(p1, p2)
    assert f.trials_needed(p1, p2, z_beta=1.2816) >= base, "90% power needs at least as many trials as 80%"
    assert f.trials_needed(p1, p2, z_alpha=2.5758) >= base, "alpha 0.01 needs at least as many trials as 0.05"


@req("P14-14", 1, "0.5 against 0.7 needs 93 trials per arm", 1, ["trials_needed"])
def _(f, rng, i):
    assert f.trials_needed(0.5, 0.7) == 93, "got %r" % (f.trials_needed(0.5, 0.7),)


@req("P14-15", 3, "extreme rates (0.01 against 0.03, 0.97 against 0.99) give a finite whole number", 100, ["trials_needed"])
def _(f, rng, i):
    p1 = float(rng.choice([0.01, 0.97])) + float(rng.uniform(0, 0.005))
    n = f.trials_needed(p1, p1 + 0.02)
    assert int(n) == n and 1 <= n < 10 ** 7, "got %r" % (n,)
