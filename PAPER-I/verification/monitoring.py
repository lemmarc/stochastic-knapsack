"""Finite checks of a fractional trigger and overlapping reports."""
from fractions import Fraction as F
from itertools import permutations, product
law = [({0,1},1), ({1},1), ({0,2,3},1), ({2,3},1), ({4},2)]
# All marginals 1/3, conditioned mass multiplicity / 2.
values = []
for order in permutations(range(5)):
    x = (18,19,20,21,23)
    w = [x[i] for i in order]
    w[-1] -= 1
    assert sum(w) == 100
    tested = rect = area = F(0)
    for A,q in law:
        W = 0
        for j in reversed(range(5)):
            if order[j] not in A:
                continue
            W += w[j]
            paid = 0
            for i in order[j:]:
                if i in A:
                    paid += x[i]
                if paid >= 25:
                    break
            assert paid <= 50
            tested += F(q,2)*w[j]*paid
            rect += F(q,2)*w[j]*min(25,W)
        area += F(q,4)*(W**2 if W <= 25 else 50*W-625)
    assert tested >= rect >= area >= 1250
    values.append(tested/10000)
print(len(values), min(values), max(values))

p = F(13,15)
t = p/2-F(1,5)
m = pair = overlap = loss = F(0)
for u,v in product(range(5), repeat=2):
    a = [u == 0]+[(v+j*u)%5 == 0 for j in range(5)]
    for b in product(range(2), repeat=6):
        h = sum(b)
        q = t**h*(1-t)**(6-h)/25
        L = [s or (r and h < 4) for s,r in zip(a,b)]
        assert sum(l and not s for l,s in zip(L,a)) <= 3
        m += q*L[0]
        pair += q*(L[0] and L[1])
        overlap += q*(a[0] and b[0] and h < 4)
        loss += q*(b[0] and h >= 4)/t
assert 0 < loss <= F(2,3)
assert overlap > 0 and m >= p/6 and pair <= (p/2)**2
print(m, pair, overlap, loss)
