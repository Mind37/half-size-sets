"""Recheck the degree-three claims from incidence lists. Python 3.10+."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random
from rows import A,B

old=[(4,7,8,9),(1,4,6,9),(3,5,6,9),(0,2,3,7),(4,5,6,8),(3,5,7,8)]
term=iter(range(3))
new=[(3+i,3+j,10+k if k else next(term),10+l) for (i,j),(k,l) in zip(A,B)]
def linear(E):
    return len({tuple(sorted(p)) for e in E for p in combinations(e,2)})==6*len(E)

def local(G):
    n=max(map(max,G))+1
    assert Counter(x for e in G for x in e)==Counter({i:1 if i<3 else 3 for i in range(n)})
    assert all(len(set(e))==4 for e in G)
    masks=[sum(1<<v for v in e) for e in G]
    valid=[s for s in range(1<<n) if all((s&m).bit_count()==2 for m in masks)]
    print(n,'vertices, exhaustive solutions:',[[i for i in range(n) if s>>i&1] for s in valid])
    assert len(valid)==2 and valid[0]^valid[1]==(1<<n)-1 and set(s&7 for s in valid)=={0,7}
    return valid
def check_parity():
    for L,target in [([1,3,5,6,7,8,9,12],12),([2,6,7,9,10,11,12],13)]:
        parity=set()
        for i in L:parity.symmetric_difference_update(new[i-1])
        assert parity-{0,1,2}=={target}
        print('Odd multiplicities in rows',L,sorted(parity))

def truth(F):
    keys=sorted({abs(i) for c in F for i in c})
    for y in product((0,1),repeat=len(keys)):
        x=dict(zip(keys,y))
        if all(sum(x[abs(i)]==(i>0) for i in c)==1 for c in F):yield x

def build(F,seed):
    rng=Random(seed)
    X=sorted({abs(i) for c in F for i in c})
    L=[(i,i,-i,-i) for i in X]+[tuple(-i for i in c)+(0,) for c in F]
    pos=defaultdict(list)
    E=[]
    for row in 6*L:
        e=[]
        for x in row:
            v=4*len(E)+len(e)
            pos[x].append(v)
            e.append(v)
        E.append(tuple(e))
    n=4*len(E)
    for loc in pos.values():
        rng.shuffle(loc)
        k=len(loc)//3
        assert k>=2
        # Occurrences are cycle edges, followed by diameters.
        for j in range(2*k):
            labels=[loc[j],loc[(j-1)%(2*k)],loc[2*k+j%k]]
            rng.shuffle(labels)
            labels+=list(range(n,n+15))
            n+=15
            E.extend(tuple(labels[v] for v in e) for e in new)
    pin=tuple(pos[0][:4])
    assert n==264*len(L) and len(E)==198*len(L)
    assert Counter(x for e in E for x in e)==Counter({i:3 for i in range(n)})
    assert linear(E+[pin]) and all(len(set(e))==4 for e in E+[pin])
    return E,pin,pos,n

def check():
    assert not linear(old) and linear(new)
    local(old);local(new);check_parity()
    for m in range(1,4):
        for bits in product((1,-1,2,-2),repeat=3*m):
            f=[bits[i:i+3] for i in range(0,len(bits),3)]
            want=list(truth(f))
            got=[]
            for r,x,y in product((0,1),repeat=3):
                val={1:x,-1:1-x,2:y,-2:1-y}
                if all(sum(val[-i] for i in c)+r==2 for c in f):
                    got.append((r,x,y))
            assert len(got)==2*len(want)*(2 if len(set(map(abs,bits)))==1 else 1)
        print(4**(3*m),'signed formulas of length',m,'checked at logical level')
    for seed in range(100):
        rng=Random(seed)
        F=[tuple(rng.choice([-3,-2,-1,1,2,3]) for _ in range(3)) for _ in range(seed%5+1)]
        build(F,seed)
    print('100 randomized incidence and pin checks passed')

if __name__=='__main__':check()
