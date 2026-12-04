"""Exact clipped wheel-union bound for active and same-side central vertices.
Independent C++ reference scans integers and uses trial division.
"""
from bisect import bisect_left
from functools import lru_cache
from math import gcd,isqrt
from pathlib import Path
import hashlib,random,subprocess,tempfile
WHEELS=(1,3,15,105,1155)
FACTORS=(3,5,7,11)

def sieve(n):
    p=bytearray(b'\1')*(n+1);p[:2]=b'\0\0'
    for i in range(2,isqrt(n)+1):
        if p[i]:p[i*i::i]=b'\0'*((n-i*i)//i+1)
    return p

def intervals(A,B,r,g,N,t):
    lo=max(3,A//2+1);hi=min(B//2-1,N-3)
    spans=[(lo,hi)] if t<0 else [(max(lo,N-t),min(hi,t)),(max(lo,t+1),min(hi,N-t-1))]
    for a,b in spans:
        for x,y in ((a,min(b,N//2-1)),(max(a,N//2+1),b)):
            l=-((r-x)//g);h=(y-r)//g
            if l<=h:yield l,h

def segments(A,B,r,g,T,t):
    events={}
    for N in T:
        for l,h in intervals(A,B,r,g,N,t):
            events.setdefault(l,[]).append((N,1));events.setdefault(h+1,[]).append((N,-1))
    active={};prev=None
    for pos,changes in sorted(events.items()):
        if prev is not None and prev<pos and active:yield prev,pos-1,tuple(sorted(active))
        for N,d in changes:
            active[N]=active.get(N,0)+d
            if not active[N]:del active[N]
        prev=pos
    assert not active

@lru_cache(maxsize=16384)
def prefix(W,r,g,T):
    out=[0]
    for k in range(W):
        p=(r+g*k)%W
        out.append(out[-1]+int(gcd(p,W)==1 and any(gcd(N-p,W)==1 for N in T)))
    return tuple(out)

def count_period(l,h,pre):
    W=len(pre)-1
    def F(n):
        q,r=divmod(n,W);return q*pre[-1]+pre[r]
    return F(h+1)-F(l)

def solve(T,r,g,t,P):
    A,B=T[0],T[-1];ss=list(segments(A,B,r,g,T,t));spacing=max(0,(B//2-1-r)//g-(-((r-max(3,A//2+1))//g))+1)
    counts=[];exceptions=[];actual=set();bad=set()
    for l,h,Ts in ss:
        for k in range(l,h+1):
            p=r+g*k
            if P[p] and any(P[N-p] for N in Ts):actual.add(p)
    for W in WHEELS:
        regular=sum(count_period(l,h,prefix(W,r%W,g%W,tuple(sorted({N%W for N in Ts})))) for l,h,Ts in ss)
        candidates={p for ell in FACTORS if W%ell==0 for p in (ell,*(N-ell for N in T)) if p%g==r and A<2*p<B and p>=3}
        add=set()
        for p in candidates:
            k=(p-r)//g
            for l,h,Ts in ss:
                if l<=k<=h:
                    if P[p] and any(P[N-p] for N in Ts) and not (gcd(p,W)==1 and any(gcd(N-p,W)==1 for N in Ts)):add.add(p)
                    break
        counts.append(regular+len(add));exceptions.append(len(add))
    assert spacing>=counts[0] and all(x>=y for x,y in zip(counts,counts[1:])) and counts[-1]>=len(actual)
    if t>=0:
        # Same-side edges have a central endpoint. Enumerate via central actual vertices.
        for p in actual:
            for N in T:
                q=N-p
                if q>=3 and q!=p and P[q] and ((p<=t)==(q<=t)):
                    bad.add(tuple(sorted((p,q))))
        assert all(any(v in actual for v in edge) for edge in bad)
    return spacing,len(actual),len(bad),*counts,*exceptions

def fixtures(P):
    H=[N for N in range(16,len(P),2) if not P[N-1] and not P[N//2]];rng=random.Random(1004000);F=[];seen=set()
    def add(T):
        T=tuple(sorted(set(T)))
        if len(T)>=2 and T not in seen:seen.add(T);F.append(T)
    for T in ((16,56,66),(16,40,50),(16,26),(16,36,56),(28,40,52),(16,28,40),(22,34,46),(46,56,66)): 
        if all(N in H for N in T):add(T)
    for upper,count,widths in ((250,250,(12,24,48,100)),(20000,400,(12,24,60,120)),(200000,350,(24,80,160,400))):
        start=len(F);attempts=0
        while len(F)-start<count:
            attempts+=1;assert attempts<100000
            A=rng.choice(H[:bisect_left(H,upper)]);D=rng.choice(widths);window=H[bisect_left(H,A):bisect_left(H,min(A+D+1,upper+1))]
            if len(window)>=2:add(rng.sample(window,rng.randint(2,min(6,len(window)))))
    return F

def main():
    P=sieve(200400);F=fixtures(P);base=Path(__file__).parent
    data=''.join(' '.join(map(str,(i,len(T),*T)))+'\n' for i,T in enumerate(F));
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'wheel';subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(base/'wheel_reference.cpp'),'-o',str(exe)],check=True,timeout=30)
        out=subprocess.run([str(exe)],input=data,text=True,capture_output=True,check=True,timeout=45).stdout
    ref=iter(out.splitlines());rows=0;blocks=0;improved=0;bad_improved=0;zero_bound=0;exceptions=0;max_spacing=0;max_actual=0;sums=[0]*5;actual_sum=0;best=None;better_than_active=0;no_self=0;threshold_sum=0;threshold_actual_sum=0
    for i,T in enumerate(F):
        A,B=T[0],T[-1];g=gcd(*(N-A for N in T[1:]));rs=[r for r in range(1,g,2) if (2*r-A)%g==0];no_self+=not rs
        for r in rs:
            blocks+=1;results={}
            for t in sorted({-1,A//2,(A+B)//4,B//2}):
                got=solve(T,r,g,t,P);line=next(ref);expected=tuple(map(int,line.split()));assert (i,r,t,*got)==expected,(T,r,t,got,expected)
                rows+=1;results[t]=got;exceptions+=sum(got[8:]);zero_bound+=got[7]==0
            row=results[-1];spacing,actual=row[:2];max_spacing=max(max_spacing,spacing);max_actual=max(max_actual,actual);actual_sum+=actual
            sums=[x+y for x,y in zip(sums,row[3:8])];improved+=row[7]<spacing
            threshold=min((v[7],t,v[1]) for t,v in results.items() if t>=0);bad_improved+=threshold[0]<row[7];better_than_active+=threshold[2]<actual
            threshold_sum+=threshold[0];threshold_actual_sum+=threshold[2]
            reduction=spacing-threshold[0]
            if best is None or reduction>best[0]:best=(reduction,T,r,g,spacing,row[7],actual,*threshold)
    T=(50,70,78);cycle=(3,67,11,59,19,31,47)
    assert len(set(cycle))==len(cycle)==7 and all(P[p] for p in cycle)
    assert all(p+q in T for p,q in zip(cycle,cycle[1:]+cycle[:1]))
    assert all(not P[N-1] and not P[N//2] for N in T)
    triangle_vertices=((T[0]+T[1]-T[2])//2,(T[0]+T[2]-T[1])//2,(T[1]+T[2]-T[0])//2)
    assert not all(P[p] for p in triangle_vertices)
    edges=sum(1 for N in T for p in range(3,(N-1)//2+1,2) if P[p] and P[N-p])
    assert next(ref)==f'certificate {edges} 0 {len(cycle)}'
    assert next(ref,None) is None
    print('distinct_H_families',len(F),'no_self_residue_families',no_self,'self_blocks',blocks,'comparison_rows',rows)
    print('active_bound_sums_by_wheel',*sums,'actual_active_sum',actual_sum,'strict_spacing_improvements',improved,'max_spacing',max_spacing,'max_actual',max_actual)
    print('threshold_strict_wheel_improvements',bad_improved,'threshold_actual_smaller_than_active',better_than_active,'zero_bound_rows',zero_bound,'exception_additions_across_wheels_rows',exceptions)
    print('best_reduction',best)
    print('selected_threshold_bound_sum',threshold_sum,'selected_threshold_actual_sum',threshold_actual_sum)
    print('triangle_free_certificate',T,'cycle',cycle,'edge_count',edges,'triangle_vertices',triangle_vertices)
    print('row_sha256',hashlib.sha256(out.encode()).hexdigest())
    print('PASS: periodic clipped unions, direct trial division, exact exceptions and same-side deletion')
if __name__=='__main__':main()
