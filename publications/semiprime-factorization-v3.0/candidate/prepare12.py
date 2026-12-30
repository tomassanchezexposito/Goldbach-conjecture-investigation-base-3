"""Bounded, deterministic independent cohorts. No factors passed to solver."""
import argparse,csv,math,pathlib,random
from sympy import isprime
p=argparse.ArgumentParser();p.add_argument('--smoke',action='store_true');p.add_argument('--seed',type=int,default=2026123012);a=p.parse_args(); rng=random.Random(a.seed); D=pathlib.Path('results/fixtures');D.mkdir(parents=True,exist_ok=False)
N=16 if a.smoke else 512; MAX=2**64-1

def prime(x,upper=MAX):
    x=max(3,x|1)
    for _ in range(50000):
        if x>upper:break
        if isprime(x):return x
        x+=2
    raise RuntimeError('bounded prime scan exhausted')
def put(name,rows):
    with (D/(name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['M','status','p','q']);w.writerows(rows)
    print('fixtures',name,len(rows),flush=True)
for name in ['near','balanced','unequal','tiny','square','upper64','even','composite']:
    rows=[];seen=set()
    for _ in range(30*N):
        if len(rows)==N:break
        if name=='near':p=prime(rng.randrange(2**30,2**32-250000));q=prime(p+rng.randrange(2,200000),2**32-1)
        elif name=='balanced':p=prime(rng.randrange(2**30,2**32-100000));q=prime(rng.randrange(2**30,2**32-100000))
        elif name=='unequal':p=prime(rng.randrange(2**16,2**23));q=prime(rng.randrange(2**37,2**40))
        elif name=='tiny':p=prime(rng.randrange(3,2**14));q=prime(rng.randrange(2**40,2**48))
        elif name=='square':p=prime(rng.randrange(2**30,2**32-100000));q=p
        elif name=='upper64':p=prime(rng.randrange(2**32-2000000,2**32-50000),2**32-1);q=prime(rng.randrange(2**32-2000000,2**32-50000),2**32-1)
        elif name=='even':p=2;q=prime(rng.randrange(2**61,2**63-100000))
        else:p=prime(rng.randrange(2**12,2**20));q=prime(rng.randrange(2**12,2**20))
        p,q=sorted((p,q));m=p*q*(3 if name=='composite' else 1)
        if m>MAX or m in seen:continue
        seen.add(m);rows.append((m,3,0,0) if name=='composite' else (m,1,p,q))
    assert len(rows)==N,name;put(name,rows)
# Known factor classifications, independent exhaustive trial oracle for small n.
def small(n):
    if n<4:return (n,0,0,0)
    for p in range(2,math.isqrt(n)+1):
        if n%p==0:
            q=n//p;return (n,1,p,q) if isprime(p) and isprime(q) else (n,3,0,0)
    return (n,2,0,0)
put('small',[small(n) for n in range(2001 if a.smoke else 50001)])
primes={2**64-59, 4294967291, 2,3,5}
for _ in range(64 if a.smoke else 1024):primes.add(prime(rng.randrange(2**63,MAX-100000)))
assert all(isprime(x) for x in primes);put('prime',[(n,0 if n<4 else 2,0,0) for n in sorted(primes)])
# Fixed adversarial values, including the exact uint64 endpoint and strong pseudoprimes.
B=[]; BW=[]
for p,q in [(2,2),(11,31),(4294967291,4294967279),(4294967291,4294967291),(2,9223372036854775783),(10670053,32010157)]:
    p,q=sorted((p,q));assert isprime(p) and isprime(q) and p*q<=MAX;B.append((p*q,1,p,q))
for m,d in [(MAX,3),(MAX-1,2),(MAX-3,2),(2**63,2),(561,3),(1105,5),(1729,7),(3215031751,151),(3825123056546413051,149491)]:
    assert 1<d<m and m%d==0 and (not isprime(d) or not isprime(m//d));B.append((m,3,0,0));BW.append((m,d))
B.append((MAX-58,2,0,0));assert isprime(MAX-58)
put('boundary',B)
with (D/'boundary_witness.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['M','divisor']);w.writerows(BW)

# Lists generated from independent cohorts: deliberately present and absent factors.
for name in ['compact','sparse','high64']:
    L=set();F=[]; witnesses=[]
    if name=='compact':
        from sympy import primerange
        L=set(map(int,primerange(3,100000 if a.smoke else 1000000)))
        P=sorted(L)
        for i in range(N):
            p=rng.choice(P);q=rng.choice(P) if i%2==0 else prime(rng.randrange(2**32,2**33));p,q=sorted((p,q));witnesses.append((p*q,p,q));F.append((p*q,1 if p in L and q in L else 5,p if p in L and q in L else 0,q if p in L and q in L else 0))
    else:
        import itertools
        # All generated factors <= uint64; use a fixed number of attempts, never rejection until an impossible count.
        for _ in range(1024 if a.smoke else 24000):L.add(prime(rng.randrange(2**35,2**39) if name=='sparse' else rng.randrange(2**63,MAX-100000)))
        fs=[]
        for i in range(N):
            p=prime(rng.randrange(2**12,2**20));q=prime(rng.randrange(2**30,2**36));p,q=sorted((p,q));fs.append((p,q));L.add(p)
            if i%2==0:L.add(q)
        for p,q in fs:
            witnesses.append((p*q,p,q));ok=p in L and q in L;F.append((p*q,1 if ok else 5,p if ok else 0,q if ok else 0))
    (D/('list_'+name+'.txt')).write_text('\n'.join(map(str,sorted(L)))+'\n');put('list_'+name,F)
    with (D/('list_'+name+'_witness.csv')).open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['M','p','q']);w.writerows(witnesses)
# Independent known-pair multiprecision campaign. >64-bit SymPy tests are probable primality.
with (D/'big.txt').open('w') as f:
    for bits in (80,128,192,256):
        for target in (0,1,100,10000,19900,21000):
            for i in range(1 if a.smoke else 8):
                b=1<<(bits//2);p=prime(rng.randrange(4*b//5,9*b//10),b-1);q=p if target==0 else prime(p+math.isqrt(8*p*target),b-1);m=p*q;t=math.isqrt(m);k=(p+q)//2-t-(t*t!=m);assert m.bit_length()==bits and k>=0;f.write(f'{m} {p} {q} {k}\n')
print('fixture generation complete',flush=True)
