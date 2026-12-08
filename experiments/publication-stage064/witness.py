"""Independent exact witness check; not the historical AR-SIEVE algorithm."""
import json, math, sys
from pathlib import Path
N=60818464996
def first_divisor(x):
    for d in range(2,math.isqrt(x)+1):
        if x%d==0:return d
    return None
def sieve(n):
    a=bytearray(b"\1")*(n+1);a[:2]=b"\0\0"
    for p in range(2,math.isqrt(n)+1):
        if a[p]:a[p*p::p]=b"\0"*((n-p*p)//p+1)
    return [p for p,v in enumerate(a) if v]
limit=math.isqrt(N-5);divisors=sieve(limit)
assert first_divisor(2) is None and first_divisor(3) is None and first_divisor(5) is None
results=[]
for p in (2,3,5):
    q=N-p
    d=first_divisor(q)
    other=next((r for r in divisors if q%r==0),None)
    assert d==other
    results.append(dict(p=p,q=q,first_divisor=d))
assert [r["first_divisor"] for r in results]==[2,11,None]
record=dict(N=N,minimum_pair=[5,N-5],trial_limit=limit,prime_divisors_checked=len(divisors),rows=results,scope="exact finite witness; original historical AR-SIEVE time and RAM not reproduced")
Path(sys.argv[1]).write_text(json.dumps(record,indent=2)+"\n")
print(json.dumps(record))
