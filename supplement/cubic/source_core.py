"""Independent checks of the December 12 draft. Python 3.10+, standard library."""
from itertools import product, combinations
from collections import defaultdict, Counter
from random import Random
rng=Random(1277)

def sat(F):
    return sum(all(sum(bits[abs(i)-1] == (i>0) for i in clause)==1 for clause in F)
               for bits in product([0,1], repeat=max(abs(i) for c in F for i in c)))

def interior(F,h):
    m=16*len(F)
    k=min(h,m-h)
    groups=defaultdict(list)
    X=[]
    for clause in F:
        for i in (*clause,0):
            for _ in range(4):
                groups[abs(i)].append(len(X))
                X.append(i)
    # Even vertex = true. Randomize agreement cycles and filler matchings.
    A=[]
    start=0
    for n in ([m//2-1,m//2+1] if k%4==2 else [m]):
        for i in range(n):
            A.append({2*(start+(i+j)%n)+b for j in [*range(k-1),k] for b in (0,1)})
        start+=n
    B=[]
    for group in groups.values():
        rng.shuffle(group)
        B.extend({2*i,2*j+1} for i,j in zip(group,group[1:]+group[:1]))
    C=[]
    for a in range(0,m,16):
        for s,t in product(range(4),repeat=2):
            C.append({2*i+((X[i]<=0)^(s>=2)) for i in
                      [a+(s+t)%4,a+4+t,a+8+t,a+12+t]})
    for rows in [B,C]:
        choices=[list(set(range(m))-{v//2 for v in e}) for e in rows]
        for _ in range(k-len(rows[0])//2):
            mate={}
            def path(i,seen):
                rng.shuffle(choices[i])
                for j in choices[i]:
                    if j not in seen:
                        seen.add(j)
                        if j not in mate or path(mate[j],seen):
                            mate[j]=i
                            return True
                return False
            for i in range(m):
                assert path(i,set())
            for j,i in mate.items():
                choices[i].remove(j)
                rows[i].update([2*j,2*j+1])
    V=set(range(2*m))
    core=[e if k==h else V-e for e in A+B+C]
    i,j=groups[0][:2]
    pin={2*i,2*j}|{2*p+b for p in sorted(set(range(m))-{i,j})[:h-1] for b in (0,1)}
    assert len(set(map(frozenset,core+[pin])))==3*m+1
    assert all(len(e)==2*h for e in core+[pin])
    assert Counter(v for e in core for v in e)==Counter({v:3*h for v in V})
    return core,pin

