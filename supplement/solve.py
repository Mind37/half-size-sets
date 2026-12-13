from regular import *
import z3 as z
def solve(m,B,h):
    X=[z.Int('v%d'%j) for j in range(2*m)]
    solver=z.Tactic('smt').solver()
    solver.set(timeout=12000)
    solver.add(*[z.And(x>=0,x<=1) for x in X],z.Sum(X)==m)
    for b in B:solver.add(z.Sum([x for j,x in enumerate(X) if b>>j&1])<=h)
    found=set()
    while True:
        val=solver.check()
        if val==z.unsat:return found
        if val!=z.sat:raise RuntimeError((m,h,solver.reason_unknown()))
        assignment=solver.model()
        chosen=[j for j,x in enumerate(X) if assignment.eval(x).as_long()==1]
        found.add(sum(1<<j for j in chosen))
        solver.add(z.Or([X[j]==0 for j in chosen]))
def run(F,ranks):
    cases=0
    for h in ranks:
        m=16*len(F)
        for pin in ([True] if h in (1,m-1) else [False,True]):
            _,B=graph(F,h) if h in (1,m-1) else interior(F,h,pin)
            expected={s for x in solutions(F) for s in encode(F,x,h,pin)}
            assert solve(m,B,h)==expected,(F,h,pin)
            cases+=1
    print(F,cases,'instances matched',len(list(solutions(F))),'source solutions',flush=True)
if __name__=='__main__':
    print('Z3',z.get_version_string(),flush=True)
    for F in [[(1,2,3)],[(1,1,1)],[(1,-1,1)]]:run(F,range(1,16))
    for F in [[(1,-2,3),(-1,2,4)],[(1,2,3),(-1,-2,-3)]]:run(F,[1,2,3,6,15,16,17,26,30,31])
