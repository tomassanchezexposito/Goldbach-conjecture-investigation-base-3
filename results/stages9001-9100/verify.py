from fractions import Fraction as F
from math import prod
from itertools import product

checks=0
for p in [3,5,7,11,13,17,19,23,29,31]:
    f=F(p-1,p-2)
    for N in range(1,p):
        old=[f if t==0 else F(1) for t in range(p)]
        new=[f if t!=N else F(0) for t in range(p)]
        assert sum(old)==sum(new)==F(p-1)*f
        assert old[0]==new[0]==f
        pairs=sum((m*k-N)%p!=0 for m,k in product(range(p),repeat=2))
        assert pairs==p*p-p+1
        checks+=1
N=4**6
q=7
W=2*3*5
Q=q*W
assert N%q==1 and N%2==0 and (2**6-1)*(2**6+1)==N-1
pairs=0
for m,k in product(range(Q),repeat=2):
    if m%2==k%2==1 and m%q==k%q==1 and all((N-m*k)%p for p in (3,5)):
        assert (N-m*k)%q==0
        pairs+=1
assert pairs==prod(p*p-p+1 for p in (3,5))
print({'local_cases':checks,'crt_modulus':Q,'admissible_pairs':pairs,'expected':147})
