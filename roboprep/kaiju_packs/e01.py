"""Kaiju pack for E01. This file is a grader: read kaiju/REQUIREMENTS.md for the conditions instead.

Conventions from the lab: quaternions are [x, y, z, w]; euler_zyx(R) returns (yaw, pitch, roll)
with R = Rz(yaw) Ry(pitch) Rx(roll).
"""
import numpy as np

from roboprep.kaiju import Pack

PACK = Pack("E01")
req = PACK.req
TAU = 2 * np.pi


def _R(rng):
    q, r = np.linalg.qr(rng.normal(size=(3, 3)))
    q = q @ np.diag(np.sign(np.diag(r)))
    if np.linalg.det(q) < 0:
        q[:, 0] = -q[:, 0]
    return q


def _rz(t):
    c, s = np.cos(t), np.sin(t)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])


def _ry(t):
    c, s = np.cos(t), np.sin(t)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def _rx(t):
    c, s = np.cos(t), np.sin(t)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def _zyx(y, p, r):
    return _rz(y) @ _ry(p) @ _rx(r)


def _T(f, rng):
    R, p = _R(rng), rng.normal(size=3) * rng.choice([0.01, 1, 100])
    return R, p, np.asarray(f.make_T(R, p), float)


def _axis(rng):
    return rng.normal(size=3) * rng.choice([1e-3, 1, 50])


def _q(f, rng):
    return np.asarray(f.quat_from_axis_angle(_axis(rng), rng.uniform(-TAU, TAU)), float)


@req("E01-01", 1, "make_T(R, p) is 4x4 with R top-left, p in the last column, [0, 0, 0, 1] as the last row", 200, ["make_T"])
def _(f, rng, i):
    R, p, T = _T(f, rng)
    assert T.shape == (4, 4), "shape %s" % (T.shape,)
    assert np.allclose(T[:3, :3], R) and np.allclose(T[:3, 3], p), "R or p in the wrong place"
    assert np.allclose(T[3], [0, 0, 0, 1]), "last row %s" % T[3]


@req("E01-02", 1, "apply(T, x) maps a point to R x + p", 200, ["make_T", "apply"])
def _(f, rng, i):
    R, p, T = _T(f, rng)
    x = rng.normal(size=3) * 10
    got = np.asarray(f.apply(T, x), float)
    assert got.shape == (3,), "apply must return 3 numbers, got shape %s" % (got.shape,)
    assert np.allclose(got, R @ x + p, atol=1e-9 * (1 + np.abs(p).max())), "apply(T, %s) = %s" % (np.round(x, 3), np.round(got, 3))


@req("E01-03", 1, "inv_T(T) @ T and T @ inv_T(T) are both the 4x4 identity", 300, ["make_T", "inv_T"])
def _(f, rng, i):
    _, _, T = _T(f, rng)
    Ti = np.asarray(f.inv_T(T), float)
    assert np.allclose(Ti @ T, np.eye(4), atol=1e-9) and np.allclose(T @ Ti, np.eye(4), atol=1e-9), "not an inverse"


@req("E01-04", 2, "inv_T(inv_T(T)) gives T back", 200, ["make_T", "inv_T"])
def _(f, rng, i):
    _, _, T = _T(f, rng)
    assert np.allclose(np.asarray(f.inv_T(f.inv_T(T)), float), T, atol=1e-9), "double inverse differs"


@req("E01-05", 2, "apply(inv_T(T), apply(T, x)) gives x back", 200, ["make_T", "inv_T", "apply"])
def _(f, rng, i):
    _, _, T = _T(f, rng)
    x = rng.normal(size=3) * 10
    assert np.allclose(f.apply(f.inv_T(T), f.apply(T, x)), x, atol=1e-8), "round trip moved the point"


@req("E01-06", 2, "apply(T1 @ T2, x) equals apply(T1, apply(T2, x))", 200, ["make_T", "apply"])
def _(f, rng, i):
    _, _, A = _T(f, rng)
    _, _, B = _T(f, rng)
    x = rng.normal(size=3)
    assert np.allclose(f.apply(A @ B, x), f.apply(A, f.apply(B, x)), atol=1e-8), "composition order is wrong"


