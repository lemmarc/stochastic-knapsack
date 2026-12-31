"""Finite checks only. All input values and operations are exact."""
from fractions import Fraction as F
from itertools import product,permutations,combinations
from collections import defaultdict
from math import prod
assert __debug__
# W: deadline DP vs direct ordered batches (arbitrary jobs).
def scheduled(jobs,k):
 a=sorted(jobs);n=len(a);dp={}
 for end in range(n+1):
  dp[end,0,0]=0
  for r in range(1,end+1):
   for b in range(1,min(k,r)+1):
    best=float('inf')
    for i,(deadline,x) in enumerate(a[:end]):
     other=sorted(v for _,v in a[i+1:end])
     for count in range(1,min(len(other)+1,r)+1):
      z=x+sum(other[:count-1])+dp.get((i,r-count,b-1),float('inf'))
      if z<=deadline:best=min(best,z)
    if best<float('inf'):dp[end,r,b]=best
 return max(r for (end,r,b) in dp)
def exhaustive(jobs,k):
 ans=0
 for plan in product(range(k+1),repeat=len(jobs)):
  if all(not b or sum(x for (_,x),t in zip(jobs,plan) if 0<t<=b)<=d for (d,_),b in zip(jobs,plan)):
   ans=max(ans,sum(b>0 for b in plan))
 return ans
tests=0
for items in combinations([(d,x) for d in range(1,5) for x in range(0,d+1)],4):
 for k in (1,2,3):
  assert scheduled(items,k)==exhaustive(items,k)
  tests+=1
print(tests,'serial batch DP cases passed')
