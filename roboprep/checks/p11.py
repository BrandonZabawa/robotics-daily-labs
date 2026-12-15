ANSWERS = {'M1': (2.71, {'abs': 1e-06}), 'M2': (2.4, {'abs': 1e-06}), 'M3': ([-1.0, 1.0], {'abs': 1e-09})}
CHOICES = {'K1': 'a'}
RUBRIC = {'K2': ['Policy gradients handle continuous actions directly', 'Proximal Policy Optimization is on-policy and uses many samples', 'Off-policy methods reuse old data', 'Reward design and domain randomization decide what transfers']}
HINTS = {'returns': 'Loop backwards.', 'gae': 'Loop backwards with delta first.', 'ppo': 'torch.min of the plain and clipped products.', 'bandit': 'loss = -log_prob(a) * (reward - baseline)'}
import numpy as np

def check_returns(fn):
    assert np.allclose(fn([1, 0, 2], 0.5), [1.5, 1.0, 2.0]), "wrong returns"
    assert np.allclose(fn([1, 1, 1], 1.0), [3, 2, 1])

def check_gae(fn):
    r, v = [1.0, 2.0, 3.0], [0.5, 1.0, 1.5, 2.0]
    d = [r[t] + 0.9 * v[t + 1] - v[t] for t in range(3)]
    a2 = d[2]
    a1 = d[1] + 0.72 * a2
    assert np.allclose(fn(r, v, 0.9, 0.8), [d[0] + 0.72 * a1, a1, a2]), "wrong advantages"
    assert np.allclose(fn(r, v, 0.9, 0.0), d), "with lambda 0 the advantage is the one step error"

def check_ppo(fn):
    import torch
    old = torch.zeros(4)
    new = torch.log(torch.tensor([1.5, 0.5, 1.5, 0.5]))
    adv = torch.tensor([2.0, 2.0, -2.0, -2.0])
    got = float(fn(new, old, adv, 0.2))
    assert np.isclose(got, -np.mean([2.4, 1.0, -3.0, -1.6])), f"got {got:.3f}"
    p = torch.tensor([float(np.log(1.5))], requires_grad=True)
    fn(p, torch.zeros(1), torch.tensor([2.0]), 0.2).backward()
    assert float(p.grad[0]) == 0.0, "no gradient once the ratio is past the clip in the helpful direction"

def check_bandit(train):
    means = np.array([0.2, 0.5, 0.9])
    r = np.random.default_rng(3)
    probs = np.asarray(train(lambda a: float(means[a] + r.normal(0, 0.1)), 1500, 0))
    assert probs.shape == (3,) and np.isclose(probs.sum(), 1), "return three probabilities"
    assert probs[2] > 0.9, f"probability of the best arm is {probs[2]:.2f}"
