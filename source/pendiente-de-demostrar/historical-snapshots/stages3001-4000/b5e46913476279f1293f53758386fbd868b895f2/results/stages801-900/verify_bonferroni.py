"""Independent exact prime masks, binomial brackets and model Euler moments."""
from pathlib import Path
from hashlib import sha256
from math import comb, factorial, isqrt, prod
from fractions import Fraction as F
from collections import Counter
import subprocess, tempfile, io
import numpy as np
ROOT=Path(__file__).parent
P=np.ones(200001,dtype=bool);P[:2]=False
for d in range(2,isqrt(len(P)-1)+1):
    if P[d]:P[d*d::d]=False
ps=np.flatnonzero(P);ps=ps[ps>2]
with tempfile.TemporaryDirectory() as td:
    exe=Path(td)/'ref'
    subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(ROOT/'bonferroni_reference.cpp'),'-o',str(exe)],check=True)
    raw=subprocess.check_output([str(exe)],timeout=30)
rows=np.loadtxt(io.BytesIO(raw),delimiter=',',dtype=np.int64)
offset=nh=brackets=0
for x,y in ((10000,64),(100000,128)):
    n=np.arange(x+2,2*x+1,2);H=(~P[n-1])&(~P[n//2]);pp=ps[ps<=y]
    v=np.zeros(len(n),dtype=np.int64)
    for p in pp:v+=P[n-int(p)]
    assert np.array_equal(rows[offset:offset+len(n)],np.column_stack((n,H.astype(np.int64),v)))
    offset+=len(n);nh+=int(H.sum())
    for label,seq in (('even',v),('H',v[H])):
        hist=Counter(map(int,seq));z=hist[0];partial=0
        for m in range(len(pp)+1):
            b=sum(c*comb(r,m) for r,c in hist.items());partial+=(-1)**m*b
            # Independently evaluate the alternating binomial remainder by the closed form.
            closed=z+(-1)**m*sum(c*comb(r-1,m) for r,c in hist.items() if r>0)
            assert partial==closed and ((partial>=z) if m%2==0 else (partial<=z))
            if m:assert abs(partial-previous)==b
            previous=partial;brackets+=1
        assert partial==z
        print('block',x,2*x,'cutoff',y,'scope',label,'targets',len(seq),'zeros',z,'max_count',max(hist),'orders',len(pp)+1)
assert offset==len(rows)
# Exhaustive integer identity, direct alternating sum versus closed form.
fixtures=0
for n in range(129):
    partial=0
    for m in range(129):
        partial+=(-1)**m*comb(n,m)
        expected=1 if n==0 else (-1)**m*comb(n-1,m)
        assert partial==expected;fixtures+=1
# Two parity-binomial distributions: equal low moments, different zero probabilities.
for m in range(1,65):
    h=[comb(m,r) for r in range(m+1)];den=2**(m-1)
    assert sum(h[::2])==sum(h[1::2])==den
    for j in range(m):
        assert sum(h[r]*comb(r,j) for r in range(0,m+1,2))==sum(h[r]*comb(r,j) for r in range(1,m+1,2))
# Exact finite random-product moments: enumerate subsets vs multiply local moments.
ls=list(map(int,ps[ps<=29]));states=[(F(2),F(1))]
for p in ls:
    states=[(s*a,w*b) for s,w in states for a,b in ((F(p,p-1),F(1,p)),(F(p*(p-2),(p-1)**2),F(p-1,p)))]
assert sum(w for s,w in states)==1
for m in range(1,65):
    exact=sum(w*s**m for s,w in states)
    local=2**m*prod(F(1,p)*F(p,p-1)**m+F(p-1,p)*F(p*(p-2),(p-1)**2)**m for p in ls)
    assert exact==local
    # Small-prime maximum, large-prime Taylor upper bound (finite checks only).
    B=2*prod(F(p,p-1) for p in ls if p<=2*m)
    assert exact<=2*B**m
# Exact rational tail factor bounds for finite local products.
tailchecks=0
for m in (2,3,4,8,16,32,64):
    for p0 in ps[(ps>2*m)&(ps<=257)]:
        p=int(p0);v=F(1,p)*F(p,p-1)**m+F(p-1,p)*F(p*(p-2),(p-1)**2)**m
        assert 1<=v<=1+F(m*m,(p-1)**3);tailchecks+=1
print('targets',offset,'H',nh,'actual_brackets',brackets,'integer_fixtures',fixtures,'adversarial_distributions',64,'matching_moments',sum(range(1,65)))
print('states',len(states),'moment_checks',64,'local_tail_checks',tailchecks,'row_SHA256',sha256(raw).hexdigest())
print('PASS: independent exact counts and rational finite Bonferroni/moment checks')
