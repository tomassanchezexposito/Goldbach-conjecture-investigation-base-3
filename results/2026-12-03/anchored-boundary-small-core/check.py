from math import isqrt, gcd
from collections import deque, Counter
LIMIT=20000
spf=list(range(LIMIT+1))
for p in range(2,isqrt(LIMIT)+1):
    if spf[p]==p:
        for n in range(p*p,LIMIT+1,p):
            if spf[n]==n: spf[n]=p

def prime(n): return n>=2 and spf[n]==n
def factors(n):
    a=[]
    while n>1:
        p=spf[n];a.append(p)
        while n%p==0:n//=p
    return a

def residual(N):return not prime(N-1) and not prime(N//2)
def children(N,a):
    q=N-a
    return [] if prime(q) else factors(q)

def full(N):
    todo=[1]; seen={1}; terminals=set()
    while todo:
        a=todo.pop()
        if a!=1 and prime(N-a):terminals.add(a);continue
        for r in children(N,a):
            if r not in seen:seen.add(r);todo.append(r)
    return seen,terminals

def core(N):
    B=isqrt(N-1); seen=set(); done={1};todo=deque([1]); terminals=set();cycles=set()
    while todo:
        start=todo.popleft(); a=start; orbit=[]; local=set()
        while a not in local:
            local.add(a);orbit.append(a);seen.add(a)
            if a!=1 and prime(N-a):terminals.add(a);break
            fs=children(N,a)
            small=[r for r in fs if r<=B]; large=[r for r in fs if r>B]
            assert len(large)<=1
            for r in small:
                if r not in done:done.add(r);todo.append(r)
            if not large: break
            a=large[0]
        else:
            cyc=orbit[orbit.index(a):]; assert len(cyc)>=3
            c=1
            for p,q in zip(cyc,cyc[1:]+cyc[:1]):
                assert (N-p)%q==0;c*=((N-p)//q)
            assert (c-(-1)**len(cyc))%N==0
            cycles.add(tuple(sorted(cyc)))
    return seen,terminals,cycles,len(done)

cnt=total=small=cyc_targets=0; lengths=Counter();first=None; max_full=max_core=0
for N in range(4,LIMIT+1,2):
    if not residual(N):continue
    cnt+=1; s,t=full(N); s2,t2,c,k=core(N)
    assert (s,t)==(s2,t2),(N,s^s2,t^t2)
    assert t
    total+=len(s);small+=k; max_full=max(max_full,len(s));max_core=max(max_core,k)
    if c:
        cyc_targets+=1
        if first is None:first=(N,sorted(c))
        lengths.update(map(len,c))
print('limit',LIMIT,'residuals',cnt,'full vertices total',total,'core anchors total',small,'max_full',max_full,'max_core',max_core,'cycle_targets',cyc_targets,'cycles by length',dict(lengths),'first',first)
# Anchored sieve: all residuals up to 1000, exact finite half-domain.
count_rows=count_div=count_pairs=0
for N in range(4,1001,2):
    if not residual(N):continue
    cand=list(range(3,N//2,2)); roots=[r for r in range(3,isqrt(N-3)+1,2) if prime(r)]
    D={p for p in cand if any(p%r==0 and p>=r*r for r in roots)}
    F={p for p in cand if any((N-p)%r==0 and N-p>=r*r for r in roots)}
    survivors=set(cand)-D-F
    assert survivors=={p for p in cand if prime(p) and prime(N-p)}
    assert all(gcd(p,N)==1 for p in survivors)
    count_rows+=len(cand); count_pairs+=len(survivors)
    for r in factors(N):
        if r==2:continue
        dr={p for p in cand if p%r==0 and p>=r*r};fr={p for p in cand if (N-p)%r==0 and N-p>=r*r}
        assert dr<=fr
        count_div+=1
print('anchored checks: candidates',count_rows,'odd prime divisor comparisons',count_div,'surviving pairs',count_pairs)
