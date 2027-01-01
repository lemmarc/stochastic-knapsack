"""Exact physical block enumeration for the listed finite stocks only."""
if not __debug__:
    raise RuntimeError("Enable assertions")
from functools import cache
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import ceil, prod


def experiment(d, n, p, alpha, pair_test=False):
    # Label numbers 0,...,dn-1 in axis/index order. The other n are distinct extras.
    N = (d+1)*n
    C = 3**n
    X = tuple((i//n, 3**(n-1-i%n), C-3**(n-1-i%n)) if i < d*n
              else (0, 0, 2*C) for i in range(N))
    P, H = p.denominator, p.numerator
    A, a = alpha.denominator, alpha.numerator
    empty, labels = (0,)*d, tuple(range(N))
    scale = A*P**N

    @cache
    def block(x, word, left):
        # State before the block has N-left settled successes if we stop now.
        # Return total failure payout in units 1/(A*P**left), then survival
        # observations and mass numerators with denominator P**len(word).
        if not word:
            return 0, ((x, 1),)
        axis, lo, hi = X[word[0]]
        fail, out = 0, {}
        for size, weight in ((lo, P-H), (hi, H)):
            if x[axis]+size > C:
                fail += weight*a*(N-left)*P**(left-1)
            else:
                y = x[:axis]+(x[axis]+size,)+x[axis+1:]
                loss, live = block(y, word[1:], left-1)
                fail += weight*loss
                for v, w in live:
                    out[v] = out.get(v, 0)+weight*w
        return fail, tuple(out.items())

    @cache
    def value(x, k, left_ids, menu):
        # No menu restriction if menu=(). Otherwise each suffix orders left_ids.
        r = len(left_ids)
        best = (N-r)*A*P**r
        if not r:
            return best
        if len(menu) > 1:
            # A deterministic first action selects a single same-root group.
            roots = {w[0] for w in menu}
            if len(roots) > 1:
                return max(value(x, k, left_ids, tuple(w for w in menu if w[0] == i))
                           for i in roots)
        for j in range(1, (1 if k >= r-1 else r)+1):
            # With r-1 reads singleton observation weakly dominates longer blocks.
            choices = {w[:j] for w in menu} if menu else permutations(left_ids, j)
            for word in choices:
                score, live = block(x, word, r)
                new = tuple(i for i in left_ids if i not in word)
                allowed = tuple(w[j:] for w in menu if w[:j] == word)
                for y, weight in live:
                    continuation = (value(y, k-1, new, allowed) if k and j < r
                                    else (N-r+j)*A*P**(r-j))
                    score += weight*continuation
                best = max(best, score)
        return best

    def payment(k, menu=()):
        return F(value(empty, k, labels, menu), scale)

    ks = sorted({0, max(0, n-2), n-1, N-1})
    D = [payment(k) for k in ks]
    orders = list(permutations(labels))
    B1 = [max(payment(k, (u,)) for u in orders) for k in ks]
    assert B1[0] == D[0]
    print(f'd={d} n={n} p={p} alpha={alpha} k={ks}')
    print('  D    ', *D)
    print('  J(k,1)', *B1)
    if pair_test:
        # All other pairs have different roots and collapse to one order.
        pairs = [(u,v) for u,v in combinations(orders, 2) if u[0] == v[0]]
        B2 = [max([one]+[payment(k, pair) for pair in pairs]) for k, one in zip(ks, B1)]
        print('  J(k,2)', *B2, 'same-root pairs', len(pairs))
        assert all(a <= b <= c for a,b,c in zip(B1,B2,D))
    if alpha == 1:
        assert len(set(B1)) == 1
    if p == 0:
        assert all(u == N for u in B1+D)
    if 0 < p < 1 and alpha < 1:
        q, b = 1-p, 1-alpha
        cutoff = ceil(q/(b*p))
        if cutoff <= n:
            def predicted(s):
                return s+sum(q**(j-s)*(q-b*p*j) for j in range(s, cutoff))
            forecast = sum(prod(q**(i-1)*(p if i<n else 1) for i in z)*predicted(sum(z))
                           for z in product(range(1,n+1), repeat=d))
            assert forecast == D[-1] == payment(n-1)
            if n > 1:
                assert payment(n-2) < forecast
            if d == 1:
                order_min = max(1,n-1) if alpha == 0 and q == n*p else cutoff
                assert (B1[-1] == forecast) == (order_min <= 1)
                if pair_test:
                    assert (B2[-1] == forecast) == (order_min <= 2)
            print('  cutoff and full value', cutoff, forecast)
    if (d,n) == (2,2):
        # Complete the three round schedules for late vectors on this stock.
        witness = ((1,3,0,2,4,5), (1,3,0,4,5,2), (1,3,2,4,5,0))
        assert payment(1,witness) == D[-1]
        print('  three-order witness k=1', payment(1,witness))
    block.cache_clear()
    value.cache_clear()


for params in [(1,1,F(1,2),F(0)), (1,2,F(1,3),F(0),True),
               (1,2,F(1,2),F(1,2),True), (1,2,F(0),F(0)), (1,2,F(1),F(0)),
               (1,2,F(1,3),F(1),True), (1,3,F(1,4),F(0),True),
               (1,3,F(2,7),F(0),True), (2,2,F(1,2),F(1,2),True)]:
    experiment(*params)
