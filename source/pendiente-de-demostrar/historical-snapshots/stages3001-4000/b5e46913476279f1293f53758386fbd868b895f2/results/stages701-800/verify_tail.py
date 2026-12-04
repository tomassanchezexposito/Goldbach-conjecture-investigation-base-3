"""Independent exact sieve, finite Euler products, and floating asymptotic diagnostics."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt, prod
import subprocess, tempfile, io
import numpy as np
import mpmath as mp
root=Path(__file__).parent
M=100000
p=np.ones(2000001,dtype=bool);p[:2]=False
for d in range(2,isqrt(len(p)-1)+1):
    if p[d]:p[d*d::d]=False
ps=np.flatnonzero(p);odd=ps[ps>2]
a=np.ones(M+1,dtype=np.int64);b=a.copy()
for q in odd[odd<=M]:
    a[q::q]*=q-1;b[q::q]*=q-2
with tempfile.TemporaryDirectory() as td:
    exe=Path(td)/'ref'
    subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(root/'tail_reference.cpp'),'-o',str(exe)],check=True)
    raw=subprocess.check_output([str(exe)],timeout=30)
rows=np.loadtxt(io.BytesIO(raw),delimiter=',',dtype=np.int64)
assert np.array_equal(rows,np.column_stack((np.arange(1,M+1),a[1:],b[1:])))
ns=np.arange(50001,M+1);H=(~p[2*ns-1])&(~p[ns]);v=a[ns];w=b[ns]
for k in (4,8,16,32,64):
    hit=k*v<=(k+1)*w
    no=np.ones(len(ns),dtype=bool)
    for q in odd[odd<k+2]:no &= ns%q!=0
    assert not np.any(hit&~no)
    print('k',k,'tail',int(hit.sum()),'H_tail',int((hit&H).sum()),'necessary_rough',int(no.sum()))
print('targets',M,'dyadic_targets',len(ns),'H',int(H.sum()),'row_SHA256',sha256(raw).hexdigest())
# Full independent enumeration versus factorization of the finite log-Laplace transform.
ls=list(map(int,odd[odd<=29]));states=[(F(1),F(1))]
for q in ls:
    states=[(s*r,w*c) for s,w in states for r,c in ((F(1),F(q-1,q)),(F(q-1,q-2),F(1,q)))]
assert sum(w for s,w in states)==1
for t in (1,2,4,8,16,32):
    direct=sum(w/s**t for s,w in states)
    fact=prod(F(q-1,q)+F(1,q)*F(q-2,q-1)**t for q in ls)
    assert direct==fact
    print('integer_t',t,'finite_log_Laplace',f'{float(fact):.12f}')
for z in (3,5,7,11,13,17,19,23,29):
    tail=[q for q in ls if q>z]
    mean=prod(1+F(1,q*(q-2)) for q in tail)
    # Elementary product bound via expansion: product(1+x) <= 1/(1-sum x).
    total=sum((F(1,q*(q-2)) for q in tail),F(0))
    assert total<=F(1,z-1) and mean<=1/(1-total)
print('states',len(states),'transform_checks',6,'tail_mean_checks',9)
# Floating diagnostics only; finite truncation at 2e6, not an interval calculation.
mp.mp.dps=50
I=mp.quad(lambda u: mp.exp(-u)/u,[1,mp.inf])-mp.quad(lambda u: -mp.expm1(-u)/u,[0,1])
assert abs(I+mp.euler)<mp.mpf('1e-45')
print('kernel_integral',mp.nstr(I,20))
q=odd.astype(float);r=np.log1p(1/(q-2))
for t in (100,1000,10000):
    correction=np.log1p(np.exp(-t*r[q<=t])/(q[q<=t]-1)).sum() + np.log1p(np.expm1(-t*r[q>t])/q[q>t]).sum()
    print('t',t,'scaled_log_correction_truncated',f'{np.log(t)*correction:.10f}')
print('PASS: exact factor rows, necessary roughness, finite rational transforms; floating kernel diagnostic separate')
