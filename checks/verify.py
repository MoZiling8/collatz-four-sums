"""Exhaustive search for Theorem 1 of Four-term sums along restricted Collatz valleys.
CPython >=3.10, standard library. No input files. All tests also run under -O.
The search enumerates signed supports. Only the separate control uses a seed cutoff.
"""

from bisect import bisect_left, bisect_right
from fractions import Fraction
from collections import Counter
from math import comb
from itertools import combinations_with_replacement

H = 4
G = 200  # checked dynamically, never assumed sufficient
K = 1 << 27
F = 4 * G  # integral scale 2**F for ratios, g <= G
DEPTH = 16
SCREEN = 12


def check(b, what):
    if not b:
        raise ArithmeticError(what)


def minima_by_lifting():
    """All trajectories for a prefix have endpoints x+tM,y+tN (t >= 0).
    Use canonical x in [0,M). The all-A word has x=0, so the first positive
    one has t=1. Extend through one of two mutually exclusive domains.
    """
    rows = [(0, 0, 1, 1)]
    minima = [1]
    for j in range(1, DEPTH + 1):
        new = []
        for x, y, M, N in rows:
            for m, r, n, c in ((8, 0, 9, 0), (16, 3, 27, 1)):
                t = (r - y) * pow(N, -1, m) % m
                a = x + t * M
                b = n * (y + t * N) - c
                check(0 <= a < m * M and b % m == 0 and b >= 0, "lift")
                new.append((a, b // m, M * m, N * n))
        check(len(new) == 2**j, "lost prefix")
        minima.append(min(x or M for x, y, M, N in new))
        rows = new
    check(minima == sorted(minima), "nonmonotone")
    return minima


def interval_table():
    # R = (9/8)^g*(3/2)^k = n/2^d. Keep every (g,k), including k=0,g.
    rows = []
    for g in range(1, G + 1):
        for k in range(g + 1):
            d = 3 * g + k
            n = 3 ** (2 * g + k)
            rows.append((n << (F - d), g, n, d))
    rows.sort()
    return rows


def make_filter(rows):
    # V has floor(K/R) for each earlier individual summand. Two summands
    # are treated independently, including equal distances and absent terms.
    check(9 ** (G + 1) > K * 8 ** (G + 1), "long gap missing")
    vals = sorted({0} | {(K << d) // n for _, _, n, d in rows})
    single = set()
    both = bytearray((2 * K + 8) // 8)
    for i, v in enumerate(vals):
        single.update(range(v - 2, v + 3))
        for w in vals[: i + 1]:
            for z in (v - w, v + w):
                for t in range(max(0, z - 3), z + 4):
                    both[t // 8] |= 1 << (t % 8)
    print("inverse bins including 0:", len(vals))
    return single, both


def search(minima):
    rows = interval_table()
    values = [z[0] for z in rows]
    beyond = 9 ** (G + 1) << (F - 3 * (G + 1))
    check(H * K < 11 * minima[SCREEN] - 1, "grid too fine")
    single, both = make_filter(rows)
    D = [11 * v - 1 for v in minima]
    D.extend([D[-1]] * (2 * H * G + 1))
    leaves = []
    layers = Counter()
    stats = [0, 0, 0]

    def visit(p, n, X, d, s, path):
        # Suffix discrepancy B=X/2**d. p,n are capacities, not requirements.
        # If B<0 flip the entire support, not just its first entry.
        if X < 0:
            X, p, n = -X, n, p
        check(X % 9 != 0, "zero or bad mod 9")
        layers[p + n] += 1
        stats[0] = max(stats[0], s)
        if X * D[s] <= H << d:
            leaves.append((s, X, d, path))
        if p + n == 0:
            return
        # Every extension has R*|B| < 8. Fail closed if the table is short.
        check(X * beyond > (2 * H) << (F + d), ("extend table", s, X, d))
        L = D[s + 1]
        denom = 9 * X * L
        for e in range(-n, p + 1):
            if not e:
                continue
            a = p - max(e, 0)
            b = n + min(e, 0)
            hi = (8 * b - 9 * e) * L + 9 * H
            if hi <= 0:
                continue
            lo = (-8 * a - 9 * e) * L - 9 * H
            left = bisect_left(values, -((-lo << (F + d)) // denom))
            right = bisect_right(values, (hi << (F + d)) // denom)
            stats[1] += right - left
            for i in range(left, right):
                _, g, N, m = rows[i]
                t = s + g
                f = d + m
                Z = X * N + (e << f)
                # Optional necessary test. No bit collisions or floating point.
                if t >= SCREEN and 1 <= a + b <= 2:
                    bucket = (abs(Z) * K) >> f
                    if a + b == 1:
                        if bucket not in single:
                            continue
                    elif bucket > 2 * K + 3 or not (
                        both[bucket // 8] & (1 << (bucket % 8))
                    ):
                        continue
                q = D[t]
                if (
                    (-(8 * a * q + 9 * H) << f)
                    <= 9 * q * Z
                    <= ((8 * b * q + 9 * H) << f)
                ):
                    stats[2] = max(stats[2], g)
                    visit(a, b, Z, f, t, path + ((e, g, m - 3 * g),))

    for last in range(1, H + 1):
        visit(H - last, H, last, 0, 0, ((last, 0, 0),))
    print("visits by unused capacity (0..7):", [layers[j] for j in range(2 * H)])
    print("max visited span, ratio probes, max accepted gap:", *stats)
    print("possible stopping nodes:", len(leaves))
    for s, X, d, path in sorted(leaves):
        # Refine 1/11 to (1-(16/27)^s)/11. The sign convention in path
        # uses the sign after each suffix normalization, for diagnostics only.
        err = (1 - Fraction(16, 27) ** s) / 11
        rhs = H * err / (minima[min(s, DEPTH)] - err)
        lhs = Fraction(X, 1 << d)
        print("span", s, "abs(B)", lhs, "must be <=", rhs, "path", path)
        check(lhs > rhs, ("unresolved relation", s, X, d, path))
    check(
        Counter((s, X, d) for s, X, d, _ in leaves)
        == Counter({(1, 1, 3): 1, (2, 1, 6): 1, (3, 1, 9): 1, (3, 2, 10): 2}),
        "audit count changed",
    )


def direct():
    # Black-box control, unrelated to the pruning criterion.
    count = 0
    for x in range(1, 65537):
        seq = [0, x]
        y = x
        while y % 8 == 0 or y % 16 == 3:
            if y % 8 == 0:
                y = 9 * y // 8
            else:
                y = (27 * y - 1) // 16
            seq.append(y)
            check(len(seq) <= 20, "unexpectedly long control")
        sums = {sum(z) for z in combinations_with_replacement(seq, H)}
        check(len(sums) == comb(len(seq) + H - 1, H), "control collision")
        count += 1
    check((27 * 3 - 1) // 16 == 5 and 5 * 3 == 3 * 5 + 2 * 0, "sharpness")
    print("direct control starts:", count)
    print("B_5 collision after adjoining zero: 3+3+3+3+3 = 5+5+5+0+0")


if __name__ == "__main__":
    a = minima_by_lifting()
    print("least positive starting values (0..16):", a)
    check(a[:4] == [1, 3, 19, 163], "initial minima")
    direct()
    search(a)
    print("PASS: no collision of at most four terms per side")
