from regular import *
from math import gcd

def mod_rank(A,p=1009):
    n=len(A)
    rows=[[int(i in S) for i in range(n)] for S in A]
    for j in range(n):
        i=next((i for i in range(j,n) if rows[i][j]),None)
        if i is None:return False
        rows[i],rows[j]=rows[j],rows[i]
        r=rows[j]
        inv=pow(r[j],-1,p)
        for i in range(j+1,n):
            f=rows[i][j]*inv%p
            if f:rows[i]=[(v-f*w)%p for v,w in zip(rows[i],r)]
    return True

def tests():
    count=0;checks=0
    for F in [[(1,2,3)],[(1,2,3),(-1,4,5)],[(1,-1,2),(1,-1,2),(-3,2,4)],[(1,-1,2),(1,-1,2),(-3,2,4),(5,-5,2)]]:
        m=16*len(F)
        X=list(solutions(F))
        assert X
        for k in range(2,m//2+1):
            W=list(windows(m,k))
            assert mod_rank(W) or mod_rank(W,1000000007)
            assert set(Counter(i for r in W for i in r).values())=={k}
            count+=1
        for h in range(1,m):
            for pin in ([True] if h in (1,m-1) else [False,True]):
                _,B=graph(F,h) if h in (1,m-1) else interior(F,h,pin)
                assert all(max((s&b).bit_count() for b in B)<=h for x in X for s in encode(F,x,h,pin))
                checks+=1
    print('Nonsingular modular incidence matrices',count,'structure and witness checks',checks)
    for x,y in product([0,1],repeat=2):
        vals=[(z,a,b,c) for z,a,b,c in product([0,1],repeat=4)
              if (1-x)+z+a==(1-y)+z+b==a+b+c==1]
        assert len(vals)==1 and vals[0][0]==x*y
    print('AND unique extensions verified')
if __name__=='__main__':tests()
