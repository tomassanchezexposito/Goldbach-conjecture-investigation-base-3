"""Exact validation of a scoped affine-graph parity obstruction.
No claim about the distribution of genuine primes.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import hashlib
import subprocess
import tempfile
import sympy as sp


def propagate(n, edges, targets):
    adj=[[] for _ in range(n)]
    for (u,v),t in zip(edges,targets,strict=True):
        adj[u].append((v,t)); adj[v].append((u,t))
    signs=[0]*n; offsets=[0]*n; dim=0; fixed=[]
    for root in range(n):
        if signs[root]: continue
        signs[root]=1; stack=[root]; component=[root]; force=None
        while stack:
            u=stack.pop()
            for v,t in adj[u]:
                if not signs[v]:
                    signs[v]=-signs[u]; offsets[v]=t-offsets[u]
                    stack.append(v); component.append(v)
                else:
                    a=signs[u]+signs[v]; b=t-offsets[u]-offsets[v]
                    if not a:
                        if b: return None
                    else:
                        q=F(b,a)
                        if force is not None and force!=q: return None
                        force=q
        if force is None: dim+=1
        else: fixed.extend((v,signs[v]*force+offsets[v]) for v in component)
    return dim,tuple(sorted(fixed))


def matrix_reference(n,edges,targets):
    B=sp.zeros(len(edges),n)
    for i,(u,v) in enumerate(edges): B[i,u]=B[i,v]=1
    rhs=sp.Matrix(len(edges),1,targets)
    aug,pivots=B.row_join(rhs).rref()
    if n in pivots: return None
    free=set(range(n))-set(pivots)
    fixed=tuple((col,F(int(aug[i,n].p), int(aug[i,n].q))) for i,col in enumerate(pivots)
                if all(aug[i,j]==0 for j in free))
    return len(free),fixed


def graph_checks():
    graphs=fixtures=inconsistent=0
    rows=[]
    for n in range(1,6):
        possible=list(combinations(range(n),2))
        for mask in range(1<<len(possible)):
            edges=[e for i,e in enumerate(possible) if mask>>i&1]
            labels=[2*(u+v+3) for u,v in edges]
            variants=[labels]
            if labels: variants.append([labels[0]+2,*labels[1:]])
            for t in variants:
                x=propagate(n,edges,t); y=matrix_reference(n,edges,t)
                assert x==y,(n,edges,t,x,y)
                fixtures+=1; inconsistent+=x is None
                rows.append(f'{n} {mask} {t} {x}\n')
            graphs+=1
    return graphs,fixtures,inconsistent,hashlib.sha256(''.join(rows).encode()).hexdigest()


def signs_checks():
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'ref'
        subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(Path(__file__).with_name('sign_reference.cpp')),'-o',str(exe)],check=True)
        raw=subprocess.check_output([str(exe)],text=True)
    cases=moments=pair_checks=0
    for line in raw.splitlines():
        n,k,*tail=map(int,line.split())
        edges=[tuple(tail[2*j:2*j+2]) for j in range(k)]
        allowed=tail[2*k]; sums=tail[2*k+1:]
        assert allowed==1<<(n-k) and len(sums)==1<<n
        full=sum((1<<a)|(1<<b) for a,b in edges)
        for m,num in enumerate(sums):
            if m&~full or any(((m>>a)&1)!=((m>>b)&1) for a,b in edges):
                expected=0
            else: expected=allowed*(-1)**(m.bit_count()//2)
            assert num==expected
            moments+=1
        for a,b in combinations(range(n),2):
            # Negative-negative probability from exact first and second sign moments.
            prob=F(allowed-sums[1<<a]-sums[1<<b]+sums[(1<<a)|(1<<b)],4*allowed)
            assert prob==(0 if (a,b) in edges else F(1,4))
            pair_checks+=1
        cases+=1
    return cases,moments,pair_checks,hashlib.sha256(raw.encode()).hexdigest()


def main():
    g,t,b,h=graph_checks()
    print('graphs',g,'rational_systems',t,'inconsistent',b,'row_sha256',h)
    c,m,p,h=signs_checks()
    print('matching_families',c,'sign_moments',m,'pair_probabilities',p,'row_sha256',h)
    primes=(3,67,11,59,19,31,47)
    edges=[(i,(i+1)%7) for i in range(7)]
    labels=[primes[u]+primes[v] for u,v in edges]
    result=propagate(7,edges,labels)
    assert result==matrix_reference(7,edges,labels)==(0,tuple(enumerate(map(F,primes))))
    assert all(sp.isprime(p) for p in primes) and set(labels)=={50,70,78}
    for t in set(labels):
        assert not sp.isprime(t-1) and not sp.isprime(t//2)
    print('historical_seven_cycle',primes,'labels',labels,'dimension',result[0])
    print('PASS: exact propagation vs rational RREF; exhaustive sign vectors vs product-moment formula')

if __name__=='__main__': main()
