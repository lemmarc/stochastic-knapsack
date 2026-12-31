"""Small exact regressions for packing, oracle and omitted-label arguments."""
from fractions import Fraction as F
from itertools import product,combinations
from math import prod
assert __debug__
count=doubled=0
for h,b in [(2,3),(3,2),(4,2)]:
    w=[(h*b+1)**(h-i-1) for i in range(h)]+[0]
    C=b*w[0]+1; D=h*C+1
    Q=lambda m:1+m+sum((F(1,i) for i in range(1,m+1)),F(0))
    labels=[(i,j) for i in range(h) for j in range(1,b+1)]
    def law(S):
        a={0:F(1)}
        for i,j in S:
            p=1-Q(h-i-1)/Q(h-i)
            z={}
            for x,v in a.items():
                for f,q in [(0,1-p),(1,p)]:
                    y=x+C+(D*f-1)*j*w[i]
                    z[y]=z.get(y,0)+v*q
            a=z
        return a
    laws={s:law(s) for s in combinations(labels,h)}
    for digits in product(range(1,b+1),repeat=h):
        s=tuple(enumerate(digits))
        cuts=[min(laws[s])]+[h*C+D*(j*w[i]+h*b*w[i+1]) for i,j in s]
        for t,a in laws.items():
            if t==s:continue
            r=next(i for i,j in s if [(k,z) for k,z in t if k==i]!=[(i,j)])
            doubled+=sum(k==r for k,z in t)>=2
            assert max(sum(v for x,v in laws[s].items() if x<=u)-
                       sum(v for x,v in a.items() if x<=u) for u in cuts)>=1/Q(h)
            count+=1
assert doubled>0
print('Packing pairs and doubled first differences',count,doubled)
n=8;k=3
sets=[frozenset(s) for r in range(k+1) for s in combinations(range(1,n+1),r)]
hidden=[s for s in sets if len(s)==k and sum(s)==13]
for free in [None]+hidden:
    M=[s for s in sets if s not in hidden or s==free]
    assert all(any(a|{x} in M for x in b-a) for a in M for b in M if len(a)<len(b))
    assert [s for s in M if len(s)==k and sum(s)<=13 and sum(n+1-i for i in s)<=k*(n+1)-13]==([] if free is None else [free])
print('Oracle cases',1+len(hidden))
# Switch orientation and replacement. A conditional experiment at a fixed time.
for P in product([0,1],repeat=3):
    # Fresh fair Bernoulli sign, independent fair movement, flag on a mismatch.
    def law(i):
        for sw,y,t in product([0,1],repeat=3):
            value=y if sw else P[i]
            yield (value*(1+t),int(value!=P[i]))
    def distribution(rows):
        out={}
        for a in product(*rows):
            key=tuple(map(sum,zip(*a)))
            out[key]=out.get(key,0)+1
        return out
    full=distribution([law(i) for i in range(3)])
    for i in range(3):
        assert full==distribution([law(j) for j in range(3) if i!=j]+[law(i)])
        assert full!=distribution([law(j) for j in range(3) if i!=j]+[[(0,0)]*8])
print('Conditional reinsertion checks and pinned-zero negative controls',24)

