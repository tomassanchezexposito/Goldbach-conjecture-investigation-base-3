"""Rotated repeated exact benchmark; imports the immutable Stage 134 implementation."""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
from statistics import median
from time import perf_counter
from fractions import Fraction as F
import importlib.util
import sys
import sympy as sp
source=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent.parent/'stages131-135'/'verify_sparse.py'
assert sha256(source.read_bytes()).hexdigest()=='f754fabf33cee9406278316fe789673f7010be4fec938b3294ada78de17f9ad4'
spec=importlib.util.spec_from_file_location('previous',source)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
e=sp.symbols('e',positive=True)
assert sp.expand(1-(F(1,9)-e/2)-(F(8,9)+e))==-e/2
for x in [F(1,1000),F(1,100),F(1,20),F(1,10)]:
    rho=F(1,9)-x/2
    assert 0<rho<F(1,9)
    assert max(F(3,4)+2*rho,F(5,6)+rho,F(1,2)+4*rho,F(2,3)+3*rho)<1
    assert 1-rho<F(8,9)+x
v,l=sp.symbols('v l',positive=True)
g=sp.log((v-l)/l)/v
assert sp.simplify(sp.diff(g,v)-(1/(v*(v-l))-sp.log((v-l)/l)/v**2))==0
print('Exact parameter fixtures and symbolic derivative: PASS',flush=True)
for X in [10000,100000]:
    st=perf_counter();P,spf,omega=m.tables(X);setup=perf_counter()-st
    groups=defaultdict(list)
    for N in range(X//2+2,X+1,2):groups[m.cutoff(N)].append(N)
    funcs={'direct':lambda:m.direct(P,spf,omega,groups),**{mode:lambda mode=mode:m.packed(X,P,groups,mode) for mode in ['full','incremental','sparse']}}
    times=defaultdict(list);expected=None;names=list(funcs)
    for i in range(4):
        for name in names[i:]+names[:i]:
            st=perf_counter();out=funcs[name]();times[name].append(perf_counter()-st)
            if expected is None:expected=out
            else:assert out==expected,(X,name)
    h=[v for v in expected if not P[v[0]-1] and not P[v[0]//2]]
    print('X',X,'targets',len(expected),'H',len(h),'PP',sum(v[1] for v in h),'SS',sum(v[2] for v in h),'J',sum(v[1]<=v[2] for v in h),'minDelta',min(v[1]-v[2] for v in h),'SHA256',sha256(repr(expected).encode()).hexdigest(),'setup',round(setup,6),flush=True)
    for name in names:print(name,'runs',list(map(lambda t:round(t,6),times[name])),'median',round(median(times[name]),6),flush=True)
    print('PASS: identical complete count rows across four methods and four rotations',flush=True)
