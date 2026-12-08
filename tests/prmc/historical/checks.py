"""Independent executable scalar grammar and bounded-profile regressions."""
import hashlib,itertools,random,subprocess,tempfile
from pathlib import Path
import prmc,guard

def recursive(fuel, bs):
    if not fuel or not bs:return None
    b,*tail=bs
    if b<128:return b,1
    if b>=256:return None
    p=recursive(fuel-1,tail)
    if p is None or p[0]==0:return None
    return b-128+128*p[0],p[1]+1

def grammar(bs,lim):
    p=recursive(37,list(bs))
    return p if p is not None and p[0]<=lim else None

def concrete(bs,lim):
    c=prmc.Cursor(bs)
    try:return c.var(lim),c.pos
    except prmc.FormatError:return None

def main():
    g=random.Random(6106); count=0
    for n in (0,1,2):
        for b in itertools.product(range(256),repeat=n):
            b=bytes(b)
            for lim in (127,30030,prmc.MAX_INT+1):
                assert grammar(b,lim)==concrete(b,lim),(b,lim);count+=1
    for _ in range(50000):
        b=g.randbytes(g.randrange(0,51));lim=g.choice([0,127,30030,prmc.MAX_INT,prmc.MAX_INT+1]);assert grammar(b,lim)==concrete(b,lim);count+=1
    for x in [0,1,127,128,prmc.MAX_INT,prmc.MAX_INT+1]+[z for i in range(1,37) for z in (128**i-1,128**i,128**i+1) if z<=prmc.MAX_INT+1]+[g.getrandbits(256) for _ in range(10000)]:
        b=prmc.uv(x)+b'\xff';assert grammar(b,prmc.MAX_INT+1)==concrete(b,prmc.MAX_INT+1)==(x,len(b)-1);count+=1
    print('scalar differential cases',count,flush=True)
    def sign(b):return b+hashlib.sha256(b).digest()
    def header(W,B,n,ne,nb,span):return prmc.MAGIC+b'\x00'+b''.join(map(prmc.uv,(W,B,n,ne,nb,span)))+bytes(32)
    # Syntactically valid header with a count outside the deployment profile.
    attacks=[('count',sign(header(1,1,guard.MAX_VALUES+1,0,0,0))),('entries',sign(header(1,1,guard.MAX_ENTRIES+1,0,guard.MAX_ENTRIES+1,0)))]
    # 1025 singleton bitmap frames, each expanding to 128 KiB; decoded digest intentionally wrong.
    B=1<<20;n=1025;payload=prmc.compress(b'\x01'+bytes(B//8-1));directory=(prmc.uv(1)+prmc.uv(1)+b'\x01'+prmc.uv(len(payload)))*n
    attacks.append(('raw-work',sign(header(1,B,n,0,n,(n-1)*B+1)+directory+payload*n)))
    # Make a non-single-segment frame declare a 16 MiB window; fail before libzstd.
    frame=bytearray(prmc.compress(b'\x01'+bytes(127)));assert frame[4]&0x20
    frame[4]&=~0x20;frame.insert(5,14<<3)
    attacks.append(('window',sign(header(1,1024,1,0,1,1)+b'\x01\x01\x01'+prmc.uv(len(frame))+frame)))
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'archive.prmc'
        for name,b in attacks:
            p.write_bytes(b);r=guard.verify_file(p);assert r.returncode==2 and 'profile:' in r.stderr,(name,r);print('budget rejection',name,r.stderr.strip(),flush=True)
        for v in ([],[0,2,17,1001,prmc.MAX_INT],list(range(0,100000,7))):
            p.write_bytes(prmc.encode(v,210));r=guard.verify_file(p);assert r.returncode==0 and r.stdout.strip()==f'PASS {len(v)}',r;print('valid profile',len(v),flush=True)
        p.write_bytes(prmc.encode([3,5,7]));b=bytearray(p.read_bytes()[:-32]);c=prmc.Cursor(b);c.take(6)
        for _ in range(6):c.var()
        b[c.pos]^=1;p.write_bytes(sign(bytes(b)));r=guard.verify_file(p);assert r.returncode==2 and 'decoded checksum' in r.stderr,r
        print('bad decoded digest rejected',flush=True)
        p.write_bytes(bytes(guard.MAX_BYTES+1));r=guard.verify_file(p);assert r.returncode==2 and 'file budget' in r.stderr,r
        print('oversized file rejected',flush=True)
    print('PASS',flush=True)
if __name__=='__main__':main()
