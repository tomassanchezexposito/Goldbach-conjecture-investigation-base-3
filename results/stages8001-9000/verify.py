"""Independent exact decomposition and rectangle inclusion checks."""
import hashlib
import subprocess
import tempfile
from math import isqrt
from pathlib import Path
import numpy as np


def main():
    L=48000
    prime=np.ones(L+1,dtype=bool);prime[:2]=False
    for p in range(2,isqrt(L)+1):
        if prime[p]: prime[p*p::p]=False
    ps=np.flatnonzero(prime)
    spf2=np.zeros(L+1,dtype=np.int64)
    for r in ps:
        if r*r>L: break
        qs=ps[(ps>=r)&(ps<=L//r)]
        spf2[r*qs]=r
    rows=[]
    for X in (1200,6000,24000):
        K=isqrt(isqrt(X)); sums=np.zeros(6,dtype=np.int64)
        for N in range(X+4,2*X+1,12):
            assert not prime[N-1] and not prime[N//2]
            p=ps[(ps>=3)&(ps<=N-3)]; b=N-p; r=spf2[b]
            pp=int(np.count_nonzero(prime[b])); rough=int(np.count_nonzero((r>0)&(r**3>N-3)))
            discard=int(np.count_nonzero((r>0)&(r**3<=N-3)))
            ep=int(prime[N-2] or spf2[N-2]>0)
            d=int(np.count_nonzero(prime[N-ps[ps<=N-2]] | (spf2[N-ps[ps<=N-2]]>0)))
            assert pp%2==0 and d==pp+rough+discard+ep
            rect=int(np.count_nonzero((p%12==5)&(b%12==11)&(2*p>X)&(4*p<=3*X)&(2*b>X)&(4*b<=3*X)&(r>=5)&(r<=K)))
            assert rect<=discard
            sums+=np.array([d,pp,rough,discard,ep,rect]);rows.append(f'{X} {N} {d} {pp} {rough} {discard} {ep} {rect}\n')
        # Factorized rectangle count, no target enumeration.
        pc=np.count_nonzero((ps%12==5)&(2*ps>X)&(4*ps<=3*X))
        rect_product=0
        for r in ps[(ps>=5)&(ps<=K)]:
            q=ps[(ps>r)&(2*r*ps>X)&(4*r*ps<=3*X)&((r*ps)%12==11)]
            rect_product+=int(pc)*len(q)
        assert sums[-1]==rect_product
        print('X',X,'targets',len(range(X+4,2*X+1,12)),'D PP_ordered rough discarded epsilon2 rectangle',*map(int,sums),'rectangle_product',rect_product)
    with tempfile.TemporaryDirectory() as td:
        exe=Path(td)/'ref'
        subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(Path(__file__).with_name('reference.cpp')),'-o',str(exe)],check=True)
        raw=subprocess.check_output([str(exe)],text=True)
    assert raw==''.join(rows)
    print('rows',len(rows),'fields',8*len(rows),'row_sha256',hashlib.sha256(raw.encode()).hexdigest())
    print('PASS: independent trial-division vs Eratosthenes/product classification, exact decomposition and rectangle product')

if __name__=='__main__':main()
