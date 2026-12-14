ANSWERS = {'M1': 138, 'M2': (0.5, {'abs': 1e-09}), 'M3': 180000}
CHOICES = {'K1': 'a'}
RUBRIC = {'K2': ['The global one covers the whole map for route planning', 'The local one is a small rolling window around the robot', 'The local one updates faster from live sensors', 'Each can have its own layers, resolution and rate']}
HINTS = {'inflation': 'Check the cases in the order of the table.', 'simulate': 'Compute x, y and theta together from the old theta.', 'choose': 'Broadcast path[:, None, :2] - obstacles[None] to get all distances.'}
import numpy as np

def check_inflation(fn):
    got = [fn(d, 0.3, 1.0, 3.0) for d in (0.0, 0.2, 0.3, 0.5, 1.0, 1.01)]
    assert got == [254, 253, 253, 138, 30, 0], f"got {got}"

def check_simulate(fn):
    out = np.asarray(fn((0.0, 0.0, 0.0), 1.0, 0.0, 0.1, 10))
    assert out.shape == (10, 3) and np.allclose(out[-1], [1, 0, 0]), "straight line is wrong"
    out = np.asarray(fn((1.0, 2.0, np.pi / 2), 0.5, 1.0, 0.1, 2))
    assert np.allclose(out[0], [1.0, 2.05, np.pi / 2 + 0.1], atol=1e-9), "use the heading from before the step"

def check_choose(fn):
    cands = [(0.5, 0.0), (0.5, 0.8), (0.5, -0.8), (0.0, 1.0)]
    goal = np.array([2.0, 0.0])
    none = np.zeros((0, 2))
    assert tuple(fn((0, 0, 0), goal, none, cands, 0.2)) == (0.5, 0.0), "with no obstacles, drive at the goal"
    wall = np.array([[0.6, 0.0], [0.6, -0.15]])
    assert tuple(fn((0, 0, 0), goal, wall, cands, 0.15)) == (0.5, 0.8), "go around on the open side"
    ring = np.array([[0.1, 0.0], [-0.1, 0.0]])
    assert fn((0, 0, 0), goal, ring, cands, 0.2) is None, "return None when every command collides"
