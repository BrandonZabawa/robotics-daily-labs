ANSWERS = {'M1': 10000, 'M2': (0.75, {'abs': 1e-06}), 'M3': (0.125, {'abs': 1e-09})}
CHOICES = {'K1': 'b'}
RUBRIC = {'K2': ['Fewer decisions, so errors compound less', 'Captures motion over time such as pauses', 'Less reactive to new observations inside a chunk', 'Temporal ensembling or shorter execution reduces the cost']}
HINTS = {'attention': 'Set masked scores to -inf before the softmax.', 'chunks': 'Build an index array (T, k) and clip it with np.minimum.', 'policy': 'queries is an nn.Parameter of shape (8, width); attend over the queries plus the encoded observation.'}
import numpy as np

def check_attention(fn):
    r = np.random.default_rng(0)
    Q, K, V = r.normal(0, 1, (4, 6)), r.normal(0, 1, (5, 6)), r.normal(0, 1, (5, 3))
    s = Q @ K.T / np.sqrt(6)
    w = np.exp(s) / np.exp(s).sum(1, keepdims=True)
    out, got = fn(Q, K, V)
    assert np.allclose(got, w) and np.allclose(out, w @ V), "weights or output are wrong (check the scaling and softmax axis)"
    mask = np.tril(np.ones((4, 5), bool))
    out, got = fn(Q, K, V, mask)
    assert np.allclose(got[~mask], 0) and np.allclose(got.sum(1), 1), "masked positions need zero weight and rows must sum to 1"
    big, _ = fn(Q * 1000, K, V)
    assert np.isfinite(big).all(), "large scores must not overflow"

def check_chunks(fn):
    a = np.arange(10.0).reshape(5, 2)
    chunks, valid = fn(a, 3)
    assert chunks.shape == (5, 3, 2) and valid.shape == (5, 3), f"shapes {chunks.shape}, {valid.shape}"
    assert np.allclose(chunks[1], a[1:4]) and np.allclose(chunks[4], a[[4, 4, 4]]), "chunk contents are wrong"
    assert valid[2].tolist() == [True, True, True] and valid[3].tolist() == [True, True, False], "valid mask is wrong"

def check_policy(train):
    import torch
    prof = np.sin(np.linspace(0.2, 2.9, 8))
    def demos(n, seed):
        X = np.random.default_rng(seed).uniform(-1, 1, (n, 2))
        return torch.tensor(X, dtype=torch.float32), torch.tensor(X[:, None] * prof[None, :, None], dtype=torch.float32)
    X, Y = demos(512, 0)
    model = train(X, Y, 300, 0)
    Xv, Yv = demos(200, 7)
    with torch.no_grad():
        out = model(Xv)
    assert out.shape == Yv.shape, f"output shape {tuple(out.shape)}, expected (200, 8, 2)"
    mse = float(((out - Yv) ** 2).mean())
    assert mse < 2e-3, f"error on new observations is {mse:.2e}"
    assert any(isinstance(m, torch.nn.MultiheadAttention) for m in model.modules()), "use nn.MultiheadAttention"
