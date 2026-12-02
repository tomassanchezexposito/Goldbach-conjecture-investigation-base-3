"""Central-strip conditioning/min-cut vs folded-order independent-set DP."""
from itertools import combinations
from math import gcd,isqrt
from pathlib import Path
import hashlib,random,subprocess,tempfile
import networkx as nx

def primes(limit):
    a=bytearray(b'\1')*(limit+1);a[:2]=b'\0\0'
    for p in range(2,isqrt(limit)+1):
        if a[p]:a[p*p::p]=b'\0'*((limit-p*p)//p+1)
    return [p for p in range(3,limit+1,2) if a[p]]

def graph(S,T):
    G=nx.Graph();G.add_nodes_from(S);ss=set(S)
    G.add_edges_from((p,N-p) for p in S for N in T if p<N-p and N-p in ss)
    return G

def cut_cover(G,L,w):
    L=set(L);R=set(G)-L;F=nx.DiGraph();s='s';t='t';F.add_nodes_from([s,t]);M=1+sum(w[v] for v in G)
    F.add_edges_from((s,v,{'capacity':w[v]}) for v in L)
    F.add_edges_from((v,t,{'capacity':w[v]}) for v in R)
    for u,v in G.edges():
        if u not in L:u,v=v,u
        assert u in L and v in R;F.add_edge(u,v,capacity=M)
    val,(A,B)=nx.minimum_cut(F,s,t,flow_func=nx.algorithms.flow.edmonds_karp)
    C=(L&B)|(R&A);assert val==sum(w[v] for v in C)
    assert all(u in C or v in C for u,v in G.edges())
    return C

def core_cover(G,C,L,w):
    C=sorted(C);CS=set(C);best=set(G);bestcost=sum(w[v] for v in G)
    for mask in range(1<<len(C)):
        K={v for i,v in enumerate(C) if mask>>i&1}
        if any(u in K and v in K for u,v in G.edges()):continue
        forced={v for u in K for v in G[u]}-CS
        D=(CS-K)|forced
        R=G.subgraph(set(G)-CS-forced)
        cand=D|cut_cover(R,L&set(R),w);cost=sum(w[v] for v in cand)
        assert all(u in cand or v in cand for u,v in G.edges())
        if cost<bestcost:best,bestcost=cand,cost
    return bestcost

def solve(S,T):
    G=graph(S,T);a,b=T[0],T[-1];g=gcd(*(N-a for N in T[1:]));assert g>0
    groups={}
    for p in S:
        r=p%g;groups.setdefault(min(r,(a-r)%g),[]).append(p)
    unit=dict.fromkeys(S,1);w={p:1+p%7 for p in S};tau=weighted=coremax=selfwidth=0
    for r,V in groups.items():
        H=G.subgraph(V);selforbit=r==(a-r)%g
        if not selforbit:
            L={v for v in V if v%g==r};C=set()
        else:
            L={v for v in V if 2*v<=a};C={v for v in V if a<2*v<b and H.degree(v)}
            assert len(C)<=(b-a+2*g-1)//(2*g)
            coremax=max(coremax,len(C))
            order=sorted(V,key=lambda p:(abs(4*p-a-b),p));pos={v:i for i,v in enumerate(order)}
            width=max((abs(pos[u]-pos[v]) for u,v in H.edges()),default=0)
            assert width<=2*((b-a)//(2*g))+1
            selfwidth=max(selfwidth,width)
        tau+=core_cover(H,C,L,unit);weighted+=core_cover(H,C,L,w)
    order=sorted(S,key=lambda p:(abs(4*p-a-b),p));pos={v:i for i,v in enumerate(order)}
    width=max((abs(pos[u]-pos[v]) for u,v in G.edges()),default=0)
    return (G.number_of_edges(),tau,weighted,width),coremax,selfwidth

def main():
    rng=random.Random(1003);V=list(range(3,23,2));F=[]
    for _ in range(360):
        S=tuple(v for v in V if rng.randrange(2));T=tuple(sorted(rng.sample(range(8,43,2),rng.randint(2,5))));F.append((S,T,False))
    P=set(primes(110));H=[N for N in range(16,111,2) if N-1 not in P and N//2 not in P]
    for T in rng.sample(list(combinations(H,3)),60):
        if len(primes(T[-1]-3))<=20:F.append((tuple(primes(T[-1]-3)),T,True))
    P=set(primes(10200));H=[N for N in range(1000,10200,2) if N-1 not in P and N//2 not in P]
    for base in (1000,2000,4000,8000,10000):
        for spread in (8,16,24):
            T=tuple(N for N in H if base<=N<=base+spread)
            if len(T)>=2:F.append((tuple(primes(T[-1]-3)),T,True))
    data=''.join(' '.join(map(str,(len(S),len(T),int(a),*S,*T)))+'\n' for S,T,a in F)
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'fold';subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(Path(__file__).with_name('fold_reference.cpp')),'-o',str(exe)],check=True,timeout=30)
        out=subprocess.run([str(exe)],input=data,text=True,capture_output=True,check=True,timeout=60).stdout
    rows=out.splitlines();assert len(rows)==len(F);maxcore=maxwidth=maxself=0
    for (S,T,a),row in zip(F,rows):
        got,c,w=solve(S,T);assert got==tuple(map(int,row.split())),(S,T,got,row)
        maxcore=max(maxcore,c);maxwidth=max(maxwidth,got[3]);maxself=max(maxself,w)
    print('fixtures',len(F),'abstract',sum(not a for _,_,a in F),'actual',sum(a for _,_,a in F),'large_actual',sum(a and T[-1]>=1000 for _,T,a in F))
    print('largest_support',max(len(S) for S,_,_ in F),'max_active_core',maxcore,'max_fold_width',maxwidth,'max_self_fold_width',maxself)
    print('row_sha256',hashlib.sha256(out.encode()).hexdigest())
    print('PASS: exact core cuts vs folded-order DP; exhaustive third check on supports <=12')
if __name__=='__main__':main()
