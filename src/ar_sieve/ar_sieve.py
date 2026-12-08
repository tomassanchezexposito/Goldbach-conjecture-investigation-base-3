"""Reconstructed AR-SIEVE v2, not recovered historical source.
Unsigned 64-bit even N; strictly distinct prime pairs; no RH assumption."""
import math
BASES=(2,325,9375,28178,450775,9780504,1795265022)
SMALL=(2,3,5,7,11,13)
def prime(n):
    if not 0<=n<2**64: raise ValueError("uint64 required")
    if n<2:return False
    for r in SMALL:
        if n%r==0:return n==r
    d=n-1;s=0
    while d%2==0:d//=2;s+=1
    for a in BASES:
        if a%n==0:continue
        x=pow(a,d,n)
        if x in (1,n-1):continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1:break
        else:return False
    return True
def cube(n):
    lo,hi=0,1<<22
    while hi-lo>1:
        m=(lo+hi)//2
        if m**3<=n:lo=m
        else:hi=m
    return lo
def base_primes(z):
    b=bytearray(b'\1')*(z+1);b[:2]=b'\0'*min(2,z+1)
    for r in range(2,math.isqrt(z)+1):
        if b[r]:b[r*r::r]=b'\0'*((z-r*r)//r+1)
    return [r for r in range(3,z+1,2) if b[r]]
def pairs(N,first=True,window=256,cap=16384):
    if not isinstance(N,int) or not 4<=N<2**64 or N%2:raise ValueError("even uint64 >=4")
    if not 1<=window<=cap<=2**20:raise ValueError("window bounds")
    z=cube(N-3);rs=base_primes(z)
    wr=[r for r in rs if r<=13];W=2*math.prod(wr);period=W//2
    mask=bytes(all((3+2*a)%r and (N-3-2*a)%r for r in wr) for a in range(period))
    s=N//2-3;lo=0;last=(s-1)//2
    while lo<=last:
        hi=min(last,lo+window-1);m=hi-lo+1
        alive=bytearray(mask[(lo+i)%period] for i in range(m))
        # Restore exceptions exactly; wheel divisibility alone would delete a small prime.
        for r in wr:
            a=(r-3)//2
            for i in (a,s-a):
                if lo<=i<=hi:
                    p=3+2*i;q=N-p
                    alive[i-lo]=all((p==t or p%t) and (q==t or q%t) for t in wr)
        for r in rs:
            if r<=13:continue
            u=(r*r-3)//2
            left=max(lo,u);start=left+(u-left)%r
            for a in range(start,hi+1,r):alive[a-lo]=0
            right=min(hi,s-u);start=lo+(s-u-lo)%r
            for a in range(start,right+1,r):alive[a-lo]=0
        for i,v in enumerate(alive):
            if v:
                p=3+2*(lo+i);q=N-p
                if prime(p) and prime(q):
                    yield p,q
                    if first:return
        lo=hi+1;window=min(cap,window*2)
