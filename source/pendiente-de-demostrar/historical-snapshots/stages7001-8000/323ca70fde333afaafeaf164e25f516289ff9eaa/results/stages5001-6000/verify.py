"""Exact independent jump and rational Selberg certificates; no asymptotic test claim."""
from fractions import Fraction as F
from math import gcd,lcm,isqrt,prod
from pathlib import Path
import hashlib,subprocess,tempfile
import sympy as sp

def sieve(n):
    p=bytearray(b'\1')*(n+1);p[:2]=b'\0\0'
    for d in range(2,isqrt(n)+1):
        if p[d]:p[d*d::d]=b'\0'*((n-d*d)//d+1)
    return p

def certificate(k,c,D,z):
    n=k**3+c; P=[p for p in range(3,z+1,2) if sp.isprime(p)]
    rho={p:1 if n%p==0 else 2 for p in P}
    divs=[d for d in range(1,D+1) if prod(p for p in P if d%p==0)==d]
    h=lambda d:prod(F(rho[p],p) for p in P if d%p==0)
    g=lambda d:prod(F(rho[p],p-rho[p]) for p in P if d%p==0)
    mu=lambda d:(-1)**sum(d%p==0 for p in P)
    G=sum(g(d) for d in divs)
    lam={d:mu(d)*sum(g(e) for e in divs if e%d==0)/(h(d)*G) for d in divs}
    assert lam[1]==1 and all(abs(v)<=1 for v in lam.values())
    Q=sum(lam[d]*lam[e]*h(lcm(d,e)) for d in divs for e in divs)
    assert Q==1/G
    M=sp.Matrix([[sp.Rational(h(lcm(d,e))) for e in divs] for d in divs]); v=M.inv()[:,0];v=v/v[0]
    assert list(v)==[sp.Rational(lam[d]) for d in divs]
    # Direct actual sifted count and exact residue remainders on [1,k^2].
    X=k*k; count=sum(all(q*(n-k*q)%p for p in P) for q in range(1,X+1))
    mods={lcm(d,e) for d in divs for e in divs}; counts={}
    for m in mods:
        roots=[r for r in range(m) if all(r*(n-k*r)%p==0 for p in P if m%p==0)]
        assert len(roots)==m*h(m)
        counts[m]=sum((X-r)//m+(r>0) for r in roots)
        assert abs(counts[m]-X*h(m))<=len(roots)
    exact=sum(lam[d]*lam[e]*counts[lcm(d,e)] for d in divs for e in divs)
    assert count<=exact<=F(X,G)+D**4
    return len(divs),len(mods)

def main():
    with tempfile.TemporaryDirectory() as td:
        exe=Path(td)/'ref';subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(Path(__file__).with_name('reference.cpp')),'-o',str(exe)],check=True)
        out=subprocess.check_output([str(exe)],text=True)
    p=sieve(307**2); primes=[k for k in range(5,308) if p[k]]; rows=[]
    for k in primes:
        for c in (1,3):
            n=k**3+c; ok=p[:k*k].copy();ok[:k]=b'\0'*k
            for ell in range(3,k,2):
                if p[ell]:
                    a=n*pow(k,-1,ell)%ell
                    ok[a::ell]=b'\0'*((len(ok)-1-a)//ell+1)
            qs=[q for q in range(k,k*k) if ok[q]]
            assert all(n-k*q>k for q in qs)
            pp=sum(sp.isprime(n-k*q) for q in qs);rows.append((k,c,len(qs)+(c==3),pp,len(qs)-pp))
    assert rows==[tuple(map(int,l.split())) for l in out.splitlines()]
    # Exact divisor expansion and tail bound components, independent factorisation.
    expansions=0; roots=0; tails=0
    for k in primes:
        for c in (1,3):
            n=k**3+c; ps=[int(q) for q in sp.factorint(n) if q>2]
            ds=[1]
            for q in ps:ds += [d*q for d in ds]
            f=prod(F(q,q-1) for q in ps)
            assert f==sum(F(1,int(sp.totient(d))) for d in ds);expansions+=1
            for T in (10,30,100):
                # Square rational bound uses ceil(sqrt(d)); avoids numerical radicals.
                lhs=sum(F(1,int(sp.totient(d))) for d in ds if d>T)
                rhs=sum(F(isqrt(d)+1,int(sp.totient(d))) for d in ds)
                assert lhs*lhs*T<=rhs*rhs;tails+=1
    for ell in range(3,258,2):
        if p[ell]:
            for c in (1,3):
                r=[a for a in range(1,ell) if (a**3+c)%ell==0];assert len(r)<=3;roots+=1
    certs=terms=moduli=0
    for k in (11,13,17,29,53,101):
        for c in (1,3):
            for D,z in ((5,3),(10,5),(18,7),(24,7)):
                a,b=certificate(k,c,D,z);certs+=1;terms+=a;moduli+=b
    print('jump_rows',len(rows),'prime_roots',len(primes),'max_root',max(primes),'sum_c1',sum(r[2] for r in rows if r[1]==1),'sum_c3',sum(r[2] for r in rows if r[1]==3))
    print('selberg_certificates',certs,'weight_terms',terms,'residue_moduli_instances',moduli,'divisor_expansions',expansions,'tail_checks',tails,'root_checks',roots)
    print('row_sha256',hashlib.sha256(out.encode()).hexdigest())
    print('PASS: independent exact jump counts, rational matrix optima, residue remainders, divisor and tail identities')
if __name__=='__main__':main()
