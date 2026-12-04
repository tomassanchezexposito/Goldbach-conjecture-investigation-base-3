"""Check the finite residue factors and geometric constant, not an asymptotic theorem."""
from fractions import Fraction
from math import gcd, prod
from itertools import product
for primes in [(3,), (3,5), (3,5,7), (3,5,7,11)]:
    m = prod(primes)
    units = [a for a in range(m) if gcd(a,m)==1]
    denom = len(units)**2
    a = sum(gcd(x+y-1,m)==1 for x,y in product(units,repeat=2))
    b = sum(gcd(x+y,m)==1 for x,y in product(units,repeat=2))
    fa = prod(1-Fraction(r-2,(r-1)**2) for r in primes)
    fb = prod(1-Fraction(1,r-1) for r in primes)
    assert Fraction(a,denom)==fa and Fraction(b,denom)==fb
    print(f'm={m}, unit pairs={denom}, exclusion A fraction={fa}, exclusion B fraction={fb}: PASS')
area = (Fraction(1,2)-Fraction(1,8))/2
assert area == Fraction(3,16)
print('Unordered dyadic triangle area:',area)
print('These are exact finite algebra checks only; no coverage scan or analytic proof verification.')
