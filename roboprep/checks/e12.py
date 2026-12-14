ANSWERS = {'M1': (0.25, {'abs': 1e-06}), 'M2': (1.498, {'abs': 0.002}), 'M3': 3}
CHOICES = {'K1': 'a'}
RUBRIC = {'K2': ['Image-based measures error in the image', 'It tolerates calibration error better', 'Its path in 3D can be strange and it needs depth', 'Position-based needs a full pose estimate and is sensitive to its errors']}
HINTS = {'matrix': 'Copy the two rows from the map above.', 'servo': 'np.linalg.pinv of the stacked (2N, 6) matrix.', 'limit': 'k = max(1, linear_norm / max_lin, angular_norm / max_ang).'}
import numpy as np

def _proj(P):
    return P[:, :2] / P[:, 2:3]

def _step(P, v, dt):
    return P + dt * (-v[:3] - np.cross(v[3:], P))

def check_matrix(fn):
    r = np.random.default_rng(0)
    for _ in range(5):
        P = r.uniform([-0.3, -0.3, 0.5], [0.3, 0.3, 1.5], (1, 3))
        x, y = _proj(P)[0]
        L = np.asarray(fn(x, y, P[0, 2]))
        assert L.shape == (2, 6), f"shape {L.shape}, expected (2, 6)"
        num = np.column_stack([(_proj(_step(P, e, 1e-6)) - _proj(P))[0] / 1e-6 for e in np.eye(6)])
        assert np.allclose(L, num, atol=1e-4), "does not match the finite difference of the projection"

def check_servo(fn):
    target = np.array([[-0.1, -0.1, 1.0], [0.1, -0.1, 1.0], [0.1, 0.1, 1.0], [-0.1, 0.1, 1.0]])
    goal = _proj(target)
    c, s = np.cos(0.3), np.sin(0.3)
    P = target @ np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]).T + [0.1, -0.05, 0.3]
    for _ in range(300):
        v = np.asarray(fn(_proj(P), goal, P[:, 2], 1.0))
        assert v.shape == (6,), f"velocity shape {v.shape}, expected (6,)"
        P = _step(P, v, 0.05)
    err = np.abs(_proj(P) - goal).max()
    assert err < 1e-3, f"image error after 15 s is {err:.4f}"

def check_limit(fn):
    v = np.array([0.3, 0.4, 0.0, 0.0, 0.0, 0.3])
    out = np.asarray(fn(v, 0.1, 0.3))
    assert np.allclose(out, v / 5), "scale the whole vector by one factor"
    v = np.array([0.01, 0.0, 0.0, 0.0, 0.0, 0.9])
    assert np.allclose(fn(v, 0.1, 0.3), v / 3), "the angular limit must also be applied"
    v = np.array([0.01, 0.02, 0.0, 0.0, 0.1, 0.0])
    assert np.allclose(fn(v, 0.1, 0.3), v), "a velocity inside the limits must not change"
