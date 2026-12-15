ANSWERS = {'M1': (4.78, {'abs': 1e-06}), 'M2': 115, 'M3': (0.005, {'abs': 1e-09})}
CHOICES = {'K1': 'a'}
RUBRIC = {'K2': ['When samples are expensive, since old data is reused', 'Proximal Policy Optimization suits many fast parallel simulations', 'Off-policy training can be less stable and needs tuning', 'Demonstrations can be placed in the replay buffer']}
HINTS = {'buffer': 'A list plus a write index that wraps around.', 'tqc': 'reshape to (B, critics*M), sort, slice.', 'logp': 'Subtract log(1 - tanh(u)^2 + 1e-6) before summing.', 'sac': 'Critic loss: (Q(s,a) - r)^2. Actor loss: alpha*logp - Q(s, new action).'}
import numpy as np

def check_buffer(cls):
    b = cls(3)
    for i in range(5):
        b.add(i)
    assert len(b) == 3, "length stays at capacity"
    got = set(b.sample(200, np.random.default_rng(0)))
    assert got == {2, 3, 4}, f"should hold the newest three items, sampled {sorted(got)}"

def check_tqc(fn):
    import torch
    q = torch.tensor([[[1.0, 9.0, 3.0], [2.0, 8.0, 4.0]]])
    out = fn(torch.tensor([1.0]), torch.tensor([0.0]), q, 1, 0.5)
    assert torch.allclose(out, torch.tensor([[1.5, 2.0, 2.5, 3.0]])), f"got {out}"
    out = fn(torch.tensor([1.0]), torch.tensor([1.0]), q, 1, 0.5)
    assert torch.allclose(out, torch.ones(1, 4)), "no bootstrap when done"

def check_logp(fn):
    import torch
    u = torch.tensor([[0.3, -1.0], [2.0, 0.0]])
    mu, std = torch.zeros(2, 2), torch.ones(2, 2) * 0.5
    ref = (torch.distributions.Normal(mu, std).log_prob(u) - torch.log(1 - torch.tanh(u) ** 2)).sum(1)
    assert torch.allclose(fn(u, mu, std), ref, atol=1e-4), "include the tanh correction and sum over dimensions"

def check_sac(train):
    env = lambda s, a: -(np.asarray(a) - 0.6 * np.sin(3 * np.asarray(s))) ** 2
    policy = train(env, 1500, 0)
    s = np.linspace(-1, 1, 41)
    err = np.abs(np.asarray(policy(s)) - 0.6 * np.sin(3 * s)).mean()
    assert err < 0.12, f"mean action error {err:.3f}"
