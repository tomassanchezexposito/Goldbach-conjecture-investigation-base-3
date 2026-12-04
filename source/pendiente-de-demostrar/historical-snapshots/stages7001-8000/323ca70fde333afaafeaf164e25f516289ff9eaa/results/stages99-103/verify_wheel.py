"""Exact clean-semiprime enumeration with optional dynamic wheel. Finite audit only."""
from math import isqrt
from bisect import bisect_right
from collections import Counter
from hashlib import sha256
from statistics import median
from time import perf_counter
from functools import lru_cache
import json

def tables(X):
    p=bytearray(b'\1')*(X+1); p[:2]=b'\0\0'
    for r in range(2,isqrt(X)+1):
        if p[r]: p[r*r::r]=b'\0'*((X-r*r)//r+1)
    spf=list(range(X+1))
    for r in range(2,isqrt(X)+1):
        if spf[r]==r:
            for i in range(r*r,X+1,r):
                if spf[i]==i: spf[i]=r
    F=[(),()]
    for n in range(2,X+1): F.append((spf[n],)+F[n//spf[n]])
    assert all(bool(p[i])==(len(F[i])==1) for i in range(X+1))
    return p,F,[r for r in range(3,X+1,2) if p[r]]

def cutoff(N):
    z=1
    while (z+1)**3<=N-3:z+=1
    return z

def direct(N,z,F):
    out=set(); shared=set(); square=set()
    for x in range(3,N//2,2):
        y=N-x; f,g=F[x],F[y]
        if len(f)==len(g)==2 and min(f[0],g[0])>z:
            if set(f)&set(g):shared.add((x,y))
            if f[0]==f[1] or g[0]==g[1]:square.add((x,y))
            if len(set(f+g))==4:out.add((x,y))
    return out,shared,square

@lru_cache(maxsize=16384)
def inv(r,t):return pow(r,-1,t)

def exact_count(K,W,A):return sum(1+(K-1-a)//W for a in A if a<K)

def wheel(N,z,r,t,s0,u0,K,stats):
    W=1;A=[0]
    for l in (3,5,7):
        if l>z or W*l>105 or K<4*l:break
        a=(-s0*pow(2*t,-1,l))%l;b=(u0*pow(2*r,-1,l))%l
        assert (a==b)==(N%l==0)
        work=len(A)*l
        B=[x+j*W for x in A for j in range(l) if (x+j*W)%l not in (a,b)]
        stats['construction_tests']+=work
        assert len(B)==len(A)*(l-(1 if a==b else 2))
        if work+exact_count(K,W*l,B)>=exact_count(K,W,A):break
        W*=l;A=B;stats['wheel_accepts']+=1
    stats['modulus_'+str(W)]+=1
    return W,A

def enumerate_pairs(N,z,P,primes,mode,stats):
    out=set();prune=mode!='base'
    for r in primes:
        if r<=z:continue
        if 2*r*(r+2)>=N:break
        if prune and N%r==0:stats['outer_divisor_skips']+=1;continue
        for t in primes:
            if t<=z or t==r:continue
            if t*(t+2)+r*(r+2)>N:break
            if prune and N%t==0:stats['inner_divisor_skips']+=1;continue
            lo=r+2;hi=min((N-1)//(2*r),(N-t*(t+2))//r)
            if hi<lo:continue
            stats['blocks']+=1
            a=N*(inv(r,t) if prune else pow(r,-1,t))%t
            s0=lo+(a-lo)%t
            if s0%2==0:s0+=t
            K=max(0,(hi-s0)//(2*t)+1)
            if not K:continue
            u0=(N-r*s0)//t
            assert r*s0+t*u0==N
            stats['raw_terms']+=K
            W,A=wheel(N,z,r,t,s0,u0,K,stats) if mode=='wheel' else (1,[0])
            for a in A:
                for k in range(a,K,W):
                    stats['visited']+=1
                    s=s0+2*t*k;u=u0-2*r*k
                    assert s>r and u>t and r*s<t*u and r*s+t*u==N
                    if P[s] and P[u] and s!=t and u!=r and u!=s:
                        pair=(r*s,t*u);assert pair not in out;out.add(pair)
    return out

def check_shared(N,z,P,F,primes,shared,squares):
    large={r for r in F[N//2] if r>z and r%2};assert len(large)<=2
    triples={(r,s,N//r-s) for r in large for s in primes[:bisect_right(primes,N//(2*r))]
             if z<s<N//(2*r) and N//r-s>z and P[N//r-s]}
    images={(r*s,r*t) for r,s,t in triples}
    assert len(images)==len(triples)==len(shared) and images==shared
    assert len(shared)<=2*(N//(4*(z+1)))
    roots=primes[:bisect_right(primes,isqrt(N-3))]
    assert len(squares)<=len(roots)
    assert len(shared|squares)<=2*(N//(4*(z+1)))+len(roots)

def audit(targets,P,F,primes):
    stats={m:Counter() for m in ('base','prune','wheel')};d=sha256();count=H=cleanH=0
    for N in targets:
        z=cutoff(N);ref,shared,squares=direct(N,z,F)
        check_shared(N,z,P,F,primes,shared,squares)
        for m in stats:assert ref==enumerate_pairs(N,z,P,primes,m,stats[m]),(N,m)
        count+=len(ref)
        if not P[N-1] and not P[N//2]:H+=1;cleanH+=len(ref)
        d.update((str(N)+':'+str(sorted(ref))+'\n').encode())
    print('Exact pair sets and cardinal bounds PASS:',len(targets),'targets; H=',H,'clean=',count,'clean on H=',cleanH)
    print('Record SHA256:',d.hexdigest())
    for m in stats:print(m,json.dumps(dict(stats[m]),sort_keys=True))
    return d.hexdigest()

def benchmark(targets,P,primes,expected,reps):
    times={m:[] for m in ('base','prune','wheel')}
    for i in range(reps):
        order=list(times);order=order[i%3:]+order[:i%3]
        for m in order:
            inv.cache_clear();start=perf_counter();d=sha256();stats=Counter()
            for N in targets:
                ref=enumerate_pairs(N,cutoff(N),P,primes,m,stats)
                d.update((str(N)+':'+str(sorted(ref))+'\n').encode())
            times[m].append(perf_counter()-start);assert d.hexdigest()==expected
    for m,ts in times.items():print(m,'seconds',[round(t,6) for t in ts],'median',round(median(ts),6))
    print('Ratios base/prune and base/wheel:',round(median(times['base'])/median(times['prune']),3),round(median(times['base'])/median(times['wheel']),3))

if __name__=='__main__':
    X=10000;large=[100000,200000,500000,1000000];P,F,primes=tables(max(large))
    for targets,reps in [(list(range(8,X+1,2)),3),(large,3)]:
        print('Range:',targets[0],targets[-1],len(targets),'targets',flush=True)
        d=audit(targets,P,F,primes);benchmark(targets,P,primes,d,reps)
    print('Finite checks; times include equal output hashing and statistics; table setup excluded.')
