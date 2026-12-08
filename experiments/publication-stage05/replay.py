"""Independent standard-library replay of selected Stage 05 applications.
Not a proof of the wire parser or a performance comparison."""
import bisect, hashlib, math, random, struct, sys
import prmc
def sieve(n):
    a=bytearray(b'\1')*(n+1);a[:2]=b'\0\0'
    for p in range(2,math.isqrt(n)+1):
        if a[p]:
            start=p*p;a[start::p]=b'\0'*((n-start)//p+1)
    return a
def hash32(xs):
    h=hashlib.sha256()
    for x in xs:h.update(struct.pack('<I',x))
    return h.hexdigest()
def main():
    a=sieve(32452919)
    xs=[i for i in range(11,len(a)) if a[i]]
    assert len(xs)==2000000
    assert hash32(xs)=="fb71b67adea8f5987a663af0834c0d9a7d44149313a1cc1e9f6f09f396f3129c"
    b=prmc.encode(xs,30030);ar=prmc.Archive(b,0)
    assert ar.verify() and list(ar.values())==xs
    g=random.Random(44)
    for _ in range(1000):
        k=g.randrange(len(xs));p=xs[k];y=p+1
        while math.gcd(y,30030)!=1 or y<len(a) and a[y]:y+=1
        assert ar.contains(p) and not ar.contains(y) and ar.rank(y)==bisect.bisect_left(xs,y) and ar.select(k)==p
        assert ar.rank(p+1001)-ar.rank(p)==bisect.bisect_right(xs,p+1000)-k
    print("PRIME TABLE PASS: 2,000,000 values, 5,000 queries, bytes",len(b),flush=True)
    records=[]
    for N,want in [(835396,3458),(40627876,99073),(140043556,302688)]:
        a=sieve(N);lower=[p for p in range(2,N//2) if a[p] and a[N-p]]
        assert len(lower)==want
        payload=prmc.encode(lower,30030,N=N);ar=prmc.Archive(payload)
        assert ar.verify() and list(ar.pairs())==[(p,N-p) for p in lower]
        records.append((N,len(lower),len(payload)))
    print("PAIRS PASS",records,flush=True)
    K,E=2996863034895,1290000;W=30030;B=K*pow(2,E,W)%W
    residues=[m for m in range(W//6) if math.gcd(B+6*m-1,W)==math.gcd(B+6*m+1,W)==1]
    good=set(residues);ids=[m for m in range(1,1000001) if m%(W//6) in good]
    assert len(ids)==296703 and 597 in ids
    assert hash32(ids)=="530082aed3052d5062af977cb78c59d842411d10752bbe143e7d73f6e2132f01"
    print("DISTRIBUTED PASS",len(ids),hash32(ids),flush=True)
    a=sieve(100001);bits=[bool(a[x]) for x in range(3,100002,2)]
    def balance(b):
        pp=ss=0
        for i in range(len(b)//2):
            x,y=b[i],b[-i-1];pp+=x and y;ss+=x!=y
        return 2*pp+ss==sum(b)
    assert balance(bits)
    bad=bits.copy();bad[0]=not bad[0];assert balance(bad)
    bad=bits.copy();i=bad.index(True);j=bad.index(False);bad[i]=False;bad[j]=True
    assert bad!=bits and sum(bad)==sum(bits) and balance(bad)
    print("INVARIANT NO-GO PASS: identity holds on corrupt masks, even with preserved count",flush=True)
    print("ALL SELECTED INDEPENDENT REPLAYS PASS")
if __name__=="__main__":main()
