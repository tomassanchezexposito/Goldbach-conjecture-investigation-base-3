"""Finite correspondence probes for the canonical scalar and digest prefix."""
import random, hashlib, prmc, wire_oracle

def uv_model(f,n):
    if f==0:return b''
    if n<128:return bytes([n])
    return bytes([128+n%128])+uv_model(f-1,n//128)

def canonical(n,xs):
    return b'PRMC-data-v1\x00'+(b'\x00' if n is None else b'\x01'+uv_model(37,n))+b''.join(uv_model(37,x) for x in xs)

g=random.Random(61062026)
vs=[0,1,127,128,255,256,2**256-1,2**256]+[n for k in range(1,37) for n in (128**k-1,128**k,128**k+1) if n<=2**256]+[g.getrandbits(256) for _ in range(10000)]
for n in vs:
    assert uv_model(37,n)==prmc.uv(n)==wire_oracle.uv(n)
for i in range(1000):
    xs=sorted({g.randrange(2**255) for _ in range(g.randrange(30))})
    N=None if i%2==0 else 2**256-1
    assert hashlib.sha256(canonical(N,xs)).digest()==prmc.canonical_hash(xs,N)
print(f'PASS: {len(vs)} scalar encodings, 1000 canonical digest streams')
