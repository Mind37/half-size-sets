"""Compare the intersection-count recurrence with literal order statistics."""
from collections import Counter
from itertools import combinations
from random import Random

def dynamic(A,m,h):
    q=len(A[0])
    total=0
    for i,test in enumerate(A):
        D=Counter({(0,(0,)*q):1})
        for j,row in enumerate(A):
            if i==j:
                continue
            v=tuple(int(x>=y) for x,y in zip(row,test))
            C=D.copy()
            for (s,w),mult in D.items():
                nextw=tuple(a+b for a,b in zip(w,v))
                if s<m and max(nextw)<=h:
                    C[s+1,nextw]+=mult
            D=C
        total+=sum(val for (s,w),val in D.items() if s==m)
    return total

def direct(A,m,h):
    return sum(all(sorted((A[j][r] for j in J),reverse=True)[h]<x
                   for r,x in enumerate(row))
               for i,row in enumerate(A)
               for J in combinations([j for j in range(len(A)) if j!=i],m))

rng=Random(91)
cases=0
for n in range(2,10):
    for q in range(1,5):
        for values in (1,2,5):
            A=[[rng.randrange(values) for _ in range(q)] for _ in range(n)]
            for m in range(1,n):
                for h in range(m):
                    assert dynamic(A,m,h)==direct(A,m,h)
                    cases+=1
print(cases,'screening counts matched direct order statistics')
