"""Finite checks of deadline routing and mark scans. Use python3 -ISB."""
from bisect import bisect_right
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Do not disable assertions")


def make_grid(k, vertices, edges):
    cells = list(product(range(1, k + 1), repeat=2))
    domains = {(i, j): [(v, v) for v in vertices] if i == j
               else [p for edge in edges for p in (edge, edge[::-1])] for i, j in cells}
    # (key, left, right, function to apply to a pair)
    links = []
    for i, j in cells:
        links.append((2*j, (i, j), (i, j), lambda pair: pair))
        if i < k:
            links.append((2*j, (i, j), (i+1, j), lambda pair: pair[1]))
        if j < k:
            links.append((2*j+1, (i, j), (i, j+1), lambda pair: pair[0]))
    groups = [(0, c) for c in reversed(cells)] + [(1, c) for c in cells]
    tags = {g: {p: [] for p in domains[g[1]]} for g in groups}
    total = 0
    for _, left, right, symbol in sorted(links, key=lambda link: link[0]):
        labels = sorted(set(map(symbol, domains[left]+domains[right])))
        for group in [(0, left), (1, right)]:
            for p in tags[group]:
                z = labels.index(symbol(p))
                tags[group][p].extend((total+z+1, total+2*len(labels)-z))
        total += 2*len(labels)
    D, A, R = 4*total, 400*total*(k+1), 4*len(links)
    for (side, (i, _)), local in tags.items():
        for p, block in local.items():
            local[p] = sorted((A + (-1)**side*(D*i+t) for t in block), reverse=True)
    return groups, tags, links, D, A, R


def check_grid(k, n, edges, exhaustive):
    groups, tags, links, D, A, R = make_grid(k, list(range(n)), edges)
    scale = 10*R
    assert 16*(R-1)**(R-2) > 2*R**(R-2)
    assert 216*(3*R-1)**(3*R-3) > 27*(3*R)**(3*R-3)
    if exhaustive:
        inputs = product(*(tags[g] for g in groups))
    else:
        # Valid diagonal labeling when edges form K_k. Change each local choice alone.
        reference = [(c[0]-1, c[1]-1) for _, c in groups]
        inputs = [reference] + [reference[:i]+[p]+reference[i+1:]
                  for i, g in enumerate(groups) for p in tags[g] if p != reference[i]]
    counters, agreements = set(), 0
    for trial, choices in enumerate(inputs, 1):
        label = dict(zip(groups, choices))
        failures = sum(sym(label[0, l]) != sym(label[1, r]) for _, l, r, sym in links)
        agreements += failures == 0
        jumps = [z for g in groups for z in tags[g][label[g]]]
        assert len(jumps) == R and all(a > b for a, b in zip(jumps, jumps[1:]))
        assert jumps[0] <= 2*A-D and sum(jumps[-3:]) > 2*A
        pairs = sum(a+b <= 2*A-d for a,b in combinations(jumps,2) for d in [D, 0])
        shifted = [scale*(10*A+v) for v in jumps] + [
            scale*(10*A+v)-i for i,v in enumerate([D]*R+[0]*R,1)]
        assert all(a > b for a,b in zip(shifted, shifted[1:]))
        limit = 32*A*scale
        assert sum(shifted[:2]) <= limit < sum(shifted[-4:])
        ordered = sorted(shifted)
        triples = sum(bisect_right(ordered,limit-ordered[i]-ordered[j],lo=j+1)-j-1
                      for i,j in combinations(range(3*R),2))
        assert triples == comb(2*R,3)+R*comb(2*R,2)+R*pairs
        counters.add(pairs+failures)
    assert len(counters) == 1
    if exhaustive:
        assert agreements == sum(all(i != j and tuple(sorted((i,j))) in edges
            for i,j in combinations(assignment,2))
            for assignment in product(range(n),repeat=k))
    else:
        assert agreements == 1
    print("Grid", k, "vertices", n, "routes", trial, "agree", agreements,
          "pair benchmark", counters.pop(), "exhaustive" if exhaustive else "one-group perturbations")


check_grid(2, 2, [(0,1)], True)
for size in [3, 4]:
    check_grid(size, size, list(combinations(range(size), 2)), False)


