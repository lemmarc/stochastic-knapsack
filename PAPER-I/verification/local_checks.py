"""Local terminal, transfer and margin checks. Uses the gain from lower.py.
Run the full cover separately with verify.py.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial, prod

if not __debug__:
    raise RuntimeError("Enable assertions.")


def terminal():
    ticks = 2**32 - 1
    long_first = Q(2**32 - 1, ticks)
    short_second = Q(2, ticks)
    cost = long_first + short_second
    # The greatest exceptional residual is below 1 + .05/ticks.
    # The least ordinary high residual in the same units is 1000.
    assert 1 + Q(1, 20*ticks) < cost < 1000
    print("Shared cost in xi units", cost)
    # For the 512-rank family, with the gain from lower.py.
    x, m = Q(".36"), 10**6
    assert (1-x)*m == 640000
    assert (1+x*x*(2-x))*(1-Q(1, m)) > Q(6, 5)
    lower = (3+Q(30074455807, 10**12)-Q(1, 2**24))*(1-Q(1, m))
    assert lower > Q("3.030070425734")
    print("Finite lower floor in units 1e-12 with L=25", lower*10**12//1)


def transfer():
    # Two heavy labels in the short prefix. The last member is light.
    l, u = Q(1979, 2000), Q(3979, 4000)
    x, X = Q(5429939, 8000000), Q(2743313, 4000000)
    y, Y = Q(127547, 128000), Q(31991, 32000)
    h, b, H, w = map(Q, (".3066", ".247", "1.10363", ".793"))
    assert Q(".958") <= l <= u <= 1
    gap = h-b
    D = 1/u-1

    def cost(t):
        return max((t + max(p*H, 4*h/9+23*p*H/27) - H
                    + (1-p)*(w-2*b))/p for p in (l, u))

    def log_bound(v):
        s = (v-h)/(v+h)
        return 2*sum(s**i/i for i in (1, 3, 5, 7, 9))

    v, r = min(Q(".834"), Y-x), max(h, y-X)
    assert v >= r > h and v >= l*log_bound(r)
    A = cost(X)
    Z = cost(Y)-log_bound(r)
    W = min(Z, A+b)
    assert 2*b <= A < 1 and 2*b <= W < 1
    X0 = min(X, x*(1+X-x))
    factor = min(Y, y*(1+Y-y))*max(0, 1+W-Z)

    def minimum(T, L, U):
        # Intersect all pairs of lines, including extensions. Extra
        # feasible points are harmless. Each line is az + b'E = c.
        lines = [(Q(1), 0, i*gap) for i in range(3)]
        lines += [(1+D, 0, T-2*b), (Q(0), 1, L), (Q(0), 1, U)]
        for i in range(5):
            lines += [(D, 1, T-i*h), (1+D, 1, T-i*b)]
        best = Q(1)
        for (a1, b1, c1), (a2, b2, c2) in combinations(lines, 2):
            det = a1*b2-a2*b1
            if not det:
                continue
            z, E = (c1*b2-c2*b1)/det, (a1*c2-a2*c1)/det
            M = T-D*z
            if not (0 <= z <= 2*gap and 2*b+z <= M and L <= E <= min(U, M)):
                continue
            slots = (b+min(gap, z), b+max(0, z-gap), b, b, b)
            left = M-E
            pieces = []
            for size in slots:
                pieces.append(min(left, size))
                left -= pieces[-1]
            assert left == 0 and all(0 <= p < 1-E for p in pieces)
            best = min(best, prod(1-p/(1-E) for p in pieces))
        return best

    full = factor*minimum(W, Q(0), Q(1))-r
    short = X0*minimum(A, Q(0), A)-h
    assert max(short, full) <= 0
    low, d = Q(0), A
    for _ in range(12):
        m = (low+d)/2
        if X0*minimum(A, m, A) > h:
            d = m
        else:
            low = m
    J = min(1-d-h/l, h*(1-d+log_bound(v))/v-h/l)
    probability = minimum(A, d, d)
    cut = 1-y*max(Q(0), J)*probability/h
    assert 0 < cut < W
    margin = factor*minimum(W, Q(0), cut)-r
    assert margin*10**12//1 == 16338
    for key, value in (("A", A), ("Z", Z), ("W", W), ("short excess", short),
                       ("whole excess", full), ("d", d), ("J", J),
                       ("short product", probability), ("cut", cut),
                       ("transferred excess", margin)):
        print(key, "floor in units 1e-12", value*10**12//1)


def constants():
    lo = sum(Q(1, factorial(i)) for i in range(13))
    hi = lo + Q(2, factorial(13))
    assert Q("2.7182818") < lo < hi < Q("2.7182819")
    assert Q(5000, 511)/lo * Q(20000, 19999) < Q(18, 5)
    margin = Q("3.4")*Q("2.7182818")*Q(".32462")*Q(24999, 25000)-3
    assert margin > 0
    print("One-inspection implementation margin", margin)


if __name__ == "__main__":
    terminal()
    transfer()
    constants()
