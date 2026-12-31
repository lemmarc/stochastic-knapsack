"""Finite checks only. All input values and operations are exact."""
from fractions import Fraction as F
from itertools import product,permutations,combinations
from collections import defaultdict
from math import prod
assert __debug__
A,B,C=[(F(2),F(1,2)),(F(3),F(2)),(F(1),F(4))]
def law(x,y):
 d=defaultdict(F)
 for i,j in product(range(2),repeat=2): d[x[i]+y[j]]+=F((3,1)[i]*(3,1)[j],16)
 return d
def grid(x):
 return tuple(min(u for u in [-F(9,2),-1,0,3,F(9,2)] if u>=a-x[0]) for a in x)
assert grid(A)==grid(B)==(0,-1)
assert law(grid(A),grid(C))==dict(zip([-1,0,2,3],[F(i,16) for i in (3,9,1,3)]))
def cut(d,x,weak):
 return sum(v for u,v in d.items() if u<x or weak and u==x)
aa,bb=law(A,C),law(B,C)
for x,w in product(set(aa)|set(bb),[0,1]):assert cut(aa,x,w)>=cut(bb,x,w)
assert [cut(d,3,w) for d in (aa,bb) for w in (1,0)]==[F(3,4),F(3,16),F(3,16),0]
print('AC/BC all strict and weak cuts, grid and restored tables passed')
# Machine 2 forces cardinality. Include the rational rescaling in II.
tests=0
for h,n in [(2,4),(3,6)]:
 p=F(1,h);q=1-p;J=(4*h+10)*n;L=3*n
 a=4*h*h/q**(h-1);gamma=q**h+q**(h-1)*(F(1,2)+F(1,4*h))
 for r in range(n+1):
  for S in combinations(range(1,n+1),r):
   d={F(0):F(1)}
   for i in S:
    e=defaultdict(F)
    for time,mass in d.items():
     for t,weight in [(L,q),(L+J+i,p/2),(L+J-i,p/2)]:
      e[time+F(t,L)]+=mass*weight
    d=e
   for R in combinations(range(1,n+1),h):
    val=0 if r<h else sum(cut(d,h+F(J+j*z,L),1) for j in R for z in [-1,1])/(2*h)
    if r==h:assert val==gamma-len(set(R)-set(S))/a
    else:assert val<gamma-F(1,4*h)
    tests+=1
print(tests,'assignment-request pairs passed')
