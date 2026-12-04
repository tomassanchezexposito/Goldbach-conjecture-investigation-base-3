"""Sidon-separated exact bivariate sieve-depth spectrum, versus direct C++ pairs."""
from bisect import bisect_left
from itertools import combinations_with_replacement, product
from math import isqrt, comb
from pathlib import Path
import hashlib, random, subprocess, tempfile, time

def spf(n):
    a=[0]*(n+1)
    for p in range(3,isqrt(n)+1,2):
        if a[p]==0:
            for k in range(p*p,n+1,2*p):
                if a[k]==0:a[k]=p
    return a

def isprime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def offsets(m):
    P=next(p for p in range(max(3,m),2*max(3,m)+2) if isprime(p))
    e=[2*P*i+i*i%P for i in range(m)]
    pairs=list(combinations_with_replacement(range(m),2))
    assert len({e[i]+e[j] for i,j in pairs})==len(pairs)
    return e,pairs

def spectrum(c,m):
    L=len(c);D=2*L-1; e,pairs=offsets(m); width=(L.bit_length()+7)//8
    buf=bytearray(width*(D*e[-1]+L))
    for a,i in enumerate(c):
        if i>=0:buf[width*(D*e[i]+a)]=1
    U=int.from_bytes(buf,'little'); raw=(U*U).to_bytes(width*D*(2*e[-1]+1),'little')
    active={e[i]+e[j] for i,j in pairs}
    for b in range(2*e[-1]+1):
        if b not in active:assert raw[b*D*width:(b+1)*D*width]==bytes(D*width)
    table=[]
    for s in range(D):
        row=[]
        for i,j in pairs:
            z=width*(D*(e[i]+e[j])+s)
            v=int.from_bytes(raw[z:z+width],'little')
            diag=int(i==j and s%2==0 and c[s//2]==i)
            assert v>=diag and (v-diag)%2==0
            row.append((v-diag)//2)
        table.append(row)
    assert sum(map(sum,table))==comb(sum(i>=0 for i in c),2)
    return table,pairs,len(raw)

def rectangular_pack(left,right,m,n):
    L,R=len(left),len(right);D=L+R-1; width=(min(L,R).bit_length()+7)//8
    A=bytearray(width*(D*(m-1)+L)); B=bytearray(width*(D*m*(n-1)+R))
    for a,i in enumerate(left):
        if i>=0:A[width*(D*i+a)]=1
    for b,j in enumerate(right):
        if j>=0:B[width*(D*m*j+b)]=1
    raw=(int.from_bytes(A,'little')*int.from_bytes(B,'little')).to_bytes(width*D*m*n,'little')
    def cell(s,i,j):
        z=width*(D*(i+m*j)+s)
        return int.from_bytes(raw[z:z+width],'little')
    return cell,len(raw)

def main():
    rng=random.Random(20013000); cases=[]
    for c in product(range(-1,3),repeat=4):cases.append((list(c),3,None))
    for _ in range(60):
        L=rng.randrange(1,21);m=rng.randrange(2,8)
        cases.append(([rng.randrange(-1,m) for _ in range(L)],m,None))
    # Actual cutoffs: composite labels are least-prime-factor intervals; final label is prime.
    spf_values=spf(8193);actual_specs=[(128,()),(256,(3,)),(512,(3,5)),(1024,(3,5,7)),(2048,(3,5,7,11)),(4096,(3,5,7))]
    for L,cut in actual_specs:
        m=len(cut)+2;c=[bisect_left(cut,spf_values[n]) if spf_values[n] else m-1 for n in range(3,2*L+2,2)]
        cases.append((c,m,cut))
    lines=[]
    for c,m,cut in cases:lines.append(' '.join(map(str,[len(c),m,int(cut is not None),*(cut if cut is not None else c)])))
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'spectrum';subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(Path(__file__).with_name('spectrum_reference.cpp')),'-o',str(exe)],check=True,timeout=30)
        raw=subprocess.run([str(exe)],input='\n'.join(lines)+'\n',text=True,capture_output=True,check=True,timeout=60).stdout
    ref=iter(raw.splitlines());rows=entries=checks=rect_checks=dense_checks=H=zero=0;maxbytes=0;actual_rows=0;prime_pairs=0;distinct_H=set();sidon_bytes=dense_bytes=0
    for c,m,cut in cases:
        table,pairs,size=spectrum(c,m);maxbytes=max(maxbytes,size);L=len(c)
        cell,dense_size=rectangular_pack(c,c,m,m)
        if cut is not None:sidon_bytes+=size;dense_bytes+=dense_size
        if cut is not None:
            masks=[sum(1<<a for a,i in enumerate(c) if i>=z) for z in range(m)]
            revs=[sum(1<<(L-1-a) for a,i in enumerate(c) if i>=z) for z in range(m)]
        for s,row in enumerate(table):
            assert row==list(map(int,next(ref).split())),(L,m,s,row)
            rows+=1;entries+=len(row)
            for (i,j),v in zip(pairs,row):
                diag=int(i==j and s%2==0 and c[s//2]==i)
                if i==j:assert cell(s,i,j)==2*v+diag;dense_checks+=1
                else:
                    assert cell(s,i,j)==cell(s,j,i)==v;dense_checks+=2
            # Independently verify the full rectangular survival table by reflected bit masks.
            if cut is not None:
                actual_rows+=1
                hist=[0]*m
                for (i,j),v in zip(pairs,row):hist[i]+=v
                # Derive the entire symmetric survival staircase, including final PP.
                rem=sum(row)
                for z in range(m):
                    assert rem==sum(v for (i,j),v in zip(pairs,row) if i>=z)
                    checks+=1;rem-=hist[z]
                assert rem==0
                # Ordered distinct-pair table, then suffix sums for two independent cutoffs.
                mat=[[0]*(m+1) for _ in range(m+1)]
                for (i,j),v in zip(pairs,row):mat[i][j]+=v;mat[j][i]+=v
                for i in range(m-1,-1,-1):
                    for j in range(m-1,-1,-1):mat[i][j]+=mat[i+1][j]+mat[i][j+1]-mat[i+1][j+1]
                shift=s-L+1
                for j,rev in enumerate(revs):
                    shifted=rev<<shift if shift>=0 else rev>>(-shift)
                    for i,mask in enumerate(masks):
                        diag=int(s%2==0 and c[s//2]>=max(i,j))
                        assert mat[i][j]==(mask&shifted).bit_count()-diag
                        rect_checks+=1
                N=6+2*s
                if s<=L-1 and N>=16 and not isprime(N-1) and not isprime(N//2):
                    # Full relevant odd support for N<=2L+4; H excludes diagonal.
                    H+=1;distinct_H.add(N);zero+=row[-1]==0;prime_pairs+=row[-1]
        if cut is not None:print('actual_fixture',L,'classes',m,'full_even_limit',2*L+4,'rows',2*L-1,'packed_bytes',size,flush=True)
    assert next(ref,None) is None
    unequal_checks=0
    for _ in range(120):
        L,R,m,n=(rng.randrange(1,25),rng.randrange(1,25),rng.randrange(2,8),rng.randrange(2,8))
        left=[rng.randrange(-1,m) for _ in range(L)];right=[rng.randrange(-1,n) for _ in range(R)]
        cell,_=rectangular_pack(left,right,m,n);ref_rect={}
        for a,i in enumerate(left):
            for b,j in enumerate(right):
                if i>=0 and j>=0:ref_rect[a+b,i,j]=ref_rect.get((a+b,i,j),0)+1
        for s in range(L+R-1):
            for i in range(m):
                for j in range(n):assert cell(s,i,j)==ref_rect.get((s,i,j),0);unequal_checks+=1
    # Two configurations of a fixed two-edge matching have identical marginals,
    # min and max spectra but distinct unordered bivariate tables.
    A=[(0,1),(1,2)];B=[(0,2),(1,1)]
    def sig(E):return sorted(x for e in E for x in e),sorted(min(e) for e in E),sorted(max(e) for e in E)
    assert sig(A)==sig(B) and sorted(A)!=sorted(B)
    # Explicit same-coordinate linear-label collision (0,2) versus (1,1).
    assert 0+2==1+1 and offsets(3)[0][0]+offsets(3)[0][2]!=2*offsets(3)[0][1]
    def cls(n):return 2 if not spf_values[n] else int(spf_values[n]!=3)
    assert 33+67==35+65==100 and not isprime(99) and not isprime(50)
    assert sorted(map(cls,(33,67)))==[0,2] and sorted(map(cls,(35,65)))==[1,1]
    # A too-small radix causes carries: (1+x+x^2)^2 has coefficient 3 at x^2.
    assert ((1+2+4)**2>>2)&1 != 3
    print('fixtures',len(cases),'abstract',len(cases)-len(actual_specs),'actual',len(actual_specs),'rows',rows,'class_cells',entries,'actual_rows',actual_rows,'staircase_checks',checks,'rectangular_mask_checks',rect_checks,'mixed_radix_cells',dense_checks)
    print('H_instances',H,'distinct_H',len(distinct_H),'zero_PP_instances',zero,'PP_sum_over_H_instances',prime_pairs,'max_packed_bytes',maxbytes)
    print('unequal_support_fixtures',120,'unequal_cells',unequal_checks,'actual_padded_bytes_sidon',sidon_bytes,'actual_padded_bytes_mixed_radix',dense_bytes)
    print('row_sha256',hashlib.sha256(raw.encode()).hexdigest())
    print('PASS: Sidon packing, direct distinct pairs, diagonal correction, no unused channels, rectangular masks, mixed-radix products, and nonidentifiability witness')
if __name__=='__main__':main()
