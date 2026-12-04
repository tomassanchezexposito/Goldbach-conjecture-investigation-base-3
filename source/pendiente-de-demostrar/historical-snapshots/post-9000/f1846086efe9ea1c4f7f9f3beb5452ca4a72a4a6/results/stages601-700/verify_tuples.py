"""Independent exact counts, tuple intersections, CRT and rational Laplace bounds."""
from pathlib import Path
from hashlib import sha256
from math import isqrt, gcd, prod, comb
from fractions import Fraction as F
from itertools import combinations, product
import subprocess, tempfile, io
import numpy as np
ROOT=Path(__file__).parent
P=np.ones(400001,dtype=bool);P[:2]=False
for d in range(2,isqrt(len(P)-1)+1):
    if P[d]:P[d*d::d]=False
ps=np.flatnonzero(P);ps=ps[ps>2]
with tempfile.TemporaryDirectory() as td:
    exe=Path(td)/'ref'
    subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(ROOT/'tuple_reference.cpp'),'-o',str(exe)],check=True)
    raw=subprocess.check_output([str(exe)],timeout=60)
rows=np.loadtxt(io.BytesIO(raw),delimiter=',',dtype=np.int64)
lookup=np.array([i.bit_count() for i in range(256)],dtype=np.uint8)
offset=nh=intersections=0
for x,y in ((10000,24),(50000,48),(200000,96)):
    n=np.arange(x+2,2*x+1,2);H=(~P[n-1])&(~P[n//2]);pp=ps[ps<=y]
    masks=[P[n-int(p)] for p in pp];v=np.sum(masks,axis=0,dtype=np.int64)
    assert np.array_equal(rows[offset:offset+len(n)],np.column_stack((n,H.astype(np.int64),v)))
    offset+=len(n);nh+=int(H.sum()); packed=[np.packbits(a) for a in masks]
    facts=[]
    for k in (1,2,3):
        fac=sum(comb(int(a),k) for a in v if a>=k);via=0
        for tup in combinations(packed,k):
            b=tup[0].copy()
            for m in tup[1:]:b &= m
            via+=int(lookup[b].sum());intersections+=1
        assert fac==via;facts.append(fac)
    print('block',x,2*x,'cutoff',y,'P',len(pp),'H',int(H.sum()),'H_zeros',int((v[H]==0).sum()),'binomial_moments',facts)
assert offset==len(rows)
# Actual distinct prime tuples: CRT factor product vs direct even-residue counts.
fixtures=tuples=0
for ls in ((2,3,5),(2,3,5,7),(2,3,5,7,11)):
    w=prod(ls)
    for y in (31,61,97):
        pp=list(map(int,ps[ps<=y]));counts=[sum(gcd(a-p,w)==1 for p in pp) for a in range(0,w,2)]
        for k in range(1,5):
            left=sum(prod(l-len({p%l for p in t}) for l in ls) for t in combinations(pp,k))
            right=sum(comb(c,k) for c in counts if c>=k)
            assert left==right;fixtures+=1;tuples+=comb(len(pp),k)
# Unit-residue tuples with replacement: local occupancy vs two-point moment.
local=0;unit_tuples=0
for l in (3,5,7,11,13):
    for k in range(1,6):
        total=sum(l-len(set(t)) for t in product(range(1,l),repeat=k))
        lhs=F(total,(l-1)**k*l)*F(l,l-1)**k
        rhs=F(1,l)*F(l,l-1)**k+F(l-1,l)*F(l*(l-2),(l-1)**2)**k
        assert lhs==rhs;local+=1;unit_tuples+=(l-1)**k
# Exact rational finite Euler product and Taylor brackets for the Laplace transform.
ls=list(map(int,ps[ps<=29]));states=[(F(2),F(1))]
for l in ls:
    states=[(s*a,w*b) for s,w in states for a,b in ((F(l,l-1),F(1,l)),(F(l*(l-2),(l-1)**2),F(l-1,l)))]
assert sum(w for s,w in states)==1 and sum(s*w for s,w in states)==2
assert sum(s*s*w for s,w in states)==4*prod(1+F(1,(l-1)**3) for l in ls)
for kap in (F(1,2),F(1),F(2)):
    lower=upper=F(0)
    for s,w in states:
        t=kap*s;term=poly=F(1)
        for j in range(1,81):
            term*= -t/j;poly+=term
            if j==79:lower+=w*poly
        upper+=w*poly
    assert 0<lower<=upper<1 and upper-lower<F(1,10**18)
    # Tail bound from the second moment and conditional Jensen/Taylor.
    # For w=29: 0 <= full - finite <= 4*kappa^2/(w-1)^2.
    tail=4*kap*kap/F(28**2);scale=10**8
    lo=(lower*scale).__floor__();hi=((upper+tail)*scale).__ceil__()
    print('kappa',str(kap),'finite_laplace',f'{float((lower+upper)/2):.10f}', 'rigorous_full_bracket',f'{lo/scale:.8f}',f'{hi/scale:.8f}')
print('targets',offset,'H',nh,'intersections',intersections,'CRT_fixtures',fixtures,'CRT_tuple_instances',tuples,'local_fixtures',local,'unit_tuple_instances',unit_tuples,'laplace_states',len(states))
print('row_SHA256',sha256(raw).hexdigest())
print('PASS: independent exact counts, tuple intersections, CRT, local moments and rational brackets')
