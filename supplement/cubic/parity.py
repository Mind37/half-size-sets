from random import Random
from itertools import combinations
rng=Random(2026)
def cubic(n):
    while True:
        p=list(range(n))*3
        rng.shuffle(p)
        edges=[tuple(sorted(e)) for e in zip(p[::2],p[1::2])]
        if len(set(edges))==len(edges) and all(x!=y for x,y in edges):return edges
def sums(E):
    return {(s.bit_count(),sum((((s>>i)^(s>>j))&1)<<k for k,(i,j) in enumerate(E))) for s in range(1,(1<<n)-1)}
for n in [8]:
 for _ in range(100):
    A=cubic(n);B=cubic(n)
    def pair(P,U):
        if len(P)==len(A):return P
        a=A[len(P)]
        for b in U:
            if any(set(a)&set(c) and set(b)&set(d) for c,d in zip(A,P)):continue
            z=pair(P+[b],U-{b})
            if z:return z
    C=pair([],set(B))
    if C and sums(A).isdisjoint(sums(C)):
        print("A =",A);print("B =",C);quit()
