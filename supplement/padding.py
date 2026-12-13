"""Exhaustively test the common-padding shortcut and regular endpoint characterization."""
from itertools import combinations
from math import comb
def choices(m,h,edges):
    return [set(c) for c in combinations(range(2*m),m) if all(len(set(c)&e)<=h for e in edges)]
for E in [[{0,1},{2,3}],list(map(set,combinations(range(4),2)))]:
    orig=choices(2,1,E)
    new=choices(3,2,[b|{4,5} for b in E])
    print('common padding',len(E),'edges:',len(orig),'original,',len(new),'padded,',sum(len(s&{4,5})==0 for s in new),'skip both new vertices')
count=0
for m in (1,2,3):
    V=set(range(2*m))
    pairs=list(combinations(V,2))
    for mask in range(1<<len(pairs)):
        E=[set(e) for i,e in enumerate(pairs) if mask>>i&1]
        if len({sum(v in e for e in E) for v in V})!=1:continue
        colors={}; bip=True; components=0
        for v in V:
            if v in colors:continue
            colors[v]=0;components+=1;todo=[v]
            while todo:
                u=todo.pop()
                for e in E:
                    if u not in e:continue
                    w,=e-{u}
                    if w not in colors:colors[w]=1-colors[u];todo.append(w)
                    elif colors[w]==colors[u]:bip=False
        expected=comb(2*m,m) if not E else 2**components if bip else 0
        assert len(choices(m,1,E))==expected
        if m>=2:assert len(choices(m,m-1,[V-e for e in E]))==expected
        count+=1
print('regular graphs verified',count)
