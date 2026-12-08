"""Bounded reproducible release tests; never a proof of hostile-input safety."""
import bisect, hashlib, json, random, struct, sys
import prmc

def main():
    g=random.Random(6062026); corpus=[];queries=0
    for i in range(500):
        W=g.choice((1,6,30,210,2310,30030)); B=g.choice((1,7,64,1024,65536)); N=None
        origin=g.choice((0,10**9,2**250));v=sorted({origin+g.randrange(2048) for _ in range(g.randrange(65))})
        if i%5==0:N=2*(origin+2049)
        blob=prmc.encode(v,W,B,N);a=prmc.Archive(blob,0)
        assert a.verify() and list(a.values())==v and a.N==N
        if N is not None:assert list(a.pairs())==[(x,N-x) for x in v]
        for k,x in enumerate(v):
            assert a.select(k)==x and a.contains(x);queries+=2
        for x in (-1,0,prmc.MAX_INT,prmc.MAX_INT+1,origin+g.randrange(2048)):
            assert a.rank(x)==bisect.bisect_left(v,x) and a.contains(x)==(x in v);queries+=2
        if i<128:corpus.append((blob,v,N))
    rejected=accepted=0
    for i in range(4096):
        blob,v,N=corpus[i%len(corpus)];body=bytearray(blob[:-32]);p=g.randrange(len(body));body[p]^=1<<g.randrange(8)
        mutant=bytes(body)+hashlib.sha256(body).digest()
        try:
            a=prmc.Archive(mutant,0);a.verify()
        except prmc.FormatError:rejected+=1;continue
        assert a.N==N and list(a.values())==v
        accepted+=1
    print(json.dumps(dict(status='PASS',roundtrips=500,queries=queries,resigned_mutations=4096,rejected=rejected,accepted_same_data=accepted,python=sys.version.split()[0],zstd=prmc.zstd_version()),sort_keys=True))
if __name__=='__main__':main()
