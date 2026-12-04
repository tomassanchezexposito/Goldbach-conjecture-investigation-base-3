"""Exact independent SPF endpoint check and rational Selberg-form checks."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from math import gcd, lcm, prod, isqrt
import csv, subprocess, tempfile
import numpy as np
import sympy as sp
root=Path(__file__).parent
AB=((2,5),(1,2),(11,20),(3,5),(9,10),(1,1))
ns=sorted(set(range(6,4097,2))|{k**3+3+(k**3+3)%2+d for k in range(17,41) for d in (-2,0,2)}|{1000000+2*((7919*i)%100003) for i in range(64)})
X=max(ns)
spf=np.arange(X+1,dtype=np.int64)
for p in range(2,isqrt(X)+1):
    if spf[p]==p:
        idx=np.arange(p*p,X+1,p); mask=spf[idx]==idx; spf[idx[mask]]=p
P=spf==np.arange(X+1);P[:2]=False
q=np.arange(X+1,dtype=np.int64)//np.maximum(spf,1)
semi=(spf>2)&P[q]&(~P);semi[:2]=False
# Exact rational comparisons, precomputed by SPF, not prime-product enumeration.
flags=np.zeros((len(AB),X+1),dtype=bool)
for v in np.flatnonzero(semi):
    r,s=int(spf[v]),int(q[v])
    for i,(a,b) in enumerate(AB):flags[i,v]=r**b<=s**a
ps=np.flatnonzero(P);ps=ps[ps>2]
with tempfile.TemporaryDirectory() as td:
    exe=Path(td)/'ref';subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(root/'ratio_reference.cpp'),'-o',str(exe)],check=True)
    raw=subprocess.check_output([str(exe)],timeout=70)
rows=[tuple(map(int,row)) for row in csv.reader(raw.decode().splitlines())]
assert [r[0] for r in rows]==ns
h=0;pp0=0;sumpp=0;sumt=0;sumu=0;sumw=[0]*len(AB);moving_sum=0;strict_half=0;nonzero_moving=0;witness=None;maxw=0;divisor_cases=0
for row in rows:
    n,z,pp,t,u,*rest=row;x=n-3
    assert z**3<=x<(z+1)**3
    pp_diag=int(P[n//2]);half=ps[ps<n//2];assert pp==2*int(np.count_nonzero(P[n-half]))+pp_diag
    p=ps[ps<=x];v=n-p;cp=P[v];cs=semi[v];rough=cs&(spf[v]>z)
    pp1=int(cp.sum());t1=int((cp|cs).sum());u1=int((cp|rough).sum());assert (pp,t,u)==(pp1,t1,u1)
    computed=[];assert not np.any(rough & (spf[v]**3<=x))
    # Check r | N implies p=r for genuine prime p, r the least semiprime factor.
    dv=cs & ((n%spf[v])==0);assert np.all(p[dv]==spf[v[dv]]);divisor_cases+=int(dv.sum())
    for i,(a,b) in enumerate(AB):
        low=cs&flags[i,v];L=cp|low;U=cp|rough;W=L&U
        l,w,uni=map(int,(L.sum(),W.sum(),(L|U).sum()));computed.extend((l,w,uni));assert l+u-uni==w and uni<=t
        if 2*a<=b:assert w==pp
        if i:assert w>=computed[-5]
        if a==1 and b==1:assert w==u
        sumw[i]+=w-pp
    assert tuple(computed)==tuple(rest[:-1]);strict_half+=int(computed[4]==pp)
    k=x.bit_length();moving=pp+sum(int(spf[w])**(2*k)<=int(q[w])**(k+2) for w in v[rough]);assert moving==rest[-1]
    moving_sum+=moving-pp;nonzero_moving+=int(moving>pp);maxw=max(maxw,moving-pp)
    residual=not P[n-1] and not P[n//2]
    if residual:
        h+=1;pp0+=int(pp==0)
        if witness is None and computed[0]>pp and u>pp:
            # Erase the smaller endpoint of every prime pair; all mixed rows persist.
            deleted={int(s) for s in half[P[n-half]]};assert len(deleted)==pp//2
            keep=np.array([int(s) not in deleted for s in p]);prime_keep=cp & keep & np.array([int(w) not in deleted for w in v]);assert not prime_keep.any()
            low_mixed=cs&flags[0,v]&keep;rough_mixed=rough&keep;assert low_mixed.any() and rough_mixed.any() and not (low_mixed&rough_mixed).any()
            witness=(n,pp//2,int(low_mixed.sum()),int(rough_mixed.sum()),sorted(deleted))
    sumpp+=pp;sumt+=t;sumu+=u
assert witness is not None
print('targets',len(ns),'range',min(ns),max(ns),'H',h,'zero_PP_on_H',pp0,'row_SHA256',sha256(raw).hexdigest())
print('sum_oriented_PP',sumpp,'sum_T',sumt,'sum_U',sumu,'all_ratio_contamination',sumw,'boundary_checks',strict_half)
print('moving_ratio_contamination',moving_sum,'positive_targets',nonzero_moving,'max_per_target',maxw,'r_divides_N_cases',divisor_cases)
print('deletion_countermodel_N_deleted_low_mixed_rough_mixed_deleted_primes',witness)
# Rational checks of the generic Selberg quadratic form, independent of prime counts.
# Direct quadratic matrix and exact linear solve vs Möbius inversion weights.
fixtures=0;residue_checks=0
for n in (84,210,242,500,1010,1032):
    for r in (19,23,29):
        if n%r==0:continue
        for D in (6,10,14):
            assert r>D
            ds=[d for d in range(1,D+1) if sp.mobius(d)!=0]
            def g(d):return prod((F(1,p) if n%p==0 else F(2,p)) for p in sp.factorint(d))
            def hh(d):return prod((g(p)/(1-g(p))) for p in sp.factorint(d))
            G=sum(hh(d) for d in ds);lam={d:F(int(sp.mobius(d)))*hh(d)/g(d)*sum(hh(m) for m in ds if m*d<=D and gcd(m,d)==1)/G for d in ds}
            assert lam[1]==1 and all(abs(lam[d])<=d for d in ds)
            Q=sum(lam[d]*lam[e]*g(lcm(d,e)) for d in ds for e in ds);assert Q==1/G
            mat=sp.Matrix([[sp.Rational(g(lcm(d,e))) for e in ds] for d in ds]);rhs=sp.zeros(len(ds),1);rhs[0]=1
            sol=mat.inv()*rhs;sol=sol/sol[0];assert list(sol)==[sp.Rational(lam[d]) for d in ds]
            Y=n//r
            exact=sum(sum(lam[d] for d in ds if (q0*(n-r*q0))%d==0)**2 for q0 in range(1,Y+1))
            expanded=sum(lam[d]*lam[e]*sum((q0*(n-r*q0))%lcm(d,e)==0 for q0 in range(1,Y+1)) for d in ds for e in ds);assert exact==expanded
            surv=sum(all((q0*(n-r*q0))%p!=0 for p in sp.primerange(2,D+1)) for q0 in range(1,Y+1));assert exact>=surv
            for d in ds:
                count=sum((q0*(n-r*q0))%d==0 for q0 in range(d));assert F(count,d)==g(d);residue_checks+=1
            fixtures+=1
print('exact_Selberg_quadratic_fixtures',fixtures,'residue_density_checks',residue_checks,'matrix_optimum_agrees',True)
print('PASS: independent exact finite checks; asymptotic upper bound and human review separate')
