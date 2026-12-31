"""Finite comparisons of weighted scores at zero salvage under peelability."""
from fractions import Fraction as F
from functools import cache
from itertools import product

def check(x,y,v,p):
    q, n = 1-p, len(x)
    N = (1<<n)-1
    def ids(A):
        return [i for i in range(n) if A>>i & 1]
    def subs(A):
        return (B for B in range(N+1) if B&A==B)
    X = [sum(x[i] for i in ids(A)) for A in range(N+1)]
    V = [sum(v[i] for i in ids(A)) for A in range(N+1)]
    d = [12+x[i]-y[i] for i in range(n)]
    assert all(any(d[i]>=X[A] for i in ids(A)) for A in range(1,N+1))
    assert all(y[i]+y[j]>12 for i in range(n) for j in range(i))

    @cache
    def direct(A,h,k):
        value = V[A]
        for B in subs(N^A):
            if B==0: continue
            z = 0
            for H in subs(B):
                load = X[B^H]+sum(y[i] for i in ids(H))
                if load<=h:
                    gain = direct(A|B,h-load,k-1) if k else V[A|B]
                    z += p**H.bit_count()*q**(B^H).bit_count()*gain
            value = max(value,z)
        return value

    @cache
    def score(A,k):
        value = 0
        for B in subs(N^A):
            S = A|B
            f = [i for i in ids(B) if d[i]>=X[S]]
            scale = q**(S.bit_count()-1)
            value = max(value,scale*(q+p*len(f))*V[S])
            if k and B and len(f)==B.bit_count():
                gain = sum(max(q**T.bit_count()*V[S|T]
                       for T in subs(N^S) if X[S|T]<=d[i]) for i in f)
                value = max(value,score(S,k-1)+scale*p*gain)
        return value
    for k in range(n+1):
        assert direct(0,12,k)==score(0,k)

cases = [((4,2,1,1),(8,10,11,11)),
         ((3,2,2,1),(7,9,9,12)),
         ((0,0,1,2),(12,10,9,10)),
         ((2,2,2,2),(6,8,9,10)),
         ((1,0,1,0),(11,12,11,12))]
count = 0
for (x,y),v,p in product(cases,product((0,1,4),repeat=4),
                         (F(1,5),F(1,2),F(3,4))):
    if sum(v):
        check(x,y,v,p)
        count += len(v)+1
print(count)
