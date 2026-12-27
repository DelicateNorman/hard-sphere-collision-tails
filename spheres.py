"""Independent numerical experiment: free flights to the first actual sphere hit."""

from random import Random
from mpmath import mp


def dot(p, q):
    return sum(x * y for x, y in zip(p, q))


def add(p, q, a=1):
    return tuple(x + a * y for x, y in zip(p, q))


def launch(L, seed):
    b = mp.mpf(1) / 16
    d = mp.mpf(1) / 256
    w = mp.mpf(1) / 32
    dirs = [(mp.one, 0, 0), (d, mp.sqrt(1 - d * d), 0)]
    sigma = mp.power(2, -28 * (L + 1))
    start = mp.power(2, -L - 2)
    rng = Random(seed)

    def noise(scale):
        return tuple(scale * rng.randint(-1000, 1000) / 1000 for _ in range(3))

    def child(parent, direction, intercept, slope):
        center, speed = parent
        x = add(center, direction, 1 + sigma * (intercept + start * slope))
        return x, add(speed, direction, slope)

    zero = (mp.zero,) * 3
    path, leaves = [(zero, zero)], []
    for j in range(L + 1):
        p, q = dirs[j % 2], dirs[(j + 1) % 2]
        a = mp.power(510, -j) if j < L else 1 / (mp.power(510, L - 1) * 512)
        t = 510 if j + 1 < L else 512
        c = 1 / (mp.mpf(512) * t) if j < L else 0
        path.append(child(path[-1], p, a * (1 - c) / 2 ** (j + 1), a * (2 * c - 1)))
        if j == L:
            break
        e = 2 * (b - 2 * w / t)
        f = -2 * w
        m = add(zero, p, (e - d * f) / (1 - d * d))
        m = add(m, q, (f - d * e) / (1 - d * d))
        leaf = (*m[:2], (-1) ** j * mp.sqrt(1 - dot(m, m)))
        leaves.append(child(path[-1], leaf, 0, a * b))
    x, u = zip(*(path + leaves))
    return (
        [add(y, noise(sigma**2)) for y in x],
        [add(y, noise(sigma)) for y in u],
        sigma,
        start,
    )


def run(L, seed, digits):
    mp.dps = digits
    x, u, sigma, tau = launch(L, seed)
    n = len(x)
    energy = sum(dot(z, z) for z in u)
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    hits = []
    step = 2 ** (L + 1)
    finish = 1 - tau
    worst = mp.zero
    while True:
        dt = (finish - tau) * sigma
        edge = None
        for i, j in pairs:
            r = add(x[i], x[j], -1)
            s = add(u[i], u[j], -1)
            b = dot(r, s)
            c = dot(r, r) - 1
            assert c > -mp.power(10, 4 - digits)
            if b >= 0:
                continue
            disc = b * b - dot(s, s) * c
            if disc > 0:
                delta = c / (mp.sqrt(disc) - b)
                if delta < dt:
                    dt, edge = delta, (i, j)
        if edge is None:
            break
        assert dt > 0
        x = [add(y, z, dt) for y, z in zip(x, u)]
        tau += dt / sigma
        i, j = edge
        r = add(x[i], x[j], -1)
        impulse = dot(r, add(u[j], u[i], -1))
        assert impulse > 0
        u[i] = add(u[i], r, impulse)
        u[j] = add(u[j], r, -impulse)
        grid = int(mp.nint(tau * step))
        worst = max(worst, abs(tau * step - grid))
        hits.append((grid, edge))
    # Predict each edge's hits separately, after the simulation is complete.
    expected = []
    for j in range(L + 1):
        h = step // (2**j)
        expected.extend((k, (j, j + 1)) for k in range(h // 2, step, h))
        if j < L:
            expected.extend((k, (j + 1, L + j + 2)) for k in range(h, step, h))
    assert sorted(hits) == sorted(expected)
    assert worst < mp.power(2, -4 * L)
    residual = abs(sum(dot(z, z) for z in u) - energy)
    assert residual < mp.power(10, 8 - digits)
    print(n, digits, seed, len(hits), mp.nstr(worst, 6), mp.nstr(residual, 4))


if __name__ == "__main__":
    for L in (2, 3, 4, 6):
        run(L, 123, 180)
    run(6, 123, 260)
    run(6, 789, 220)
