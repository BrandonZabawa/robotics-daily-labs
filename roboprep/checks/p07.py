ANSWERS = {'M1': 32, 'M2': 448, 'M3': (1.1, {'abs': 1e-06})}
CHOICES = {'K1': 'b'}
RUBRIC = {'K2': ['The same weights are reused at every position', 'Far fewer parameters', 'A shifted object gives a shifted response', 'Nearby pixels are related, and depth widens the view']}
HINTS = {'backprop': 'g = 2 * diff / diff.size; the hidden gradient is (g @ W2.T) * (1 - h**2).', 'cnn': 'Two Conv2d + ReLU blocks, a global pooling layer, then Linear(16, 2). Use cross_entropy.', 'stop': 'Track the best index and a counter that resets on improvement.'}
import numpy as np

def check_backprop(fn):
    r = np.random.default_rng(0)
    p = [r.normal(0, 1, (3, 5)), r.normal(0, 1, 5), r.normal(0, 1, (5, 2)), r.normal(0, 1, 2)]
    X, y = r.normal(0, 1, (7, 3)), r.normal(0, 1, (7, 2))
    def f(q):
        return np.mean((np.tanh(X @ q[0] + q[1]) @ q[2] + q[3] - y) ** 2)
    loss, grads = fn(*p, X, y)
    assert np.isclose(loss, f(p)), "loss is wrong"
    for k in range(4):
        num = np.zeros_like(p[k])
        for i in np.ndindex(p[k].shape):
            a, b = [x.copy() for x in p], [x.copy() for x in p]
            a[k][i] += 1e-6
            b[k][i] -= 1e-6
            num[i] = (f(a) - f(b)) / 2e-6
        assert np.shape(grads[k]) == p[k].shape and np.allclose(grads[k], num, atol=1e-6), f"gradient {['dW1', 'db1', 'dW2', 'db2'][k]} is wrong"

def _bars(n, seed):
    import torch
    r = np.random.default_rng(seed)
    X, y = r.normal(0, 0.1, (n, 1, 16, 16)), r.integers(0, 2, n)
    for i in range(n):
        a, b = r.integers(1, 15), r.integers(0, 8)
        if y[i] == 0:
            X[i, 0, a, b:b + 8] += 1
        else:
            X[i, 0, b:b + 8, a] += 1
    return torch.tensor(X, dtype=torch.float32), torch.tensor(y)

def check_cnn(train):
    import torch
    X, y = _bars(256, 1)
    model = train(X, y, 60, 0)
    Xv, yv = _bars(400, 99)
    with torch.no_grad():
        out = model(Xv)
    assert tuple(out.shape) == (400, 2), f"output shape {tuple(out.shape)}, expected (400, 2)"
    acc = float((out.argmax(1) == yv).float().mean())
    assert acc > 0.95, f"accuracy on new images is {acc:.2f}"
    n = sum(p.numel() for p in model.parameters())
    assert any(isinstance(m, torch.nn.Conv2d) for m in model.modules()), "use a convolution layer"
    assert n < 20000, f"{n} parameters; keep it under 20000"

def check_stop(fn):
    assert fn([5, 4, 3, 3.5, 3.2, 2.0], 2) == 2, "must stop before reaching the later improvement"
    assert fn([5, 4, 3, 3.5, 2.9, 2.0], 2) == 5, "the counter resets on a new lowest value"
    assert fn([1.0, 2.0, 3.0], 5) == 0 and fn([3.0, 3.0, 3.0], 2) == 0, "an equal value is not an improvement"
