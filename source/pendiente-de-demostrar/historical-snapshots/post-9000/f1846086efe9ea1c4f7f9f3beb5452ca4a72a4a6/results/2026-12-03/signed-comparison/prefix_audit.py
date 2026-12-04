"""Independent exact sorted-prefix factor partition for fixed cutoffs.
Audits the integer support of the analytic major-arc density, not its asymptotic error."""
import numpy as np
from math import isqrt,gcd
import json,hashlib,time
X=8000000
prime=np.ones(X+1,dtype=bool);prime[:2]=False
for p in range(2,isqrt(X)+1):
 if prime[p]:prime[p*p::p]=False
ps=np.flatnonzero(prime)
# Independent Omega computation using additive valuations.
om=np.zeros(X+1,dtype=np.uint8)
for p in ps:
 v=int(p)
 while v<=X:om[v::v]+=1;v*=int(p)
assert np.array_equal(om==1,prime)
result={}
for z in [5,7]:
 expected=(om>=2);expected[:3]=False
 for p in ps[ps<=z]:expected[p::p]=False
 hits=np.zeros(X+1,dtype=np.uint8);types=np.zeros(X+1,dtype=np.uint8)
 first=int(np.searchsorted(ps,z,side='right'));count_prefix=0;counts=[0]*10
 # Each branch is the sorted list of all factors except its largest.
 def recurse(K,start,j):
  global count_prefix
  bound=isqrt(X//K);end=int(np.searchsorted(ps,bound,side='right'))
  for i in range(start,end):
   p=int(ps[i]);B=K*p
   R=ps[i:int(np.searchsorted(ps,X//B,side='right'))]
   vals=B*R
   assert vals.size and np.all(hits[vals]==0)
   hits[vals]=1;types[vals]=j+1;counts[j+1]+=len(vals);count_prefix+=1
   recurse(B,i,j+1)
 recurse(1,first,1)
 assert np.array_equal(hits!=0,expected)
 assert np.array_equal(types[expected],om[expected])
 # Exact sorted-prefix supports and factor classes agree, including possible j=8.
 assert counts==np.bincount(om[expected],minlength=10).tolist()
 result[str(z)]={'prefixes':count_prefix,'composites':int(expected.sum()),'factor_classes':counts,'support_sha256':hashlib.sha256(hits.tobytes()).hexdigest()}
print(json.dumps(result,indent=2))
# Finite checks of primorial divisor probability and absolute-tail lower bound.
# For a uniformly weighted divisor with weights 1/phi(d), the inclusion
# probabilities are 1/p; numerator denominator is primorial.
from math import prod
from fractions import Fraction

def tail_rec(primes,J):
 n=len(primes);suffix=[1]*(n+1)
 for i in range(n-1,-1,-1):suffix[i]=suffix[i+1]*primes[i]
 def rec(i,d,w):
  if d>J:return w*suffix[i]
  if d*suffix[i]<=J or i==n:return 0
  p=primes[i]
  return rec(i+1,d,w*(p-1))+rec(i+1,d*p,w)
 return Fraction(rec(0,1,1),suffix[0])

def tail_direct(primes,J):
 # Independent exhaustive enumeration of divisor masses using phi factors.
 ds=[(1,1)]
 for p in primes:ds += [(d*p,phi*(p-1)) for d,phi in ds]
 return sum((Fraction(1,phi) for d,phi in ds if d>J),Fraction(0))/prod(Fraction(p,p-1) for p in primes)
fixtures=[]
for z in [13,19,29,43,61,79]:
 primes=[int(p) for p in ps[ps<=z]];P=prod(primes);q=int(ps[np.searchsorted(ps,z,side='right')]);k=pow(P,-1,q);N=P*k
 assert N%2==0 and N//2>3 and N%q==1 and N-1>q and N<2**(2*z)
 # N-1 composite, N/2 has a factor 3 and is larger than 3.
 for B in (1,2,4):
  J=(2*z)**B;v=tail_rec(primes,J)
  if z<=43:assert v==tail_direct(primes,J)
  fixtures.append({'z':z,'B':B,'N':str(N),'q':q,'J':J,'divisor_probability':str(v),'decimal_diagnostic':float(v),'direct_check':z<=43})
print(json.dumps({'tail_fixtures':fixtures,'independent_exact_checks':12},indent=2))
