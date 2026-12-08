"""OS-independent native replay; no Python codec or platform guard required."""
import hashlib, json, math, random, bisect, subprocess, sys, tempfile, platform
from pathlib import Path
root=Path(__file__).resolve().parents[2]
exe=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
def sieve(n):
    a=bytearray(b"\1")*(n+1);a[:2]=b"\0\0"
    for p in range(2,math.isqrt(n)+1):
        if a[p]:a[p*p::p]=b"\0"*((n-p*p)//p+1)
    return a
def run(*a,inp=None,valid=True):
    r=subprocess.run([str(exe),*map(str,a)],input=inp,capture_output=True,timeout=90)
    if valid:assert r.returncode==0,(r.args,r.returncode,r.stderr[:2000])
    else:assert r.returncode==2 and not r.stdout,(r.args,r.returncode,r.stderr[:2000])
    return r.stdout.decode("ascii").splitlines()
g=random.Random(6401);checks=0;valid=0;mutations=0;details=[]
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/"input.prmc";t=Path(d)/"values.txt"
    def exact(path,xs,N,all_modes=True):
        global valid,checks
        want=["set" if N is None else f"pair {N}"]+list(map(str,xs))
        for mode,extra in [("decode",[]),("decode-lazy",[1]),("decode-lazy",[32])] if all_modes else [("decode",[])]:
            assert run(mode,path,*extra)==want
            valid+=1
        req=[];ans=[]
        for x in [-1,0,2**256,2**256-1]+[g.getrandbits(256) for _ in range(4)]+(g.choices(xs,k=32) if xs else []):
            i=bisect.bisect_left(xs,x);req.extend([f"rank {x}",f"contains {x}"]);ans.extend([str(i),str(int(i<len(xs) and xs[i]==x))])
        for k in g.choices(range(len(xs)),k=32) if xs else []:
            req.append(f"select {k}");ans.append(str(xs[k]))
        for mode,extra in [("query",[]),("query-lazy",[1]),("query-lazy",[32])]:
            assert run(mode,path,*extra,inp=("\n".join(req)+"\n").encode())==ans
            checks+=len(ans)
    for row in json.loads((root/"tests/prmc/fixtures/expected_python_observation.json").read_text()):
        path=root/"tests/prmc/fixtures"/row["file"]
        assert hashlib.sha256(path.read_bytes()).hexdigest()==row["sha256"]
        N=row["N"];a=sieve(N or row["last"])
        xs=[x for x in range(2,N//2) if a[x] and a[N-x]] if N else [x for x in range(row["first"],row["last"]+1) if a[x]]
        assert len(xs)==row["count"]
        assert hashlib.sha256("".join(f"{x}\n" for x in xs).encode()).hexdigest()==row["sequence_sha256_decimal_lf"]
        exact(path,xs,N)
        details.append(dict(file=row["file"],members=len(xs),sha256=row["sha256"]))
    cases=[([],1,1,None),([0,2,17,1001,2**256-1],210,64,None),([3,5,7,9],210,64,100),([2**64-1,2**64,2**64+1],1,64,None),([2**250,2**250+5],30030,7,None)]
    for i in range(40):
        b=g.choice([0,2**64,2**128,2**250]);xs=sorted({b+g.randrange(8192) for _ in range(50)})
        cases.append((xs,g.choice([1,30,210,30030]),g.choice([7,64,1024,65536]),None))
    for xs,W,B,N in cases:
        t.write_text("".join(f"{x}\n" for x in xs),encoding="ascii")
        run("encode",t,p,W,B,"-" if N is None else N,3)
        exact(p,xs,N)
        blob=p.read_bytes()
        for bad in (blob[:-1],blob[:-1]+bytes([blob[-1]^1])):
            p.write_bytes(bad);run("decode",p,valid=False);mutations+=1
result=dict(status="PASS",platform=platform.platform(),machine=platform.machine(),valid_decodes=valid,queries=checks,invalid=mutations,historical=details)
(out/"portable.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result),flush=True)
