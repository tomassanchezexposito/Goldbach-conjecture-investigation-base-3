"""Exact finite checks of signed balances and sharp abstract marginal bounds.
No extrapolation to universal existence; original finite range unchanged.
"""
from math import isqrt

X = 10_000
spf = list(range(X + 1))
for p in range(2, isqrt(X) + 1):
    if spf[p] == p:
        for n in range(p*p, X+1, p):
            if spf[n] == n:
                spf[n] = p
omega = [0] * (X+1)
for n in range(2, X+1):
    omega[n] = 1 + omega[n // spf[n]]
H = bad = covered_bad = exceptions = 0
sums = [0]*4
z = 1
for n in range(8, X+1, 2):
    while (z+1)**3 <= n-3:
        z += 1
    pp=ps=sp=ss=score=l=r=v=actual=0
    for p in range(3, n//2, 2):
        q=n-p
        if omega[p] == omega[q] == 1:
            actual += 1
        if (omega[p]>1 and spf[p]<=z) or (omega[q]>1 and spf[q]<=z):
            continue
        assert 1 <= omega[p] <= 2 and 1 <= omega[q] <= 2
        a,b = omega[p]==1,omega[q]==1
        v+=1; l+=a; r+=b
        score -= (-1)**omega[p]+(-1)**omega[q]
        if a and b: pp+=1
        elif a: ps+=1
        elif b: sp+=1
        else: ss+=1
    d=pp-ss
    assert actual==pp and score==2*d and v==pp+ps+sp+ss and l+r-v==d
    assert max(0,l+r-v)<=pp<=min(l,r)
    assert (actual>0)==(d>-ss) and (actual==0)==(d==-ss)
    if omega[n-1]!=1 and omega[n//2]!=1:
        H+=1; bad+=d<=0; covered_bad+=(d<=0 and actual>0); exceptions+=actual==0
        for i,t in enumerate((pp,ps,sp,ss)):
            sums[i]+=t
assert bad==covered_bad+exceptions
print(f'Actual late pairs: 4997 targets through {X}; H={H}; PP,PS,SP,SS={sums}; bad={bad}; covered_bad={covered_bad}; exceptions={exceptions}')
c=0
for v in range(101):
    for l in range(v+1):
        for r in range(v+1):
            pp=max(0,l+r-v); ps=l-pp; sp=r-pp; ss=v-(l+r-pp)
            assert min(pp,ps,sp,ss)>=0 and pp+ps+sp+ss==v and pp+ps==l and pp+sp==r
            c+=1
print(f'Sharp abstract marginal bound: {c} triples (v,l,r), v<=100, PASS')
