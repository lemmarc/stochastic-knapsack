"""Check the continuum separation for partial protection.
Run with Python 3.14 and -ISB. Input proposals carry no proof obligation.
All instances are rechecked below by exact inequality and physical fit tests.
"""
from functools import lru_cache
from itertools import product
from math import factorial
M=10**12
bands=[
(0,6200,100,360,128,0,302496342),
(6200,8000,50,380,128,0,74713229),
(8000,8500,20,390,128,0,77204412),
(8500,8800,10,390,128,0,11239160),
(8800,8950,5,392,256,0,5791689),
(8950,9000,2,393,512,0,12499713),
(9000,9700,50,393,64,14,118962419),
(9700,10400,25,393,128,16,71295424),
(10400,10800,10,397,128,16,26287491),
(10800,11000,5,398,256,16,3553656)]

# Proposal only. Reconstruct the original small-grid witness, no trust in
# feasibility, rounding or search optimality. Quantities here scaled by M.
def ceildiv(a,b):return -(-a//b)
def mul(a,b):return ceildiv(a*b,M)
@lru_cache(maxsize=4000)
def prop_exp(z):
    a,b=M,2*M
    for i in reversed(range(1,27)):
        a,b=M+a*z//(M*i),M+ceildiv(b*z,M*i)
    return a,b
def propose(left,a,x,y,t,s,N):
    b=M-a
    h=a+b*M//prop_exp(ceildiv(M*M,b))[1]-100
    D=ceildiv(b*M,prop_exp(M*M//b)[0])
    def K(z):return a+mul(D,prop_exp(z)[1])
    def solo(j):return (h-mul(a,j))*M//K(j)
    q,r=solo(y),solo(x)
    u=q+mul(t,M-q)
    if not s:
        r=min(r,(h-mul(a,y))*M//(mul(mul(a,x),u)+mul(q,K(x+y))),
              (h-mul(a,y))*M//mul(x+mul(b,y),u))
    AX=mul(r,u)+mul(mul(M-r,q),s)
    G=y+mul(x,AX)
    @lru_cache(None)
    def costs(k):
        z=k*M//1000
        lo,hi=prop_exp(z)
        l=(b*z//M+a*(lo-M)//M) if s else z
        return l,M*M//hi,K(l+x),K(l+y),K(l+x+y)
    def propose_rank(T,i):
        z=ceildiv(i*M,N)
        A=M if T else r+mul(M-r,z)
        X=q+mul(M-q,z) if T else q
        H=mul(r,q+mul(mul(t,M-q),z)) if T else mul(r,q)
        j=x+y*T
        @lru_cache(None)
        def test(k):
            l,p,ka,kx,kh=costs(k)
            for cost,FIT,LOW,kk,alternatives in [
                (x,A,r,ka,((x,mul(l,A)),(0,l+mul(x,A)))),
                (y,X,q,kx,((y,mul(l,X)),(0,l+mul(y,X)))),
                (x+y,H,mul(r,q),kh,((G,mul(l,H)),(x,mul(l,A)+mul(y,H)),
                (y,mul(l,X)+mul(x,H)),(0,l+max(mul(x,A)+mul(y,H),mul(y,X)+mul(x,H)))))]:
                common=max(mul(mul(b,cost+l),FIT),mul(LOW,kk))
                for c,g in alternatives:
                    p=min(p,(h-mul(a,c))*M//(common+mul(a,g)))
            return p*(l+(M-left)*j//M)//M,p,l
        lo,hi=1,900
        while hi-lo>4:
            c,e=(2*lo+hi)//3,(lo+2*hi)//3
            if test(c)[0]<test(e)[0]:lo=c
            else:hi=e
        k=max(range(lo,hi+1),key=lambda k:test(k)[0])
        _,p,l=test(k)
        test.cache_clear()
        return k*M//1000,p,l
    return r,q,propose_rank

# Proof side. Direct positive Taylor summation through degree 36.
# exp(2) tail <= 2*2^37/37! < 10^-24. All inputs nonnegative.
H=M*M
assert 2**38*H < factorial(37)
@lru_cache(maxsize=16000)
def bounds(num,den=M):
    assert 0<=num<=2*den
    v,w=1,1
    for i in range(1,37):
        w*=i*den
        v=v*i*den+num**i
    base=v*H//w
    return base,base+2
def params(a):
    b=M-a
    e,E=bounds(M,b)
    # d=b exp(-1/b) and h=a+d, in units H
    return a*M+b*M*H//E,a*M+ceildiv(b*M*H,e)
def verify(left,a,x,y,t,s,N,r,q,generate):
    # H per individual outcome, including rank masses. Size units here
    # are xi/(100*N), and BIG stands for the knapsack capacity.
    b=M-a
    assert 0<q<M and 0<r<M and 0<=s<M and 0<t<M and M%N==0
    assert x+y+(y if s else 0)<=M
    h,hmax=params(a)
    L,_=params(left)
    BIG=10**6*N
    def opener(price,prob,passing,low,slack):
        assert prob*bounds(price)[1]<=M*H
        return [(0 if low==0 else low*N,prob*passing),
                (200*N,prob*(M-passing)),(BIG-slack*N,(M-prob)*M)]
    op=[opener(x,r,t,0,120),opener(y,q,s,90,110),opener(y,q,0,0,95)]
    prices=[x,y,y]
    # Dynamic programming by last label. For every eligible subset, store
    # maximal expected bank of permanent rewards over all orders, in M*H^3.
    S=H**3
    @lru_cache(None)
    def K(j):return a*M+ceildiv((hmax-a*M)*bounds(j)[1],H)
    def check(mask,choices,prices,all_low,cache):
        ids=[i for i in range(3) if mask>>i&1]
        fit=0
        for draws in product(*(choices[i] for i in ids)):
            size=0
            prob=1
            for w,mass in draws:
                size+=w
                prob*=mass
            if size<=BIG:fit+=prob
        fit*=H**(3-len(ids))
        j=sum(prices[i] for i in ids)
        g=max(cache[mask^(1<<i)]+prices[i]*fit for i in ids)
        cache[mask]=g
        low=S
        for i in ids:low=low*all_low[i]//M
        assert a*g+max(b*j*fit,K(j)*low)<=h*S
    cache={0:0}
    for mask in range(1,8 if s else 4):
        check(mask,op,prices,[r,q,q],cache)
    J=[]
    for T in range(2):
        j=x+y*T
        mean=0
        for i in range(1,N+1):
            z,p,l=generate(T,i)
            assert 0<p<M and 0<l and 0<z<=M
            e,E=bounds(z)
            assert p*E<=H*M and l*H<=b*z*M+a*(e-H)
            residual=(120-10*T)*N-i
            choices=[]
            # Split each opener's uniform ranks into [1,i], [i+1,N].
            # All prefixes tested below contain a terminal. The proof of rank
            # compression in the article justifies each representative.
            for t0 in range(2):
                choices.append(op[t0][:2]+[(op[t0][-1][0]+i,op[t0][-1][1]*i//N),
                                           (op[t0][-1][0]+N,op[t0][-1][1]*(N-i)//N)])
            choices.append([(residual,p*M)]) # missing mass always fails
            for mask in [4,5,6,7]:
                check(mask,choices,[x,y,l],[r,q,p],cache)
            mean+=p*(l*M+(M-left)*j)
        J.append(left*j+mean//(N*M))
    # Adaptive lower at left. W(j) = a(j+2) + b(2+1/b-j)/exp(1/b-j).
    def W(j,upper=False):
        B=M-left
        z=M*M-B*j
        lo,hi=bounds(z,M*B)
        num=(2*M*B+z)*H
        return left*(j+2*M)+(ceildiv(num,lo) if upper else num//hi)
    continuation=W(x+y)
    if s:
        after=(q*W(x+2*y)+(M-q)*(x+2*y)*M)//M
        continuation=((M-s)*continuation+s*after)//M
    X=(q*continuation+(M-q)*J[1])//M
    low=((M-t)*W(x)+t*X)//M
    V=(r*low+(M-r)*J[0])//M
    assert L<=hmax<4*H//10
    return (L*V-hmax*W(0,True))//(M*H)

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    cursor=cells=menus=0
    for lo,hi,step,Y,N,sp,goal in bands:
        assert cursor==lo and step>0 and (hi-lo)%step==0
        results=[]
        x,y,t,s=17*M//100,Y*M//1000,(37 if sp else 40)*M//100,sp*M//100
        for i in range(lo,hi,step):
            left=i*M//100000
            a=(i+step)*M//100000
            res=verify(left,a,x,y,t,s,N,*propose(left,a,x,y,t,s,N))
            print("cell",i,i+step,N,res)
            results.append((res,i))
            cells+=1
            menus+=2*N
            cursor=i+step
        value,idx=min(results)
        print(lo,hi,len(results),idx,value,goal,flush=True)
        assert value>=goal>=3553656
    assert cursor==11000 and cells==330 and menus==119808
    assert 3553656*100>22*10**6*16
    print("Exact closed cells",cells,"terminal choices",menus)
