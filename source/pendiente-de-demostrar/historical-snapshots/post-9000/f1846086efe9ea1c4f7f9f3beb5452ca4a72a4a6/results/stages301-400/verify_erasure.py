"""Exact path law vs independent C++ enumeration; modified support only."""
from collections import defaultdict, Counter
from fractions import Fraction
from hashlib import sha256
from math import isqrt, prod
from pathlib import Path
import csv, subprocess, tempfile
import numpy as np
ROOT=Path(__file__).parent

def edges(s,n):
    return [(v,n-v) for v in s if v<n-v and n-v in s]

def path_law(s,a,b):
    A,B=edges(s,a),edges(s,b)
    adj=defaultdict(list)
    for colour,ee in enumerate((A,B)):
        for u,v in ee:
            adj[u].append((v,colour));adj[v].append((u,colour))
    seen=set();ways=1;minimum=maximum=bb=0;types=Counter()
    for v in sorted(adj):
        if len(adj[v])!=1 or v in seen:continue
        cur=v;prev=None;colours=[];seen.add(v)
        while True:
            nex=[(w,c) for w,c in adj[cur] if w!=prev]
            if not nex:break
            assert len(nex)==1
            w,c=nex[0];assert w not in seen;seen.add(w);colours.append(c);prev,cur=cur,w
        assert all(x!=y for x,y in zip(colours,colours[1:]))
        k=colours.count(1);m=colours.count(0);t=colours[0]+colours[-1];types[t]+=1
        if t==0:assert m==k+1;ways*=k+2
        elif t==1:assert m==k;ways*=1
        else:assert m==k-1;ways=0;minimum+=1;bb+=1
        maximum+=(k+1)//2
    assert seen==set(adj)
    assert ways*4**len(B)<=3**len(B)*2**len(A)
    return (len(A),len(B),ways,minimum,maximum,len(A)+bb),types

def sieve(x):
    p=np.ones(x+1,dtype=bool);p[:2]=False
    for n in range(2,isqrt(x)+1):
        if p[n]:p[n*n::n]=False
    return p

with tempfile.TemporaryDirectory() as td:
    exe=Path(td)/'reference'
    subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(ROOT/'erasure_reference.cpp'),'-o',str(exe)],check=True)
    raw=subprocess.check_output([str(exe)],timeout=70)
P=sieve(40000);prime_set=set(map(int,np.flatnonzero(P[:181]))) - {2};ps=np.flatnonzero(P);ps=ps[ps>2]
counts=Counter();types=Counter();hole_stats=defaultdict(list);deletions={};qcache={}
for a in (56,100,1000,10000,20000):
    aa=ps[ps<a//2];D=a-aa[P[a-aa]];Q=P.copy();Q[D]=False
    deletions[a]=len(D);qcache[a]=Q
expected_f=iter([(mask,a,b) for mask in range(256) for a in range(8,33,2) for b in range(8,33,2) if a!=b]+[(-1,a,b) for a in range(8,161,2) if not P[a-1] and not P[a//2] for b in range(8,181,2) if a!=b])
expected_i=iter((a,n) for a in (56,100,1000,10000,20000) for n in range(8,2*a+1,2) if not P[n-1] and not P[n//2])
for row in csv.reader(raw.decode().splitlines()):
    if row[0]=='F':
        tag,a,b,*values=map(int,row[1:]);assert (tag,a,b)==next(expected_f)
        s=prime_set if tag==-1 else {3+2*i for i in range(8) if tag>>i&1}
        expect,t=path_law(s,a,b);assert tuple(values[:5])==expect[:5]
        if tag>=0:assert values[5]==expect[5]
        else:assert values[5]==-1
        counts['prime' if tag==-1 else 'abstract']+=1;types.update(t)
        counts['forced']+=int(expect[3]>0);counts['zero_possible']+=int(expect[2]>0)
    else:
        assert row[0]=='I';a,n,old,new=map(int,row[1:]);assert (a,n)==next(expected_i)
        p=ps[ps<n//2];Q=qcache[a];expected=(int(P[n-p].sum()),int((Q[p]&Q[n-p]).sum()))
        assert (old,new)==expected and new>=old-deletions[a]
        hole_stats[a].append((n,old,new));counts['isolation_rows']+=1
assert next(expected_f,None) is None and next(expected_i,None) is None
print('row_SHA256',sha256(raw).hexdigest(),'abstract',counts['abstract'],'prime',counts['prime'],'isolation_rows',counts['isolation_rows'])
print('component_types_AA_AB_BB',*[types[t] for t in (0,1,2)],'forced_survival_fixtures',counts['forced'],'zero_possible_fixtures',counts['zero_possible'])
for a,rows in hole_stats.items():
    initial=[n for n,old,new in rows if old==0];created=[n for n,old,new in rows if old>0 and new==0]
    assert not initial and created==[a]
    print('anchor',a,'deleted',deletions[a],'H_targets',len(rows),'original_zeros',len(initial),'new_zeros',created,'minimum_other_R',min(new for n,old,new in rows if n!=a))
# Exact conditional-expectation selector for a smaller finite rich family.
# Full orientation enumeration is used here as an independent existence/algorithm check.
s=prime_set;a=120;A=edges(s,a);family=[b for b in range(8,181,2) if b!=a and not P[b-1] and not P[b//2] and len(edges(s,b))>=8]
Bs={b:edges(s,b) for b in family};bounds=sum((Fraction(path_law(s,a,b)[0][2],2**len(A)) for b in family),Fraction(0))
assert bounds<1
scores=[]
for u in range(2**len(A)):
    D={edge[(u>>i)&1] for i,edge in enumerate(A)}
    scores.append(sum(all(v in D or w in D for v,w in ee) for ee in Bs.values()))
assert Fraction(sum(scores),len(scores))==bounds
active=list(range(len(scores)));prefix=[]
for i in range(len(A)):
    groups=[[u for u in active if (u>>i)&1==j] for j in (0,1)]
    means=[Fraction(sum(scores[u] for u in g),len(g)) for g in groups]
    j=min(range(2),key=means.__getitem__);active=groups[j];prefix.append(j)
assert len(active)==1 and scores[active[0]]==0
print('conditional_expectation_anchor',a,'family_size',len(family),'expected_holes',str(bounds),'final_holes',scores[active[0]],'orientation', ''.join(map(str,prefix)))
print('PASS: exact finite path law, cover, modified-support isolation and conditional expectations')
