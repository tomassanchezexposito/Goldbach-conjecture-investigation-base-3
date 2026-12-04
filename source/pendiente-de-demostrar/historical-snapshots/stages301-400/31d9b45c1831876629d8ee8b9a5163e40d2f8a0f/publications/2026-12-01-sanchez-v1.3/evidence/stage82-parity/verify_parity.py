import numpy as np
from math import isqrt, log
from collections import Counter
X=100000
spf=np.arange(X+1,dtype=np.int32)
for p in range(2,isqrt(X)+1):
    if spf[p]==p:
        a=spf[p*p::p]; a[a==np.arange(p*p,X+1,p,dtype=np.int32)]=p
omega=np.zeros(X+1,dtype=np.int8)
for n in range(2,X+1): omega[n]=1+omega[n//int(spf[n])]
prime=omega==1
stats=Counter(); minmargin=None; first=[]; firstsign=[]; firstother=[]; minratio=None; ex={}
z=1
for n in range(8,X+1,2):
    while (z+1)**3<=n-3: z+=1
    p=np.arange(3,n//2,2,dtype=np.int32); q=n-p
    mask=(prime[p]|(spf[p]>z))&(prime[q]|(spf[q]>z))
    pp=p[mask]; qq=q[mask]
    u=prime[pp]; v=prime[qq]
    assert np.all(omega[pp]<=2) and np.all(omega[qq]<=2)
    a=int(np.sum(u&v)); b=int(np.sum(u&~v)); c=int(np.sum(~u&v)); d=int(np.sum(~u&~v))
    H=not prime[n-1] and not prime[n//2]
    key='H' if H else 'other'
    stats[key]+=1;stats[key+'_PP']+=a;stats[key+'_SS']+=d
    if a==0:stats[key+'_zeroPP']+=1
    if a<=d:
        stats[key+'_nonpositive']+=1
        if len(first if H else firstother)<10:(first if H else firstother).append((n,z,a,b,c,d))
    if a+d <= b+c:
        stats[key+'_prod_nonpositive']+=1
        if H and len(firstsign)<5:firstsign.append((n,z,a,b,c,d))
    if H:
        score=a-d
        ratio=score*log(n)**2/n
        if minmargin is None or score<minmargin[0]:minmargin=(score,n,z,a,b,c,d)
        if minratio is None or ratio<minratio[0]:minratio=(ratio,n,z,a,b,c,d)
    if n in (16,28,88,100,1000,10000,44100,100000): ex[n]=(H,z,a,b,c,d)
    if n in (10000,100000):print('cutoff',n,'stats',dict(stats),'first',first,'minmargin',minmargin,'minratio',minratio,'product',firstsign,'examples',ex,flush=True)
