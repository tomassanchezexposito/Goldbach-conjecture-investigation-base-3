"""Exact mod-3 obstruction and CRT fixture; no asymptotic verification."""
from math import isqrt,prod
from pathlib import Path
import pandas as pd
D=Path(__file__).parent
rows=pd.read_csv(D/'rows.csv')
blocked=(rows.h%3!=0)&(rows.M%3==rows.h%3)
assert (rows.loc[blocked,'single']<=1).all()
assert (rows.loc[rows.h==2,'single']==rows.loc[rows.h==2,'split']).all()
print('blocked rows',int(blocked.sum()),'zero on blocked',int((rows.loc[blocked,'single']==0).sum()),'zero outside',int(((rows.single==0)&~blocked).sum()))
# CRT constructed by enumeration independently of symbolic CRT.
mod=12*5*7*11
classes=[n for n in range(mod) if n%12==4 and n%5==2 and n%7==3 and n%11==5]
assert classes==[1732]
def prime(n):
 return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def rep(n):
 return next(((p,n-p) for p in range(3,n//2,2) if prime(p) and prime(n-p)),None)
for k in range(200):
 N=1732+mod*k;M=N-2
 assert N%4==0 and (N-1)%3==0 and (M-1)%7==0 and (M//2)%5==0 and (M-3)%11==0
 assert not any(prime(v) for v in (N-1,N//2,M-1,M//2,M-3))
 if k<10: print('fixture',N,M,rep(N),rep(M))
print('PASS: 200 exact CRT fixtures, primality by trial division; infinite-family proof uses CRT, not finite tests')
