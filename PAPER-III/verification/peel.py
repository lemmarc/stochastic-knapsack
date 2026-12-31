"""Finite checks only. All input values and operations are exact."""
from fractions import Fraction as F
from itertools import product,permutations,combinations
from collections import defaultdict
from math import prod
assert __debug__
# Five-coordinate peel vs independent full event enumeration.
tests=0
for ds in [(1,1,2,2,3),(2,4,5,5,7),(1,1,1,1,1)]:
 for U in range(2,15):
  remaining=list(enumerate(ds));order=[]
  while remaining:order.append(remaining.pop(0 if remaining[0][1]+remaining[-1][1]<=U else -1))
  for bits in product([0,1],repeat=len(ds)):
   ts=[F((i+1)*bit,7) for i,bit in enumerate(bits)]
   v=-1;Z,M,J,A,E=1,0,0,0,0
   for i,d in reversed(order):
    t=ts[i];q=1-t
    A,E=q*A+t*((J+M)*(d+v<U)+J*(d+v==U)),q*E+t*M*(d+v==U)
    M,J=(t*Z,q*(J+M)) if d>v else (q*M+t*Z*(d==v),q*J+t*Z*(d<v))
    Z*=q;v=max(d,v)
   ans=[0]*5
   for hit in product([0,1],repeat=len(ds)):
    mass=prod(t if b else 1-t for t,b in zip(ts,hit))
    num=sum(hit);total=sum(x*b for x,b in zip(ds,hit))
    if num<2 or num==2 and total<=U:
     ans[0 if not num else 1+(total<v) if num==1 else 3+(total==U)]+=mass
   assert ans==[Z,M,J,A,E]
   tests+=1
print(tests,'peel cases including ties and skips passed')
