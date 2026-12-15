ANSWERS = {'M1': (0.142857, {'abs': 0.0001}), 'M2': (0.72727, {'abs': 0.001}), 'M3': (0.66667, {'abs': 0.001})}
CHOICES = {'K1': 'a'}
RUBRIC = {'K2': ['Predicting all background already scores 98%', 'Overlap metrics ignore the large correct background', 'A missed object shows as zero overlap', 'Precision and recall show which way it fails']}
HINTS = {'iou': 'Clamp the overlap width and height at zero.', 'nms': 'Keep a box only if it overlaps no kept box above the threshold.', 'ap': 'np.maximum.accumulate on the reversed precision.', 'dice': 'Handle the empty case first.'}
import numpy as np

def check_iou(fn):
    assert np.isclose(fn((0, 0, 4, 4), (2, 2, 6, 6)), 4 / 28), "partial overlap is wrong"
    assert fn((0, 0, 1, 1), (3, 3, 4, 4)) == 0, "disjoint boxes must give 0 (clamp the width and height)"
    assert np.isclose(fn((0, 0, 4, 4), (1, 1, 2, 2)), 1 / 16) and np.isclose(fn((0, 0, 2, 3), (0, 0, 2, 3)), 1), "nested or identical boxes are wrong"

def check_nms(fn):
    b = np.array([[0, 0, 10, 10], [1, 1, 11, 11], [20, 20, 30, 30], [0, 0, 10, 9], [21, 21, 31, 31]], float)
    s = np.array([0.8, 0.9, 0.6, 0.7, 0.95])
    assert [int(i) for i in fn(b, s, 0.5)] == [4, 1], "expected indices [4, 1]"
    assert [int(i) for i in fn(b, s, 1.0)] == [4, 1, 0, 3, 2], "with threshold 1 nothing is removed; keep score order"

def check_ap(fn):
    assert np.isclose(fn([0.9, 0.8, 0.7], [True, True, True], 3), 1.0), "perfect detections score 1"
    got = fn([0.5, 0.9, 0.8, 0.7], [True, True, False, True], 4)
    assert np.isclose(got, 0.25 * 1 + 0.5 * 0.75), f"got {got:.4f}, expected 0.625"
    assert fn([0.9, 0.8], [False, False], 2) == 0

def check_dice(fn):
    a = np.zeros((4, 4), bool)
    b = a.copy()
    assert fn(a, b) == 1.0, "two empty masks score 1"
    a[:2] = True
    b[1:3] = True
    assert np.isclose(fn(a, b), 0.5), "half overlapping masks give 0.5"
