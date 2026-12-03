"""Independent exact regression by trial factorization on selected targets."""
import csv, hashlib, random
from math import isqrt
from pathlib import Path
from functools import lru_cache
@lru_cache(None)
def factors(n):
    out=[]; d=2
    while d*d<=n:
        while n%d==0:out.append(d); n//=d
        d+=1
    if n>1:out.append(n)
    return out

def cutoff(n,a,b):
    lo,hi=0,n+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**b<=n**a:lo=mid
        else:hi=mid
    return lo

def count(N):
    assert len(factors(N-1))>1 and len(factors(N//2))>1
    ys=[cutoff(N-3,a,b) for a,b in [(1,4),(2,7),(1,3)]]
    R=0; cc=[0]*3; tc=0; hist={}; J=0; odd=0; triples=0
    for p in range(3,N//2,2):
        q=N-p; f,g=factors(p),factors(q); P=len(f)==1; Q=len(g)==1
        if P and Q:R+=1
        if not P and not Q:
            r=min(f[0],g[0]);hist[r]=hist.get(r,0)+1
            for i,y in enumerate(ys):cc[i]+=int(r>y)
            if r>ys[0] and max(len(f),len(g))>=3:tc+=1
        if (P or f[0]>ys[0]) and (Q or g[0]>ys[0]):
            assert max(len(f),len(g))<=3
            J+=1;odd+=len(f)%2+len(g)%2;triples+=int(len(f)==3)+int(len(g)==3)
    t=1
    while sum(v for r,v in hist.items() if r>t)>=R:t+=1
    assert odd-J-triples==R-cc[0]
    return [N,R,*cc,tc,t,R-cc[-1]],ys,odd-J,triples

if __name__=='__main__':
    path=Path(__file__).with_name('results.csv'); rows=list(csv.DictReader(path.open()))
    rows=[{k:int(v) for k,v in row.items()} for row in rows]
    failures=[r for r in rows if r['R']<=r['c4']]
    selected={r['N'] for r in failures+rows[:10]+rows[-10:]}
    for key in ['c4','c27','c3']:
        selected.add(min(rows,key=lambda r:(r['R']-r[key])/r['R'])['N'])
    selected.add(max(rows,key=lambda r:r['threshold'])['N'])
    selected.update(r['N'] for r in random.Random(20261203).sample(rows,40))
    for r in rows:
        if r['N'] not in selected:continue
        result,ys,raw,triples=count(r['N']); assert result==list(r.values()), (r,result)
        if r in failures:print('FAIL quartic criterion:',result,'cutoffs',ys,'raw signed',raw,'triple endpoints',triples)
    print('independently checked targets',len(selected),'PASS')
    print('source rows SHA256',hashlib.sha256(path.read_bytes()).hexdigest())
