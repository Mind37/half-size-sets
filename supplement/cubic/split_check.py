"""Test the original K4 method on complete graphs of constraints."""
import z3 as z
from source_core import interior
from test_cubic import old,new,truth,combinations,Counter,linear
from random import Random
rng=Random(55)

def test(F,G):
    core,pin=interior(F,2)
    n=32*len(F)
    base=6+4*(max(map(max,G))-2)
    P=list(combinations(range(4),2))
    M={v:rng.sample(range(6),6) for v in range(n)}
    E=[[base*v+M[v].pop() for v in e] for e in core]
    for v in range(n):
        for i in range(4):
            labels=[base*v+j for j,p in enumerate(P) if i in p]
            rng.shuffle(labels)
            k=(base-6)//4
            start=base*v+6+i*k
            labels+=list(range(start,start+k))
            E.extend([[labels[j] for j in row] for row in G])
    assert len(set(map(frozenset,E)))==len(E)
    assert Counter(x for e in E for x in e)==Counter({i:3 for i in range(base*n)})
    X=[z.Bool('x%d'%i) for i in range(n*base)]
    s=z.Solver()
    s.set(timeout=30000)
    for e in E:
        for a,b,c in combinations(e,3):
            s.add(z.Or(X[a],X[b],X[c]),z.Or(~X[a],~X[b],~X[c]))
    sol=[]
    while True:
        check=s.check()
        if check==z.unsat:break
        if check!=z.sat:raise RuntimeError(s.reason_unknown())
        m=s.model()
        S={i for i,x in enumerate(X) if z.is_true(m[x])}
        assert len(S)==n*base//2
        assert all(len(S.intersection(range(v*base,v*base+6))) in (0,6) for v in range(n))
        sol.append(S)
        s.add(z.Or([~X[i] if i in S else X[i] for i in range(n*base)]))
    expected=len(list(truth(F)))
    assert len(sol)==2*expected
    for _ in range(20):
        p=[v*base+rng.randrange(6) for v in pin]
        assert frozenset(p) not in set(map(frozenset,E))
        assert sum(len(S.intersection(p))<=2 for S in sol)==expected
    print(F,base*n,'vertices',len(sol),'core',expected,'pinned')
for F in [[(1,1,1)],[(1,1,-1)],[(1,-2,3)],[(1,-2,3),(-1,2,4)]]:
    test(F,old)
