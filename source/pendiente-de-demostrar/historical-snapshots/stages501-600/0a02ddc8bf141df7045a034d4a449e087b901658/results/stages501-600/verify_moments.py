"""Independent exact shifted masks, pair intersections, and local Euler factors."""
from pathlib import Path
from hashlib import sha256
from math import isqrt, gcd, prod
from fractions import Fraction as F
from collections import Counter
import subprocess, tempfile, io
import numpy as np
ROOT=Path(__file__).parent
XMAX=800_000
Q=np.ones(XMAX+513,dtype=bool);Q[:2]=False
for d in range(2,isqrt(len(Q)-1)+1):
    if Q[d]:Q[d*d::d]=False
P=Q[:XMAX+1]
ps=np.flatnonzero(P);ps=ps[ps>2]
with tempfile.TemporaryDirectory() as td:
    exe=Path(td)/'ref'
    subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(ROOT/'moment_reference.cpp'),'-o',str(exe)],check=True)
    raw=subprocess.check_output([str(exe)],timeout=60)
rows=np.loadtxt(io.BytesIO(raw),delimiter=',',dtype=np.int64)
lookup=np.array([i.bit_count() for i in range(256)],dtype=np.uint8)
start=targets=residuals=checks=shift_checks=0
for x,y in ((20000,128),(220000,256),(400000,512)):
    n=np.arange(x+2,2*x+1,2);z=0
    while (z+1)**3<=x:z+=1
    H=(~P[n-1])&(~P[n//2]);pp=ps[ps<=y]
    masks=[P[n-int(p)] for p in pp]
    packed=[np.packbits(a) for a in masks]
    acc=np.zeros((2,len(n)),dtype=np.int64)
    for p,a in zip(pp,masks):
        acc[1]+=a
        if p<=z:acc[0]+=a
    expected=np.column_stack((n,H.astype(np.int64),acc.T))
    assert np.array_equal(rows[start:start+len(n)],expected)
    start+=len(n);targets+=len(n);residuals+=int(H.sum())
    for i,cut in enumerate((z,y)):
        m=int((pp<=cut).sum());v=acc[i];fac=int((v*(v-1)).sum());pair=0;diff=0;shift_mult=Counter();common={}
        for j in range(m):
            for k in range(j+1,m):
                h=int(pp[k]-pp[j]);shift_mult[h]+=1
                val=int(lookup[np.bitwise_and(packed[j],packed[k])].sum());pair+=val;checks+=1
                if h not in common:
                    # q odd in (x,2x]; q+h may exceed 2x, use only q where available.
                    # Extend the exact prime table for that endpoint below.
                    common[h]=int((Q[x+1:2*x+1:2]&Q[x+1+h:2*x+1+h:2]).sum())
                delta=val-common[h];assert abs(delta)<=2*int(pp[k]);diff+=delta
        base=sum(vv*common[h] for h,vv in shift_mult.items());shift_checks+=len(common)
        assert 2*pair==fac and pair==base+diff and sum(shift_mult.values())==m*(m-1)//2
        print('block',x,2*x,'cutoff',cut,'P',m,'H',int(H.sum()),'H_zeros',int((v[H]==0).sum()),'sum',int(v.sum()),'factorial2',fac,'common_pairs',base,'endpoint_delta',diff,'unique_shifts',len(common))
assert start==len(rows)
# Independent finite wheel convolution of reduced classes, exact rational moments.
classes=0
for ls in ((2,3),(2,3,5),(2,3,5,7),(2,3,5,7,11)):
    W=prod(ls);units=[a for a in range(W) if gcd(a,W)==1];cnt=Counter((a+b)%W for a in units for b in units)
    B=[F(W*cnt[a],len(units)**2) for a in range(0,W,2)]
    assert sum(B,F(0))/len(B)==2
    second=sum((v*v for v in B),F(0))/len(B)
    K=prod(1+F(1,(p-1)**3) for p in ls if p>2)
    assert second==4*K
    # Pair of independent unit classes: prime-shift Euler factors.
    C2=prod(1-F(1,(p-1)**2) for p in ls if p>2)
    meanF=sum((prod(F(p-1,p-2) for p in ls if p>2 and (a-b)%p==0) for a in units for b in units),F(0))/len(units)**2
    assert C2*meanF==K
    print('wheel',W,'classes',len(B),'mean',2,'second',second,'shift_factor',C2*meanF)
    classes+=len(B)
print('targets',targets,'H',residuals,'counts',2*targets,'pair_intersections',checks,'distinct_shift_checks',shift_checks,'wheel_classes',classes)
print('row_SHA256',sha256(raw).hexdigest())
print('PASS: independent exact counts, factorial moments, endpoint corrections, Euler products')
