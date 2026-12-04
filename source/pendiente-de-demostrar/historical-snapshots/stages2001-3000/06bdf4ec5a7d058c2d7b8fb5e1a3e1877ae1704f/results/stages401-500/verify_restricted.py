"""Independent Eratosthenes and shifted-prime masks; exact finite evidence."""
from pathlib import Path
from math import isqrt, gcd, prod
from hashlib import sha256
from fractions import Fraction
import subprocess, tempfile, csv, io
import numpy as np
ROOT=Path(__file__).parent
X=2_000_000
P=np.ones(X+1,dtype=bool);P[:2]=False
for d in range(2,isqrt(X)+1):
    if P[d]:P[d*d::d]=False
ps=np.flatnonzero(P);cuts=(16,32,64,256)
with tempfile.TemporaryDirectory() as td:
    exe=Path(td)/'ref'
    subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(ROOT/'restricted_reference.cpp'),'-o',str(exe)],check=True)
    raw=subprocess.check_output([str(exe)],timeout=60)
rows=iter(csv.reader(io.StringIO(raw.decode())))
nt=nh=0
for lo in (10_000,100_000,1_000_000):
    ns=np.arange(lo+2,2*lo+1,2);H=(~P[ns-1])&(~P[ns//2]);nt+=len(ns);nh+=int(H.sum())
    # Shifted-prime accumulation, not per-target pair scan.
    acc=np.zeros((4,len(ns)),dtype=np.int32)
    for p in ps[ps<=cuts[-1]]:
        hit=P[ns-p]
        for k,y in enumerate(cuts):
            if p<=y:acc[k]+=hit
    for i,n in enumerate(ns):
        tag,*fields=next(rows);assert tag=='R'
        assert tuple(map(int,fields))==(int(n),int(H[i]),*map(int,acc[:,i]))
    print('interval',lo,2*lo,'targets',len(ns),'H',int(H.sum()))
    for y,a in zip(cuts,acc):
        v=a[H].astype(np.int64)
        print(' cutoff',y,'H_zeros',int((v==0).sum()),'H_sum',int(v.sum()),'H_square_sum',int((v*v).sum()))
    # Fixed wheel 210: enumerate eligible first-prime classes independently.
    w=210
    units=[a for a in range(w) if gcd(a,w)==1]
    for a in range(0,w,2):
        c=sum(gcd(a-b,w)==1 for b in units)
        want=prod((l-1 if a%l==0 else l-2) for l in (3,5,7))
        assert c==want
    cls=H&(ns%210==2)
    print('class_2_mod_210',int(cls.sum()),'H_zero_counts',[int((a[cls]==0).sum()) for a in acc])
ng=0;largest=(0,0,0,0)
for a,b in zip(ps[:-1],ps[1:]):
    a,b=int(a),int(b);n=4*((b-1)//4);y=n-a-1
    if y<3 or n<=8 or n-1<=a:continue
    tag,*fields=next(rows);assert tag=='G' and tuple(map(int,fields))==(a,b,n,y)
    assert n%4==0 and a<n-1<b and not P[n-1] and not P[n//2]
    assert not P[n-ps[ps<=y]].any()
    ng+=1
    if y>largest[3]:largest=(a,b,n,y)
assert next(rows,None) is None
# Independent exact CRT checks for all even residue classes, four fixed wheels.
crt=0
for primes in ((2,3),(2,3,5),(2,3,5,7),(2,3,5,7,11)):
    w=prod(primes);units=[b for b in range(w) if gcd(b,w)==1]
    for a in range(0,w,2):
        actual=sum(gcd(a-b,w)==1 for b in units)
        expected=prod(l-1 if a%l==0 else l-2 for l in primes)
        assert actual==expected
        ratio=Fraction(w*actual,len(units)**2)
        factor=2*prod(Fraction(l,l-1) if a%l==0 else Fraction(l*(l-2),(l-1)**2) for l in primes if l>2)
        assert ratio==factor;crt+=1
print('targets',nt,'H',nh,'gap_fixtures',ng,'largest_gap_cutoff',largest,'CRT_classes',crt)
print('row_SHA256',sha256(raw).hexdigest())
print('PASS: all per-target restricted counts, actual gap certificates and CRT factors agree')
