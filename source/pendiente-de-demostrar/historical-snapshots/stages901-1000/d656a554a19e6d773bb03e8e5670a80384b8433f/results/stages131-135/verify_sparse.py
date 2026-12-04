"""Exact coefficient updates; independently factorised direct baseline."""
from collections import defaultdict
from math import isqrt
from bisect import bisect_right
from time import perf_counter
from hashlib import sha256
import numpy as np


def cutoff(n):
    z=0
    while (z+1)**3<=n-3: z+=1
    return z


def tables(X):
    P=np.ones(X+1,dtype=bool);P[:2]=False
    spf=np.arange(X+1,dtype=np.int64)
    for p in range(2,isqrt(X)+1):
        if P[p]:
            P[p*p::p]=False
            block=spf[p*p::p];idx=np.arange(p*p,X+1,p)
            block[block==idx]=p
    omega=np.zeros(X+1,dtype=np.uint8)
    for n in range(2,X+1):omega[n]=omega[n//spf[n]]+1
    assert np.array_equal(P,omega==1)
    return P,spf,omega


def pack(a,w):
    b=bytearray(w*len(a));b[::w]=a.tobytes();return int.from_bytes(b,'little')


def digit(raw,w,k):return int.from_bytes(raw[w*k:w*(k+1)],'little')


def direct(P,spf,omega,groups):
    out=[]
    for z,ns in groups.items():
        for n in ns:
            x=np.arange(3,n//2,2);y=n-x
            out.append((n,int(np.count_nonzero(P[x]&P[y])),int(np.count_nonzero((omega[x]==2)&(omega[y]==2)&(spf[x]>z)&(spf[y]>z)))))
    return out


def packed(X,P,groups,mode):
    L=(X-6)//2+1;w=max(1,(L.bit_length()+7)//8);assert 256**w>L
    a=P[3:X-2:2].astype(np.uint8);assert len(a)==L
    b=np.zeros(L,dtype=np.uint8);buckets=defaultdict(list)
    ps=[int(p) for p in np.flatnonzero(P) if p>2]
    for r in ps[bisect_right(ps,min(groups)):bisect_right(ps,isqrt(X-3))]:
        for s in ps[bisect_right(ps,r-1):bisect_right(ps,(X-3)//r)]:
            i=(r*s-3)//2;assert not b[i];b[i]=1;buckets[r].append(i)
    initial=b.copy();A=pack(b,w);C=A*A;size=w*(2*L-1)
    praw=(pack(a,w)**2).to_bytes(size,'little');base=C.to_bytes(size,'little');raw=base
    removed=[];prev=min(groups);out=[]
    for z,ns in groups.items():
        if z!=prev:
            ids=[i for r in range(prev+1,z+1) for i in buckets.get(r,())]
            assert all(b[i] for i in ids);b[ids]=0;removed.extend(ids)
            if mode=='full':raw=(pack(b,w)**2).to_bytes(size,'little')
            elif mode=='incremental':
                d=np.zeros(L,dtype=np.uint8);d[ids]=1;D=pack(d,w)
                C=C-2*A*D+D*D;A-=D;raw=C.to_bytes(size,'little')
        prev=z
        if mode=='sparse':rem=np.array(removed,dtype=np.int64)
        for n in ns:
            k=n//2-3;pd=int(k%2==0 and a[k//2]);sd=int(k%2==0 and b[k//2]);pc=digit(praw,w,k)-pd
            if mode=='sparse':
                # b = initial-d; b*b = initial*initial-d*initial-d*b.
                j=k-rem;v=j[(j>=0)&(j<L)]
                sc=digit(base,w,k)-int(initial[v].sum())-int(b[v].sum())-sd
            else:sc=digit(raw,w,k)-sd
            assert pc>=0 and sc>=0 and pc%2==sc%2==0
            out.append((n,pc//2,sc//2))
    return out


def run(X):
    st=perf_counter();P,spf,omega=tables(X);setup=perf_counter()-st
    groups=defaultdict(list)
    for n in range(X//2+2,X+1,2):groups[cutoff(n)].append(n)
    funcs={'direct':lambda:direct(P,spf,omega,groups),**{m:lambda m=m:packed(X,P,groups,m) for m in ['full','incremental','sparse']}}
    times={};expected=None
    for mode,fn in funcs.items():
        st=perf_counter();rows=fn();times[mode]=round(perf_counter()-st,6)
        if expected is None:expected=rows
        else:assert rows==expected,(X,mode)
        print('run',X,mode,times[mode],flush=True)
    h=[r for r in expected if not P[r[0]-1] and not P[r[0]//2]]
    print('X',X,'targets',len(expected),'H',len(h),'PP',sum(r[1] for r in h),'SS',sum(r[2] for r in h),'J',sum(r[1]<=r[2] for r in h),'zero_PP',sum(r[1]==0 for r in h),'min_Delta',min(r[1]-r[2] for r in h),'SHA256',sha256(repr(expected).encode()).hexdigest(),'setup',round(setup,6),'seconds',times,flush=True)

if __name__=='__main__':
    import sys
    for X in map(int,sys.argv[1:] or ['10000','200000']):run(X)
