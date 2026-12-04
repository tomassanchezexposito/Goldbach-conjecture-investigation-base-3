"""Exact clean SS enumeration and fixed heuristic hybrid benchmark."""
from bisect import bisect_left, bisect_right
from collections import defaultdict, Counter
from hashlib import sha256
from math import isqrt, gcd
from statistics import median
from time import perf_counter


def tables(X):
    p=bytearray(b'\1')*(X+1); p[:2]=b'\0\0'
    spf=list(range(X+1))
    for r in range(2,isqrt(X)+1):
        if p[r]: p[r*r::r]=b'\0'*((X-r*r)//r+1)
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
    return {(x,N-x) for x in range(3,N//2,2)
            if len(F[x])==len(F[N-x])==2 and F[x][0]>z and F[N-x][0]>z
            and len(set(F[x]+F[N-x]))==4}


def modular(N,z,P,primes):
    out=set()
    for r in primes[bisect_right(primes,z):bisect_right(primes,isqrt(N//2))]:
        if 2*r*(r+2)>=N:break
        if N%r==0:continue
        for t in primes[bisect_right(primes,z):bisect_right(primes,isqrt(N-r*(r+2)))]:
            if t==r or N%t==0:continue
            lo=r+2;hi=min((N-1)//(2*r),(N-t*(t+2))//r)
            if lo>hi:continue
            s0=lo+(N*pow(r,-1,t)-lo)%t
            if s0%2==0:s0+=t
            for s in range(s0,hi+1,2*t):
                x=r*s;y=N-x;u=y//t
                assert y%t==0 and u>t and x<y
                if P[s] and P[u] and s!=t and u!=r and u!=s:
                    assert (x,y) not in out;out.add((x,y))
    return out


def reflection(N,z,F,eligible):
    out=set()
    for x in eligible[:bisect_left(eligible,N//2)]:
        y=N-x;f,g=F[x],F[y]
        if len(g)==2 and g[0]>z and g[0]!=g[1] and f[0]!=g[0] and f[0]!=g[1] and f[1]!=g[0] and f[1]!=g[1]:out.add((x,y))
    return out


def batch(targets,P,F,primes,mode):
    groups=defaultdict(list);out={};chosen=Counter()
    for N in targets:groups[cutoff(N)].append(N)
    for z,ns in groups.items():
        top=max(ns);which=mode
        if mode=='hybrid':
            # Uncalibrated deterministic cost proxy. Count odd endpoint setup
            # vs upper estimate of modular blocks. Favor reuse for >=4 targets.
            blocks=sum(max(0,bisect_right(primes,isqrt(N//2))-bisect_right(primes,z))*max(0,bisect_right(primes,isqrt(N))-bisect_right(primes,z)) for N in ns)
            which='reflection' if len(ns)>=4 or top//4<=8*blocks else 'modular'
        chosen[which]+=len(ns)
        if which=='reflection':
            eligible=[x for x in range(3,top//2,2) if len(F[x])==2 and F[x][0]>z and F[x][0]!=F[x][1]]
            for N in ns:out[N]=reflection(N,z,F,eligible)
        else:
            for N in ns:out[N]=modular(N,z,P,primes)
    d=sha256();cnt=0
    for N in targets:
        cnt+=len(out[N]);d.update((str(N)+':'+str(sorted(out[N]))+'\n').encode())
    return d.hexdigest(),cnt,dict(chosen)


def wheel_audit():
    tests=0
    for W in (3,15,105,1155):
        factors=[p for p in (3,5,7,11) if W%p==0]
        # Two affine forms s=s0+2tk, u=u0-2rk; slopes invertible.
        for r,t in ((13,17),(17,19)):
            assert gcd(2*r*t,W)==1
            for s0 in range(1,12,2):
                for u0 in range(1,12,2):
                    N=r*s0+t*u0;A=[0];m=1
                    for p in factors:
                        a=(-s0*pow(2*t,-1,p))%p;b=(u0*pow(2*r,-1,p))%p
                        assert (a==b)==(N%p==0)
                        B=[x+j*m for x in A for j in range(p) if (x+j*m)%p not in (a,b)]
                        assert len(B)==len(A)*(p-(1 if a==b else 2));A=B;m*=p
                    assert sorted(A)==[k for k in range(W) if gcd((s0+2*t*k)*(u0-2*r*k),W)==1]
                    for K in (0,1,W-1,W,W+1,3*W+2):
                        a=sorted(k for x in A for k in range(x,K,W))
                        b=[k for k in range(K) if gcd((s0+2*t*k)*(u0-2*r*k),W)==1]
                        assert a==b and len(a)==sum(1+(K-1-x)//W for x in A if x<K);tests+=1
    print('Exact CRT lifts and clipped wheel index comparisons:',tests,'PASS')


if __name__=='__main__':
    wheel_audit();P,F,primes=tables(1000000)
    for targets in (list(range(8,10001,2)),[100000,200000,500000,1000000]):
        d=sha256();cnt=0
        for N in targets:
            pairs=direct(N,cutoff(N),F);cnt+=len(pairs);d.update((str(N)+':'+str(sorted(pairs))+'\n').encode())
        expected=d.hexdigest();print('Targets:',len(targets),'pairs:',cnt,'SHA256:',expected,flush=True)
        times=defaultdict(list);choices={}
        modes=['modular','reflection','hybrid']
        for i in range(3):
            for m in modes[i:]+modes[:i]:
                st=perf_counter();h,c,choice=batch(targets,P,F,primes,m);times[m].append(perf_counter()-st)
                assert (h,c)==(expected,cnt);choices[m]=choice
        for m in modes:print(m,'choices',choices[m],'seconds', [round(t,6) for t in times[m]],'median',round(median(times[m]),6))
    print('PASS; table setup excluded equally, list setup and selection included. Finite tests, not coverage proof.')
