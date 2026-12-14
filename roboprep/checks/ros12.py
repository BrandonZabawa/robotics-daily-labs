ANSWERS = {'M1': ([1.0, 1.0], {'abs': 1e-09}), 'M2': (2.0, {'abs': 1e-09}), 'M3': 21}
CHOICES = {'K1': 'a'}
RUBRIC = {'K2': ['Inverse kinematics only solves the end pose', 'The goal state or the way there can collide', 'Joint limits restrict the path', 'A sampling planner can run out of time in narrow passages']}
HINTS = {'state': 'Closest point on a segment: project, then clip the parameter to 0..1.', 'edge': 'n = ceil(largest joint change / step), then check n + 1 states.', 'time': 'np.diff, divide by vmax, take the max per row, cumulative sum.'}
import numpy as np

def check_state(fn):
    L = [1.0, 1.0]
    assert fn([0, 0], L, []) is True or fn([0, 0], L, []) == True, "no obstacles means free"
    assert not fn([0, 0], L, [(1.5, 0.05, 0.1)]), "second link hits the circle"
    assert not fn([0, 0], L, [(0.5, 0.0, 0.1)]), "check the middle of a link, not only its ends"
    assert fn([0, 0], L, [(2.5, 0.0, 0.1)]), "beyond the tip is free"
    assert fn([np.pi / 2, -np.pi / 2], L, [(1.0, 0.0, 0.2)]), "link angles accumulate"
    assert not fn([np.pi / 2, -np.pi / 2], L, [(0.0, 0.5, 0.1)])

def check_edge(fn):
    seen = []
    def free(q):
        seen.append(np.array(q))
        return True
    assert fn([0.0, 0.0], [1.0, 0.5], free, 0.05)
    s = np.array(seen)
    assert np.allclose(s[0], [0, 0]) and np.allclose(s[-1], [1.0, 0.5]), "include both ends"
    assert np.abs(np.diff(s, axis=0)).max() <= 0.05 + 1e-9, "a joint moved more than step between checks"
    assert not fn([0.0], [1.0], lambda q: not 0.4 < q[0] < 0.5, 0.05), "a collision in the middle must be found"

def check_time(fn):
    path = np.array([[0.0, 0.0], [1.0, 0.4], [1.0, 1.4], [0.5, 1.4]])
    assert np.allclose(fn(path, np.array([0.5, 1.0])), [0, 2.0, 3.0, 4.0]), "the slowest joint sets each segment time"
