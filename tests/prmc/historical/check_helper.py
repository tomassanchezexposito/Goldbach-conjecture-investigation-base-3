"""Independent executable adapter check; finite tests, not a foreign contract proof."""
import hashlib, random, subprocess, tempfile, sys
from pathlib import Path
import prmc

def main(executable):
    g=random.Random(6108)
    with tempfile.TemporaryDirectory() as d:
        src=Path(d)/'in'; dst=Path(d)/'out'
        def run(mode,limit,data):
            src.write_bytes(data);dst.unlink(missing_ok=True)
            r=subprocess.run([executable,mode,str(limit),str(src),str(dst)],capture_output=True,timeout=10)
            return dst.read_bytes() if r.returncode==0 else None
        sha=ok=reject=0
        for i in range(120):
            b=g.randbytes(g.choice((0,1,7,32,55,56,63,64,65,127,128,1024,8192))) if i%2 else bytes(g.randrange(0,10000))
            assert run('sha',32,b)==hashlib.sha256(b).digest();sha+=1
            z=prmc.compress(b,g.choice((1,3,9)))
            assert run('zstd',len(b),z)==b;ok+=1
            for invalid in [z[:-1], z+z, z+b'\x00', b'\x00'+z]:
                assert run('zstd',len(b),invalid) is None;reject+=1
            if b:
                assert run('zstd',len(b)-1,z) is None;reject+=1
        print(f'PASS: SHA-256={sha}, Zstd={ok}, malformed/bound rejection={reject}')
        print('libzstd Python:',prmc.zstd_version())
if __name__=='__main__':main(sys.argv[1])
