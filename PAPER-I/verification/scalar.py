"""Check scalar substitutions in Section 4, independently of the cover."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

h, b, w, tau, t = map(Q, (".3066", ".247", ".793", ".916", ".958"))


def chord(p):
    return Q(".004") + (p-tau) * Q(13, 7)


def excess(y, x):
    """One million times the excess y F(y,x) - h for uniform slots."""
    assert 0 <= x <= y < 1
    remaining = y - x
    product = Q(1)
    while remaining:
        fill = min(remaining, h)
        product *= 1 - fill/(1-x)
        remaining -= fill
    return (y*product - h) * 10**6


def main():
    # Hazard caps, chord endpoints and the tangent at .940.
    assert h / Q(".85") < tau * (b + Q(".15"))
    assert h / Q(".89") < min(Q(".345"), b + Q(".11"))
    assert h * 3 < min(tau*(b+1), b+1)
    assert h + tau*(b+Q(".15")) < tau and 2*b < w
    for p, target in ((tau, Q(".004")), (t, Q(".082"))):
        for z in (p*b, h):
            assert (z+p*b) * (1-z/((2*p-tau)*w)) / h - 1 > target
    assert chord(t) == Q(".082") and b - chord(t)/2 == Q(".206")
    p = Q(".94")
    value = Q(".206") * p**2 * chord(p) - (p-tau)*h/Q(".85")
    slope = Q(".206") * (2*p*chord(p) + p**2*Q(13, 7)) - h/Q(".85")
    for x, lower in ((tau, Q(".00027")), (t, Q(".00011"))):
        tangent = value + (x-p)*slope
        assert tangent > lower
        print("tangent at endpoint", x, tangent)

    # Sloping edge, interior knot and horizontal edges of the forbidden
    # regions in the pair and triple tests.
    for n, row in ((2, [8216, 4602, 2683]), (3, [30807, 537, 828])):
        a, c, low, high = Q(".35")*n, (n-1)*h, n*b, n*h
        values = [excess(y, a-y) // 1 for y in (low, (a+c)/2, high)]
        assert values == row
        other = high if n == 2 else low
        assert excess(other, other-c) > 5000
        if n == 3:
            assert min(excess(y, 0) for y in (low, high)) > 50
        else:
            assert low > h
        print("row", n, values)

    # The alternative fixed-set estimate at the end of Section 7.
    partial = sum(Q(1, factorial(j)) for j in range(9))
    assert partial == Q(109601, 40320)
    assert (1-Q(1, 10**4)) * 511 * partial / 5000 > Q(5, 18)
    print("PASS")


if __name__ == "__main__":
    main()
