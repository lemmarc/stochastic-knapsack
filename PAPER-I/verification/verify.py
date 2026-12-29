"""Reconstruct the rational box cover of Section 4.

Every leaf must satisfy a strict exclusion test. The proof that these
tests suffice, including the reduction of the product minimum to polygon
vertices, is in the paper. No stored witness or input file is needed.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

h, b0, w, H, a, tau, t, cap = map(Q, (
    ".3066", ".247", ".793", "1.10363", ".700", ".916", ".958", ".834"
))
zero, one = Q(0), Q(1)


def check_constants():
    """Enclose e and verify the price, crossing and approximation bounds."""
    e0 = sum(one / factorial(i) for i in range(20))
    e1 = e0 + 2 * one / factorial(20)
    assert H*e1 < 3 and h*e1 < cap and 9*h*e1 < 11*a
    assert h*(e1-1) < a and 2*t-tau == 1 and a+(1-t)*w/tau < 3*b0 < 1
    assert max(H*a + h, 23*H*a/27 + 13*h/9) < H
    assert 3/h == Q(5000, 511)
    assert 3/(h*e0) < Q("3.599604") < Q("3.6") * 19999 / 20000


def heavy(p):
    """The heavy-label price Lambda(p)."""
    return min(one, max(p, 2*p-tau))


def log_lower(v):
    """A lower bound on log(v/h) from the positive odd series."""
    assert v >= h
    z = (v-h)/(v+h)
    return 2 * sum(z**i / i for i in (1, 3, 5, 7, 9))


@lru_cache(maxsize=65536)
def minimum(A, L, U, n, b, C, D):
    """Compute P_n(A,L,U) for slot ceiling C and excess coefficient D."""
    assert 0 <= L <= U and 0 <= n <= 3 and 5*b > 1 and C >= b and D >= 0
    if A >= 1:
        return zero
    if A < max(L, n*b):
        return one

    # Horizontal range of the feasible region in (z,E).
    gap = C-b
    stop = min(n*gap, (A-n*b)/(1+D))
    if D:
        stop = min(stop, (A-L)/D)

    # Include both ends, the vertical divisions, and every intersection
    # of E = A - Dz - ib - min(z,i*gap) with L or U on either piece.
    points = {stop, *(i*gap for i in range(n+1))}
    for i in range(5):
        for E in (L, U):
            y = A-i*b-E
            if y/(1+D) <= i*gap:
                points.add(y/(1+D))
            if D and (y-i*gap)/D >= i*gap:
                points.add((y-i*gap)/D)

    result = one
    vertices = 0
    for z in points:
        if not 0 <= z <= stop:
            continue
        m = A-D*z
        assert m >= max(L, n*b+z)
        prefix = [i*b + min(z, i*gap) for i in range(6)]
        assert prefix[0] == 0 and prefix[5] > 1
        for E in {L, U, *(m-p for p in prefix[:-1])}:
            if not L <= E <= min(U, m):
                continue
            vertices += 1
            mass = one
            for i in range(5):
                piece = min(prefix[i+1], m-E) - min(prefix[i], m-E)
                assert 0 <= piece < 1-E
                mass *= 1 - piece/(1-E)
            result = min(result, mass)
    assert vertices > 0
    return result


def excluded(box, k, j):
    """Try the feasibility, short-prefix, whole-prefix and transfer tests."""
    (lo, hi), (x, X), (y, Y) = box
    C = h/heavy(lo)
    b = C if hi <= tau else b0
    D = min((heavy(p)-p)/p for p in (lo, hi))

    def cost(V, n):
        return max((V + max(p*H, 4*h/9 + 23*p*H/27)
                    - H + (heavy(p)-p)*(w-n*b))/p for p in (lo, hi))

    v, r = min(cap, Y-x), max(h, y-X)
    if v < max(y-X, j*heavy(lo)*b, lo*log_lower(r)):
        return True
    A, Z = cost(X, k), cost(Y, k+j)-log_lower(r)
    W = min(Z, A+b+(1+D)*j*(C-b))
    if A < k*b or W < (k+j)*b:
        return True
    assert A < 1
    X0, Y0 = min(X, x*(1+X-x)), min(Y, y*(1+Y-y))

    def before(L, U):
        return minimum(A, L, U, k, b, C, D)

    def after(U):
        factor = Y0 * max(zero, 1+W-Z)
        return factor * minimum(W, zero, U, k+j, b, C, D) > r

    if after(one) or X0*before(zero, A) > h:
        return True

    # Only a successful exclusion of the entire upper interval lowers d.
    low, d = zero, A
    for _ in range(12):
        m = (low+d)/2
        if X0*before(m, A) > h:
            d = m
        else:
            low = m
    p = heavy(lo) if j else lo
    slack = 1-d-min(h, v)/p
    if v > h:
        slack = min(slack, (1-d+log_lower(v))*h/v-h/p)
    cut = 1-y*max(zero, slack)*before(d, d)/h
    return cut < 0 or after(cut)


def cover(box, k, j, depth=0):
    """Visit both closed halves, breaking weighted-width ties in order."""
    if excluded(box, k, j):
        return 1, depth
    assert depth < 40, (box, k, j)
    i = max(range(3), key=lambda i: (8, 11, 12)[i]*(box[i][1]-box[i][0]))
    lo, hi = box[i]
    mid = (lo+hi)/2
    assert lo < mid < hi

    def visit(segment):
        return cover(box[:i] + [segment] + box[i+1:], k, j, depth+1)

    left, dl = visit((lo, mid))
    right, dr = visit((mid, hi))
    return left+right, max(dl, dr)


def main():
    check_constants()
    counts = []
    deepest = 0
    for lo, hi in ((a, tau), (tau, t), (t, one)):
        for k in range(3):
            for j in range(2):
                # Ignore classes in the first band. The triple lemma
                # excludes three heavy labels in the last band.
                if (hi == tau and k+j > 0) or (lo == t and k+j == 3):
                    continue
                count, depth = cover([(lo, hi), (k*lo*b0, a), (a, a+cap)], k, j)
                print(lo, hi, k, j, count, depth)
                counts.append(count)
                deepest = max(depth, deepest)
    assert counts == [590, 138, 346, 271, 730, 804, 905, 116, 148, 119, 314, 358]
    assert sum(counts) == 4839 and deepest == 24
    print("PASS", len(counts), "classes", sum(counts), "leaves", deepest, "max depth")


if __name__ == "__main__":
    main()
