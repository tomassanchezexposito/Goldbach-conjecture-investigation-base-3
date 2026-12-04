"""Windowed canonical distinct pairs; middle-channel overlap vs direct C++ reflection.
All arithmetic exact. Byte totals refer to padded product buffers, not process RSS.
"""
from bisect import bisect_left
from collections import Counter
from itertools import combinations_with_replacement, product
from math import isqrt, comb
from pathlib import Path
import hashlib, random, subprocess, tempfile


def spf(n):
    a=[0]*(n+1)
    for p in range(3,isqrt(n)+1,2):
        if a[p]==0:
            for k in range(p*p,n+1,2*p):
                if a[k]==0:a[k]=p
    return a


def packed(A,C,m,t0,t1,compressed):
    n,r=len(A),len(C);D=n+r-1
    assert 0<=t0<=t1<D
    # Keep both input encodings injective, isolate only requested middle coefficients.
    d=max(n,r,t1+1,D-t0) if compressed else D
    assert max(n,r)<=d<=D
    width=(min(n,r).bit_length()+7)//8
    X=bytearray(width*(d*(m-1)+n));Y=bytearray(width*(d*m*(m-1)+r))
    for a,i in enumerate(A):
        if i>=0:X[width*(d*i+a)]=1
    for b,j in enumerate(C):
        if j>=0:Y[width*(d*m*j+b)]=1
    raw=(int.from_bytes(X,'little')*int.from_bytes(Y,'little')).to_bytes(width*(d*(m*m-1)+D),'little')
    def cell(t,i,j):
        z=width*(d*(i+m*j)+t)
        return int.from_bytes(raw[z:z+width],'little')
    return cell,len(raw),width*D*m*m,d


