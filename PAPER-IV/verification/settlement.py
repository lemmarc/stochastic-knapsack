"""Finite Bellman comparison for ordered binary stocks."""
from fractions import Fraction as F
from functools import cache
from itertools import permutations, product

def compare(n,p,a):
    cap=4**n
    q=1-p
    b=1-a
    @cache
    def dp(rest,space,k):
        bank=n-len(rest)
        best=F(bank)
        for l in range(1,len(rest)+1):
            for block in permutations(rest,l):
                left=tuple(i for i in rest if i not in block)
                score=F(0)
                for flags in product((0,1),repeat=l):
                    prob=p**sum(flags)*q**(l-sum(flags))
                    size=space
                    for t,(i,h) in enumerate(zip(block,flags)):
                        low=4**(n-i)
                        size-=cap-low if h else low
                        if size<0:
                            score+=prob*a*(bank+t)
                            break
                    else:
                        score+=prob*(dp(left,size,k-1) if k else bank+l)
                best=max(best,score)
        return best
    def T(i,h):return max(a*(1-q**j)/p+b*j*q**(j-1) for j in range(i,h+1))
    for k in range(n):
        actual=dp(tuple(range(1,n+1)),cap,k)
        formula=max(T(r,n)+sum(p*T(i,n-r+i)-a*(1-q**i) for i in range(1,r)) for r in range(1,k+2))
        assert actual==formula,(n,p,a,k,actual,formula)
        if a==1:
            d=min(k,(n-1)//2)
            assert p*actual==1-q**n+q*(1-q**d)*(1-q**(n-1-d))
    return n

print(sum(compare(n,p,a) for n in range(1,6) for p in (F(1,5),F(1,2),F(3,4)) for a in (F(0),F(1,3),F(2,3),F(1))),'exact Bellman values match')
