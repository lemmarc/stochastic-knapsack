from fractions import Fraction as F
from itertools import combinations, product, permutations
for h,b in [(2,2),(3,2),(2,3)]:
    n=h*b
    J,L,q=(4*h+10)*n,3*n,F(h-1,h)
    a=4*h*h/q**(h-1)
    gamma=q**h+q**(h-1)*(F(1,2)+F(1,4*h))
    assert 2*(J-n)>h*L+J+n
    count=0
    for size in [h,h+1]:
        for y in combinations(range(1,n+1),size):
            dist={}
            for signs in product((-1,0,1), repeat=size):
                k=sum(abs(i) for i in signs)
                time=size*L+J*k+sum(i*j for i,j in zip(signs,y))
                dist[time]=dist.get(time,0)+q**(size-k)*F(1,2*h)**k
            for x in combinations(range(1,n+1),h):
                v=sum(p for j in x for t in [h*L+J-j,h*L+J+j]
                      for c,p in dist.items() if c<=t)/(2*h)
                if size==h:
                    assert v==gamma-len(set(x)-set(y))/a
                else:
                    assert 0<v<=gamma-F(1,4*h)
                count+=1
    print(h,b,count)
A=[[(0,2),(1,1),(1,1)],[(2,0),(2,0),(1,1)],[(1,0),(1,1),(0,1)]]
def fit(row,cut,strict):
    return all(sum(x[i] for x in row)+strict[i]<=cut[i] for i in range(2))
count=0
for cut in product(range(-1,7),repeat=2):
    for strict in product([0,1],repeat=2):
        num=sum(fit(row,cut,strict) for row in product(*A))
        den=sum(fit(row,cut,strict) for perm in product(*(permutations(a) for a in A))
                for row in zip(*perm))
        assert num*24==den
        count+=1
print(count)
