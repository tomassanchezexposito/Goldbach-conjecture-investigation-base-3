"""Valid high-expansion archive versus bounded verification profile."""
import hashlib,pathlib,tempfile,time,sys
import prmc,guard
B=1<<20;n=1025;v=[i*B for i in range(n)]
p=prmc.compress(b'\x01'+bytes(B//8-1))
d=(b'\x01\x01\x01'+prmc.uv(len(p)))*n
h=prmc.MAGIC+b'\x00'+b''.join(map(prmc.uv,(1,B,n,0,n,v[-1]+1)))+prmc.canonical_hash(v)
b=h+d+p*n;b+=hashlib.sha256(b).digest()
a=prmc.Archive(b,0);t=time.perf_counter();assert a.verify()
print('valid stress fixture',len(b),'bytes',n*B//8,'raw bytes',n,'values','seconds',round(time.perf_counter()-t,3))
with tempfile.TemporaryDirectory() as tmp:
    f=pathlib.Path(tmp)/'stress.prmc';f.write_bytes(b);r=guard.verify_file(f)
    print(r.returncode,r.stderr.strip());assert r.returncode==2 and 'raw payload budget' in r.stderr
if len(sys.argv)>1:
    t=time.perf_counter();r=guard.verify_file(sys.argv[1]);print('historical 2m',r.returncode,r.stdout.strip(),'seconds',round(time.perf_counter()-t,3));assert r.returncode==0 and r.stdout.strip()=='PASS 2000000'
