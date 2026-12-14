ANSWERS = {'M1': (0.05, {'abs': 1e-09}), 'M2': (0.021484, {'abs': 0.0001}), 'M3': (0.1, {'abs': 1e-09})}
CHOICES = {'K1': 'a'}
RUBRIC = {'K2': ['The difference is not significant at 0.05', 'That does not show the two are equal', 'Report the intervals and the paired counts', 'Run more trials or training seeds before claiming a gain']}
HINTS = {'wilson': 'Follow the formula term by term.', 'mcnemar': 'math.comb; handle b + c = 0.', 'trials': 'Use math.ceil at the end.'}
import math

def _near(a, b, tol=1e-6):
    return abs(a - b) < tol

def check_wilson(fn):
    lo, hi = fn(17, 20)
    assert _near(lo, 0.639582, 1e-4) and _near(hi, 0.947598, 1e-4), f"17 of 20 gave ({lo:.4f}, {hi:.4f})"
    lo, hi = fn(0, 30)
    assert _near(lo, 0.0, 1e-9) and 0.10 < hi < 0.12, "0 of 30 must give a non-zero upper bound"

def check_mcnemar(fn):
    assert _near(fn(1, 9), 22 / 1024) and _near(fn(9, 1), 22 / 1024), "symmetric in b and c"
    assert fn(0, 0) == 1.0 and fn(5, 5) == 1.0, "p is capped at 1"
    assert _near(fn(0, 8), 2 / 256)

def check_trials(fn):
    assert fn(0.5, 0.7) == 93, f"0.5 versus 0.7 needs 93, got {fn(0.5, 0.7)}"
    assert fn(0.85, 0.95) > fn(0.5, 0.8), "a smaller gap needs more trials"
