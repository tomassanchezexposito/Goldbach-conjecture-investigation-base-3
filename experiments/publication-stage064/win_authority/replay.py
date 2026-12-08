"""Compile unchanged Lean proof modules; exercise real authority on Windows Job Object."""
import hashlib,json,math,os,subprocess,sys,shutil,tempfile
from pathlib import Path
root=Path(__file__).resolve().parents[3]
build=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=True)
src=root/"formalization";mods=out/"olean";mods.mkdir(exist_ok=True)
env=os.environ.copy();env["LEAN_PATH"]=str(mods)+os.pathsep+env.get("LEAN_PATH","")
lean=shutil.which("lean");assert lean
def compile(args,name):
    r=subprocess.run([lean,*map(str,args)],env=env,capture_output=True,timeout=240)
    (out/(name+".log")).write_bytes(r.stdout+r.stderr)
    assert r.returncode==0,(name,(r.stdout+r.stderr).decode(errors="replace")[-3000:])
    return r.stdout
assert b"version 4.36.0" in compile(["--version"],"version")
for m in ("PrimeCodecCore","PrimeWireVar","PrimeWireStructure","PrimeWireSemantics","PrimeArchiveRefinement","PrimeWireContracts","PrimeAuthority","PrimeIndependentGrammar","PrimeHeaderGrammar","PrimeFullGrammar","PrimeIORefinement"):
    compile(["--root="+str(src),"-DwarningAsError=true","-o",mods/(m+".olean"),src/(m+".lean")],m)
subprocess.run([sys.executable,str(root/"tools/audit_axioms_061c.py"),str(src),str(out)],check=True)
compile(["--root="+str(src),"-DwarningAsError=true",src/"PrimeAuthorityIO.lean"],"PrimeAuthorityIO")
guard=build/"prmc-job-guard.exe";helper=build/"prmc-helper.exe";worker=Path(__file__).with_name("worker.py")
assert guard.exists() and helper.exists()
cmd=[str(guard),str(8<<30),"300000","256",sys.executable,str(worker)]
def run(path,expected):
    p=subprocess.run(cmd+[str(path),lean,"--run",str(src/"PrimeAuthorityIO.lean"),str(helper)],
        env=env,stdin=subprocess.DEVNULL,capture_output=True,timeout=315)
    assert "PRMC_JOB_READY" in p.stderr.decode(errors="replace"),p.stderr
    assert p.returncode==expected,(p.returncode,p.stderr[-2000:],p.stdout[:100])
    if expected!=0:assert not p.stdout
    return p
def sieve(n):
    b=bytearray(b"\1")*(n+1);b[:2]=b"\0\0"
    for r in range(2,math.isqrt(n)+1):
        if b[r]:b[r*r::r]=b"\0"*((n-r*r)//r+1)
    return b
results=[]
for row in json.loads((root/"tests/prmc/fixtures/expected_python_observation.json").read_text()):
    path=root/"tests/prmc/fixtures"/row["file"];assert hashlib.sha256(path.read_bytes()).hexdigest()==row["sha256"]
    p=run(path,0);N=row["N"];b=sieve(N or row["last"])
    xs=[x for x in range(2,N//2) if b[x] and b[N-x]] if N else [x for x in range(row["first"],row["last"]+1) if b[x]]
    assert len(xs)==row["count"]
    expected=("set\n" if N is None else f"pair {N}\n").encode()+b"".join(f"{x}\n".encode() for x in xs)
    assert expected==p.stdout
    results.append(dict(file=row["file"],members=len(xs),exact=True,stderr=p.stderr.decode(errors="replace")))
    print(results[-1],flush=True)
    if N is not None:
        with tempfile.TemporaryDirectory() as d:
            bad=Path(d)/"bad.prmc";bad.write_bytes(path.read_bytes()[:-1]);run(bad,2)
            bad.write_bytes(b"\0"*((16<<20)+1));run(bad,3)
(out/"windows_authority.json").write_text(json.dumps(dict(status="PASS",historical=results,negative=2),indent=2)+"\n")
