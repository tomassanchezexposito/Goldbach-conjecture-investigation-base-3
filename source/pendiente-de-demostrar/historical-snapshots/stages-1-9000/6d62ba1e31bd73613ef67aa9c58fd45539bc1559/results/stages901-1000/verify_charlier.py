"""Exact Charlier certificate tests with independent monomial expectations."""
from fractions import Fraction as F
from math import comb, factorial, prod, isqrt

def add(a,b):
    c=[F(0)]*max(len(a),len(b))
    for i,v in enumerate(a):c[i]+=v
    for i,v in enumerate(b):c[i]+=v
    return c

def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):c[i+j]+=v*w
    return c

def scale(a,s):return [v*s for v in a]
def ev(a,n):return sum(v*n**i for i,v in enumerate(a))
def ff(j):return prodpoly([[-i,1] for i in range(j)])
def prodpoly(xs):
    z=[F(1)]
    for a in xs:z=mul(z,a)
    return z

def C(j,a):
    z=[F(0)]
    for i in range(j+1):z=add(z,scale(ff(i),comb(j,i)*(-a)**(j-i)))
    return z

def K(d,a):return sum((a**j/F(factorial(j)) for j in range(d+1)),F(0))
def expect(poly,b):
    row=[1];mom=[F(1)]
    for k in range(1,len(poly)):
        row=[0]+[(row[i] if i<len(row) else 0)*i+row[i-1] for i in range(1,k+1)]
        mom.append(sum((F(v)*b**i for i,v in enumerate(row)),F(0)))
    return sum((c*m for c,m in zip(poly,mom)),F(0))
fixtures=points=orth=recon=0
for a in map(F,(1,2,4,8,16)):
    for d in range(9):
        c=C(d,a);k=K(d,a);q=[F(0)]
        for j in range(d+1):q=add(q,scale(C(j,a),F((-1)**j,factorial(j))/k))
        U=mul(q,q);L=mul([1,-1],U);G=mul([0,1],U)
        assert ev(q,0)==1
        shifted=[sum(q[j]*comb(j,i) for j in range(i,len(q))) for i in range(len(q))]
        assert shifted==scale(c,F((-1)**d,factorial(d))/k)
        assert expect(U,a)==1/k
        for j in range(d+1):
            assert expect(mul(c,C(j,a)),a)==(factorial(d)*a**d if j==d else 0);orth+=1
        for b in (a,a+F(1,2),a+1):
            rhs=b*sum((F(comb(d,i)**2*factorial(i))*b**i*(b-a)**(2*(d-i)) for i in range(d+1)),F(0))/(factorial(d)**2*k*k)
            assert expect(G,b)==rhs;fixtures+=1
        for n in range(65):
            assert ev(L,n)<=int(n==0)<=ev(U,n);points+=1
        for poly in (U,L):
            coef=[sum((-1)**(j-i)*comb(j,i)*ev(poly,i) for i in range(j+1)) for j in range(len(poly))]
            rebuilt=[F(0)]
            for j,v in enumerate(coef):rebuilt=add(rebuilt,scale(ff(j),v/factorial(j)))
            assert rebuilt==poly;recon+=1
print('intensity_degree_fixtures',45,'shifted_poisson_fixtures',fixtures,'orthogonality_checks',orth,'integer_bracket_checks',points,'binomial_reconstructions',recon,flush=True)
# Independent trial division versus prime-multiple updates. Cancel common baseline.
for X in (100,1000,10000):
    p=[True]*(X+1);p[0]=p[1]=False
    for i in range(2,isqrt(X)+1):
        if p[i]:p[i*i::i]=[False]*((X-i*i)//i+1)
    primes=[i for i in range(3,X+1,2) if p[i]];s=[F(1) for _ in range(X//2)]
    for p0 in primes:
        for n in range((X//2//p0+1)*p0,X+1,p0):s[n-X//2-1]*=F(p0-1,p0-2)
    def trial(n):
        while n%2==0:n//=2
        v=F(1);d=3
        while d*d<=n:
            if n%d==0:
                v*=F(d-1,d-2)
                while n%d==0:n//=d
            d+=2
        return v*(F(n-1,n-2) if n>1 else 1)
    assert all(v==trial(n) for n,v in zip(range(X//2+1,X+1),s))
    for k in (1,2,3,4):
        actual=sum((v**k for v in s),F(0))/len(s)
        model=prod(1-F(1,p0)+F(1,p0)*F(p0-1,p0-2)**k for p0 in primes)
        assert actual<=2*model
    print('arithmetic_block',X,'targets',len(s),'moment_orders',4,flush=True)
print('PASS: exact polynomial expansion, Touchard expectation, and independent arithmetic factor checks')
