"""Finite differential archive tests; public/synthetic data only."""
import hashlib,json,random,sys
from pathlib import Path
import prmc,wire_oracle as oracle,guard

def sign(b):return bytes(b)+hashlib.sha256(b).digest()
def original(b):
    guard.verify_bytes(b);a=prmc.Archive(b,0);return list(a.values()),a.N

def both(b):
    results=[]
    for f,exc in ((original,prmc.FormatError),(oracle.decode,oracle.Invalid)):
        try:results.append(f(b))
        except exc:results.append(None)
    assert results[0]==results[1],(len(b),results[0] is None,results[1] is None,b[:90].hex())
    return results[0]

def explicit(mode,offsets,B=32):
    raw=bytearray((B+7)//8);ds=b'';prev=-1
    for x in offsets:raw[x//8]|=1<<(x%8);ds+=oracle.uv(x-prev);prev=x
    data=bytes(raw) if mode<2 else ds
    if mode&1:data=prmc.compress(data)
    uv=oracle.uv;header=b'PRMC\x01\x00'+b''.join(map(uv,(1,B,len(offsets),0,1,offsets[-1]+1)))
    header+=hashlib.sha256(b'PRMC-data-v1\x00\x00'+b''.join(map(uv,offsets))).digest()
    return sign(header+uv(1)+uv(len(offsets))+bytes([mode])+uv(len(data))+data)

def main():
    g=random.Random(61022026);corpus=[];modes=set();n=0
    for i in range(600):
        W=g.choice((1,6,30,210,2310,30030));B=g.choice((1,7,32,64,1024,65536));origin=g.choice((0,10**9,2**250));N=None
        v=sorted({origin+g.randrange(8192) for _ in range(g.randrange(100))})
        if i%4==0:N=2*(origin+8193)
        if N is not None and not oracle.residues(W,N%W):W=1
        b=prmc.encode(v,W,B,N);assert both(b)==(v,N);n+=1
        modes.update(e.mode for e in prmc.Archive(b).entries)
        if i<128:corpus.append(b)
    for m in range(4):
        for vs in ([0],[0,2,31],list(range(32))):
            b=explicit(m,vs);assert both(b)==(list(vs),None);corpus.append(b);n+=1
    rejected=accepted=0
    for _ in range(4096):
        b=g.choice(corpus);body=bytearray(b[:-32]);p=g.randrange(len(body));body[p]^=1<<g.randrange(8)
        r=both(sign(body))
        if r is None:rejected+=1
        else:accepted+=1;assert r==both(b)
    trunc=0
    for b in corpus[-12:]:
        for i in range(len(b)-32):
            assert both(sign(b[:i])) is None;trunc+=1
    print(json.dumps(dict(valid=n,automatic_modes=sorted(modes),explicit_modes=4,mutations=4096,rejected=rejected,accepted_same_semantics=accepted,truncations=trunc,status='PASS',python=sys.version.split()[0],zstd=prmc.zstd_version()),sort_keys=True),flush=True)
    for p in sys.argv[1:]:
        b=Path(p).read_bytes();r=both(b);assert r is not None
        print('historical',Path(p).name,len(r[0]),r[1],hashlib.sha256(b).hexdigest(),flush=True)
if __name__=='__main__':main()
