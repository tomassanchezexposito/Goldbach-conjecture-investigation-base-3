import csv,pathlib,hashlib,statistics,collections
from sympy import isprime
import sys
R=pathlib.Path(sys.argv[1])/'results'; S=pathlib.Path(sys.argv[2])
def rows(name):return list(csv.DictReader((R/name).open()))
for src,kind in [('native_batch.csv','batch'),('native_modes.csv','modes'),('native_lists.csv','lists')]:
 n=0; groups=collections.defaultdict(list)
 for r in rows(src):groups[r['group'],r.get('workers',r.get('method','list'))].append(r)
 for (g,v),rs in groups.items():
  p=pathlib.Path(g); data=((R if p.parent.name=='fresh' else S)/p).read_text().split(); islist=kind=='lists'
  if islist:
   k,nf=map(int,data[:2]); L=set(map(int,data[2:2+k])); fs=[tuple(map(int,data[i:i+4])) for i in range(2+k,len(data),4)]; out='out_'+p.stem+'.csv'
  else:
   fs=[tuple(map(int,data[i:i+3])) for i in range(1,len(data),3)]; out='out_'+p.parent.name+'_'+p.stem+'.csv' if kind=='batch' else 'out_modes_'+p.stem+'_'+v+'.csv'
  outs=rows(out); assert len(fs)==len(outs); values=[]
  for f,o in zip(fs,outs):
   m,a,b=f[:3]; assert m==a*b==int(o['M']) and isprime(a) and isprime(b)
   z=tuple(int(o[x]) for x in ('status','p','q')); values.append(z)
   if islist:
    assert bool(f[3])==(a in L and b in L); assert z in ([(1,a,b),(4,0,0)] if f[3] else [(5,0,0),(4,0,0)])
   else:assert z in [(1,a,b),(4,0,0)]
  d=hashlib.sha256(repr(values).encode()).hexdigest()
  for r in rs:assert r['digest']==d and int(r['found'])==sum(z[0]==1 for z in values) and int(r['limit'])==sum(z[0]==4 for z in values)
  n+=len(values)*len(rs)
 print(kind,len(groups),len(rows(src)),n)
big=rows('big_bench.csv'); f=[tuple(map(int,l.split())) for l in (R/'fresh/big.txt').read_text().splitlines()]; assert len(f)==80
for m,p,q,k in f:assert m==p*q and isprime(p) and isprime(q)
for line in (R/'big_outputs.csv').read_text().splitlines():
 r,fil,i,p,q,k,roots=map(int,line.split(',')); m,a,b,t=f[i];assert (p,q,k)==((a,b,t+1) if t<20000 else (0,0,20000));assert 0<=roots<=k
print('big outputs',len((R/'big_outputs.csv').read_text().splitlines())); print('big median ratio',statistics.median(int(r['wall_ns']) for r in big if r['filtered']=='0')/statistics.median(int(r['wall_ns']) for r in big if r['filtered']=='1'))
for g in ['fresh/near.txt','fresh/balanced.txt','fresh/mixed.txt','fresh/unequal.txt']:
 rs=[r for r in rows('summary_native_batch.csv') if r['group']==g]; best=min(rs,key=lambda r:int(r['median_wall_ns'])); b=next(r for r in rs if r['variant']=='1');print(g,best['variant'],int(b['median_wall_ns'])/int(best['median_wall_ns']),best['same_result_ratio_search'],best['found'],best['limit'])
