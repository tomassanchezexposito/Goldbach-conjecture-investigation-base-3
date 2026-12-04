"""Moving cube-root sieve: exact two-path transitions and fixed-wheel jump bounds."""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
import hashlib, subprocess, tempfile
import numpy as np

WHEELS=(1,3,15,105,1155)
FACTORS=(3,5,7,11)

def root3(x):
    lo,hi=0,1
    while hi**3<=x:hi*=2
    while hi-lo>1:
        m=(lo+hi)//2
        if m**3<=x:lo=m
        else:hi=m
    return lo

def spf_omega(M):
    f=np.zeros(M+1,dtype=np.int32)
    for p in range(2,isqrt(M)+1):
        if f[p]==0:
            v=f[p*p::p];v[v==0]=p
    P=f==0;P[:2]=False
    # Count factors with multiplicity using disjoint prime-power divisibility masks.
    O=np.zeros(M+1,dtype=np.int8)
    for p in np.flatnonzero(P):
        k=int(p)
        while k<=M:
            O[k::k]+=1;k*=int(p)
    return f,P,O

def main():
    targets=set(range(8,602,2))
    for k in range(2,102):
        e=k**3+3+(k%2==0)
        targets.update(n for n in (e-2,e,e+2) if n>=8)
    targets=sorted(targets);M=max(targets)+1
    F,P,O=spf_omega(M)
    data=f'{M} {len(targets)}\n'+'\n'.join(map(str,targets))+'\n'
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'jump';subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(Path(__file__).with_name('jump_reference.cpp')),'-o',str(exe)],check=True,timeout=30)
        out=subprocess.run([str(exe)],input=data,text=True,capture_output=True,check=True,timeout=60).stdout
    ref=iter(out.splitlines());stats=Counter();examples={};wheel_totals={c:[0]*5 for c in (1,3)};common_wheels={c:[0]*5 for c in (1,3)};common_losses={c:0 for c in (1,3)};event_rows=[]
    for N in targets:
        a,b=root3(N-5),root3(N-3);p=np.arange(3,(N+1)//2,2,dtype=np.int32)
        assert b-a in (0,1)
        def survive(x,z):return P[x]|(F[x]>z)
        def mask(n,z):return (2*p<n)&survive(p,z)&survive(n-p,z)
        A,B,C,D=mask(N-2,a),mask(N,a),mask(N,b),mask(N-2,b)
        count=lambda v:int(np.count_nonzero(v))
        ca,cb,cc,cd=map(count,(A,B,C,D))
        birth,death,birth2,death2=map(count,(B&~A,A&~B,C&~D,D&~C))
        Lp,Lm=B&~C,A&~D;lp,lm=map(count,(Lp,Lm))
        assert cc-ca==birth-death-lp==birth2-death2-lm
        assert (birth-death)-(birth2-death2)==lp-lm
        assert not np.any(C&~B) and not np.any(D&~A)
        if a==b or not P[b]:assert lp==lm==0
        ps=count(Lp&(((O[p]==1)&(O[N-p]==2))|((O[p]==2)&(O[N-p]==1))))
        ss=count(Lp&(O[p]==2)&(O[N-p]==2));triple=count(Lp&((O[p]==3)|(O[N-p]==3)))
        assert lp==ps+ss+triple
        pp0=count((2*p<N-2)&P[p]&P[N-2-p]);pp1=count(P[p]&P[N-p])
        ss0=count(A&(O[p]==2)&(O[N-2-p]==2));ssf=count(B&(O[p]==2)&(O[N-p]==2));ss1=count(C&(O[p]==2)&(O[N-p]==2))
        assert ssf-ss1==ss and (pp1-ss1)-(pp0-ss0)==pp1-pp0-(ssf-ss0)+ss
        H=int(not P[N-1] and not P[N//2]);vals=[]
        for n,loss in ((N-2,lm),(N,lp)):
            for w in WHEELS:
                if a==b or b<5 or not P[b] or any(w%ell==0 and ell>=b for ell in FACTORS):vals.append(-1);continue
                qs=np.arange(b,(n-3)//b+1,2,dtype=np.int32);qs=qs[P[qs]];ys=n-b*qs
                extra=int(n==b**3+3);actual=count(survive(ys,b-1))+extra
                assert actual==loss and np.all(ys%b!=0)
                if n==b**3+3:assert np.all(qs[survive(ys,b-1)]%3==2)
                good=(np.gcd(ys,w)==1)|(P[ys]&(w%ys==0));ub=count(good)+extra
                assert ub>=loss;vals.append(ub);stats['wheel_bound_checks']+=1
            usable=[v for v in vals[-5:] if v>=0];assert all(x>=y for x,y in zip(usable,usable[1:]))
            if usable:
                for i,v in enumerate(vals[-5:]):
                    if v>=0:wheel_totals[n-b**3][i]+=v
                if b>11:
                    common_losses[n-b**3]+=loss
                    for i,v in enumerate(vals[-5:]):common_wheels[n-b**3][i]+=v
        row=(N,a,b,ca,cb,cc,cd,birth,death,birth2,death2,lp,lm,ps,ss,triple,pp0,pp1,ss0,ssf,ss1,H,*vals)
        assert row==tuple(map(int,next(ref).split())),(N,row)
        stats['H']+=H;stats['zero_PP_H']+=H and pp1==0
        stats['positive_change']+=cc>ca;stats['negative_change']+=cc<ca
        stats['total_shift_births']+=birth;stats['total_shift_deaths']+=death
        if b>a:
            stats['cube_events']+=1;stats['prime_events']+=bool(P[b]);stats['nonprime_events']+=not P[b]
            stats['loss_plus']+=lp;stats['loss_minus']+=lm;stats['loss_PS']+=ps;stats['loss_SS']+=ss;stats['loss_triple']+=triple
            if P[b] and b>=5:
                assert N==b**3+3 and triple==1
                event_rows.append((b,N,lp,lm,ps,ss,cc-ca))
                if cc>ca:examples.setdefault('prime_jump_increase',(N-2,N,ca,cb,cc,lp))
                if cc<ca:examples.setdefault('prime_jump_decrease',(N-2,N,ca,cb,cc,lp))
                if H and not P[N-3] and not P[(N-2)//2]:
                    if cc>ca:examples.setdefault('both_H_increase',(N-2,N,ca,cb,cc,lp))
                    if cc<ca:examples.setdefault('both_H_decrease',(N-2,N,ca,cb,cc,lp))
            if b==3:examples['k3']=(N,lp,ps,ss,triple)
    local={}
    for c in (1,3):
        for w in WHEELS:
            good=total=1
            for ell in FACTORS:
                if w%ell:continue
                r=sum((u**3+c)%ell==0 for u in range(1,ell))
                good*=(ell-1)**2-(ell-1)+r;total*=(ell-1)**2
            assert next(ref)==f'wheel {c} {w} {good} {total}'
            local[c,w]=str(Fraction(good,total))
    assert next(ref,None) is None
    print('distinct_targets',len(targets),'min',targets[0],'max',targets[-1], 'exact_row_fields',len(row))
    print('counts',dict(sorted(stats.items())))
    print('prime_events_k_ge_5',len(event_rows),'max_k',max(x[0] for x in event_rows),'examples',examples)
    print('max_loss_event',max(event_rows,key=lambda x:x[2]))
    print('wheel_totals_by_offset',wheel_totals,'(different eligible event subsets for different W)')
    print('common_k_ge_13_wheel_totals',common_wheels,'actual_losses',common_losses)
    print('local_CRT_exact_fractions',local)
    print('row_sha256',hashlib.sha256(out.encode()).hexdigest())
    print('PASS: independent square-start sieve vs SPF, two-path transitions, loss classes, wheel bounds and CRT')
if __name__=='__main__':main()
