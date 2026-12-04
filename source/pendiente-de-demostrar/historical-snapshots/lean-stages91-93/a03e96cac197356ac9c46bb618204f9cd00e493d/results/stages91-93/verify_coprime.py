"""Exact audit of common-factor late survivors; no extension of the existing range."""
from math import gcd,isqrt
from collections import Counter
X=10000
# Independent trial factorization, multiplicities retained.
f=[[] for _ in range(X+1)]
for n in range(2,X+1):
    m=n
    for d in range(2,isqrt(n)+1):
        if d*d>m: break
        while m%d==0: f[n].append(d);m//=d
    if m>1: f[n].append(m)
P=lambda n:len(f[n])==1
stats=Counter(); examples={};z=1
for N in range(8,X+1,2):
    while (z+1)**3<=N-3:z+=1
    if P(N-1) or P(N//2):continue
    stats['H']+=1
    large={r for r in f[N] if r>z and r%2}
    assert len(large)<=2
    ss=shared=pp=0
    for p in range(3,N//2,2):
        q=N-p
        if not (P(p) or f[p][0]>z) or not (P(q) or f[q][0]>z):continue
        assert len(f[p])<=2 and len(f[q])<=2
        g=gcd(p,q); assert g==gcd(p,N)==gcd(q,N)
        if P(p) and P(q):pp+=1;assert g==1
        if g>1:
            assert P(g) and g in large
            assert P(q//g) and (p==g or P(p//g))
            if p==g:stats['shared_PS']+=1
            else:
                assert not P(p) and not P(q) and p//g>z and q//g>z
                shared+=1;examples.setdefault('shared_SS',(N,z,p,q,g))
        if not P(p) and not P(q):
            ss+=1
            if g==1:examples.setdefault('coprime_SS',(N,z,p,q,g))
    formula=sum(sum(1 for u in range(z+1,(N//r+1)//2) if P(u) and P(N//r-u)) for r in large)
    assert shared==formula
    assert shared<=sum((N//r-1)//2 for r in large)<=N//(z+1)
    assert pp-(ss-shared)==pp-ss+shared
    stats['PP']+=pp;stats['SS']+=ss;stats['shared_SS']+=shared
    stats['strict_improvement_targets']+=shared>0
print(dict(stats));print(examples)
