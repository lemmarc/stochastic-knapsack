// Closed-box exclusion at slope 4/3. Use the single argument 43.
// Integer prices and endpoints are expressed in multiples of 1/unit.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstring>
#include <cstdio>
#include <vector>

using I = long long;
static_assert(sizeof(I)==8);
using std::min;
using std::max;
constexpr I unit = 63000000;
constexpr I one = unit;

constexpr I cap = 10*unit;

static I ceilfrac(I num, I den) {
    assert(num>=0 && den>0);
    return (num+den-1)/den;
}
static I lo(I x, I y) {
    assert(x>=0 && y>=0);
    return x*y/unit;
}
static I hi(I x, I y) {
    assert(x>=0 && y>=0);
    return ceilfrac(x*y,unit);
}
static I divlo(I x, I y) {
    assert(x>=0 && y>0);
    return x*unit/y;
}
static I divhi(I x, I y) {
    assert(x>=0 && y>0);
    return ceilfrac(x*unit,y);
}
static I pos(I x) {return max(I(0),x);}

// Integral of (a-b/u)+ over u in [0,y], rounded down.
static I area(I a,I b,I y) {
    if(a<=0 || b>=hi(a,y)) return 0;
    I ay=lo(a,y);
    if(b>=ay) return 0;
    if(!b) return ay;
    I z=one-divhi(b,ay), pow=z, v=0;
    for(I k=2;k<=18;++k) {
        pow=lo(pow,z);
        if(!pow) break;
        v+=pow/(k*(k-1));
    }
    return lo(ay,v);
}

// Decreasing profile at L / v.
// All output quantities are ceiling bounds.
struct Loss {
    I f;
    Loss(I L,I v) {
        if(!v){f=0; return;}
        assert(v<L);
        I j=(L-v)/v;
        if(j>=28){f=1; return;}
        I pow=I(1)<<j, d=L-j*v, a=2*v-d;
        assert(0<=a && a<=v);
        I y=divhi(v,d);
        f=ceilfrac(y,pow);
    }
};