def solve(c,m,u,v,B,compressed=True):
    L=len(c);w=v-u+1;ps=list(combinations_with_replacement(range(m),2));ix={p:i for i,p in enumerate(ps)}
    rows=[[0]*len(ps) for _ in range(w)]
    stats=Counter();stats['max_accumulator_cells']=w*len(ps)
    # The canonical smaller endpoint can never lie outside this range.
    # Core: 2a<u. Fringe: u<=2a<v. Bounds clip to actual support.
    end=min(L-1,(u-1)//2)
    for l in range(0,end+1,B):
        h=min(end,l+B-1);r=max(0,u-h);q=min(L-1,v-l)
        if r>q:continue
        n=h-l+1;R=q-r+1;D=n+R-1
        t0=max(0,u-l-r);t1=min(D-1,v-l-r)
        if t0>t1:continue
        cell,size,full,d=packed(c[l:h+1],c[r:q+1],m,t0,t1,compressed)
        assert R<=n+w-1
        assert d<=n+w-1 or not compressed
        stats['products']+=1;stats['compressed_products']+=d<D
        stats['bytes']+=size;stats['full_bytes']+=full
        stats['max_product_bytes']=max(stats['max_product_bytes'],size)
        stats['max_full_tile_bytes']=max(stats['max_full_tile_bytes'],full)
        for t in range(t0,t1+1):
            row=rows[t+l+r-u]
            for i in range(m):
                for j in range(m):
                    row[ix[min(i,j),max(i,j)]]+=cell(t,i,j)
    for a in range(max(0,(u+1)//2),min(L-1,(v-1)//2)+1):
        stats['fringe_positions']+=1
        if c[a]<0:continue
        for s in range(max(u,2*a+1),min(v,a+L-1)+1):
            b=s-a;stats['fringe_attempts']+=1
            assert a<b<L
            if c[b]>=0:rows[s-u][ix[min(c[a],c[b]),max(c[a],c[b])]]+=1
    assert stats['fringe_positions']<=w//2
    # Padded global product for an entire length-L input, as in K2400.1.
    stats['global_padded_bytes']=((L.bit_length()+7)//8)*(2*L-1)*m*m
    return rows,stats


def mask_reference(c,m,u,v):
    L=len(c);masks=[sum(1<<a for a,z in enumerate(c) if z==i) for i in range(m)]
    rev=[sum(1<<(L-1-a) for a,z in enumerate(c) if z==i) for i in range(m)]
    rows=[]
    for s in range(u,v+1):
        shift=s-L+1;other=[x<<shift if shift>=0 else x>>(-shift) for x in rev];row=[]
        for i,j in combinations_with_replacement(range(m),2):
            n=(masks[i]&other[j]).bit_count()
            if i==j:
                diag=int(s%2==0 and c[s//2]==i);assert (n-diag)%2==0;n=(n-diag)//2
            row.append(n)
        rows.append(row)
    return rows


def main():
    rng=random.Random(30014000);cases=[]
    # All supports with length 3, absence + 3 labels, all 15 target intervals.
    for c in product(range(-1,3),repeat=3):
        for u in range(5):
            for v in range(u,5):cases.append((list(c),3,u,v,rng.randint(1,4),None))
    for _ in range(180):
        L=rng.randint(1,100);m=rng.randint(2,7);u=rng.randrange(2*L-1);v=rng.randint(u,2*L-2)
        c=[rng.randrange(-1,m) for _ in range(L)];cases.append((c,m,u,v,rng.randint(1,32),None))
    # Arithmetic input: distinct narrow windows near low/middle/high targets and truncated tails.
    S=spf(100003);specs=[(257,(3,5)),(1024,(3,5,7)),(8192,(3,5,7,11)),(50000,(3,5,7,11))]
    for L,cut in specs:
        m=len(cut)+2;c=[bisect_left(cut,S[n]) if S[n] else m-1 for n in range(3,2*L+2,2)]
        win=[(0,0),(max(0,L//3-4),L//3+8),(L-17,L+15),(2*L-29,2*L-2)]
        for u,v in win:
            for B in (17,128,512):cases.append((c,m,u,v,B,cut))
    data=''.join(' '.join(map(str,(len(c),m,int(cut is not None),u,v,*(cut if cut is not None else c))))+'\n' for c,m,u,v,B,cut in cases)
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'reference';subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(Path(__file__).with_name('window_reference.cpp')),'-o',str(exe)],check=True,timeout=30)
        out=subprocess.run([str(exe)],input=data,text=True,capture_output=True,check=True,timeout=60).stdout
    ref=iter(out.splitlines());tot=Counter();actual=Counter();rows=cells=H_instances=zero=0;H_targets=set();actual_windows=set();recombined=0
    maxcase=None;maxratio=0;fullcase=None;fullratio=0;full_rows=tail_rows=0
    for c,m,u,v,B,cut in cases:
        got,stats=solve(c,m,u,v,B);full,st=solve(c,m,u,v,B,False)
        assert got==full==mask_reference(c,m,u,v),(len(c),u,v,B)
        assert stats['full_bytes']==st['bytes']
        assert stats['bytes']<=stats['full_bytes']
        for s,row in zip(range(u,v+1),got):
            assert row==list(map(int,next(ref).split())),(len(c),s,B)
            rows+=1;cells+=len(row)
            if cut is not None:
                full_rows+=s<=len(c)-1;tail_rows+=s>len(c)-1
            if cut is not None and s<=len(c)-1:
                N=6+2*s;half=N//2
                # N>=16, genuine compositeness of both N-1 and N/2 (including even).
                if N>=16 and S[N-1] and ((half%2==0 and half>2) or (half%2==1 and S[half])):
                    H_instances+=1;H_targets.add(N);zero+=row[-1]==0
        # Partition every small interval at its midpoint, then concatenate the results.
        if cut is None and v>u:
            mid=(u+v)//2
            first,_=solve(c,m,u,mid,B);second,_=solve(c,m,mid+1,v,B)
            assert first+second==got;recombined+=1
        tot.update({k:v for k,v in stats.items() if not k.startswith('max_')})
        if cut is not None:
            actual_windows.add((len(c),u,v));actual.update({k:v for k,v in stats.items() if not k.startswith('max_')})
            actual['max_product_bytes']=max(actual['max_product_bytes'],stats['max_product_bytes'])
            actual['max_full_tile_bytes']=max(actual['max_full_tile_bytes'],stats['max_full_tile_bytes'])
            if stats['max_product_bytes']>0:
                ratio=stats['global_padded_bytes']/stats['max_product_bytes']
                if ratio>maxratio:maxratio=ratio;maxcase=(len(c),m,u,v,B,stats['global_padded_bytes'],stats['max_product_bytes'])
                if v<=len(c)-1 and ratio>fullratio:fullratio=ratio;fullcase=(len(c),m,u,v,B,stats['global_padded_bytes'],stats['max_product_bytes'])
    assert next(ref,None) is None
    # Explicit actual collision in unguarded target-width-only packing. u=v=5 (N=16),
    # A indices 0..2, right indices 3..5: odd numbers (3,5,7) and (9,11,13).
    # Prime label 1, composite label 0. Stride 1 aliases other cells into queried ones.
    A=[1,1,1];C=[0,1,1];m=2;bad=Counter();true=Counter();stride=1
    for a,i in enumerate(A):
        for b,j in enumerate(C):bad[stride*(i+m*j)+a+b]+=1;true[i,j,a+b]+=1
    mismatches=[(i,j,true[i,j,2],bad[stride*(i+m*j)+2]) for i in range(m) for j in range(m) if true[i,j,2]!=bad[stride*(i+m*j)+2]]
    assert mismatches
    # Test sharpness of the uniform guard for all n,r<=6 and all query intervals.
    # Enumerate geometrical collisions independently of the guard formula. For every
    # unsafe stride exhibit a one-pair labelled support that contaminates a queried digit.
    guard_cases=unsafe_cases=0
    for n,r in product(range(1,7),repeat=2):
        D=n+r-1
        for t0 in range(D):
            for t1 in range(t0,D):
                dmin=max(n,r,t1+1,D-t0)
                for d in range(max(n,r),D+1):
                    # For m=2, all four ordered label channels are attainable independently.
                    collisions=[(k,t,kp,tp) for k in range(4) for t in range(t0,t1+1)
                                for kp in range(4) if kp!=k for tp in range(D)
                                if k*d+t==kp*d+tp]
                    assert (not collisions)==(d>=dmin);guard_cases+=1
                    if collisions:
                        k,t,kp,tp=collisions[0];aa=max(0,tp-r+1);bb=tp-aa
                        assert aa<n and bb<r
                        left=[-1]*n;right=[-1]*r;left[aa]=kp%2;right[bb]=kp//2
                        # Single-pair exponents, no carry possible, wrong queried digit 1.
                        X=2**(d*left[aa]+aa);Y=2**(d*2*right[bb]+bb)
                        assert ((X*Y)>>(d*k+t))&1==1
                        assert (left[aa]+2*right[bb],aa+bb)!=(k,t);unsafe_cases+=1
    # Overlap-add should reconstruct a full small spectrum with no loss of endpoints.
    checksum_cases=0
    for L in range(1,25):
        c=[rng.randrange(-1,4) for _ in range(L)];n=0
        for u in range(0,2*L-1,5):
            rows1,_=solve(c,4,u,min(2*L-2,u+4),3);n+=sum(map(sum,rows1))
        assert n==comb(sum(x>=0 for x in c),2);checksum_cases+=1
    print('fixtures',len(cases),'abstract',len(cases)-len(specs)*12,'actual_instances',len(specs)*12,'actual_distinct_windows',len(actual_windows),'rows',rows,'unordered_cells',cells)
    print('all_products',tot['products'],'all_compressed_products',tot['compressed_products'],'partition_recombinations',recombined,'global_checksum_cases',checksum_cases)
    print('H_instances',H_instances,'distinct_H',len(H_targets),'zero_PP_instances',zero,'max_H',max(H_targets))
    print('actual_products',actual['products'],'actual_compressed_products',actual['compressed_products'],'padded_bytes_compressed',actual['bytes'],'padded_bytes_full_tiles',actual['full_bytes'],'largest_compressed_product',actual['max_product_bytes'],'largest_full_tile',actual['max_full_tile_bytes'])
    print('actual_full_rows',full_rows,'actual_restricted_tail_rows',tail_rows)
    print('largest_reduction_fixture',maxcase,'largest_full_window_fixture',fullcase)
    print('guard_cases',guard_cases,'unsafe_single_pair_certificates',unsafe_cases)
    print('bad_stride_collision_N16',mismatches)
    print('row_sha256',hashlib.sha256(out.encode()).hexdigest())
    print('PASS: guarded window packing, full-stride comparison, independent C++ and reflected masks, partitions and checksum')
if __name__=='__main__':main()
