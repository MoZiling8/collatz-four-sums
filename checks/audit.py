"""Supplementary checks for the four-term sum paper. Python 3.10+.

The prefix enumeration uses whole-word congruences. The filter audit
inspects the actual lookup arrays built by verify.py. This script does
not run the main search or replace it.
"""

from pathlib import Path
from math import comb
from itertools import product, combinations, combinations_with_replacement
import ast
import runpy

ROOT = Path(__file__).resolve().parent


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def forms(letterseq):
    # Starting from X, write the successive values as (a*X-b)/d.
    a, b, d = 1, 0, 1
    out = [(a, b, d)]
    for letter in letterseq:
        if letter == "A":
            a, b, d = 9 * a, 9 * b, 8 * d
        else:
            a, b, d = 27 * a, 27 * b + d, 16 * d
        out.append((a, b, d))
    return out


def independent_minima_and_short_cases():
    minima = [1]
    counts = []
    for s in range(1, 17):
        best = None
        pairs = 0
        for w in product("AB", repeat=s):
            rec = forms(w)
            a, b, d = rec[-1]
            initial = (pow(a, -1, d) * b) % d
            first = initial or d
            # One congruence at the end works for all prefixes.
            need(
                all((j * first - k) % m == 0 and j * first > k for j, k, m in rec),
                "domain",
            )
            best = first if best is None else min(first, best)
            if s > 3:
                continue
            # All choices of 1..4 positions. Values are (A*X-B)/d.
            lifted = [(j * (d // m), k * (d // m)) for j, k, m in rec]
            sums = []
            for n in range(1, 5):
                for terms in combinations_with_replacement(lifted, n):
                    aa, bb = zip(*terms)
                    sums.append((sum(aa), sum(bb)))
            need(len(sums) == comb(s + 5, 4) - 1, "multisets")
            for (u, v), (r, t) in combinations(sums, 2):
                pairs += 1
                need(u != r, "equal slopes")
                xx, rem = divmod(v - t, u - r)
                if rem == 0 and xx > 0:
                    need(
                        any((j * xx - k) % m for j, k, m in rec),
                        ("true collision", w, xx),
                    )
        minima.append(best)
        if s <= 3:
            counts.append(pairs)
    observed = ast.literal_eval(
        (ROOT / "results.txt").read_text("utf8").splitlines()[0].split(": ", 1)[1]
    )
    need(minima == observed, "minima")
    need(counts == [182, 2244, 18768], "pair counts")
    print("all 131070 affine prefixes, independent minimum inputs through length 16")
    print(
        "distinct pairs for spans 1..3:",
        counts,
        "collisions for any legal positive input: 0",
    )
    # Two printed examples.
    u = [163, 275, 464, 522]
    w = [36 * y - 5 for y in u]
    need(w == [5863, 9895, 16699, 18787], "V")
    exponents = []
    for i, ee in enumerate(((1, 1, 2), (1, 1, 2), (1, 2))):
        y = w[i]
        for v in ee:
            z = 3 * y + 1
            need((z & -z) == 1 << v, "valuation")
            y = z >> v
            exponents.append(v)
        need(y == w[i + 1], "valley")
    L = len(exponents)
    S = sum(exponents)
    need(
        4 * (3**L * 2 ** (S - L) - 2**S) == 201760 and 4 * 6**L == 6718464,
        "paper 346 thresholds",
    )
    print("valley comparison", w, "L, S:", L, S)


def screen():
    # Inspect the released filter only after separately building a larger
    # domain of distances without using the fixed interval-table length.
    K = 2**27
    vals = {0}
    g = 1
    while K * 8**g >= 9**g:
        p = K * 8**g
        q = 9**g
        for k in range(g + 1):
            vals.add(p // q)
            p *= 2
            q *= 3
        g += 1
    obj = runpy.run_path(str(ROOT / "verify.py"))
    need(obj["K"] == K, "K")
    rows = obj["interval_table"]()
    expected = set()
    for steps in range(1, 201):
        for count in range(steps + 1):
            num = 9**steps * 3**count
            den = 8**steps * 2**count
            power = den.bit_length() - 1
            expected.add(((num << 800) // den, steps, num, power))
    need(rows == sorted(expected) and len(rows) == 20300, "ratio table")
    need(obj["G"] == 200 and obj["F"] == 800 and obj["H"] == 4, "parameters")
    need(obj["DEPTH"] == 16 and obj["SCREEN"] == 12, "cutoffs")
    print("All 20300 scaled gap ratios and their order checked")
    one, two = obj["make_filter"](rows)
    for v in vals:
        need(all(t in one for t in range(max(0, v - 2), v + 3)), "single")
    pairs = 0
    need(len(vals) == 1677, "bin count")
    for v, w in combinations_with_replacement(vals, 2):
        pairs += 1
        for target in (v + w, abs(v - w)):
            for t in range(max(0, target - 3), target + 4):
                need(two[t >> 3] & (1 << (t % 8)), "absent bin")
    print(
        "all filter neighborhoods independently checked:", pairs, "unordered bin pairs"
    )


def short_bounds():
    from fractions import Fraction

    for span, first, upper in [
        (1, 3, (1, 20)),
        (2, 19, (43, 3452)),
        (3, 163, (1417, 801728)),
    ]:
        delta = (1 - Fraction(16, 27) ** span) / 11
        bound = 4 * delta / (first - delta)
        need(bound == Fraction(*upper) < Fraction(1, 8**span), "terminal bound")
    print("All three terminal inequalities checked")


if __name__ == "__main__":
    independent_minima_and_short_cases()
    short_bounds()
    screen()
    print("PASS supplementary checks")
