"""Independent evidence review; no solver imports. May run on extracted result archive."""
import collections,csv,hashlib,math,pathlib,sys
from sympy import isprime
R=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'results');D=R/'fixtures'; mode=(R/'campaign.txt').read_text().strip(); smoke=mode=='--smoke'; rounds=2 if smoke else 15; n=16 if smoke else 512
assert mode in ('full','--smoke')
def csvrows(p):return list(csv.DictReader(p.open()))
def expected(g):
    fs=[tuple(int(r[k]) for k in ('M','status','p','q')) for r in csvrows(D/(g+'.csv'))];L=None;w=None
    if g.startswith('list_'):
        l=list(map(int,(D/(g+'.txt')).read_text().split())); assert l==sorted(set(l)) and all(isprime(x) for x in l); L=set(l);w=csvrows(D/(g+'_witness.csv'));assert len(w)==len(fs)
    for i,(m,s,a,b) in enumerate(fs):
        assert 0<=m<2**64
        if L is not None:
            v,p,q=(int(w[i][k]) for k in ('M','p','q'));assert m==v==p*q and 2<=p<=q and isprime(p) and isprime(q);assert (s,a,b)==((1,p,q) if p in L and q in L else (5,0,0))
        elif s==1:assert 2<=a<=b and m==a*b and isprime(a) and isprime(b)
        elif s==2:assert m>=4 and isprime(m) and a==b==0
        elif s==0:assert m<4 and a==b==0
        elif s==3:
            assert a==b==0 and m>=4
            if g=='composite':assert m%3==0 and m//3>1 and not isprime(m//3)
            elif g=='boundary':
                div={int(r['M']):int(r['divisor']) for r in csvrows(D/'boundary_witness.csv')}[m];assert 1<div<m and m%div==0 and (not isprime(div) or not isprime(m//div))
            else:
                p=next(x for x in range(2,math.isqrt(m)+1) if m%x==0);assert not isprime(m//p)
        else:raise AssertionError((g,m,s))
    return fs
G=collections.defaultdict(list)
for r in csvrows(R/'timings.csv'):G[r['group'],r['variant']].append(r)
checks=0; expected_keys=set(); cache={}
for g in ['near','balanced','unequal','tiny','square','upper64','even','composite','list_compact','list_sparse','list_high64','small','prime','boundary']:
    fs=expected(g);cache[g]=fs
    if g not in ('small','prime','boundary'):assert len(fs)==n
    elif g=='small':assert [x[0] for x in fs]==list(range(2001 if smoke else 50001))
    elif g=='boundary':assert len(fs)==16
    variants=['list'] if g.startswith('list_') else ['auto','brent','hybrid'] if g in ('small','prime','boundary') else ['auto','brent','hybrid','w4','w8','w16','w20']; base=None
    for v in variants:
        raw=csvrows(R/'outputs'/f'{g}_{v}.csv');assert len(raw)==len(fs);out=[]
        for (m,s,a,b),r in zip(fs,raw):
            x,st,p,q,mid,work,rho=(int(r[k]) for k in ('M','status','p','q','midpoints','list_work','rho_evaluations'));assert x==m and ((st,p,q)==(s,a,b) or (g not in ('small','prime') and s in (1,3,5) and (st,p,q)==(4,0,0)));assert 0<=mid<=20000 and 0<=work<=20000 and 0<=rho<=200000;out.append((x,st,p,q))
        if v=='auto':base=raw
        elif v.startswith('w'):assert raw==base
        if g not in ('small','prime','boundary'):
            expected_keys.add((g,v));rs=G[g,v];assert sorted(int(r['round']) for r in rs)==list(range(rounds));d=hashlib.sha256(repr(out).encode()).hexdigest()
            for r in rs:assert r['digest']==d and int(r['found'])==sum(z[1]==1 for z in out) and int(r['limit'])==sum(z[1]==4 for z in out) and int(r['wall_ns'])>0 and int(r['search_ns'])>0
            checks+=len(out)*len(rs)
        else:checks+=len(out)
assert set(G)==expected_keys
big=[tuple(map(int,l.split())) for l in (D/'big.txt').read_text().splitlines()];assert len(big)==(24 if smoke else 192)
for m,p,q,k in big:
    t=math.isqrt(m);assert m==p*q and p<=q and isprime(p) and isprime(q) and k==(p+q)//2-t-(t*t!=m)
seen=set()
for l in (R/'big_outputs.csv').read_text().splitlines():
    r,f,i,p,q,k,roots=map(int,l.split(','));key=(r,f,i);assert key not in seen;seen.add(key);m,a,b,t=big[i];assert (p,q,k)==((a,b,t+1) if t<20000 else (0,0,20000));assert 0<=roots<=k and (f==1 or roots==k)
assert seen=={(r,f,i) for r in range(1 if smoke else 10) for f in (0,1) for i in range(len(big))}
print('independent semantic/digest checks',checks,'multiprecision rows',len(seen))
for p in sorted(R.glob('wasm_*.csv')):
    counts=collections.Counter(); wanted={}
    for g,fs in cache.items():
        step=(1 if smoke else 5) if g=='small' else 1 if g in ('prime','boundary') else max(1,len(fs)//(8 if smoke else 32));wanted[g]=collections.deque(fs[::step])
    for r in csvrows(p):
        g=r['group'];m,s,a,b=wanted[g].popleft();x,st,pf,qf,k,e=(int(r[key]) for key in ('M','status','p','q','steps','evals'));assert x==m and ((st,pf,qf)==(s,a,b) or (g not in ('small','prime') and s in (1,3,5) and (st,pf,qf)==(4,0,0)));assert 0<=e<=200000 and 0<=k<=(20000 if g.startswith('list_') else 64);counts[g]+=1
    assert all(not q for q in wanted.values());print(p.name,'independent output rows',sum(counts.values()))
print('REVIEW PASS; unavailable backends still require their own gates')
