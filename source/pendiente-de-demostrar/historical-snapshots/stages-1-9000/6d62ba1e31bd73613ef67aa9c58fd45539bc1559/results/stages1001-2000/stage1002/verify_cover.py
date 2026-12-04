"""Exact residue-orbit decomposition versus independent exhaustive C++ reference."""
from itertools import combinations
from math import gcd,isqrt
from pathlib import Path
import hashlib, random, subprocess, tempfile
import networkx as nx

def prime_list(limit):
    a=bytearray(b'\1')*(limit+1);a[:2]=b'\0\0'
    for p in range(2,isqrt(limit)+1):
        if a[p]:a[p*p::p]=b'\0'*((limit-p*p)//p+1)
    return [p for p in range(3,limit+1,2) if a[p]]

def graph(s,t):
    S=set(s);G=nx.Graph();G.add_nodes_from(s)
    for N in t:
        G.add_edges_from((p,N-p) for p in s if p<N-p and N-p in S)
    return G

def exhaustive_cover(G,w):
    V=[v for v in G if G.degree(v)];edges=list(G.edges());best=sum(w[v] for v in V)
    for mask in range(1<<len(V)):
        C={v for i,v in enumerate(V) if mask>>i&1}
        val=sum(w[v] for v in C)
        if val<best and all(u in C or v in C for u,v in edges):best=val
    return best

def flow_cover(G,L,w):
    L=set(L);R=set(G)-L;F=nx.DiGraph();s='source';t='sink';F.add_nodes_from([s,t]);M=sum(w.values())+1
    for u in L:F.add_edge(s,u,capacity=w[u])
    for v in R:F.add_edge(v,t,capacity=w[v])
    for u,v in G.edges():
        if u not in L:u,v=v,u
        assert u in L and v in R;F.add_edge(u,v,capacity=M)
    val,(A,B)=nx.minimum_cut(F,s,t,flow_func=nx.algorithms.flow.edmonds_karp)
    C=(L&B)|(R&A);assert val==sum(w[v] for v in C)
    assert all(u in C or v in C for u,v in G.edges())
    return val

def solve(s,t,actual):
    G=graph(s,t);a=t[0];g=gcd(*(n-a for n in t[1:]));assert g>0
    groups={}
    for v in s:
        r=v%g;r2=(a-r)%g;groups.setdefault(min(r,r2),[]).append(v)
    assert all(min(u%g,(a-u)%g)==min(v%g,(a-v)%g) for u,v in G.edges())
    tau=weighted=nu=bad=0;paired=0;self_bipartite=True
    for key,vs in groups.items():
        C=G.subgraph(vs);w={v:1+v%5 for v in vs};unit=dict.fromkeys(vs,1)
        if key==(a-key)%g:
            if C.number_of_edges():bad+=1
            self_bipartite &= nx.is_bipartite(C)
            tau+=exhaustive_cover(C,unit);weighted+=exhaustive_cover(C,w)
            if actual and gcd(*t)>2: # may have self residues mod g but graph bipartite by common divisor
                assert nx.is_bipartite(C)
        else:
            paired+=int(bool(C.number_of_edges()));L=[v for v in vs if v%g==key]
            tau+=flow_cover(C,L,unit);weighted+=flow_cover(C,L,w)
        nu+=len(nx.max_weight_matching(C,maxcardinality=True))
    assert nx.is_bipartite(G)==self_bipartite
    assert nu<=tau<=2*nu
    if actual and gcd(*t)>2:
        assert nx.is_bipartite(G) and tau==nu
    triangles=0;S=set(s)
    for A,B,C in combinations(t,3):
        u,v,w=(A+B-C)//2,(A+C-B)//2,(B+C-A)//2
        if u in S and v in S and w in S:triangles+=1
    assert triangles==sum(nx.triangles(G).values())//3
    return (G.number_of_edges(),tau,weighted,nu,triangles),bad,paired

def main():
    rng=random.Random(1002)
    T=sorted(set(rng.sample(list(combinations(range(8,33,2),3)),24)+[(12,24,36),(16,24,32),(10,22,34),(14,26,38),(8,20,32),(16,20,24),(12,18,24),(10,16,22)]))
    V=tuple(range(3,18,2));fixtures=[]
    for mask in range(256):
        s=tuple(v for i,v in enumerate(V) if mask>>i&1)
        fixtures.extend((s,t,False) for t in T)
    P=set(prime_list(66));H=[n for n in range(16,67,2) if n-1 not in P and n//2 not in P]
    allT=list(combinations(H,3));common=[t for t in allT if gcd(*t)>2];mixed=[t for t in allT if gcd(*t)==2]
    actual=sorted(set(rng.sample(common,min(30,len(common)))+rng.sample(mixed,min(50,len(mixed)))+[(16,56,66),(16,40,50)]))
    for t in actual:fixtures.append((tuple(prime_list(t[-1]-3)),t,True))
    data=''.join(' '.join(map(str,(len(s),len(t),int(a),*s,*t)))+'\n' for s,t,a in fixtures)
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'cover';subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(Path(__file__).with_name('cover_reference.cpp')),'-o',str(exe)],check=True,timeout=30)
        output=subprocess.run([str(exe)],input=data,text=True,capture_output=True,check=True,timeout=60).stdout
    rows=output.splitlines();assert len(rows)==len(fixtures);bad=paired=gap=actual_common=triangle_total=0
    for (s,t,a),row in zip(fixtures,rows):
        got,b,p=solve(s,t,a);assert got==tuple(map(int,row.split())),(s,t,got,row)
        bad+=b;paired+=p;gap+=int(got[1]>got[3]);actual_common+=int(a and gcd(*t)>2);triangle_total+=got[4]
    print('abstract',256*len(T),'actual',len(actual),'actual_common_divisor',actual_common,'rows',len(rows))
    print('nonempty_self_orbits',bad,'nonempty_paired_orbits',paired,'strict_cover_matching_gap_fixtures',gap,'triangles',triangle_total)
    t=(16,56,66);s=tuple(prime_list(63));G=graph(s,t);got,_,_=solve(s,t,True)
    assert got==(11,7,22,6,1)
    print('full_prime_counterexample',t,'edges',got[0],'cover',got[1],'weighted_cover',got[2],'matching',got[3],'triangles',got[4])
    print('row_sha256',hashlib.sha256(output.encode()).hexdigest())
    print('PASS: exact residue-orbit covers and independent exhaustive reference')
if __name__=='__main__':main()
