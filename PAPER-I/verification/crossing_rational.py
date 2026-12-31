"""Alternate one-inspection subdivision with rational bounds and outward rounding."""
from fractions import Fraction as Q
from math import factorial, isqrt
from collections import Counter

h, a, H = map(Q, ('.32462', '.65', '1.10363'))
one, zero = Q(1), Q(0)


def constants():
    low = sum(Q(1, factorial(j)) for j in range(17))
    high = low + Q(2, factorial(17))
    w = Q('.85')
    if not (h*high < Q('.883') and H*high < 3 and high*Q('.36787') < 1
            and low*h*Q('3.4') > 3 and h*(high-1) < a and 2*h < a
            and h/a+1/low < 1 and 2*(h*high/a-1) < w**2
            and 2*w/3-w**2/4+w**3/15 < Q(1, 2)
            and H*(1-a) > h+(h-a*Q('.3678'))/2):
        raise ValueError('constant check failed')


def lower_log(t):
    r = max(zero, (t-h)/(t+h))
    return 2*sum(r**j/j for j in range(1, 14, 2))


def probability(total, price, nominal, lo, hi):
    # Times nominal bounds strict payment. Also bounds short success.
    # None indicates contradiction.
    if not 0 <= lo <= hi <= total < 1 or nominal < 0:
        raise ValueError((total, price, nominal, lo, hi))
    denom = 2**40
    mass = (total-lo)/(1-lo)
    c = h/price
    prob = zero
    for _ in range(19):
        paid = prob*nominal
        if paid > h:
            return None
        bound = one
        prev = zero
        for j in range(1, 13):
            rad = j*(j*h-(j-hi)*paid)/price
            root = Q(isqrt(rad*denom**2//1)+1, denom)
            cur = min(mass, min(root, j*c)/(1-hi))
            if not prev <= cur < 1:
                raise ValueError('cumulative mass out of range')
            bound *= 1 - (cur-prev)
            prev = cur
            if prev == mass:
                break
        bound *= 1 - (mass-prev)
        new = Q(bound*denom//1, denom)
        if new <= prob:
            break
        prob = new
    return prob if prob*nominal <= h else None


def classify(price, short, last, depth):
    l, r = price
    x, X = short
    v, V = last
    v = max(v, a-X)
    if v > V:
        return 'no crossing'
    y, Y = max(a, x+v), X+V
    hazard = lower_log(v)
    cap = min(h/l, V/l-hazard)

    def cost(s):
        return max((s-(1-t)*H+max(zero, (h-t*Q('.3678'))/2))/t for t in price)

    B = cost(X)
    Z = cost(Y)-hazard
    M = min(B+cap, Z)
    if min(B, cap, M) < 0:
        return 'cost'
    if (v+x*(1-cap)-Y*B)*Q('.36787') > h:
        return 'inspect last'
    if M >= 1:
        return
    short_value = min(X, x*(1+X-x))
    whole_value = min(Y, y*(1+Y-y))*min(one, h/v if v else one)*max(zero, 1-Z+M)

    def cells(total, effective, upper, levels):
        remaining = [(zero, upper, levels)]
        while remaining:
            i, j, k = remaining.pop()
            p = probability(total, l, effective, i, j)
            if p is None:
                continue
            if k == 0 or i == j:
                yield j, p
            else:
                mid = (i+j)/2
                remaining.extend([(mid, j, k-1), (i, mid, k-1)])

    resolution = min(9, 2+depth//4)
    if not any(cells(M, whole_value, M, resolution)):
        return 'whole'
    logV = lower_log(V)
    for u, p in cells(B, short_value, B, min(6, resolution)):
        last_slack = 1-u-min(V, h)/l
        if V > h:
            last_slack = min(last_slack, h*((1-u+logV)/V-1/l))
        slack = max(1-B, p)*max(zero, last_slack)
        maximum = min(M, 1-y*slack/h)
        if maximum >= 0 and any(cells(M, whole_value, maximum, resolution)):
            return
    return 'short or transferred'


def independent():
    constants()
    work = [(0, ((a, one), (zero, a), (zero, Q('.883'))))]
    tally = Counter()
    deepest = 0
    while work:
        depth, region = work.pop()
        reason = classify(*region, depth)
        if reason:
            tally[reason] += 1
            deepest = max(deepest, depth)
            continue
        if depth >= 48:
            raise ArithmeticError(region)
        widths = [(b-a0)*w for (a0, b), w in zip(region, (5, 8, 5))]
        j = widths.index(max(widths))
        lo, hi = region[j]
        midpoint = (lo+hi)/2
        for piece in ((lo, midpoint), (midpoint, hi)):
            work.append((depth+1, region[:j]+(piece,)+region[j+1:]))
    print('leaves', sum(tally.values()), 'depth', deepest, dict(tally))


if __name__ == '__main__':
    independent()
