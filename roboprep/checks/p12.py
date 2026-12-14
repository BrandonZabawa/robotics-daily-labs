ANSWERS = {'M1': (0.0078125, {'abs': 1e-09}), 'M2': 35, 'M3': (0.01, {'abs': 1e-09})}
CHOICES = {'K1': 'a'}
RUBRIC = {'K2': ['Predict chunks of actions per model call', 'Use a slow reasoning model with a fast action head or controller', 'Keep a safety layer running at the high rate', 'Measure latency on the actual compute']}
HINTS = {'tokenize': 'Scale to 0..bins, floor, clip.', 'detokenize': 'Add 0.5 before multiplying by the bin width.', 'vla': 'Concatenate an instruction embedding with the vision vector; output 2 * bins logits.'}
import numpy as np

def check_tokenize(fn):
    got = np.asarray(fn(np.array([-1.0, -0.76, 0.0, 0.99, 1.0, 5.0, -5.0]), -1, 1, 8))
    assert got.tolist() == [0, 0, 4, 7, 7, 7, 0], f"got {got.tolist()}"
    assert np.issubdtype(got.dtype, np.integer), "tokens are integers"

def check_detokenize(fn):
    assert np.allclose(fn(np.array([0, 4, 7]), -1, 1, 8), [-0.875, 0.125, 0.875]), "decode to the bin centers"

def check_vla(train):
    def data(n, seed):
        r = np.random.default_rng(seed)
        vis, instr = r.uniform(-1, 1, (n, 4)), r.integers(0, 2, n)
        return instr, vis, np.where(instr[:, None] == 0, vis[:, :2], vis[:, 2:])
    i, v, a = data(4000, 0)
    tok = np.clip(np.floor((a + 1) / 2 * 21), 0, 20).astype(int)
    predict = train(i, v, tok, 21, 0)
    iv, vv, av = data(500, 9)
    out = np.asarray(predict(iv, vv))
    assert out.shape == (500, 2), f"shape {out.shape}, expected (500, 2)"
    err = np.abs(-1 + (out + 0.5) * 2 / 21 - av).mean()
    assert err < 0.12, f"mean action error on new scenes is {err:.3f}"
    flipped = np.asarray(predict(1 - iv, vv))
    assert (flipped != out).any(axis=1).mean() > 0.7, "changing the instruction should change the action"
