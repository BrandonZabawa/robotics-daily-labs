ANSWERS = {'M1': 35, 'M2': (0.3, {'abs': 1e-06}), 'M3': 6250}
CHOICES = {'K1': 'b'}
RUBRIC = {'K2': ['Least squares is pulled away by objects and outliers', 'RANSAC fits minimal samples and keeps the one with most inliers', 'The threshold should match the sensor noise', 'A larger wall or box face can win, so restrict the normal direction or the region']}
HINTS = {'voxel': 'np.unique(keys, axis=0, return_inverse=True), then np.add.at and np.bincount.', 'ransac': 'n = cross(b - a, c - a), normalize, flip if n[2] < 0, d = -n @ a.', 'cluster': 'Flood fill: a stack of indices and a seen mask.'}
import numpy as np

def check_voxel(fn):
    r = np.random.default_rng(3)
    p = r.uniform(-1, 1, (500, 3))
    out = np.asarray(fn(p, 0.25))
    keys = np.floor(p / 0.25).astype(int)
    uniq = np.unique(keys, axis=0)
    assert out.shape == (len(uniq), 3), f"expected {len(uniq)} points, got shape {out.shape}"
    ref = np.array([p[(keys == k).all(axis=1)].mean(axis=0) for k in uniq])
    order = lambda a: a[np.lexsort(a.T)]
    assert np.allclose(order(out), order(ref)), "each output must be the mean of the points in one voxel"

def check_ransac(fn):
    r = np.random.default_rng(4)
    xy = r.uniform(-0.5, 0.5, (1500, 2))
    z = 0.2 * xy[:, 0] - 0.1 * xy[:, 1] + 0.4 + r.normal(0, 0.001, 1500)
    plane = np.c_[xy, z]
    other = r.uniform(-0.5, 0.5, (600, 3)) + [0, 0, 0.9]
    pts = np.vstack([plane, other])
    n, d, mask = fn(pts, 0.008, 200, np.random.default_rng(0))
    true = np.array([-0.2, 0.1, 1.0])
    k = np.linalg.norm(true)
    true, td = true / k, -0.4 / k
    assert abs(np.linalg.norm(n) - 1) < 1e-6 and n[2] >= 0, "normal must be unit length with n_z >= 0"
    assert np.degrees(np.arccos(np.clip(n @ true, -1, 1))) < 1.0, "plane normal is off by more than 1 degree"
    assert abs(d - td) < 0.005, f"offset d={d:.3f}, expected about {td:.3f}"
    mask = np.asarray(mask)
    assert mask.dtype == bool and mask[:1500].mean() > 0.98 and mask[1500:].mean() < 0.05, "inlier mask is wrong"

def check_cluster(fn):
    r = np.random.default_rng(5)
    sizes = [200, 120, 60]
    blobs = [r.uniform(0, 0.08, (s, 3)) + [i * 0.4, 0, 0] for i, s in enumerate(sizes)]
    noise = np.c_[np.arange(10) * 0.2, np.full(10, 1.0), np.zeros(10)]
    pts = np.vstack([*blobs, noise])
    perm = r.permutation(len(pts))
    pts = pts[perm]
    out = fn(pts, 0.04, 20)
    assert [len(c) for c in out] == sizes, f"cluster sizes {[len(c) for c in out]}, expected {sizes}"
    owner = np.r_[np.repeat([0, 1, 2], sizes), np.full(10, -1)][perm]
    for i, c in enumerate(out):
        assert set(owner[np.asarray(c)]) == {i}, "a cluster mixes two objects"
