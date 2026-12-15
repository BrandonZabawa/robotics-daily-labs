ANSWERS = {'M1': (1.4859, {'abs': 0.001}), 'M2': 5000, 'M3': ([0.1, 1.2], {'abs': 1e-09})}
CHOICES = {'K1': 'a'}
RUBRIC = {'K2': ['The planner searches for actions that look cheap in the model', 'It exploits the errors', 'Long horizons make errors compound', 'Collect more data where the planner goes, and keep horizons short']}
HINTS = {'fit': 'Stack [S, U] and call np.linalg.lstsq.', 'rollout': 'Append A @ s + B @ u.', 'plan': 'Simulate all sequences at once: s @ A.T + U[:, t] @ B.T.'}
import numpy as np

def _ab():
    dt = 0.1
    A = np.array([[1, 0, dt, 0], [0, 1, 0, dt], [0, 0, 1, 0], [0, 0, 0, 1.0]])
    return A, np.array([[0, 0], [0, 0], [dt, 0], [0, dt]])

def check_fit(fn):
    A, B = _ab()
    A = A + 0.01
    r = np.random.default_rng(1)
    S, U = r.uniform(-1, 1, (50, 4)), r.uniform(-1, 1, (50, 2))
    Ah, Bh = fn(S, U, S @ A.T + U @ B.T)
    assert np.allclose(Ah, A) and np.allclose(Bh, B), "does not recover the true matrices"

def check_rollout(fn):
    A, B = _ab()
    U = np.array([[1.0, 0.0], [0.0, 1.0], [0.0, 0.0]])
    s0 = np.array([0.0, 0.0, 1.0, 0.0])
    ref = [s0]
    for u in U:
        ref.append(A @ ref[-1] + B @ u)
    out = np.asarray(fn(s0, U, A, B))
    assert out.shape == (4, 4) and np.allclose(out, ref), "states are wrong"

def check_plan(fn):
    A, B = _ab()
    r = np.random.default_rng(0)
    s, goal = np.zeros(4), np.array([1.0, -0.8, 0.0, 0.0])
    for _ in range(80):
        u = np.asarray(fn(s, goal, A, B, r))
        assert u.shape == (2,) and np.abs(u).max() <= 2.0 + 1e-9, "return one action inside the limits"
        s = A @ s + B @ u
    d = np.linalg.norm(s[:2] - goal[:2])
    assert d < 0.15, f"ends {d:.2f} from the goal"
