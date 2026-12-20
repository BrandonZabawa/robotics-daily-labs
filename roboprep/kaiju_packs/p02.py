"""Kaiju pack for P02. This file is a grader: read kaiju/REQUIREMENTS.md for the conditions instead.

Conventions from the lab: grids are boolean arrays (True = obstacle) indexed [row, col]; inflate(grid, r)
marks every cell within Euclidean distance r of an obstacle; astar(grid, start, goal, h=octile) returns
(path, expansions) with path a list of cells, 8-connected, no corner cutting, and (None, expansions) when
there is no path.
"""
import heapq
import time

import numpy as np

from roboprep.kaiju import Pack

PACK = Pack("P02")
req = PACK.req
SQ2 = np.sqrt(2)


def _grid(rng, lo=15, hi=30, dmin=0.1, dmax=0.35):
    h, w = rng.integers(lo, hi + 1, 2)
    return rng.random((h, w)) < rng.uniform(dmin, dmax)


def _free_pair(rng, g):
    h, w = g.shape
    s = (int(rng.integers(h)), int(rng.integers(w)))
    t = (int(rng.integers(h)), int(rng.integers(w)))
    g[s] = g[t] = False
    return s, t


def _dijkstra(g, s, t):
    h, w = g.shape
    dist, pq, done = {s: 0.0}, [(0.0, s)], set()
    while pq:
        d, u = heapq.heappop(pq)
        if u in done:
            continue
        if u == t:
            return d
        done.add(u)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx == dy == 0:
                    continue
                v = (u[0] + dx, u[1] + dy)
                if not (0 <= v[0] < h and 0 <= v[1] < w) or g[v]:
                    continue
                if dx and dy and (g[u[0] + dx, u[1]] or g[u[0], u[1] + dy]):
                    continue
                nd = d + (SQ2 if dx and dy else 1.0)
                if nd < dist.get(v, np.inf):
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))
    return None


def _cells(path):
    return [tuple(int(x) for x in c) for c in path]


