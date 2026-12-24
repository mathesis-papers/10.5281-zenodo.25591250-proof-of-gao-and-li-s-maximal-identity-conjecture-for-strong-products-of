from math import gcd
from itertools import product

def check(i,j):
    cells=list(product(range(i),range(j)))
    n=len(cells)-1
    def adjacent(a,b,x,y):
        return max(abs(a-x),abs(b-y))==1
    L=[[-int(adjacent(a,b,x,y)) for x,y in cells] for a,b in cells]
    for k,row in enumerate(L):row[k]=-sum(row)
    m=[row[k]-1 for k,row in enumerate(L)]
    M=sum(m)
    assert M==7*i*j-6*i-6*j+4
    # Fraction-free Gauss-Jordan elimination with the last vertex grounded.
    A=[r[:n]+[int(k==s) for s in range(n)] for k,r in enumerate(L[:n])]
    d=1
    for k in range(n):
        p=A[k][k]
        for s in range(n):
            if s==k: continue
            z=A[s][k]
            new=[p*x-z*y for x,y in zip(A[s],A[k])]
            assert all(x%d==0 for x in new)
            A[s]=[x//d for x in new]
        d=p
    adj=[r[n:] for r in A]
    assert all(sum(a*b for a,b in zip(r,c))==d*(s==t)
        for s,r in enumerate(L[:n]) for t,c in enumerate(zip(*adj)))
    E=d//gcd(d,*(x for r in adj for x in r))
    v=[sum(a*b for a,b in zip(row,m)) for row in adj]
    ok=[all((x-M*(row[s] if s<n else 0))%d==0 for x,row in zip(v,adj)) for s in range(n+1)]
    if i==2:
        assert ok==[b in (0,j-1) or j%3==1 for a,b in cells]
    assert i==2 or E>M+1
    assert all(ok)==(i==2 and (j==2 or j%3==1))
    if i>=3:
        h,k=1,3
        for _ in range(i-2):h,k=k,5*k-h
        B=3*k-h
        assert d>=B**(j-1)
        assert d<=E**(i-1)*(6*i if i%3==2 else 1)**(j-1)
        if i==5:assert 8192*896**(j-2)<=d<=2*E**3*30**(j-1)
    return (i,j,M,E,sum(ok))
rows=[check(i,j) for j in range(2,9) for i in range(2,j+1)]
print(len(rows),sum(i*j for i,j,*_ in rows))
print("i, j, maximal total, exponent, number of identity sinks")
print(*(r for r in rows if r[0] <= 2 or r[0] in (3,5) and r[0]==r[1]),sep='\n')
print("All sinks have maximal identity", [r[:2] for r in rows if r[-1]==r[0]*r[1]])
