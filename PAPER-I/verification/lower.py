"""Exact reconstruction of the two-gate example in Section 3.

Run with Python 3 and assertions enabled. All prices, test values and
Taylor enclosures are rational. The physical case reduction and the
ordinary-stock lemma are proved in the paper.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

a, x, t, p, z, ell, d, cap = map(Q, (
    ".052", ".36", ".733", ".57", ".0135", ".932", ".99815", ".367879"
))
N, early, direct, grid = 512, 88, 282, 10**6
S, beta = a + x, Q(early, N)


def check_sizes():
    """Check rank visibility and skipped positions on an integer grid."""
    # One tick is Delta, split into 100 N parts. One microscopic unit
    # therefore has D * tick parts. The smallest ordinary cost is 1000 units.
    tick = 100 * N
    unit = (2**32 - 1) * tick
    ranks = range(1, N + 1)
    ra = [unit + 5*N - i for i in ranks]
    rx = [unit + 3*N - i for i in ranks]
    h = [(2**31 * tick - 40*N if i <= early else unit - 50*N) + i
         for i in ranks]
    assert min(ra) > max(rx) > unit > max(h)
    assert max(ra) < min(2 * unit, min(rx) + min(h), 2 * min(rx))
    for i in ranks:
        # Fits at equality are included in all three matched cases.
        assert sum(v >= ra[i-1] for v in ra) == i
        assert sum(v >= rx[i-1] for v in rx) == i
        assert sum(v <= h[i-1] for v in h) == i

    short = [2**j * tick for j in range(32)]
    long = [(2**32 - 2**j) * tick for j in range(32)]
    assert min(rx) + tick > max(ra)
    assert all(sum(short[:j]) + long[j] == unit for j in range(32))
    assert all(short[j] < long[j] for j in range(31))
    assert short[-1] == long[-1] == min(long)
    assert all(long[i] + short[j] > max(ra)
               for i in range(31) for j in range(i + 1, 32))
    assert h[early-1] < min(long)
    assert min(h) + min(long) > max(ra)
    assert min(h) + tick > h[early-1]
    assert h[early] + tick > max(ra)


@lru_cache(None)
def exp_lo(u):
    """Degree-16 Taylor polynomial at zero, evaluated by Horner's rule."""
    assert 0 <= u <= 1
    value = Q(1)
    for j in range(16, 0, -1):
        value = 1 + value * u / j
    return value


def exp_hi(u):
    return exp_lo(u) + Q(3, factorial(17))


def f_lo(u):
    return u * exp_lo(1 - u)


def s_hi(u):
    return exp_hi(u) - 1


def test(v, extra, discount=1):
    """Strict upper test using the nondecreasing envelope of f."""
    u = min(v, Q(1))
    return discount * u * exp_hi(1 - u) * (1 + extra) < 1


def menu(limit, passes):
    """Bisect integer millionths and retest each returned price."""
    values = []
    for i in range(1, N + 1):
        rank = Q(i, N)
        low, high = 0, int(limit * grid)
        while low < high:
            mid = (low + high + 1) // 2
            if passes(Q(mid, grid), rank):
                low = mid
            else:
                high = mid - 1
        price = Q(low, grid)
        assert 0 < price <= limit and passes(price, rank)
        assert not values or price <= values[-1]
        values.append(price)
    return values


def main():
    check_sizes()
    # The two triples correspond to omission and inclusion of A.
    cases = [(Q(0), 1, 0), (a, t, s_hi(a))]
    for v, P, Z in cases:
        assert test(v, Z) and test(v + x, Z*p + P*s_hi(x))
        assert test(v + 1 - S, Z) and test(v + cap, P*s_hi(cap))

    A = menu(1-a, lambda y, r: test(a+y, s_hi(a)*r))
    X = menu(1-S, lambda y, r: all(test(v+x+y, P*s_hi(x)*r)
                                   for v, P, _ in cases))
    C = menu(cap, lambda c, r: all(test(v+x+c, P*p*s_hi(c)*r)
                                  for v, P, _ in cases))
    late = C[early]
    assert late == Q(".359456")
    assert all(0 <= u <= 1 and (u * grid).denominator == 1
               for u in (a, S, *(S+c for c in C)))

    # The five shared-terminal rows, including both endpoint counts.
    for k in range(1, 33):
        J, Qk = ell**(k-1), ell**k
        for v, P, Z in cases:
            u = v + k*z
            assert test(u, Z, d**k)
            assert test(u+x, P*s_hi(x)*J + Z*p*beta*Qk, d**k)
            assert test(u+cap, P*s_hi(cap)*Qk, d**k)
            assert test(u+late, P*s_hi(late)*J, d**k)
            assert test(u+x+late, P*p*beta*s_hi(late)*Qk, d**k)

    # Lower bounds on the adaptive payment. Round only the denominator
    # of lambda upward. The last shared terminal has no short/long split.
    lam = d / exp_hi(z)
    rescue = exp_lo(1-S) * sum(
        lam**j * ell**(j-1) * (1-ell if j < 32 else 1) * (S+j*z)
        for j in range(1, 33)
    )
    mean_x = (sum(f_lo(S+y) for y in X[:direct]) + (N-direct)*rescue) / N
    gain = (exp_lo(a)-1) * sum(f_lo(a+y) for y in A) / N - a
    gain += t * ((exp_lo(x)-1)*mean_x - x)
    gain += t*p * sum((exp_lo(c)-1)*f_lo(S+c)-c for c in C) / N
    floor = gain * 10**12 // 1
    assert floor == 30074455807 and gain > Q(".030074")

    # L = 25 and m = grid. Use e > 2 and exp(-1/m) >= 1 - 1/m.
    error = Q(1, grid)
    assert Q(1, 2**24) < error
    assert (3 + Q(".030074") - error) * (1 - error) > Q(303, 100)
    print("All fixed tests passed. First late price", late)
    print("Gain floor in units of 10^(-12)", floor)


if __name__ == "__main__":
    main()
