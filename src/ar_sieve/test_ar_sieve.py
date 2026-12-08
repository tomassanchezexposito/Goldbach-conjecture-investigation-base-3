"""Independent exact trial-division oracle; C++ and Python cross-check."""
import json,sys,subprocess,math,random,time,statistics
from pathlib import Path
from ar_sieve import pairs,prime,cube
exe=sys.argv[1];out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
def exact(n):
    if n<2:return False
    if n%2==0:return n==2
    return all(n%d for d in range(3,math.isqrt(n)+1,2))
def ref(n,first):
    v=[]
    for p in range(3,n//2+1,2):
        if 2*p<n and exact(p) and exact(n-p):
            v.append(p)
            if first:break
    return v
def run(mode,ns):
    r=subprocess.run([exe,mode],input="".join(f"{n}\n" for n in ns),text=True,capture_output=True,check=True,timeout=180)
    a=[list(map(int,l.split())) for l in r.stdout.splitlines()]
    assert len(a)==len(ns)
    if mode=="prime":return [x[0] for x in a]
    assert all(v[0]==n and v[2]==len(v)-3 for n,v in zip(ns,a))
    return [(v[1],v[3:]) for v in a]
ks=[k for k in range(46) if exact(457+2730*k)]
ns=[4*(457+2730*k)**2 for k in ks]
assert len(ks)==20 and sum(k<=36 for k in ks)==16
g=random.Random(6404)
small=list(range(4,2002,2))+[2*g.randrange(2,30000) for _ in range(80)]+[835396]
expected=[ref(n,False) for n in small]
native=run("all",small)
for n,v,(_,got) in zip(small,expected,native):
    assert got==v and [p for p,q in pairs(n,False)]==v
assert len(expected[-1])==3458
# Tiny windows exercise reflected boundaries and wheel exceptions.
for n in range(4,502,2):
    assert [p for p,q in pairs(n,False,1,7)]==ref(n,False)
witness=[ref(n,True) for n in ns]
assert witness[-1]==[5] and ns[-1]==60818464996
for n,v,(_,got) in zip(ns,witness,run("first",ns)):
    assert got==v and [p for p,q in pairs(n)]==v
primes=list(range(5000))+[341550071728321,3825123056546413051,2**64-1,18446744073709551557]
oracle=[int(exact(n)) for n in primes[:5000]]+[0,0,0,1]
assert run("prime",primes)==oracle and [int(prime(n)) for n in primes]==oracle
for x in [0,1,7,8,9,26,27,28,2**64-1]+[g.getrandbits(64) for _ in range(1000)]:
    z=cube(x);assert z**3<=x<(z+1)**3
rows=[]
for mode in ("first","direct"):
    for rep in range(5):
        for k,n,v,(ns_elapsed,got) in zip(ks,ns,witness,run(mode,ns)):
            assert got==v;rows.append(dict(mode=mode,repeat=rep,k=k,N=n,p=got[0],elapsed_ns=ns_elapsed))
result=dict(status="PASS",family=[dict(k=k,N=n,p=v[0],q=n-v[0]) for k,n,v in zip(ks,ns,witness)],all_pair_cases=len(small),base_pairs=len(expected[-1]),small_window_cases=249,prime_checks=len(primes),cube_checks=1009,benchmarks=rows)
(out/"results.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k!="benchmarks"}))