using Axis=std::array<I,4>;
struct Cell { Axis a,b; int depth; };
struct Search {
    I L;
    I visited=0,panels=0;
    int maxDepth=0;
    std::array<I,64> reasons{};
    bool prune(Cell s, bool emit=false) {
        I c=s.a[0],C=s.b[0], r=s.a[1],R=s.b[1];
        I t=s.a[2],T=s.b[2], q=s.a[3], Q=s.b[3];
        I w=one-c,h=L-w;
        I z=L-R,v=lo(r,t),V=hi(R,T);
        I A=L-hi(R,one-t),AU=L-lo(r,one-T);
        auto done=[&](int code){++reasons[code]; return true;};
        if(h>=one) return done(0);
        Q=min(Q,divhi(w,z));
        if(z>one) Q=min(Q,divhi(one-h,z-h));
        if(!Q||Q<q) return done(1);
        assert(R>0);
        I G=area(L+v,hi(one+AU,C),one-Q);
        I N=h+v+divlo(G,Q);
        if(N>=one+V) return done(2);
        I x=pos(one-2*T);
        if(x && lo(divlo(x,one-T),lo(q,h+v)+G)>C) return done(3);

        I J=area(A,hi(one+A,C),one-Q);
        I D=one-area(A,hi(one+A,C),one);
        I d=h+divlo(G,Q);
        if(d>=D) return done(4);
        I rem=h-V-hi(Q,hi(R,one-t));
        I E=w-lo(q,z);
        if(E<0) return done(5);
        Loss loss(L,V);
        I gamma=one-loss.f;
        I M=N;
        I beta=0, betamax=E;
        I b=divhi(V,L);
        const I rank1=hi(C,one+hi(L,T));
        I ell=min(A,L-V);
        I upper_m=2*unit;
        I denM=lo(gamma,pos(ell-w));
        if(denM>0) upper_m=min(upper_m,divhi(hi(C,ell),denM));
        I maxW=upper_m;
        I prevd=-1,prevD=-1;
        for(int pass=0;pass<12;++pass) {
            if(d>=D || beta>betamax) return done(6);
            denM=lo(gamma,pos(rem+beta));
            if(denM>0) upper_m=min(upper_m,divhi(hi(C,L-v),denM));
            I Wmax=min(upper_m,D+V);
            if(M>=Wmax||lo(M,gamma)>=one) return done(7);
            maxW=min(maxW,Wmax);
            // Area loss: one decreasing deficit function on all ranks.
            I delta=one-lo(M,one-b);
            if(delta<0) return done(37);
            I cash=one-C;
            I a0=min(r,d+v);
            I shortfall=lo(a0,cash)-hi(delta,a0+cash);
            if(shortfall>0) {
                beta=max(beta,divlo(shortfall,one-delta));
                if(beta>betamax) return done(38);
            }
            I pivot=pos(D-r);
            I width=L-V-pivot;
            if(width>0) {
                I lossGood=min(hi(Q,pos(maxW-h-v)),hi(Q,D-h)-beta);
                I slopeGood=lo(M,one-Loss(L-pivot,V).f);
                if(lossGood<0) return done(16);
                if(lo(slopeGood,pos(one-Q-divhi(lossGood,width)))>C) return done(17);
            }
            I K=lo(M,gamma);
            I slope=divlo(K,L-v);

            if(lo(K,pos(ell-w))>hi(C,ell)) return done(8);
            betamax=min(betamax,hi(Q,D-h)-G);
            if(slope>0) {
                if(lo(slope,pos(rem+beta))>C) return done(9);
                betamax=min(betamax,divhi(C,slope)-rem);
            }
            if(beta>betamax) return done(18);
            I gK=area(d+A,hi(one+AU,C),one-Q);
            if(gK+lo(q,z)+beta>w) return done(13);
            I maxE=min(Q,min(r,d+v)>0?divhi(betamax,min(r,d+v)):one);
            int n=std::min(160, 4 + s.depth*s.depth/240 + pass*pass/2);
            I sumW=0,sumB=0,sumJ=0;
            I scale=min(A,L-D), freeJ=one-d-J;
            if(freeJ<0) return done(14);
            I oldM=M,oldMax=betamax;
            for(int i=0;i<n;++i) {
                I x0=ceilfrac(Q*i,n);
                I x1=ceilfrac(Q*(i+1),n);

                I e=maxE;
                if(scale<=R) e=min(e,x1-divlo(pos(lo(scale,x1)-freeJ),R));
                else e=min(e,min(x1,divhi(freeJ,scale)));
                I bound=Wmax;
                if(x1<one) {
                    I num=hi(hi(L,C),T+e);
                    // Chord upper on the reciprocal factor across this panel.
                    auto avg=[&](I y){return min(cap,ceilfrac(divhi(y,one-x0)+divhi(y,one-x1),2));};
                    bound=min({bound,avg(rank1),C+avg(num)});
                }

                sumW+=bound;
                sumB+=pos(d+v-bound);
                sumJ+=pos(A-bound);
                if(i+1<n) M=max(M,(n*N-sumW)/(n-i-1));
            }
            panels+=n;
            if(sumW<=n*N || M>=Wmax) return done(15);
            I meanB=sumB/n;
            I meanW=ceilfrac(sumW,n);
            maxW=min(maxW,meanW);
            beta=max(beta,lo(q,meanB));
            prevd=d;prevD=D;
            d=max({d,h+divlo(G,Q)+meanB,M-V});
            D=min(D,one-J-lo(q,sumJ/n));
            if(q) D=min({D,divhi(w-gK,q)-A+meanW,divhi(betamax,q)-v+meanW});
            if(beta>betamax || d>=D) return done(36);
            if(emit) {
                std::printf("pass %d N %lld M %lld Wmax %lld d %lld D %lld beta %lld:%lld avg %lld E %lld\n",pass,N,M,Wmax,d,D,beta,betamax,meanW,maxE);
            }
            if(d==prevd && D==prevD && M==oldM && oldMax==betamax && pass>=2) break;
        }
        return false;
    }
    bool check() {
        std::vector<Cell> stack;
        stack.push_back({{0,0,0,0},{2*unit-L,unit,unit,unit},0});
        while(!stack.empty()){
            auto s=stack.back();
            stack.pop_back();
            ++visited;
            if(visited%1000000==0) std::fprintf(stderr, "progress %lld panels %lld box %lld,%lld,%lld,%lld\n",visited,panels,s.a[0],s.a[1],s.a[2],s.a[3]);
            maxDepth=max(maxDepth,s.depth);
            if(prune(s)) continue;
            constexpr Axis weights={17,10,6,8};
            int j=0;
            for(int i=1;i<4;++i)
                if((s.b[i]-s.a[i])*weights[i]>(s.b[j]-s.a[j])*weights[j]) j=i;
            if(s.depth>=76 || s.b[j]-s.a[j]<2 || visited>5000000){
                for(int i=0;i<4;++i) std::printf("[%lld,%lld] ",s.a[i],s.b[i]);
                std::puts("");
                prune(s,true);
                return false;
            }
            I cut=(s.a[j]+s.b[j])/2;
            Cell low=s,high=s;
            low.depth=high.depth=s.depth+1;
            low.b[j]=high.a[j]=cut;
            stack.push_back(high);
            stack.push_back(low);
        }
        return true;
    }
};
int main(int argc,char**argv) {
    if(argc!=2 || std::strcmp(argv[1],"43")!=0) return 2;
    Search s{4*unit/3};
    bool ok=s.check();
    std::printf("%s L=%lld/%lld visited=%lld depth=%d panels=%lld\n",
           ok?"PASS":"UNRESOLVED",s.L,unit,s.visited,s.maxDepth,s.panels);
    for(unsigned i=0;i<s.reasons.size();++i) if(s.reasons[i])
        std::printf("%u %lld\n",i,s.reasons[i]);
    return ok?0:1;
}
