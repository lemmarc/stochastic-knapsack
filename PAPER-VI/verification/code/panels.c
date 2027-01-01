// Second closed-box exclusion at slope 4/3.
// C17 with the signed 128-bit integer extension. Keep assertions enabled.
#include <assert.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#ifdef NDEBUG
#error "All assertions required"
#endif
typedef long long Z;
typedef __int128 Wide;
static const Z U=300000000, L=400000000;
typedef struct { Z lo,hi; } Range;
typedef struct { Range x[4]; } Domain;
static Z min(Z a,Z b) { return a<b?a:b; }
static Z max(Z a,Z b) { return a>b?a:b; }
static Z pos(Z a) { return max(0,a); }
static Z ceil_div(Wide a,Wide b) {
    assert(a>=0 && b>0);
    Wide q=(a+b-1)/b;
    assert(q<=LLONG_MAX);
    return (Z)q;
}
static Z up(Z a,Z b) { assert(a>=0 && b>=0); return (a*b+U-1)/U; }
static Z down(Z a,Z b) { assert(a>=0 && b>=0); return a*b/U; }
static Z quot(Z a,Z b) { assert(a>=0 && b>0); return ceil_div(a*U,b); }

// Lower bound on integral over [0,y] of (a-b/u)+ using Horner evaluation.
static Z integral(Z a,Z b,Z y) {
    Z h=down(a,y);
    if(h<=b) return 0;
    if(!b) return h;
    Z z=(h-b)*U/h;
    Z p=0;
    for(int k=24;k>=2;--k) p=h/(k*(k-1))+down(p,z);
    return down(down(p,z),z);
}
// Lower 1-f(l/v).
static Z gain(Z l,Z v) {
    assert(l>v && v>=0);
    if(!v) return U;
    int k=0;
    while(l>=2*v && k<29){l-=v; k++;}
    return k==29? U-1 : U-ceil_div(v*U,l<<k);
}
// Secant mean of y/u. Rank endpoints 1-iQ/n, 1-(i+1)Q/n without rounding.
static Z reciprocal(Z y,Z a,Z b,int n) {
    assert(a>=b && b>0 && y>=0);
    return ceil_div((Wide)y*n*U*(a+b),(Wide)2*a*b);
}

