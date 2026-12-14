ANSWERS = {'M1': (0.72, {'abs': 1e-06}), 'M2': (1.0, {'abs': 1e-06}), 'M3': (0.0, {'abs': 1e-09})}
CHOICES = {'K1': 'a'}
RUBRIC = {'K2': ['Demonstrations have several valid ways to do the task', 'Inference takes many steps, so check the latency budget', 'Fewer sampling steps trade quality for speed', 'Compare on the same trials with a success rate, not training loss']}
HINTS = {'noise': 'Index alpha_bar with t, then add a trailing dimension.', 'sample': 'Loop t from the last step down to 0; add noise only when t > 0.', 'train': 'Sample random rows, random t and random eps; the target is eps.'}
import numpy as np

def _sched():
    import torch
    betas = torch.linspace(1e-4, 0.2, 50)
    return betas, torch.cumprod(1 - betas, 0)

def check_noise(fn):
    import torch
    _, ab = _sched()
    x0, eps = torch.tensor([[2.0], [-1.0]]), torch.tensor([[0.5], [1.0]])
    t = torch.tensor([3, 40])
    out = fn(x0, eps, t, ab)
    ref = ab[t][:, None].sqrt() * x0 + (1 - ab[t][:, None]).sqrt() * eps
    assert tuple(out.shape) == (2, 1) and torch.allclose(out, ref), "wrong value or shape"

def _modes(x):
    x = np.asarray(x).ravel()
    return (np.abs(x - 1) < 0.25).mean(), (np.abs(x + 1) < 0.25).mean()

def check_sample(fn):
    import torch
    betas, ab = _sched()
    def best(x, t):
        a = ab[t][:, None]
        mean = torch.tanh(a.sqrt() * x / (1 - a))
        return (x - a.sqrt() * mean) / (1 - a).sqrt()
    x = fn(best, betas, 2000, 0)
    assert tuple(x.shape) == (2000, 1), f"shape {tuple(x.shape)}"
    hi, lo = _modes(x)
    assert hi > 0.4 and lo > 0.4, f"with a perfect denoiser both modes should appear; got {hi:.2f} near +1 and {lo:.2f} near -1"

def check_train(train):
    import torch
    betas, ab = _sched()
    r = np.random.default_rng(0)
    x0 = torch.tensor((r.choice([-1.0, 1.0], 2000) + r.normal(0, 0.05, 2000))[:, None], dtype=torch.float32)
    model = train(x0, ab, 1500, 0)
    g = torch.Generator().manual_seed(1)
    x = torch.randn(1000, 1, generator=g)
    with torch.no_grad():
        for t in range(49, -1, -1):
            eps = model(x, torch.full((1000,), t, dtype=torch.long))
            x = (x - betas[t] / (1 - ab[t]).sqrt() * eps) / (1 - betas[t]).sqrt()
            if t > 0:
                x = x + betas[t].sqrt() * torch.randn(1000, 1, generator=g)
    hi, lo = _modes(x)
    assert hi + lo > 0.8 and min(hi, lo) > 0.3, f"samples near +1: {hi:.2f}, near -1: {lo:.2f}"
