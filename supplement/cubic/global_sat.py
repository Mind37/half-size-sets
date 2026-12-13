"""Global enumeration using only four-set rows, no gadget boundary assumptions."""
from test_cubic import build,truth,combinations
import z3 as z
print('Z3',z.get_version_string())
def solve(F,seed):
    E,pin,pos,n=build(F,seed)
    X=[z.Bool('v%d'%i) for i in range(n)]
    s=z.Solver()
    s.set(timeout=30000)
    clauses=[]
    for e in E:
        for a,b,c in combinations(e,3):
            clauses.extend([z.Or(X[a],X[b],X[c]),z.Or(~X[a],~X[b],~X[c])])
    s.add(*clauses)
    sets=set()
    while True:
        result=s.check()
        if result==z.unsat:break
        if result!=z.sat:raise RuntimeError(s.reason_unknown())
        model=s.model()
        S=frozenset(i for i,x in enumerate(X) if z.is_true(model[x]))
        assert len(S)==n//2 and all(len(S.intersection(e))==2 for e in E)
        sets.add(S)
        s.add(z.Or([~X[i] if i in S else X[i] for i in range(n)]))
    assert sets=={frozenset(range(n))-S for S in sets}
    pinned=[S for S in sets if len(S.intersection(pin))<=2]
    keys=sorted(i for i in pos if i>0)
    expected=sorted(tuple(x[i] for i in keys) for x in truth(F))
    observed=sorted(tuple(int(pos[i][0] in S) for i in keys) for S in pinned)
    assert observed==expected and len(sets)==2*len(expected)
    print(F,n,'vertices',len(sets),'core',len(pinned),'pinned',flush=True)
for i,F in enumerate([[(1,1,1)],[(1,-1,1)],[(1,1,-2)],[(-1,2,3)],[(1,2,3),(-1,-2,-3)],[(1,2,3),(1,2,3)],[(1,2,-3),(-2,3,4)]]):
    solve(F,i)
