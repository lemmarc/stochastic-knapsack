"""Integer one-inspection cover in units of 1/N, using only the standard library."""
from math import isqrt

N = 10**8
a = 65_000_000
h = 32_462_000
H = 110_363_000


def up(x, y):
    return -(-x // y)


def cost(y, l, r):
    # Upper bound on cost of either prefix, maximizing over price endpoints.
    def endpoint(t):
        extra = max(0, up(h*N - 36_780_000*t, 2*N))
        return H + up((y-H+extra)*N, t)
    return max(endpoint(l), endpoint(r))


def pay(y, A, l, L, U):
    # y effective nominal, A enlarged mean, E in [L,U].
    # May return >h on infeasible cells.
    if A < L:
        return h+1
    if not (0 <= L <= U <= A < N):
        raise ArithmeticError('invalid cell')
    z = 0
    cap = up(h*N, l)
    need = up((A-L)*N, N-L)
    for _ in range(20):
        w = y
        s = 0
        for j in range(1, 16):
            m = min(j*cap, 1+isqrt(j*(j*(h-z)*N+U*z)*N//l))
            t = need if j == 15 else min(need, up(m*N, N-U))
            if not (0 <= s <= t <= N):
                raise ArithmeticError('invalid product')
            w = w*(N-t+s)//N
            if t == need:
                break
            s = t
        if w <= z:
            break
        z = w
        if z > h:
            break
    return z


def covers(y, A, l, hi, depth):
    def check(L, U, i):
        if pay(y, A, l, L, U) > h:
            return True
        if i == 0 or U-L <= 1:
            return False
        b = (L+U)//2
        return check(L, b, i-1) and check(b, U, i-1)
    return check(0, min(A, hi), depth)


def loglo(v):
    # Lower bound on log(max(h,v)/h).
    if v <= h:
        return 0
    q = (v-h)*N//(v+h)
    s = q
    z = q
    for k in (3, 5, 7, 9, 11):
        z = z*q*q//(N*N)
        s += z//k
    return 2*s


def test(l, r, x, X, v, V, depth):
    # [l,r] price, [x,X] short nominal, [v,V] last nominal.
    y = max(a, x+v)
    Y = X+V
    if Y < a:
        return True
    v = max(v, a-X)
    q = loglo(v)
    if l*q > V*N:
        return True
    A = cost(X, l, r)
    if A < 0:
        return True
    nx = min(X, x*(N+X-x)//N)
    cap = min(up(h*N, l), up(V*N, l)-q)
    Z = cost(Y, l, r)-q
    W = min(Z, A+cap)
    if W < 0:
        return True
    if 36_787_000*(v*N+x*(N-cap)-Y*A) > h*N*N:
        return True
    ny = min(Y, y*(N+Y-y)//N)*max(0, N+W-Z)//max(h, v)*h//N
    if W < N and covers(ny, W, l, W, depth):
        return True

    def J(U):
        j = N-U-up(min(h, V)*N, l)
        if V > h:
            j = min(j, h*(N-U+loglo(V))//V-up(h*N, l))
        return max(0, j)

    def short(L, U, i):
        z = pay(nx, A, l, L, U)
        if z > h:
            return N
        if i == 0 or U-L <= 1:
            pq = max(N-A, z*N//nx if nx else 0)
            return pq*J(U)//N
        b = (L+U)//2
        return min(short(L, b, i-1), short(b, U, i-1))

    slack = short(0, A, min(depth, 5))
    hi = N-y*slack//h
    if hi < 0:
        return True
    return W < N and covers(ny, W, l, hi, depth)


def walk(l, r, x, X, v, V, d=0):
    if test(l, r, x, X, v, V, min(9, 2+d//4)):
        return 1, d
    if d >= 42:
        raise ArithmeticError(('unresolved', l, r, x, X, v, V))
    i = max((r-l, 0), (2*(X-x), 1), (V-v, 2))[1]
    t = [l, r, x, X, v, V]
    j = 2*i
    b = (t[j]+t[j+1])//2
    left = t.copy()
    left[j+1] = b
    t[j] = b
    n1, d1 = walk(*left, d+1)
    n2, d2 = walk(*t, d+1)
    return n1+n2, max(d1, d2)


if __name__ == '__main__':
    leaves, depth = walk(a, N, 0, a, 0, 88_300_000)
    print(f'Closed cover. Leaves {leaves}. Maximum depth {depth}.')
