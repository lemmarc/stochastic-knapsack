"""Three-gate certificate with 5,000 ranks. The companion gives the physical reduction.
Use python3 -ISB. Integer Taylor enclosures and rational chain payments
check prices, the gain, the four price lists and the single-inspection estimate.
"""
from hashlib import sha256
from math import factorial
from fractions import Fraction
from itertools import product
if not __debug__:
    raise RuntimeError("Enable assertions.")

# Prices and gate probabilities in millionths. Counts are unscaled.
n=32
N=5000
a,b,x,t,r,p=24823,32591,360117,860308,826590,596580
early=804
cut=2760
z,L,d,w=13382,933860,998218,12322

W=10**15
U=10**6
m=10**6
# all prices are multiples of 1/U; probs in 1/W
assert 3*W<factorial(18)
def e(v,up):
    # positive Taylor, recurrence with downward truncation of each term
    assert 0<=v<=U
    t=s=W
    for i in range(1,18):
        t=t*v//(i*U)
        s+=t
    return s+35 if up else s # per term <2 units, 17 terms + tail
def mult(x,y,up=True):
    assert x>=0 and y>=0
    return (x*y+(W-1 if up else 0))//W
def f(v,up=True):
    return mult(v*(W//U),e(U-v,up),up)
def s(v,up=True):
    return e(v,up)-W
def upper(v,extra,discount=W):
    return mult(mult(f(v),W+extra),discount)
def price(hi,ok):
    # no reliance on monotonicity in this search
    lo=0
    while hi>lo:
        mid=(lo+hi+1)//2
        if ok(mid):lo=mid
        else:hi=mid-1
    assert lo>0 and ok(lo)
    return lo

t,r,p=[w*(W//U) for w in (t,r,p)]
assert n==32 and 0<early<cut<N<=10**6 and all(0<v<U for v in (a,b,x,z,L,d,w))
assert W%N==0 and W%U==0 and m%U==0
assert all(0<v<W for v in (t,r,p))
S=a+b+x
T=mult(t,r)
cmax=367879
def extend(masks,v,g):
    return masks+[(u+v,mult(P,g),mult(h,g)+mult(s(v),P)) for u,P,h in masks]
A=[(0,W,0)]
B=extend(A,a,t)
X=extend(B,b,r)
masks=extend(X,x,p)
assert all(upper(v,h)<W for v,P,h in masks)
assert all(upper(v+U-S,h)<W for v,P,h in X)
assert all(upper(v+cmax,mult(P,s(cmax)))<W for v,P,h in X)
def offers(v,cost,masks,i):
    h=i*(W//N)
    return price(U-cost,lambda d: all(upper(w+v+d,mult(mult(P,s(v)),h))<W for w,P,_ in masks))
def fan(i):
    h=i*(W//N)
    return price(cmax,lambda c: all(upper(v+x+c,mult(mult(mult(P,p),s(c)),h))<W for v,P,_ in X))
assert 2**24>m and e(U,False)>2*W
prices=[fan(i) for i in range(1,N+1)]
assert prices==sorted(prices,reverse=True)
cr=prices[early]
print('C late cap',cr)
peak={}
def check(v,o,D,key):
    pay=upper(min(U,v),o,D)
    peak[key]=max(peak.get(key,0),pay)
def power(t,j):return (W*t**j+U**j-1)//U**j
# geometric mixed terminals. k counts earlier ones. b0 indicates last.
for k,b0 in product(range(n),range(2)):
    if k+b0==0:continue
    cost=k*z+b0*w
    D=power(d,k)
    G=power(L,k+b0-1)
    Q=(1-b0)*power(L,k)
    beta=early*(W//N)
    for v,P,Z in X:
        check(v+cost,Z,D,'AB')
        check(v+x+cost,mult(mult(P,s(x)),G)+mult(mult(mult(Z,p),beta),Q),D,'ABX')
        check(v+cmax+cost,mult(mult(P,s(cmax)),Q),D,'ABC early')
        check(v+cr+cost,mult(mult(P,s(cr)),G),D,'ABC late')
        check(v+x+cr+cost,mult(mult(mult(mult(P,p),beta),s(cr)),Q),D,'ABXC late')
print('max chain scaled payments (10^-15)',peak)
assert max(peak.values())<W
ex=Fraction()
alive=Fraction(1)
for j in range(1,n):
    succ=alive*Fraction(d*W,U*e(z,True))
    ex+=succ*Fraction(U-L,U)*Fraction(S+j*z,U)
    alive=succ*Fraction(L,U)
ex+=alive*Fraction(W,e(w,True))*Fraction(S+(n-1)*z+w,U)
mixed=ex*e(U-S,False)//1
menus=[]
gross=0
for v,V,P,earlier in [(a,a,W,A),(b,a+b,t,B),(x,S,T,X)]:
    row=[]
    prev=U-V
    total=0
    for i in range(1,N+1):
        dd=offers(v,V,earlier,i)
        row.append(dd)
        assert dd<=prev
        prev=dd
        if V==S and i>cut:total+=mixed
        else:total+=f(V+dd,False)
    menus.append(row)
    gain=s(v,False)*total*U - v*W**2*N
    assert P*U**2%W==0
    gross+=P*gain
    print('direct',v,'gain floors (10^-12)',10**12*P*gain//(N*U*W**3))
fan_gain=sum(s(c,False)*f(S+c,False)*U-c*W**2 for c in prices)
gross=Fraction(gross,N*U*W**3)+Fraction(T*p*fan_gain,N*U*W**4)
print('excess before ordinary estimate floor (10^-12)',10**12*gross//1)
bound=(3+gross-Fraction(1,m))*(1-Fraction(1,m))
print('ratio lower floor (10^-12)',10**12*bound//1)
assert cr == 359986 and S+cmax < U
assert 10**12*gross//1 == 30631336756
assert 10**12*bound//1 == 3030627306126
assert bound > Fraction("3.030627306126")
# Cross-check all four ordered lists against a separate reconstruction.
digest = sha256(repr(menus+[prices]).encode("ascii")).hexdigest()
assert digest == "521cfe4b023240e31a948ba644edccdd277b806d4df018750d2d7cd37e079544"
print("Menu SHA256", digest)
# On X low, the indicated number of ordinary lows fills the reward to one.
reward = Fraction(x, U)
completion = m*(1-reward)
assert completion == 639883
assert (1+reward**2*(2-reward))*(1-Fraction(1,m)) > Fraction(6,5)
print("Inspected X, ordinary completion", completion, "ratio above 6/5")
