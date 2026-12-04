"""Exact arithmetic audit: two independently generated factor tables.
No extrapolation to universal coverage. Python standard library only.
"""
from math import gcd, isqrt
from collections import Counter
from hashlib import sha256
X=10_000

def spf_table(X):
    spf=list(range(X+1))
    for r in range(2,isqrt(X)+1):
        if spf[r]==r:
            for k in range(r*r,X+1,r):
                if spf[k]==k: spf[k]=r
    out=[(),()]
    for n in range(2,X+1):
        out.append((spf[n],)+out[n//spf[n]])
    return out

def trial(n):
    fs=[]; d=2
    while d*d<=n:
        while n%d==0: fs.append(d); n//=d
        d+=1
    if n>1: fs.append(n)
    return tuple(fs)

def audit(F, method):
    totals=Counter(); first={}; digest=sha256(); z=1
    for N in range(8,X+1,2):
        while (z+1)**3<=N-3: z+=1
        H=len(F[N-1])!=1 and len(F[N//2])!=1
        P=[p for p in range(3,N,2) if len(F[p])==1] if method==2 else None
        large={r for r in F[N//2] if r>z and r%2}
        assert len(large)<=2
        pp=ss=shared=squares=both=clean=ps=sp=0
        for p in range(3,N//2,2):
            q=N-p; f,g=F[p],F[q]
            lp=len(f)==1 or (len(f)==2 and f[0]>z)
            lq=len(g)==1 or (len(g)==2 and g[0]>z)
            if not(lp and lq):continue
            if len(f)==len(g)==1:
                pp+=1; assert gcd(p,q)==1
            elif len(f)==1: ps+=1
            elif len(g)==1: sp+=1; assert gcd(p,q)==1
            else:
                ss+=1
                common=gcd(p,q)>1 if method==1 else bool(set(f)&set(g))
                sq=(isqrt(p)**2==p or isqrt(q)**2==q) if method==1 else (f[0]==f[1] or g[0]==g[1])
                if common:
                    r=gcd(p,q)
                    assert r in large and len(F[r])==1
                    assert N%r==0 and p//r<q//r and min(p//r,q//r)>z
                shared+=common; squares+=sq; both+=common and sq; clean+=not(common or sq)
                if H and not(common or sq): first.setdefault('clean_SS',(N,p,q,f,g))
                if H and common: first.setdefault('shared_SS',(N,p,q,f,g))
                if H and sq: first.setdefault('square_SS',(N,p,q,f,g))
                if H and sq and f[0]==f[1] and g[0]==g[1]:
                    assert N%8==2
                    first.setdefault('two_squares',(N,p,q,f,g))
        # Independent shared count: enumerate smaller prime factors of N/r.
        if method==2:
            direct=sum(1 for r in large for s in P if z<s<N//(2*r) and N//r-s>z and len(F[N//r-s])==1)
            # s<N/(2r) must be strict over integers; N/(2r) is integral.
            assert direct==shared,(N,direct,shared)
        D=shared+squares-both
        assert ss==D+clean and 2*(z+1)*shared<=N and squares<=isqrt(N-3)
        delta=pp-ss; reduced=delta+D
        assert reduced==pp-clean and pp==reduced+clean
        # All deleted endpoints exceed N/2, so no odd semiprime <= N-3 can use them.
        if H:
            totals.update(H=1,PP=pp,PS=ps,SP=sp,SS=ss,shared=shared,squares=squares,overlap=both,clean=clean,D=D,J=int(delta<=0),J_reduced=int(reduced<=0),improved=int(D>0))
            first.setdefault('min_delta',(delta,N))
            if (delta,N)<first['min_delta']:first['min_delta']=(delta,N)
            first.setdefault('min_reduced',(reduced,N))
            if (reduced,N)<first['min_reduced']:first['min_reduced']=(reduced,N)
        digest.update(f'{N},{int(H)},{pp},{ps},{sp},{ss},{shared},{squares},{both},{clean}\n'.encode())
    return dict(totals),first,digest.hexdigest()

if __name__=='__main__':
    A=spf_table(X); B=[trial(n) for n in range(X+1)]
    assert A==B
    a=audit(A,1); b=audit(B,2)
    assert a==b
    print('Exact SPF and independent trial factorization agree for 0..10000.')
    print('4997 even targets; all partition, divisor, size and signed balance checks PASS.')
    print('Residual totals:',a[0]); print('Witnesses:',a[1]); print('Record SHA256:',a[2])
    print('Scope: finite verification only; no universal existence assertion.')