static Z panels,nodes,leaves,deepest,volume;
static int exclude(Domain box,int depth) {
    const Range c=box.x[0], r=box.x[1], theta=box.x[2], mass=box.x[3];
    const Z q=mass.lo, w=U-c.lo, h=L-w, z=L-r.hi;
    const Z v=down(r.lo,theta.lo), V=up(r.hi,theta.hi);
    const Z A=L-up(r.hi,U-theta.lo), topA=L-down(r.lo,U-theta.hi);
    if(!r.hi || !theta.hi || h>=U) return 1;
    Z Q=min(mass.hi,quot(w,z));
    if(z>U) Q=min(Q,quot(U-h,z-h));
    if(Q<q || !Q) return 1;
    const Z price=up(U+topA,c.hi);
    const Z G=integral(L+v,price,U-Q);
    const Z J=integral(A,up(U+A,c.hi),U-Q);
    const Z base=h+G*U/Q, N=base+v;
    if(base>=U || N>=U+V) return 1;
    if(2*theta.hi<U && (U-2*theta.hi)*(down(q,h+v)+G)>c.hi*(U-theta.hi)) return 1;

    // d,m strict lower bounds, D cap for surplus, W upper mean, B,b beta interval.
    Z d=base,D=U-integral(A,up(U+A,c.hi),U),m=N,W=2*U;
    Z b=0,B=w-down(q,z);
    const Z g=gain(L,V), length=min(A,L-V);
    const Z intercept=h-V-up(Q,up(r.hi,U-theta.lo));
    const Z direct=up(c.hi,U+up(L,theta.hi));
    for(int round=0; round<13; ++round) {
        if(d>=D || B<b || m>=D+V || m*g>=U*U) return 1;
        // Tighten beta from (C), the K budget and the second chord (F).
        const Z Kg=integral(d+A,price,U-Q);
        B=min(B,min(up(Q,D-h)-G,w-down(q,z)-Kg));
        if(g) B=min(B,ceil_div((Wide)c.hi*(L-v)*U,m*g)-intercept);
        if(B<b) return 1;
        // H rearranged. The upper deficit uses v_high/lambda directly.
        const Z a=min(r.lo,d+v), cash=U-c.hi, delta=U-m*(L-V)/L;
        if(delta<0) return 1;
        Z diff=a*cash-delta*(a+cash);
        if(diff>0) b=max(b,diff/(U-delta));
        if(B<b) return 1;

        // Ceiling for M from both (F) chords and capacity one.
        Z cap=D+V;
        if(g) {
            cap=min(cap,quot(U,g));
            if(length>w) cap=min(cap,ceil_div((Wide)c.hi*length*U,g*(length-w)));
            if(intercept+b>0) cap=min(cap,ceil_div((Wide)c.hi*(L-v)*U,g*(intercept+b)));
        }
        if(m>=cap) return 1;
        W=min(W,cap);
        // Shifted chord, multiplying through by the unrounded positive width.
        const Z pivot=pos(D-r.lo), width=L-pivot-V;
        if(width>0) {
            Z cost=min(up(Q,D-h)-b,up(Q,pos(W-h-v)));
            if(cost<0 || (Wide)m*gain(L-pivot,V)*((U-Q)*width-cost*U) >
                          (Wide)c.hi*width*U*U) return 1;
        }

        const Z slack=U-d-J, scale=min(A,L-D);
        if(slack<0) return 1;
        const Z max_angle=a? min(Q,quot(B,a)):Q;
        const int n=5+depth/4+(round*round)/3;
        Z sum=0, deficits=0, charges=0;
        for(int i=0;i<n;i++) {
            panels++;
            Z left=n*U-i*Q, right=left-Q, bound=cap;
            if(right>0) {
                Z x=U-right/n;
                Z e=min(max_angle,x);
                if(scale>r.hi) e=min(e,quot(slack,scale));
                else e=min(e,x-pos(scale*x-slack*U)/r.hi);
                assert(0<=e && e<=U);
                bound=min(bound,reciprocal(direct,left,right,n));
                Z refined=up(c.hi,up(L,theta.hi+e));
                bound=min(bound,c.hi+reciprocal(refined,left,right,n));
            }
            sum+=bound;
            deficits+=pos(d+v-bound);
            charges+=pos(A-bound);
            int remaining=n-i-1;
            if(sum+remaining*cap<=n*N) return 1;
            if(remaining) m=max(m,pos(n*N-sum)/remaining);
        }
        // No intermediate rounding of the sums until the mean or mass charge.
        W=min(W,ceil_div(sum,n));
        b=max(b,(Z)((Wide)q*deficits/(n*U)));
        d=max(d,max(m-V,base+deficits/n));
        D=min(D,U-J-(Z)((Wide)q*charges/(n*U)));
        if(q) {
            D=min(D,quot(B,q)-v+W);
            D=min(D,quot(w-Kg,q)-A+W);
        }
    }
    return 0;
}

// Recurse in descending order. The midpoint belongs to both sons.
// Each leaf at depth d has tree weight 2^-d even for unequal geometric widths.
static void visit(Domain box,int depth) {
    assert(depth<=58 && ++nodes<10000000);
    deepest=max(depth,deepest);
    if(exclude(box,depth)) {
        leaves++;
        volume+=1LL<<(58-depth);
        return;
    }
    int dim=-1;
    Z score=0;
    const Z weight[]={16,11,7,9};
    for(int j=3;j>=0;j--) {
        Range a=box.x[j];
        Z s=(a.hi-a.lo)*weight[j];
        if(s>score && a.hi>a.lo+1){dim=j; score=s;}
    }
    if(dim<0 || depth==58) {
        for(int j=0;j<4;j++) fprintf(stderr,"[%lld,%lld] ",box.x[j].lo,box.x[j].hi);
        fprintf(stderr,"unresolved\n");
        exit(1);
    }
    Domain upper=box;
    Range a=box.x[dim];
    Z cut=(a.lo+a.hi+1)/2;
    assert(a.lo<cut && cut<a.hi);
    upper.x[dim].lo=cut;
    box.x[dim].hi=cut;
    visit(upper,depth+1);
    visit(box,depth+1);
}

int main(void) {
    assert(L*3==4*U && gain(L,L/2)==U/2 && gain(L,L/4)==7*U/8);
    assert(gain(L,1)==U-1 && integral(U,0,U)==U);
    assert(integral(U,U,U)==0 && reciprocal(U,2*U,U,2)==3*U/2);
    visit((Domain){{{0,2*U-L},{0,U},{0,U},{0,U}}},0);
    assert(nodes==2*leaves-1 && volume==(1LL<<58));
    printf("PASS slope=%lld/%lld nodes=%lld leaves=%lld depth=%lld panels=%lld tree_weight=%lld/2^58\n",
           L,U,nodes,leaves,deepest,panels,volume);
}
