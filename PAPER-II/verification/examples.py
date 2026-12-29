"""Exhaustive fixtures, no random sampling or input files."""
from fractions import Fraction as F
from itertools import product, accumulate
from collections import defaultdict
from math import factorial
from bisect import bisect_right

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def conv(laws):
    a = {0:1}
    for edge in laws:
        out = defaultdict(int)
        for x,m in a.items():
            for y,k in edge.items():
                out[x+y] += m*k
        a = dict(out)
    return a

def cdf(d):
    support = sorted(d)
    vals = list(accumulate(d[x] for x in support))
    return lambda x: vals[j-1] if (j := bisect_right(support,x)) else 0

def layer(h,b):
    graph = defaultdict(list)
    weights = [(h*b+1)**i for i in reversed(range(h))] + [0]
    C = b*weights[0]+1
    D = h*C+1
    for i in range(h):
        for j in range(1,b+1):
            w = j*weights[i]
            graph[i].append(((i,j),{C-w:h-i, C+(D-1)*w:1}))
            graph[i,j].append((i+1,{0:1}))
    def visit(path, laws):
        v = path[-1]
        if v == h:
            assert len(set(path)) == 2*h+1
            yield tuple(k for i,k in path[1::2]), conv(laws)
        else:
            for u,d in graph[v]:
                yield from visit(path+[u],laws+[d])
    distributions = dict(visit([0],[]))
    n = b**h
    scale = factorial(h+1)
    unit = factorial(h)
    assert len(distributions) == n
    funcs = {s:cdf(d) for s,d in distributions.items()}
    smallest = scale
    eps = F(1,h+2)
    for s,a in distributions.items():
        assert sum(a.values()) == scale and len(a) == 2**h
        assert min(a)>0 and a[min(a)] == unit
        for t,g in funcs.items():
            if s == t: continue
            i = next(i for i in range(h) if s[i]!=t[i])
            x = min(a) if s[i]>t[i] else h*C+D*(s[i]*weights[i]+h*b*weights[i+1])
            assert funcs[s](x)-g(x) == unit
            gap = max(funcs[s](z)-g(z) for z in a)
            smallest = min(smallest,gap)
            assert gap > eps*scale
    menu = set()
    for j in range(1,h+3):
        _,s = min((x,s) for s,a in distributions.items() for x in a if funcs[s](x)>=j*eps*scale)
        menu.add(s)
    worst = max(max(f(x) for f in funcs.values())-max(funcs[s](x) for s in menu)
                for x in {x for a in distributions.values() for x in a})
    assert worst<=eps*scale
    print('h,b',h,b,'eps',eps,'paths',n,'ordered pairs',n*(n-1),
          'min worst deficit',F(smallest,scale),'envelope menu',len(menu),'loss',F(worst,scale))

def signed():
    q = 2**97
    laws = [{0:1,1:q-2,2**110:1}, {F(j,19):1 for j in range(19)}, {0:1}, {0:1,1:1,2:1}]
    off = [1,F(9,19),0,1]
    grid = sorted({-1,0,1,2**110,*[F(i,19) for i in (-8,-4,4,8)]})
    def ceilgrid(y): return next(g for g in grid if g>=y)
    pairs = defaultdict(int)
    for realization in product(*(d.items() for d in laws)):
        x = y = 0
        p = 1
        for (v,m),b in zip(realization,off):
            x+=v
            y+=ceilgrid(v-b)+b
            p*=m
        assert x<=y
        pairs[x,y]+=p
    exact = conv(laws)
    upper = defaultdict(int)
    for (x,y),m in pairs.items(): upper[y]+=m
    cuts = sorted(exact.keys() | upper.keys())
    a,b = cdf(exact),cdf(upper)
    costs = []
    for z in cuts:
        assert a(z)-b(z) == sum(p for (x,y),p in pairs.items() if x<=z<y)
        costs.append(a(z)-b(z))
        assert sum(p for (x,y),p in pairs.items() if x<z<=y) == sum(p for x,p in exact.items() if x<z)-sum(p for y,p in upper.items() if y<z)
    print('signed pairs',len(pairs),'cuts',len(cuts),'max upward loss',F(max(costs),sum(exact.values())))
    # Physical A used three times before B. Erase first two occurrences.
    A,B = {0:q-1,2**110:1}, {0:1, F(1,2**100):1}
    walk,route = conv([A,A,A,B]),conv([A,B])
    assert all(cdf(route)(z)*q*q>=cdf(walk)(z) for z in walk.keys() | route.keys())
    assert cdf(walk)(0)==(q-1)**3 != (q-1)*q**2
    print('walk vs erased at zero',F(cdf(walk)(0),2*q**3),F(cdf(route)(0),2*q))
    z=F(1,2**100)
    def disp(a): return sum(min(1,F(x-y,a)**2) if a else int(x!=y) for x,y in product([0,z],repeat=2))*F(1,4)
    assert disp(0)==disp(z)==F(1,2) and disp(1)==z*z/2
    print('dispersion at 0, gap, 1',disp(0),disp(z),disp(1))

for h,b in [(2,2),(2,5),(3,3),(4,3),(5,2),(6,2),(7,2)]: layer(h,b)
signed()
