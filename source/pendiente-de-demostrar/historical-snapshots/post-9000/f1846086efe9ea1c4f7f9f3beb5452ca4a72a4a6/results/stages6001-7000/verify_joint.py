"""Exact checks of local joint polynomial factors; finite evidence only."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod, isqrt
import hashlib
import sympy as sp


def trial_odd_factors(n, primes):
    while n % 2 == 0:
        n //= 2
    out = []
    for p in primes:
        if p*p > n:
            break
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
    if n > 1:
        out.append(n)
    return out


def wt(p, r):
    return F(p, p-1)**r - 1


def expansion(ps, r):
    terms = [(1, F(1))]
    for p in ps:
        terms += [(d*p, w*wt(p, r)) for d, w in terms]
    return terms


def main():
    x = sp.Symbol('x')
    ps = list(map(int, sp.primerange(3, 258)))
    roots = {}
    for p in ps:
        for c in (1, 3):
            v = sum((a**3+c) % p == 0 for a in range(1, p))
            # Independent finite-field polynomial gcd, rather than residue enumeration.
            g = sp.gcd(sp.Poly(x**3+c, x, modulus=p), sp.Poly(x**(p-1)-1, x, modulus=p))
            assert v == g.degree() and v <= 3
            roots[p,c] = v
        assert all(not ((a**3+1)%p == (a**3+3)%p == 0) for a in range(1,p))
    crt = 0
    for W in (1,3,15,105,1155):
        fac = list(map(int, sp.factorint(W)))
        units = [a for a in range(W) if gcd(a,W)==1]
        for r,s in product(range(4),repeat=2):
            direct = sum((prod(F(p,p-1)**r for p in fac if (a**3+1)%p==0)*
                          prod(F(p,p-1)**s for p in fac if (a**3+3)%p==0) for a in units), F(0))/len(units)
            model = prod(1+F(roots[p,1],p-1)*wt(p,r)+F(roots[p,3],p-1)*wt(p,s) for p in fac)
            assert direct == model
            crt += 1
    ratios = 0
    for p in ps:
        a = F(roots[p,1],p-1)*wt(p,1); b = F(roots[p,3],p-1)*wt(p,1)
        assert 1+a+b <= (1+a)*(1+b)
        if p==5:
            assert (1+a+b)/((1+a)*(1+b))==F(288,289)
        ratios += 1
    data = []
    trials = list(map(int,sp.primerange(3, isqrt(997**3+3)+1)))
    joint = tails = 0
    for k in map(int, sp.primerange(5,998)):
        P=[]
        for c in (1,3):
            n=k**3+c
            pp=trial_odd_factors(n,trials)
            assert pp==[int(p) for p in sorted(sp.factorint(n)) if p>2]
            P.append(pp)
        assert not set(P[0]) & set(P[1])
        f1,f3=(prod(F(p,p-1) for p in pp) for pp in P)
        data.append((k,f1,f3))
        for r,s in ((1,1),(2,1),(1,2),(2,2),(3,3)):
            terms=[(d*e,w*v) for d,w in expansion(P[0],r) for e,v in expansion(P[1],s)]
            assert len({m for m,w in terms})==len(terms)
            assert sum(w for m,w in terms)==f1**r*f3**s
            joint+=1
            for T in (10,30,100):
                lhs=sum(w for m,w in terms if m>T)
                rhs=sum((isqrt(m)+1)*w for m,w in terms)
                assert T*lhs*lhs<=rhs*rhs
                tails+=1
    N=len(data); mu=sum(a for _,a,b in data)/N; mv=sum(b for _,a,b in data)/N
    cross=sum(a*b for _,a,b in data)/N
    covariance=cross-mu*mv
    model1=prod(1+F(roots[p,1],p-1)*wt(p,1) for p in ps)
    model3=prod(1+F(roots[p,3],p-1)*wt(p,1) for p in ps)
    model13=prod(1+F(roots[p,1],p-1)*wt(p,1)+F(roots[p,3],p-1)*wt(p,1) for p in ps)
    assert model13/(model1*model3)<=F(288,289)
    raw=''.join(f'{k} {a} {b}\n' for k,a,b in data)
    print('local_root_checks',len(roots),'local_ratio_checks',ratios,'CRT_moment_checks',crt)
    print('actual_prime_roots',N,'max_root',data[-1][0],'factorizations',2*N,'joint_expansions',joint,'tail_checks',tails)
    print('sample_means',format(float(mu),'.12f'),format(float(mv),'.12f'),'covariance',format(float(covariance),'.12f'),'exact_sign',sp.sign(covariance))
    print('truncated_model_through_257',*[format(float(z),'.12f') for z in (model1,model3,model13,model13-model1*model3)])
    print('row_sha256',hashlib.sha256(raw.encode()).hexdigest())
    print('PASS: independent polynomial gcd, CRT, exact factorizations, mixed expansions and rational tail checks')

if __name__=='__main__':main()