@req("E01-07", 2, "apply keeps the distance between any two points (a rigid motion)", 200, ["make_T", "apply"])
def _(f, rng, i):
    _, _, T = _T(f, rng)
    a, b = rng.normal(size=3), rng.normal(size=3)
    d0 = np.linalg.norm(a - b)
    d1 = np.linalg.norm(np.asarray(f.apply(T, a)) - np.asarray(f.apply(T, b)))
    assert abs(d0 - d1) < 1e-9 * (1 + d0), "distance changed from %.6f to %.6f" % (d0, d1)


@req("E01-08", 2, "make_T, inv_T and apply accept lists or arrays and never modify their inputs", 100, ["make_T", "inv_T", "apply"])
def _(f, rng, i):
    R, p = _R(rng), rng.normal(size=3)
    R0, p0 = R.copy(), p.copy()
    T = np.asarray(f.make_T(R.tolist(), p.tolist()), float)
    T2 = np.asarray(f.make_T(R, p), float)
    assert np.allclose(T, T2), "lists and arrays give different results"
    T0 = T2.copy()
    f.inv_T(T2)
    x = rng.normal(size=3)
    x0 = x.copy()
    f.apply(T2, x)
    f.apply(T2, x.tolist())
    assert np.array_equal(R, R0) and np.array_equal(p, p0) and np.array_equal(T2, T0) and np.array_equal(x, x0), "an input was modified"


@req("E01-09", 1, "quat_from_axis_angle returns a unit [x, y, z, w] for any axis length, normalized or not", 300, ["quat_from_axis_angle"])
def _(f, rng, i):
    u, t = _axis(rng), rng.uniform(-TAU, TAU)
    q = np.asarray(f.quat_from_axis_angle(u, t), float)
    assert q.shape == (4,), "shape %s" % (q.shape,)
    assert abs(np.linalg.norm(q) - 1) < 1e-9, "norm %.12f" % np.linalg.norm(q)
    assert np.isclose(abs(q[3]), abs(np.cos(t / 2)), atol=1e-9), "the last entry (w) must be cos(theta / 2) up to sign"


@req("E01-10", 1, "quat_to_R gives a proper rotation: R^T R = I and det R = 1", 300, ["quat_from_axis_angle", "quat_to_R"])
def _(f, rng, i):
    R = np.asarray(f.quat_to_R(_q(f, rng)), float)
    assert R.shape == (3, 3), "shape %s" % (R.shape,)
    assert np.allclose(R.T @ R, np.eye(3), atol=1e-9) and abs(np.linalg.det(R) - 1) < 1e-9, "not a rotation matrix"


@req("E01-11", 1, "the rotation leaves its axis fixed and turns by theta: R u = u and trace R = 1 + 2 cos theta", 300, ["quat_from_axis_angle", "quat_to_R"])
def _(f, rng, i):
    u, t = _axis(rng), rng.uniform(-TAU, TAU)
    R = np.asarray(f.quat_to_R(f.quat_from_axis_angle(u, t)), float)
    n = u / np.linalg.norm(u)
    assert np.allclose(R @ n, n, atol=1e-9), "the axis moved"
    assert abs(np.trace(R) - (1 + 2 * np.cos(t))) < 1e-9, "turned by the wrong angle"


@req("E01-12", 1, "quat_to_R(quat_mul(a, b)) equals quat_to_R(a) @ quat_to_R(b)", 300, ["quat_from_axis_angle", "quat_mul", "quat_to_R"])
def _(f, rng, i):
    a, b = _q(f, rng), _q(f, rng)
    assert np.allclose(f.quat_to_R(f.quat_mul(a, b)), np.asarray(f.quat_to_R(a)) @ np.asarray(f.quat_to_R(b)), atol=1e-9), "R(a b) differs from R(a) R(b)"


@req("E01-13", 2, "q and -q give the same matrix, and theta and theta + 2 pi give the same rotation", 200, ["quat_from_axis_angle", "quat_to_R"])
def _(f, rng, i):
    u, t = _axis(rng), rng.uniform(-TAU, TAU)
    q = np.asarray(f.quat_from_axis_angle(u, t), float)
    assert np.allclose(f.quat_to_R(q), f.quat_to_R(-q), atol=1e-9), "q and -q differ"
    assert np.allclose(f.quat_to_R(f.quat_from_axis_angle(u, t + TAU)), f.quat_to_R(q), atol=1e-9), "a full turn changed the rotation"


