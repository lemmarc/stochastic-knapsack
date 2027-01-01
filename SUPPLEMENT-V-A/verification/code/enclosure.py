"""Upper enclosure for the rank integral in Section 2. No external packages."""
from fractions import Fraction
import sys

N, P, W = 512, 4096, 10**7


def strip(i):
    # Keep the minimum lower bound for D_p(t), capped at one.
    a, b, arg = 1, 1, -1
    for j in range(P):
        A = (N - i) * P + i * j
        u = (P - 1 - j) * A**2 + P * (j * N)**2
        v = P * A**2
        if u <= 0 or v <= 0:
            raise ArithmeticError((i, j))
        if u * b < a * v:
            a, b, arg = u, v, j
    # arg = -1 would mean that the initial cap was never improved.
    k = (W * (b - a) + a - 1) // a
    if not (k - 1) * a < W * (b - a) <= k * a:
        raise ArithmeticError(i)
    return i, arg, a, b, k


def main(options):
    if options not in ([], ["--strips"]):
        raise SystemExit("usage: python3 enclosure.py [--strips]")
    rows = [strip(i) for i in range(N)]
    S = sum(row[-1] for row in rows)
    upper = 1 + Fraction(S, N * W)
    margin = Fraction(9, 8) - upper
    if S != 636017514 or upper != Fraction(5756017514, 5120000000) or margin <= 0:
        raise ArithmeticError((S, upper, margin))
    if options:
        print("strip,first_minimizer,numerator,denominator,ceiling")
        for row in rows:
            print(*row, sep=",")
    else:
        print("rectangles", N * P)
        print("strip sum", S)
        print("upper bound", str(N * W + S) + "/" + str(N * W))
        print("margin below 9/8", margin)


if __name__ == "__main__":
    main(sys.argv[1:])