def check_exact_scan(seed):
    # A complete layered graph. Each edge has two parallel choices.
    # Ties in increments use decreasing arc IDs from earlier to later layers.
    rows = [[(i, v) for v in range(1 if i in (0,5) else 2)] for i in range(6)]
    arcs = []
    for i in range(5):
        for u,v,a in product(rows[i], rows[i+1], range(2)):
            arcs.append((14-i-a,-len(arcs),u,v,1+((seed >> (len(arcs)%8)) & 1)))
    source, sink = rows[0][0], rows[-1][0]
    routes = [()]
    for stage in range(5):
        routes = [p+(e,) for p in routes for e in arcs if e[2] == (p[-1][3] if p else source)]
    assert len(routes) == 512
    assert all(sorted(p,reverse=True) == list(p) for p in routes)
    def cost(path):
        return sum(e[4] for e in path)
    def value(path, cut):
        B = cost(path)
        return sum(B+e[0]+f[0] <= cut for e,f in combinations(path,2))

    # Every possible comparison pattern has a representative just at a sum,
    # or strictly below all sums. Enumerate residuals, not baselines.
    results = set()
    for y in {0} | {e[0]+f[0] for e,f in combinations(arcs,2)}:
        pool, stack = sorted(arcs), []
        while pool:
            compatible = pool[0][0]+pool[-1][0] <= y
            stack.append((pool.pop(0 if compatible else -1), compatible))
        states = {(None,None,0): ()}
        for e, good in reversed(stack):
            newer = dict(states)
            for (_,_,count), p in states.items():
                if not p or e[3] == p[0][2]:
                    path = (e,)+p
                elif p[-1][3] == e[2]:
                    path = p+(e,)
                else:
                    continue
                key = (path[0],path[-1],count+good*len(p))
                if key not in newer or cost(path)<cost(newer[key]):
                    newer[key]=path
            states=newer
        for (_,_,count), path in states.items():
            if path and path[0][2] == source and path[-1][3] == sink:
                assert path in routes and value(path,cost(path)+y) == count
                results.add(path)
    for cut in range(24,32):
        assert max(value(p,cut) for p in routes) == max(value(p,cut) for p in results)
    return len(routes), len(results)


cases = [check_exact_scan(seed) for seed in (0,1,7,21,51,73,128,164,182,255)]
print("Scan networks",len(cases),"paths each",cases[0][0],"integer cuts each",8,
      "retained witness counts",[m for _,m in cases])


def check_multimark():
    # Work in odds units, so each probability is scaled by the same Z.
    # Each option is the set of increments of one arc. Odds are nonuniform.
    samples = grouped = 0
    sizes = set()
    options = [(4,), (4,5,7), (5,6), (7,), (4,6,7)]
    for choices in product(options,repeat=3):
        marks = sorted((d,i) for i,values in enumerate(choices) for d in values)
        odds = {(d,i): (1+d+2*i) for d,i in marks}
        pairs = [(e,f) for e,f in combinations(marks,2) if e[1]!=f[1]]
        totals = {0}|{d for d,_ in marks}|{e[0]+f[0] for e,f in pairs}
        for h in range(8,12):
            stack, pool = [], marks.copy()
            while pool:
                good = pool[0][0]+pool[-1][0] <= h
                stack.append((pool.pop(0 if good else -1),good))
            for l in [-1,4,7,8,h-1,h]:
                J = {u for u in totals if l<u<=h}
                sizes.add(len(J))
                def key(u):
                    assert u <= l or u in J
                    return -1 if u<=l else u
                counts = dict.fromkeys(J|{-1},0)
                known, closed, top, rest = [], set(), {}, 0
                for e,good in reversed(stack):
                    d,i = e
                    if good:
                        for f in known:
                            if f[1] != i and f[1] not in closed:
                                counts[key(d+f[0])] += odds[e]*odds[f]
                        for v,mass in top.items():
                            counts[key(d+v)] += odds[e]*mass
                        if len(top) == len(J)+1:
                            assert min(top)+d <= l
                        if rest:
                            grouped += 1
                            counts[-1] += odds[e]*rest
                    known.append(e)
                    if all((u,i) in known for u in choices[i]):
                        closed.add(i)
                        for u in choices[i]:
                            top[u] = top.get(u,0)+odds[u,i]
                        while len(top)>len(J)+1:
                            rest += top.pop(min(top))
                    expected = dict.fromkeys(J|{-1},0)
                    for f,g in pairs:
                        if f in known and g in known and f[0]+g[0]<=h:
                            expected[key(f[0]+g[0])] += odds[f]*odds[g]
                    assert counts == expected
                    samples += 1
    print("Multi-mark scan prefixes",samples,"with grouped additions",grouped,"q",sorted(sizes))


check_multimark()
