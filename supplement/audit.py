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

def mitm(core,pin,h):
    # Enumerate every vertex subset of both 16-vertex halves. Six bits per
    # coordinate prevent carries. Match the exact sum vector, including size.
    V=set(range(32))
    w=[sum(1<<(6*j) for j,e in enumerate([V]+core) if v in e) for v in range(32)]
    target=sum(w)//2
    def sums(weights):
        a=[0]
        for x in weights:
            a.extend([s+x for s in a])
        return a
    left=defaultdict(list)
    for i,s in enumerate(sums(w[:16])):
        left[s].append(i)
    sol={i+(j<<16) for j,s in enumerate(sums(w[16:])) for i in left.get(target-s,())}
    assert sol=={(1<<32)-1-x for x in sol}
    mask=sum(1<<i for i in pin)
    return len(sol),sum((x&mask).bit_count()<=h for x in sol)

def graph(F):
    groups=defaultdict(list)
    E=set()
    def add(u,v):
        assert u!=v and (v,u) not in E and (u,v) not in E
        E.add((u,v))
    for c,cl in enumerate(F):
        a=32*c
        for i,x in enumerate(cl):
            groups[abs(x)].extend(range(a+8*i,a+8*i+8,2))
            add(a+24+i,a+24+(i+1)%3)
            add(a+24+i,a+8*i+(x>0))
            add(a+8*i+2+(x<0),a+8*((i+1)%3)+4+(cl[(i+1)%3]<0))
        for x,y in product([27,28],[29,30,31]):
            add(a+x,a+y)
    for L in groups.values():
        L.sort()  # keep the four copies of each position consecutive
        for i,j in zip(L,L[1:]+L[:1]):
            add(i,i+1)
            add(i,j+1)
    n=32*len(F)
    assert len(E)==39*len(F)
    adj=[0]*n
    for x,y in E:
        adj[x]|=1<<y
        adj[y]|=1<<x
    assert set(v.bit_count() for v in adj)=={2,3}
    from functools import cache
    @cache
    def count(mask,t):
        if t==0:return 1
        if mask.bit_count()<t:return 0
        v=(mask&-mask).bit_length()-1
        rest=mask^(1<<v)
        return count(rest,t)+count(rest&~adj[v],t-1)
    return count((1<<n)-1,n//2)

G=[(8,9,4,7),(1,4,9,6),(9,3,5,6),(0,2,3,7),(8,4,5,6),(8,3,5,7)]
assert Counter(v for e in G for v in e)==Counter({i:1 if i<3 else 3 for i in range(10)})
S=[x for x in product([0,1],repeat=10) if all(sum(x[i] for i in e)==2 for e in G)]
assert len(S)==2 and {x[:3] for x in S}=={(0,0,0),(1,1,1)}
print('Cubic equality gadget, complete solution supports:',[[i for i,v in enumerate(x) if v] for x in S])
P=list(combinations(range(4),2))
assert sum(all(len({x[i] for i,e in enumerate(P) if v in e})==1 for v in range(4))
           for x in product(range(2),repeat=6))==2
print('K4 connector: 2 consistent patterns out of 64')
F1=[[(1,1,1)],[(1,-1,-1)],[(-1,2,-3)],[(1,1,-2)]]
for F in F1:
    for h in range(2,15):
        core,pin=interior(F,h)
        assert mitm(core,pin,h)==(2*sat(F),sat(F))
print('52 independently generated regular cores and 52 pinned systems matched')
F2=[[(1,1,-2),(2,-3,4)],[(1,2,3),(1,2,3)],[(1,2,3),(-1,-2,-3)]]
for F in F1+F2:
    assert graph(F)==sat(F)
print('7 graph instances matched direct include/exclude counts')

# Explicit bad order for (x, -x, y). Vertex indices use zero-based positions
# and one-based copies. Only the first two positions involve x.
cycle=[(0,2),(1,3),(0,1),(0,3),(0,4),(1,1),(1,2),(1,4)]
arcs={frozenset((('T',*i),('F',*j))) for i,j in zip(cycle,cycle[1:]+cycle[:1])}
assert frozenset((('T',0,2),('F',1,3))) in arcs
print('Arbitrary order can repeat the edge between positions 0 and 1')

# Split a full degree-six core and check the resulting incidence table.
core,pin=interior([(-1,2,-3)],2)
new=[]
occ=Counter()
for e in core:
    new.append({34*v+occ[v] for v in e})
    occ.update(e)
for v in range(32):
    for i in range(4):
        labels=[34*v+j for j,p in enumerate(P) if i in p]+list(range(34*v+6+7*i,34*v+13+7*i))
        new.extend({labels[j] for j in row} for row in G)
assert len(new)==len(set(map(frozenset,new)))==816 and all(len(e)==4 for e in new)
assert Counter(v for e in new for v in e)==Counter({v:3 for v in range(1088)})
assert {34*v for v in pin} not in new
print('Split example: 1088 vertices, 816 distinct rows, all degrees 3, pin distinct')
