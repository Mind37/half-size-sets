"""Test inclusion-exclusion with up to two edges added to regular graphs."""
from itertools import combinations
from math import comb

def count(n, core, extra):
    adj = [set() for _ in range(n)]
    for u, v in core:
        adj[u].add(v)
        adj[v].add(u)
    color, component = {}, {}
    b = 0
    for root in range(n):
        if root in color:
            continue
        color[root] = 0
        component[root] = b
        b += 1
        stack = [root]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v in color:
                    if color[u] == color[v]:
                        return 0
                else:
                    color[v] = 1-color[u]
                    component[v] = component[u]
                    stack.append(v)
    result = 0
    for r in range(len(extra)+1):
        for bad in combinations(extra, r):
            forced = set().union(*bad)
            if not core:
                ways = comb(n-len(forced), n//2) if len(forced)<=n//2 else 0
            else:
                shores = {(component[u], color[u]) for u in forced}
                touched = {component[u] for u in forced}
                ways = 0 if len(shores)!=len(touched) else 2**(b-len(touched))
            result += (-1)**r * ways
    return result

if __name__ == '__main__':
    cases = 0
    for n in (4, 6):
        V = set(range(n))
        pairs = list(combinations(range(n), 2))
        halves = list(map(set, combinations(V, n//2)))
        for mask in range(1<<len(pairs)):
            core = [e for i,e in enumerate(pairs) if (mask>>i)&1]
            if len({sum(v in e for e in core) for v in V})!=1:
                continue
            for r in (0,1,2):
                for extra in combinations([e for e in pairs if e not in core], r):
                    got = count(n, core, extra)
                    edges = list(map(set,core+list(extra)))
                    for h, family in [(1,edges),(n//2-1,[V-e for e in edges])]:
                        assert got == sum(all(len(s&e)<=h for e in family) for s in halves)
                    cases += 1
    print('Regular cores with 0 to 2 added edges checked at both endpoints:',cases)
