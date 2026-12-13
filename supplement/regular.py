"""Signed exact-one triples to simple 2h-uniform hypergraphs on 2m explicit vertices."""
from collections import defaultdict, Counter
from itertools import product
def copies(F):
    # name zero is the shared reference. Other names are positive integer indices.
    labels=[]
    for triple in F:
        assert len(triple)==3 and all(triple)
        for a in (*triple,0):
            labels.extend([a]*4)
    return labels

def filler(rows,k):
    # Complete the specified regular incidence via disjoint perfect matchings.
    m=len(rows)
    free=[set(range(m))-set(t) for t in rows]
    out=[set() for _ in rows]
    for _ in range(k):
        match={}
        def visit(i,seen):
            for j in sorted(free[i]-seen):
                if j in seen:continue
                seen.add(j)
                if j not in match or visit(match[j],seen):
                    match[j]=i
                    return True
            return False
        for i in range(m):
            if not visit(i,set()):raise ValueError('no matching')
        for j,i in match.items():
            free[i].remove(j)
            out[i].add(j)
    return out

def windows(m,k):
    # Every block is a square nonsingular k-regular matrix.
    lengths=[m] if k%4!=2 else [m//2-1,m//2+1]
    start=0
    for n in lengths:
        assert n>k
        for i in range(n):
            yield [(i+j)%n+start for j in [*range(k-1),k]]
        start+=n

def whole(indices):
    return sum(3<<(2*i) for i in indices)

def check(m,h,B,kind):
    assert len(B)==len(set(B)) and all(0<b<1<<(2*m) and b.bit_count()==2*h for b in B)
    deg=[sum(b>>i&1 for b in B) for i in range(2*m)]
    if kind=='regular':assert set(deg)=={3*h} and len(B)==3*m
    if kind=='near':assert Counter(deg)==Counter({3*h:2*m-2*h,3*h+1:2*h})
    if kind=='graph':assert max(deg)-min(deg)==1 and min(deg)>0 and max(deg)<len(B) and len(B)<=3*m
    return min(deg),max(deg)

def interior(F,h,pin=False):
    a=copies(F)
    m=len(a);k=min(h,m-h)
    assert 2<=k<=m//2
    B=[whole(row) for row in windows(m,k)]
    names=defaultdict(list)
    for i,v in enumerate(a):names[abs(v)].append(i)
    links=[(i,j) for loc in names.values() for i,j in zip(loc,loc[1:]+loc[:1])]
    for (i,j),pad in zip(links,filler(links,k-1)):
        B.append((1<<(2*i)) | (2<<(2*j)) | whole(pad))
    # Each layer shifts just the first port in its clause block.
    rows=[(b+(t+s)%4,b+4+t,b+8+t,b+12+t) for b in range(0,m,16) for s in range(4) for t in range(4)]
    for r,(inds,pad) in enumerate(zip(rows,filler(rows,k-2))):
        flip=(r//4)%4>=2
        B.append(whole(pad) | sum(1<<(2*i+((a[i]<=0)^flip)) for i in inds))
    if h!=k:B=[((1<<(2*m))-1)^b for b in B]
    if pin:
        i,j=names[0][:2]
        B.append((1<<(2*i)) | (1<<(2*j)) | whole([t for t in range(m) if t not in (i,j)][:h-1]))
    check(m,h,B,'near' if pin else 'regular')
    return m,B

def graph(F,h):
    # Four copies per literal occurrence, one 2,3 complete bipartite graph per triple.
    m=16*len(F); assert h in (1,m-1)
    labels=[v for clause in F for v in clause for _ in range(4)]
    byname=defaultdict(list)
    for i,v in enumerate(labels):byname[abs(v)].append(i)
    edges=[(2*i,2*i+1) for i in range(len(labels))]
    edges.extend((2*i,2*j+1) for loc in byname.values() for i,j in zip(loc,loc[1:]+loc[:1]))
    for t,clause in enumerate(F):
        b=2*len(labels)+8*t
        edges.extend((b+i,b+(i+1)%3) for i in range(3))
        edges.extend((b+3+i,b+5+j) for i in range(2) for j in range(3))
        lit=lambda i,s: 24*t+8*i+2*s+int(clause[i]<0)
        for i in range(3):
            edges.append((b+i,lit(i,0)^1))
            edges.append((lit(i,1),lit((i+1)%3,2)))
    B=[(1<<u)|(1<<v) for u,v in edges]
    if h==m-1:B=[((1<<(2*m))-1)^b for b in B]
    check(m,h,B,'graph')
    return m,B

def solutions(F):
    keys=sorted({abs(i) for c in F for i in c})
    for bits in product([0,1],repeat=len(keys)):
        x=dict(zip(keys,bits))
        if all(sum(x[abs(i)]^(i<0) for i in c)==1 for c in F):yield x

def encode(F,x,h,pin):
    m=16*len(F)
    if h in (1,m-1):
        y=[x[abs(i)] for c in F for i in c for _ in range(4)]
        mask=sum(1<<(2*i+1-v) for i,v in enumerate(y))
        for t,c in enumerate(F):
            b=2*len(y)+8*t
            j,=[i for i,v in enumerate(c) if x[abs(v)]^(v<0)]
            mask|=(1<<(b+j))|(7<<(b+5))
        yield mask if h==1 else ((1<<(2*m))-1)^mask
    else:
        mask=sum(1<<(2*i+1-x.get(abs(v),0)) for i,v in enumerate(copies(F)))
        yield mask
        if not pin:yield ((1<<(2*m))-1)^mask
