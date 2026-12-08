"""Replay actual Lean entrypoint; external adapter performs only SHA256/Zstd."""
import hashlib, os, random, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"src/prmc"))
import prmc
import authority
def main():
    cli,lib=sys.argv[1:]
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"fixture.prmc"
        def run(blob):
            p.write_bytes(blob)
            return subprocess.run(["lean","--load-dynlib="+lib,"--run",cli,str(p)],capture_output=True,text=True,timeout=90)
        cases=[([],1,64,None),([0,2,17,1001,prmc.MAX_INT],210,64,None),([3,5,7,9],210,64,100), (list(range(0,512,2)),1,512,None)]
        g=random.Random(6108)
        for i in range(8):
            cases.append((sorted({g.randrange(1024) for _ in range(30)}),g.choice([1,30,210]),g.choice([32,128]),None))
        for xs,W,B,N in cases:
            b=prmc.encode(xs,W,B,N)
            a=prmc.Archive(b);assert a.verify() and list(a.values())==xs
            r=run(b); expected=["set" if N is None else f"pair {N}"]+list(map(str,xs))
            assert r.returncode==0 and r.stdout.splitlines()==expected,(r.returncode,r.stdout[:500],r.stderr[:2000])
        # Construct each wire mode independently, same decoded values.
        for mode in range(4):
            xs=[1,3,7];B=16;raw=prmc.payloads(xs,B,3)[mode]
            head=prmc.MAGIC+b'\x00'+b''.join(map(prmc.uv,[1,B,len(xs),0,1,8]))+prmc.canonical_hash(xs)
            body=head+b'\x01\x03'+bytes([mode])+prmc.uv(len(raw))+raw
            blob=body+hashlib.sha256(body).digest()
            r=run(blob);assert r.returncode==0 and r.stdout.splitlines()==["set","1","3","7"],(mode,r.stdout,r.stderr)
        b=prmc.encode([3,5,7],1,32)
        bad=[b[:-1], b[:-1]+bytes([b[-1]^1])]
        body=bytearray(b[:-32]);c=prmc.Cursor(body);c.take(6)
        for _ in range(6): c.var()
        body[c.pos]^=1;bad.append(bytes(body)+hashlib.sha256(body).digest())
        for blob in bad:
            r=run(blob);assert r.returncode==2 and "REJECT" in r.stderr,(r.returncode,r.stdout,r.stderr)
        command=["lean","--load-dynlib="+lib,"--run",cli]
        good=prmc.encode([3,5,7],1,32)
        assert authority.decode_checked(good,command)==(None,(3,5,7))
        try: authority.decode_checked(bad[-1],command)
        except authority.AuthorityError: pass
        else: raise AssertionError("authority bypass")
        print("PASS: 16 valid archives including every mode; 3 invalid archives; gate checks")
if __name__=="__main__":main()