def _check_path(g, path, s, t):
    path = _cells(path)
    assert path[0] == s and path[-1] == t, "path must start at %s and end at %s" % (s, t)
    cost = 0.0
    for a, b in zip(path, path[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]
        assert max(abs(dx), abs(dy)) == 1, "illegal jump %s -> %s" % (a, b)
        assert 0 <= b[0] < g.shape[0] and 0 <= b[1] < g.shape[1] and not g[b], "step into an obstacle or off the map at %s" % (b,)
        if dx and dy:
            assert not g[a[0] + dx, a[1]] and not g[a[0], a[1] + dy], "corner cut %s -> %s" % (a, b)
        cost += SQ2 if dx and dy else 1.0
    return cost


def _expected_disc(shape, cell, r):
    rows, cols = np.indices(shape)
    return (rows - cell[0]) ** 2 + (cols - cell[1]) ** 2 <= r * r


@req("P02-01", 1, "inflate returns a grid of the same shape that keeps every obstacle", 200, ["inflate"])
def _(f, rng, i):
    g = _grid(rng)
    out = np.asarray(f.inflate(g, int(rng.integers(0, 5))))
    assert out.shape == g.shape, "shape %s, expected %s" % (out.shape, g.shape)
    assert np.all(out.astype(bool)[g]), "an obstacle cell disappeared"


@req("P02-02", 1, "one obstacle inflated by r marks exactly the cells with dx^2 + dy^2 <= r^2, clipped at the borders", 300, ["inflate"])
def _(f, rng, i):
    g = np.zeros(tuple(rng.integers(5, 25, 2)), bool)
    c = (int(rng.integers(g.shape[0])), int(rng.integers(g.shape[1])))
    g[c] = True
    r = int(rng.integers(0, 6))
    out = np.asarray(f.inflate(g, r)).astype(bool)
    exp = _expected_disc(g.shape, c, r)
    assert np.array_equal(out, exp), "cell %s, r = %d: %d cells marked, expected %d" % (c, r, out.sum(), exp.sum())


@req("P02-03", 2, "radius 0 changes nothing", 100, ["inflate"])
def _(f, rng, i):
    g = _grid(rng)
    assert np.array_equal(np.asarray(f.inflate(g, 0)).astype(bool), g), "r = 0 changed the grid"


@req("P02-04", 2, "a bigger radius never marks fewer cells: inflate(g, r) is inside inflate(g, r + 1)", 200, ["inflate"])
def _(f, rng, i):
    g, r = _grid(rng, dmin=0.02, dmax=0.1), int(rng.integers(0, 5))
    a, b = np.asarray(f.inflate(g, r)).astype(bool), np.asarray(f.inflate(g, r + 1)).astype(bool)
    assert np.all(b[a]), "r = %d marks a cell that r + 1 does not" % r


@req("P02-05", 2, "inflating a union equals the union of the inflations", 200, ["inflate"])
def _(f, rng, i):
    a, b = _grid(rng, 20, 20, 0.02, 0.08), _grid(rng, 20, 20, 0.02, 0.08)
    r = int(rng.integers(0, 4))
    lhs = np.asarray(f.inflate(a | b, r)).astype(bool)
    rhs = np.asarray(f.inflate(a, r)).astype(bool) | np.asarray(f.inflate(b, r)).astype(bool)
    assert np.array_equal(lhs, rhs), "not consistent across obstacle sets"


@req("P02-06", 2, "inflate never modifies the grid it is given", 100, ["inflate"])
def _(f, rng, i):
    g = _grid(rng)
    g0 = g.copy()
    f.inflate(g, 3)
    assert np.array_equal(g, g0), "the input grid was modified"


@req("P02-07", 1, "octile(a, a) = 0, octile is symmetric, and equals max + (sqrt 2 - 1) min of the offsets", 300, ["octile"])
def _(f, rng, i):
    a = tuple(int(x) for x in rng.integers(-50, 50, 2))
    b = tuple(int(x) for x in rng.integers(-50, 50, 2))
    dx, dy = abs(a[0] - b[0]), abs(a[1] - b[1])
    assert abs(f.octile(a, a)) < 1e-12, "octile(a, a) is not 0"
    assert abs(f.octile(a, b) - f.octile(b, a)) < 1e-12, "not symmetric"
    assert abs(f.octile(a, b) - (max(dx, dy) + (SQ2 - 1) * min(dx, dy))) < 1e-9, "octile%s = %.4f" % ((a, b), f.octile(a, b))


@req("P02-08", 1, "octile never overestimates the true shortest path cost (admissible)", 200, ["octile"])
def _(f, rng, i):
    g = _grid(rng)
    s, t = _free_pair(rng, g)
    c = _dijkstra(g, s, t)
    if c is not None:
        assert f.octile(s, t) <= c + 1e-9, "octile %.4f > true cost %.4f" % (f.octile(s, t), c)


@req("P02-09", 1, "every A* path starts and ends right, moves 8-connected, avoids obstacles and never cuts a corner", 300, ["astar"])
def _(f, rng, i):
    g = _grid(rng)
    s, t = _free_pair(rng, g)
    path, _ = f.astar(g, s, t)
    if _dijkstra(g, s, t) is None:
        assert path is None, "found a path where none exists"
    else:
        assert path is not None, "no path found from %s to %s, but one exists" % (s, t)
        _check_path(g, path, s, t)


@req("P02-10", 1, "A* path cost equals the optimal cost (Dijkstra with the same moves)", 300, ["astar"])
def _(f, rng, i):
    g = _grid(rng)
    s, t = _free_pair(rng, g)
    best = _dijkstra(g, s, t)
    if best is not None:
        path, _ = f.astar(g, s, t)
        assert path is not None, "no path found"
        cost = _check_path(g, path, s, t)
        assert abs(cost - best) < 1e-9, "cost %.4f, optimal %.4f" % (cost, best)


@req("P02-11", 1, "no path returns (None, expansions): a goal inside an obstacle or walled in", 200, ["astar"])
def _(f, rng, i):
    g = _grid(rng, dmax=0.2)
    s, t = _free_pair(rng, g)
    if s == t:
        return
    if i % 2:
        g[t] = True
    else:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                v = (t[0] + dx, t[1] + dy)
                if (dx or dy) and 0 <= v[0] < g.shape[0] and 0 <= v[1] < g.shape[1]:
                    g[v] = True
        g[s] = False
        if max(abs(s[0] - t[0]), abs(s[1] - t[1])) <= 1:
            return
    out = f.astar(g, s, t)
    assert isinstance(out, tuple) and len(out) == 2, "astar must return (path, expansions)"
    assert out[0] is None, "returned a path to an unreachable goal"


@req("P02-12", 2, "start equal to goal gives the one-cell path [start]", 100, ["astar"])
def _(f, rng, i):
    g = _grid(rng)
    s, _ = _free_pair(rng, g)
    path, _ = f.astar(g, s, s)
    assert path is not None and _cells(path) == [s], "got %s" % (path,)


@req("P02-13", 2, "with a zero heuristic A* is still optimal (it becomes Dijkstra)", 100, ["astar"])
def _(f, rng, i):
    g = _grid(rng)
    s, t = _free_pair(rng, g)
    best = _dijkstra(g, s, t)
    if best is not None:
        path, _ = f.astar(g, s, t, h=lambda a, b: 0.0)
        assert path is not None and abs(_check_path(g, path, s, t) - best) < 1e-9, "not optimal with h = 0"


@req("P02-14", 2, "the octile heuristic never needs more expansions than the zero heuristic (2 allowed for ties)", 100, ["astar"])
def _(f, rng, i):
    g = _grid(rng, 25, 30, 0.05, 0.15)
    s, t = _free_pair(rng, g)
    if _dijkstra(g, s, t) is not None:
        _, n_oct = f.astar(g, s, t)
        _, n_zero = f.astar(g, s, t, h=lambda a, b: 0.0)
        assert n_oct <= n_zero + 2, "octile %d expansions, zero heuristic %d" % (n_oct, n_zero)


@req("P02-15", 3, "a 200 x 200 grid with 25% obstacles is solved corner to corner in under 3 seconds", 3, ["astar"])
def _(f, rng, i):
    g = rng.random((200, 200)) < 0.25
    s, t = (0, 0), (199, 199)
    g[s] = g[t] = False
    t0 = time.perf_counter()
    path, _ = f.astar(g, s, t)
    dt = time.perf_counter() - t0
    assert dt < 3.0, "took %.2f seconds" % dt
    best = _dijkstra(g, s, t)
    assert (path is None) == (best is None), "path found %s, path exists %s" % (path is not None, best is not None)
    if best is not None:
        assert abs(_check_path(g, path, s, t) - best) < 1e-9, "not optimal on the big grid"


@req("P02-16", 2, "start and goal may be tuples, lists or numpy arrays; the path comes back the same", 100, ["astar"])
def _(f, rng, i):
    g = _grid(rng, dmax=0.2)
    s, t = _free_pair(rng, g)
    if _dijkstra(g, s, t) is None:
        return
    ref = _cells(f.astar(g, s, t)[0])
    for a, b in ((list(s), list(t)), (np.array(s), np.array(t))):
        path, _ = f.astar(g, a, b)
        assert path is not None and _cells(path) == ref, "a different result for start and goal given as %s" % type(a).__name__