@req("E01-14", 2, "the identity [0, 0, 0, 1] is neutral on both sides, and q times its conjugate is the identity", 200, ["quat_from_axis_angle", "quat_mul"])
def _(f, rng, i):
    q = _q(f, rng)
    e = np.array([0, 0, 0, 1.0])
    conj = q * np.array([-1, -1, -1, 1.0])
    assert np.allclose(f.quat_mul(e, q), q, atol=1e-12) and np.allclose(f.quat_mul(q, e), q, atol=1e-12), "identity is not neutral"
    assert np.allclose(np.abs(f.quat_mul(q, conj)), e, atol=1e-9), "q times conj(q) is not the identity"


@req("E01-15", 2, "quat_mul is associative: (a b) c equals a (b c)", 200, ["quat_from_axis_angle", "quat_mul"])
def _(f, rng, i):
    a, b, c = _q(f, rng), _q(f, rng), _q(f, rng)
    assert np.allclose(f.quat_mul(f.quat_mul(a, b), c), f.quat_mul(a, f.quat_mul(b, c)), atol=1e-9), "not associative"


@req("E01-16", 1, "euler_zyx(Rz(y) Ry(p) Rx(r)) returns (y, p, r) for |p| < 1.4", 300, ["euler_zyx"])
def _(f, rng, i):
    y, p, r = rng.uniform(-3.1, 3.1), rng.uniform(-1.4, 1.4), rng.uniform(-3.1, 3.1)
    got = np.asarray(f.euler_zyx(_zyx(y, p, r)), float)
    assert np.allclose(got, (y, p, r), atol=1e-9), "(%.3f, %.3f, %.3f) came back as %s" % (y, p, r, np.round(got, 3))


@req("E01-17", 2, "for any rotation matrix: yaw and roll in [-pi, pi], pitch in [-pi/2, pi/2], and the angles rebuild R", 300, ["euler_zyx"])
def _(f, rng, i):
    R = _R(rng)
    y, p, r = (float(v) for v in f.euler_zyx(R))
    assert -np.pi - 1e-12 <= y <= np.pi + 1e-12 and -np.pi - 1e-12 <= r <= np.pi + 1e-12, "yaw or roll out of range"
    assert -np.pi / 2 - 1e-12 <= p <= np.pi / 2 + 1e-12, "pitch out of range"
    assert np.allclose(_zyx(y, p, r), R, atol=1e-9), "the angles do not rebuild R"


@req("E01-18", 3, "near gimbal lock (pitch within 1e-3 to 1e-7 of plus or minus pi/2) the angles rebuild R within 1e-6", 200, ["euler_zyx"])
def _(f, rng, i):
    p = rng.choice([-1, 1]) * (np.pi / 2 - 10 ** rng.uniform(-7, -3))
    R = _zyx(rng.uniform(-3, 3), p, rng.uniform(-3, 3))
    got = np.asarray(f.euler_zyx(R), float)
    assert np.all(np.isfinite(got)), "returned %s" % got
    assert np.allclose(_zyx(*got), R, atol=1e-6), "rebuild error %.2e" % np.abs(_zyx(*got) - R).max()


@req("E01-19", 3, "at exact gimbal lock, even with R[2, 0] rounded just past plus or minus 1, the angles are finite and rebuild R", 200, ["euler_zyx"])
def _(f, rng, i):
    R = _zyx(rng.uniform(-3, 3), rng.choice([-1, 1]) * np.pi / 2, rng.uniform(-3, 3))
    R[2, 0] = np.sign(R[2, 0]) * (1 + rng.choice([0.0, 2.2e-16, 4.4e-16]))
    got = np.asarray(f.euler_zyx(R), float)
    assert np.all(np.isfinite(got)), "returned %s" % got
    assert np.allclose(_zyx(*got), R, atol=1e-6), "rebuild error %.2e" % np.abs(_zyx(*got) - R).max()
