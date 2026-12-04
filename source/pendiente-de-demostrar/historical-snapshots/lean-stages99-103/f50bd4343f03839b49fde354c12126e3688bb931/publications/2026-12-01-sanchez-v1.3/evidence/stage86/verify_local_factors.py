from fractions import Fraction as Q
from math import gcd, prod, log
for W, ps in [(3,[3]),(15,[3,5]),(105,[3,5,7]),(1155,[3,5,7,11])]:
    units = [a for a in range(W) if gcd(a,W) == 1]
    weights = [prod(Q(p-2,p-1) for p in ps if n%p == 0) for n in range(W)]
    # Ensure exact rationals even in degenerate unit classes.
    v = sum((Q(weights[(a+b)%W]) for a in units for b in units), Q(0)) / len(units)**2
    c = prod(1-Q(1,(p-1)**2) for p in ps)
    assert v == c
    print(W,len(units)**2,v,'PASS')
print('weighted strip integral, unordered:',Q(1,2)*(1-Q(1,2)))
print('lower relative density:',1-log(2)**2)
