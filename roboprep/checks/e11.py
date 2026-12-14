ANSWERS = {'M1': ([2.0, 3.0], {'abs': 1e-06}), 'M2': (0.0349, {'abs': 0.0002}), 'M3': 518400}
CHOICES = {'K1': 'b'}
RUBRIC = {'K2': ['Nearest neighbor pairs are wrong when the start is far off', 'It then converges to a local minimum', 'Wheel odometry or an inertial measurement unit provides the guess', 'Outliers and moving objects must be rejected or down-weighted']}
HINTS = {'rigid': 'H = (P - pc).T @ (Q - qc); U, S, Vt = svd(H); fix a reflection with the determinant.', 'icp': 'R, t = dR @ R, dR @ t + dt', 'trimmed': 'argsort the distances and keep the first int(keep * n).'}
import numpy as np

def _rot(a):
    return np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])

def _room(seed=0):
    r = np.random.default_rng(seed)
    s = np.linspace(0, 1, 120)
    walls = [np.c_[4 * s, 0.15 * np.sin(9 * s)], np.c_[4 + 0.15 * np.sin(7 * s), 3 * s],
             np.c_[4 * s, 3 + 0.1 * np.sin(13 * s)]]
    clutter = r.uniform([0.5, 0.5], [3.5, 2.5], (80, 2))
    return np.vstack([*walls, clutter])

def _err(R, t, R0, t0):
    ang = abs(np.arctan2((R @ R0.T)[1, 0], (R @ R0.T)[0, 0]))
    return ang, np.linalg.norm(t - t0)

def check_rigid(fn):
    r = np.random.default_rng(1)
    P = r.uniform(-2, 2, (40, 2))
    R0, t0 = _rot(2.1), np.array([0.7, -1.3])
    R, t = fn(P, P @ R0.T + t0)
    assert np.allclose(R, R0) and np.allclose(t, t0), "does not recover a known rotation and translation"
    R, _ = fn(P, P * [1, -1])
    assert np.isclose(np.linalg.det(R), 1.0), "returned a reflection: det(R) must be +1"

def check_icp(fn):
    tgt = _room()
    R0, t0 = _rot(0.06), np.array([0.08, -0.05])
    src = (tgt - t0) @ R0
    R, t = fn(src, tgt)
    a, d = _err(R, t, R0, t0)
    assert a < 0.005 and d < 0.01, f"angle error {a:.4f} rad, position error {d:.4f} m"

def check_trimmed(fn):
    tgt = _room()
    R0, t0 = _rot(0.05), np.array([0.07, -0.04])
    src = (tgt - t0) @ R0
    r = np.random.default_rng(2)
    person = r.normal([2.0, 1.2], 0.12, (90, 2))
    src = np.vstack([src, person])
    R, t = fn(src, tgt, 0.75)
    a, d = _err(R, t, R0, t0)
    assert a < 0.005 and d < 0.01, f"angle error {a:.4f} rad, position error {d:.4f} m with a new object in view"
