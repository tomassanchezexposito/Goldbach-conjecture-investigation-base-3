"""Independent exact transfer verification using Eratosthenes and sorted endpoint intervals."""
import numpy as np,pandas as pd,random,hashlib,time
from pathlib import Path
D=Path(__file__).parent
X=8000000
prime=np.ones(X+1,dtype=bool);prime[:2]=False
for p in range(2,int(X**.5)+1):
 if prime[p]: prime[p*p::p]=False
ps=np.flatnonzero(prime[3::2])*2+3
old=pd.read_csv(D.parent/'_daily11/threshold.csv')
if not (D/'targets.txt').exists():
 cand=old[old.N>4000256]
 targets=sorted(set(random.Random(20261203).sample(list(map(int,cand.N)),124)+[int(cand.iloc[0].N),int(cand.iloc[-1].N),7913132,5747344]))
 (D/'targets.txt').write_text(''.join(f'{n}\n' for n in targets))
else:
 targets=list(map(int,(D/'targets.txt').read_text().split()))
if not (D/'rows.csv').exists():raise SystemExit(0)
t0=time.monotonic();a=pd.read_csv(D/'rows.csv'); ref=old.set_index('N').R
assert len(a)==len(a[['N','M']].drop_duplicates()); assert all(a.Rsource==ref.loc[a.M].to_numpy()); assert set(a.N)==set(targets)
# Verify all rows on 16 targets, and all exact boundary/extreme rows.
ids=set(random.Random(27122026).sample(targets,16));
for col in ('single','split'):
 ratios=a[col]/a.Rsource
 ids.update([int(a.loc[ratios.idxmin(),'N']),int(a.loc[ratios.idxmax(),'N'])])
ids.update([targets[0],targets[-1]])
checked=0; brute=0
for N in sorted(ids):
 n=int(N); s=ps[ps<n];s=s[prime[n-s]]
 for row in a[a.N==n].itertuples(index=False):
  M,h,R,A,B=map(int,(row.M,row.h,row.Rsource,row.single,row.split));p=ps[ps*2<M];q=M-p;ok=prime[q];p,q=p[ok],q[ok]
  assert len(p)==R; assert np.count_nonzero(prime[p+h]|prime[q+h])==A
  # Different algorithm: number of endpoints in interval by binary search.
  left=np.searchsorted(s,p,side='left');right=np.searchsorted(s,p+h,side='right');assert np.count_nonzero(right>left)==B
  if h in (2,32,128,256):
   # Direct shift scan, independent of target endpoint list and interval logic.
   hit=np.zeros(len(p),dtype=bool)
   for t in range(0,h+1,2):hit|=prime[p+t]&prime[q+h-t]
   assert np.count_nonzero(hit)==B;brute+=1
  checked+=1
print('targets',len(targets),'source rows',len(a),'independent targets',len(ids),'independent rows',checked,'direct shift rows',brute,'seconds',time.monotonic()-t0)
print('sum R',int(a.Rsource.sum()),'sum single',int(a.single.sum()),'sum split',int(a.split.sum()))
for col in ('single','split'):
 print(col,'all transferable',int((a[col]==a.Rsource).sum()),'zero transfers',int((a[col]==0).sum()))
 for hh in (2,16,32,64,128,256):
  x=a[a.h==hh];print('h',hh,'rows',len(x),'ratio of sums',x[col].sum()/x.Rsource.sum())
 # compare fractions exactly via integer cross multiplication
 i=int((a[col]/a.Rsource).idxmax());r=a.iloc[i];assert np.all(a[col].to_numpy(dtype=np.int64)*int(r.Rsource)<=int(r[col])*a.Rsource.to_numpy(dtype=np.int64)); print('max ratio',col,r.to_dict())
print('CSV SHA256',hashlib.sha256((D/'rows.csv').read_bytes()).hexdigest())
