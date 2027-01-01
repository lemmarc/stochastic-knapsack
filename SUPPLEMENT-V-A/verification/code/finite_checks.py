"""Optional small exact checks. Run with Python 3.10+ and assertions enabled."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, prod

if not __debug__:
    raise SystemExit("Run with assertions enabled")


def pay(stock, alpha, order):
    """The rows of each item in these tests are equally likely."""
    d = len(stock[0][1][0])
    total = 0
    count = 0
    for outcomes in product(*(stock[i][1] for i in order)):
        count += 1
        bank, load = 0, (0,) * d
        for i, x in zip(order, outcomes):
            load = tuple(a + b for a, b in zip(load, x))
            if max(load) > 1:
                bank *= alpha
                break
            bank += stock[i][0]
        total += bank
    return F(total, count)


def values(stock):
    """Permanent payment. Exhaust all lists and use a small Bellman recursion."""
    labels = tuple(range(len(stock)))
    fixed = max(pay(stock, F(1), order) for k in range(len(labels) + 1)
                for order in permutations(labels, k))

    @lru_cache(None)
    def future(room, left):
        best = F(0)
        for i in left:
            v, law = stock[i]
            amount = 0
            for x in law:
                new = tuple(a - b for a, b in zip(room, x))
                if min(new) >= 0:
                    amount += v + future(new, left - {i})
            best = max(best, F(amount, len(law)))
        return best
    d = len(stock[0][1][0])
    return fixed, future((1,) * d, frozenset(labels))


def check_scores(stock, alpha):
    """Check the small-credit score and conditional means on a four-item stock."""
    n = len(stock)
    labels = range(n)

    def means(fn):
        return [F(sum(map(fn, law)), len(law)) for v, law in stock]

    w = [stock[i][0] * p for i, p in enumerate(means(lambda x: max(x) <= 1))]
    c = means(lambda x: min(1, sum(x)))
    z = list(zip(*(means(lambda x: x[k] if sum(x) < 1 else 0)
                   for k in range(len(stock[0][1][0])))))

    def expected(t):
        value = 0
        for i in labels:
            prefix = prod(1 - t[j]*c[j] for j in labels if j < i)
            full = prod(1 - t[j]*c[j] for j in labels if j != i)
            value += w[i]*t[i]*(1-c[i])*(alpha*prefix + (1-alpha)*full)
            for j, k in combinations(labels, 2):
                dot = sum(a*b for a, b in zip(z[j], z[k]))
                value -= 2*w[i]*dot*prod(t[r] for r in {i, j, k})
        return value

    t = [F(i+1, n+1) for i in labels]
    average = 0
    for bits in product((0, 1), repeat=n):
        score = expected(bits)
        assert score <= pay(stock, alpha, [i for i in labels if bits[i]])
        average += score * prod(p if b else 1-p for b, p in zip(bits, t))
    assert average == expected(t)
    for i in labels:
        before = expected(t)
        t[i] = max((0, 1), key=lambda b: expected(t[:i] + [b] + t[i+1:]))
        assert expected(t) >= before
    assert expected(t) >= average
    return 2**n


def main():
    tests = [
        ([(1, [(1,)])] * 2, F(1)),
        ([(1, [(0,), (2,)])] * 2, F(3, 4)),
        ([(1, [(0,), (1,)])] * 3, F(9, 4)),
    ]
    for d in (1, 2):
        tau = F(1, 4*d**3)
        labels = [(1, [(tau,)*d, tuple(1 if c == h else tau for c in range(d))])
                  for h in range(d) for _ in range(2)]
        tests.append((labels, F(3, 2) - F(1, 2**(2*d))))
    for stock, target in tests:
        assert values(stock) == (target, target)
    print("permanent optima", *(t for _, t in tests))

    tiny = F(1, 32)
    stock = [(i+1, [(tiny, 2*tiny), (3*tiny, tiny), (2, 2)] if i % 2
              else [(tiny, tiny), (tiny, 1)]) for i in range(4)]
    count = sum(check_scores(stock, a) for a in (F(0), F(1, 3), F(1)))
    print("inclusion masks across retentions", count)

    pairs = sum(comb(j, 2) for j in range(1, 7))
    score = sum(F(5, 6)**j/3 for j in range(1, 7)) - F(pairs * 5, 9 * 200)
    cuts = [F(1, 6), F(2, 5), F(3, 5), F(3, 4)]
    costs = [(1 + 4*b)/(a * (1-b))**2 for a, b in zip(cuts, cuts[1:])]
    assert score == F(141547, 139968) > 1
    assert costs == [260, F(2125, 16), F(1600, 9)]
    assert 200 + sum(-(-x // 1) for x in costs) == 771 < 774 - F(7, 3)
    print("first score and three thresholds", score, *costs)


if __name__ == "__main__":
    main()
