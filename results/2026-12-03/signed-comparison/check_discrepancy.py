"""Finite signed discrepancy audit, exact count and rational certificate.
Not a minor-arc bound or universal theorem."""
from fractions import Fraction as F
from math import ceil,isqrt
from pathlib import Path
import hashlib,sys,random,json,time
import numpy as np,pandas as pd
D=Path(__file__).parent
sys.path.insert(0,str(D.parent/'_daily11'))
from certify_constant import log_bounds
X=8000000
sha=lambda p: hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
assert sha(D/'fixed_gmp.csv')==sha(D/'fixed_ntt.csv')=='01d398b0044b260a7a883be492d1c8ef9ce3a27c5b07f691fad28294b032cec3'
assert sha(D.parent/'_daily19/allfactor_gmp.csv')=='9e0faf82687f8edd9e0a4a8cc2f8530cefd185f25a6902467e1aab5e4ad94c4b'
assert sha(D.parent/'_daily11/threshold.csv')=='82101e0447834bdb8f3dc458650b275f15f99a5678ebc8d101924050fe1d02ba'
q=pd.read_csv(D/'fixed_gmp.csv');r=pd.read_csv(D.parent/'_daily11/threshold.csv');r=r[r.N>X//2].reset_index(drop=True)
a=pd.read_csv(D.parent/'_daily19/allfactor_gmp.csv');assert np.array_equal(q.N,r.N) and np.array_equal(q.N,a.N)
Q=a[[c for c in a if c.startswith('U8')]].sum(axis=1).to_numpy();N=q.N.to_numpy();R2=2*r.R.to_numpy();Qlo=q.Qlo.to_numpy();Qhi=q.Qhi.to_numpy()
assert np.all(Qhi<=Q) and np.all(Q<=Qlo)
assert np.all(Q==np.where(N-3>=7**8,Qhi,Qlo)) # exact moving cutoff is 5 or 7
# Independent Eratosthenes and residue masks, no SPF recursion.
prime=np.ones(X+1,dtype=bool);prime[:2]=False
for p in range(2,isqrt(X)+1):
 if prime[p]:prime[p*p::p]=False
ps=np.flatnonzero(prime)
mask={}
for z in [5,7]:
 m=~prime.copy();m[:3]=False;m[::2]=False
 for p in ps[ps<=z]:m[p::p]=False
 mask[z]=m
# P0 normalization for diagnostics; exact certificate below instead uses rational constants.
M=X//2;num=np.ones(M+1,dtype=np.int64);den=num.copy()
for p in ps[(ps>=3)&(ps<=M)]:num[p::p]*=p-1;den[p::p]*=p-2
assert np.all(num[1:]<=np.arange(1,M+1)) and np.all(den[1:]<=num[1:])
pp=ps[ps>2].astype(float);C2=float(np.prod(1-1/(pp-1)**2));P0=2*C2*(num[N//2]/den[N//2])*N/np.log(N)**2
# Prior c(8) certified interval lies within [34916/10000,34918/10000].
c0,c1=34916,34918;scale=10000
# Upper numerators for signed difference Q_h-c(8)*2R.
U=scale*Qlo-c0*R2;V=scale*Q-c0*R2;W=scale*Qhi-c0*R2
idx={0,len(N)-1};results={}
for name,v in [('lower_fixed_cutoff',U),('moving_cutoff',V),('upper_fixed_cutoff',W)]:
 rho=v/(scale*P0);i=int(np.argmax(rho));j=int(np.argmin(rho));idx.update([i,j]);results[name]={'positive_upper_numerator_rows':int(np.count_nonzero(v>0)),'maximum_normalized_upper_diagnostic':float(rho[i]),'max_N':int(N[i]),'minimum_normalized_upper_diagnostic':float(rho[j]),'sum_discrepancy_upper_numerator':int(v.sum())}
idx.update(random.Random(20261203).sample(range(len(N)),64));j=int(np.searchsorted(N,7**8+3));idx.update([j-1,j])
for i in sorted(idx):
 n=int(N[i]);p=np.arange(3,n,2,dtype=np.int32);v=n-p
 assert np.count_nonzero(prime[p]&prime[v])==int(R2[i]);assert np.count_nonzero(prime[p]&mask[5][v])==int(Qlo[i]);assert np.count_nonzero(prime[p]&mask[7][v])==int(Qhi[i]);assert not prime[n-1] and not prime[n//2]
# C2 > 659/1000; verify rationally as in prior audit.
c=F(1)
for p in ps[(ps>=3)&(ps<=997)]:c*=1-F(1,(int(p)-1)**2)
assert c*(1-F(1,996))>F(659,1000)
# Upper log N <= ell/1000; for N<=8m use log(x) via range reduction.
log2=log_bounds(F(2))[1];LU={}
for x in range(4010000,8000001,10000):
 k=x.bit_length()-1;LU[x]=ceil(1000*(k*log2+log_bounds(F(x,2**k))[1]))
# Exact comparison with lower P0: for positive upper numerator U, 
# U/(scale P0) < U ell^2 den / (scale*2*659*1000*num*N).
# For U<=0 it is already nonpositive. Check <1/2 and <1 on all rows.
worst=(0,1,0);worst_move=(0,1,0);count_half=count_one=count_move_half=0
for n,v,w in zip(N,U,V):
 n,v,w=int(n),int(v),int(w);ell=LU[((n+9999)//10000)*10000];nn,dd=int(num[n//2]),int(den[n//2]);b=scale*2*659*1000*nn*n
 av=max(v,0)*ell*ell*dd;aw=max(w,0)*ell*ell*dd
 count_half+=2*av<b;count_one+=av<b;count_move_half+=2*aw<b
 if av*worst[1]>b*worst[0]:worst=(av,b,n)
 if aw*worst_move[1]>b*worst_move[0]:worst_move=(aw,b,n)
summary={'targets':len(N),'direct_targets':len(idx),'sum_Qlo':int(Qlo.sum()),'sum_Qhi':int(Qhi.sum()),'sum_Qmoving':int(Q.sum()),'sum_2R':int(R2.sum()),'fixed_cutoff_gap_rows':int(np.count_nonzero(Qlo>Qhi)),'max_gap':int(np.max(Qlo-Qhi)),'signed_diagnostics':results,'finite_upper_certificates':{'fixed_below_half':count_half,'fixed_below_one':count_one,'moving_below_half':count_move_half,'worst_fixed_conservative_fraction':str(F(worst[0],worst[1])),'worst_fixed_N':worst[2],'worst_moving_conservative_fraction':str(F(worst_move[0],worst_move[1])),'worst_moving_N':worst_move[2]}}
i=int(np.argmax(Qlo/R2));assert np.all(Qlo*R2[i]<=Qlo[i]*R2);assert U.max()<0
summary['max_exact_fixed_Q_over_2R']={'fraction':str(F(int(Qlo[i]),int(R2[i]))),'N':int(N[i]),'Qlo':int(Qlo[i]),'2R':int(R2[i]),'max_upper_numerator':int(U.max())}
print(json.dumps(summary,indent=2));(D/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
