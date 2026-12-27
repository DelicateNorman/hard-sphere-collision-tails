"""Exact replay in the normal coordinates of the hard-sphere tangent cone."""

from fractions import Fraction as Q

beta, w, v = Q(1, 16), Q(1, 32), Q(1, 512)


def data(L):
    # Edge indices 2j = A_j, 2j+1 = B_j. Spine vertices first.
    assert L >= 2
    edges, g, z, speeds = [], [], [], []
    gram = [{i: Q(1)} for i in range(2 * L + 1)]

    def pair(i, k, weight):
        gram[i][k] = gram[k][i] = -weight

    a = Q(1)
    for j in range(L + 1):
        i = 2 * j
        alpha = Q(0) if j == L else (v if j == L - 1 else v / (1 - beta**2))
        edges.append((j, j + 1))
        g.append(a * (1 - v * alpha) / 2 ** (j + 1))
        z.append(-a * (1 - 2 * v * alpha))
        speeds.append(a)
        if j < L:
            edges.append((j + 1, L + 2 + j))
            g.append(Q(0))
            z.append(beta * a)
            speeds.append(beta * a)
            pair(i, i + 1, beta - 2 * w * alpha)
            pair(i, i + 2, v)
            pair(i + 1, i + 2, w)
        a *= alpha
    return edges, gram, g, z, speeds


def schedule(L):
    for r in range(1, 2 ** (L + 1)):
        j = L - ((r & -r).bit_length() - 1)
        yield r, [2 * j, *range(2 * j + 3, 2 * L, 2)]


def replay(L, defect=""):
    edges, gram, g, z, a = data(L)
    if defect == "no feedback":
        gram[2][0] = 0
    if defect == "wrong end":
        gram[-3][2 * L] = -v * (1 - beta**2)
    if defect == "bad kick":
        z[1] *= Q(1001, 1000)
    dt = Q(1, 2 ** (L + 1))
    count = 0
    least = Q(1)
    for r, group in schedule(L):
        g = [x + dt * y for x, y in zip(g, z)]
        assert min(g) == 0
        assert [i for i, x in enumerate(g) if not x] == group
        assert len({b for i in group for b in edges[i]}) == 2 * len(group)
        for i in group:
            assert z[i] == -a[i]
            for k, val in gram[i].items():
                z[k] += 2 * val * a[i]
            assert z[i] == a[i]
            count += 1
        least = min(least, min(x for x in g if x))
    end = [x + dt * y for x, y in zip(g, z)]
    assert end == data(L)[2]
    assert least >= dt * a[-1] / 2
    assert count == 3 * 2**L - L - 2 >= 2 ** (L + 1)
    return count


if __name__ == "__main__":
    for L in (2, 3, 4, 6, 8, 10, 12):
        print(L, replay(L))
    for defect in ("no feedback", "wrong end", "bad kick"):
        try:
            replay(5, defect)
        except AssertionError:
            print("rejected:", defect)
        else:
            raise RuntimeError(defect)
