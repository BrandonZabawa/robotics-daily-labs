ANSWERS = {'M1': (0.4, {'abs': 1e-09}), 'M2': 2, 'M3': (0.5, {'abs': 1e-09})}
CHOICES = {'K1': 'a'}
RUBRIC = {'K2': ['The controller already does most of the task', 'Less to learn, so fewer samples', 'The correction limit bounds unsafe behavior', 'Compare with the controller alone on the same trials']}
HINTS = {'jacobian': 'Columns: heading direction, d/dθ, d/dq1, d/dq2. Turning and joint 1 move the arm the same way.', 'dls': 'np.linalg.solve(J @ J.T + λ² I, e), then multiply by J.T.', 'residual': 'Two np.clip calls.'}
import numpy as np

def _hand(s):
    x, y, th, q1, q2 = s
    a, b = th + q1, th + q1 + q2
    return np.array([x + 0.4 * np.cos(a) + 0.3 * np.cos(b), y + 0.4 * np.sin(a) + 0.3 * np.sin(b)])

def _step(s, u, dt):
    x, y, th, q1, q2 = s
    return np.array([x + u[0] * np.cos(th) * dt, y + u[0] * np.sin(th) * dt, th + u[1] * dt, q1 + u[2] * dt, q2 + u[3] * dt])

def check_jacobian(fn):
    r = np.random.default_rng(0)
    for _ in range(4):
        s = r.uniform(-1, 1, 5)
        J = np.asarray(fn(s, (0.4, 0.3)))
        assert J.shape == (2, 4), f"shape {J.shape}, expected (2, 4)"
        num = np.column_stack([(_hand(_step(s, e, 1e-7)) - _hand(s)) / 1e-7 for e in np.eye(4)])
        assert np.allclose(J, num, atol=1e-5), "does not match the finite difference of the hand position"

def check_dls(fn):
    J = np.array([[1.0, 0.0, 2.0], [0.0, 1.0, 1.0]])
    e = np.array([0.3, -0.2])
    ref = J.T @ np.linalg.inv(J @ J.T + 0.25 * np.eye(2)) @ e
    assert np.allclose(fn(J, e, 0.5), ref), "wrong formula"
    u = fn(np.array([[1.0, 1.0], [1.0, 1.0]]), e, 0.1)
    assert np.isfinite(u).all() and np.linalg.norm(u) < 5, "must stay bounded at a singularity"

def check_residual(fn):
    out = fn(np.array([0.4, 0.95, -0.9]), np.array([0.3, 0.3, -0.05]), 0.1, 1.0)
    assert np.allclose(out, [0.5, 1.0, -0.95]), f"got {out}"
