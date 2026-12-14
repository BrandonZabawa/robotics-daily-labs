ANSWERS = {'M1': (0.5, {'abs': 1e-09}), 'M2': (0.0, {'abs': 1e-09}), 'M3': 100}
CHOICES = {'K1': 'a'}
RUBRIC = {'K2': ['Too large: the latent carries nothing and the model averages the styles', 'That is posterior collapse', 'Too small: the latent stores anything, so zero at run time may be untypical', 'Judge by success rate on the robot or simulator, not training loss']}
HINTS = {'kl': '-0.5 * (1 + logvar - mu**2 - exp(logvar)), sum dim 1, mean.', 'loss': 'Index the absolute error with the boolean mask, then mean.', 'act': 'Feed [observation token, z token, K query tokens] through nn.TransformerEncoder and read the query outputs.'}
import numpy as np

def check_kl(fn):
    import torch
    mu = torch.tensor([[1.0, 0.0], [0.0, 2.0]])
    lv = torch.tensor([[0.0, 0.0], [float(np.log(4)), 0.0]])
    ref = float(np.mean([0.5, 0.5 * (4 - 1 - np.log(4)) + 2.0]))
    assert np.isclose(float(fn(mu, lv)), ref), "wrong value (sum over dimensions, mean over the batch)"

def check_loss(fn):
    import torch
    pred, tgt = torch.zeros(2, 3, 2), torch.ones(2, 3, 2)
    tgt[1, 2] = 100.0
    valid = torch.tensor([[True, True, True], [True, True, False]])
    mu, lv = torch.ones(2, 1), torch.zeros(2, 1)
    assert np.isclose(float(fn(pred, tgt, valid, mu, lv, 0.0)), 1.0), "invalid steps must not count, and use absolute error"
    assert np.isclose(float(fn(pred, tgt, valid, mu, lv, 10.0)), 6.0), "add beta times the KL term"

def check_act(train):
    import torch
    prof = np.sin(np.linspace(0.2, 2.9, 8))
    def demos(n, seed):
        r = np.random.default_rng(seed)
        obs = r.uniform(-1, 1, (n, 2))
        side = r.choice([-1.0, 1.0], n)
        Y = obs[:, None, :] * prof[None, :, None]
        Y[:, :, 1] += 0.5 * side[:, None] * prof[None]
        return torch.tensor(obs, dtype=torch.float32), torch.tensor(Y, dtype=torch.float32)
    X, Y = demos(512, 0)
    model = train(X, Y, 600, 0).eval()
    Xv, Yv = demos(200, 5)
    with torch.no_grad():
        mu, _ = model.encode(Xv, Yv)
        rec = model.decode(Xv, mu)
        run = model.decode(Xv, torch.zeros(200, model.z_dim))
    assert rec.shape == Yv.shape and run.shape == Yv.shape, f"chunk shape {tuple(rec.shape)}"
    err = float((rec - Yv).abs().mean())
    assert err < 0.08, f"with the style latent the error is {err:.3f}; the latent must carry the left or right choice"
    base = float((run[:, :, 0] - Yv[:, :, 0]).abs().mean())
    assert base < 0.12, f"with z = 0 the observation-driven dimension has error {base:.3f}"
    kinds = (torch.nn.MultiheadAttention,)
    assert any(isinstance(m, kinds) for m in model.modules()), "use transformer or attention layers"
