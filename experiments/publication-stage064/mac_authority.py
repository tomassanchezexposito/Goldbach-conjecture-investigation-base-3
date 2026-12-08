"""Real macOS authority and scoped resource probes; no hard RAM claim."""
import dataclasses,hashlib,json,math,os,subprocess,sys,shutil,tempfile
from pathlib import Path
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/"src/prmc"))
from authority_guard import run_authority,Outcome
from mac_authority_guard import run_authority_mac,MAC_EXPERIMENTAL
out=Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=True)
helper=Path(sys.argv[2]).resolve();lean=shutil.which("lean");assert lean
src=root/"formalization"
mods=out/"olean";mods.mkdir(exist_ok=True)
os.environ["LEAN_PATH"]=str(mods)+os.pathsep+os.environ.get("LEAN_PATH","")
def compile(args,name):
    r=subprocess.run([lean,*map(str,args)],capture_output=True,timeout=240)
    (out/(name+".log")).write_bytes(r.stdout+r.stderr)
    assert r.returncode==0,(name,(r.stdout+r.stderr).decode(errors="replace")[-3000:])
    return r.stdout
assert b"version 4.36.0" in compile(["--version"],"version")
for m in ("PrimeCodecCore","PrimeWireVar","PrimeWireStructure","PrimeWireSemantics","PrimeArchiveRefinement","PrimeWireContracts","PrimeAuthority","PrimeIndependentGrammar","PrimeHeaderGrammar","PrimeFullGrammar","PrimeIORefinement"):
    compile(["--root="+str(src),"-DwarningAsError=true","-o",mods/(m+".olean"),src/(m+".lean")],m)
subprocess.run([sys.executable,str(root/"tools/audit_axioms_061c.py"),str(src),str(out)],check=True)
compile(["--root="+str(src),"-DwarningAsError=true",src/"PrimeAuthorityIO.lean"],"PrimeAuthorityIO")
cmd=[lean,"--run",str(src/"PrimeAuthorityIO.lean"),str(helper)]
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/"input.prmc";p.write_bytes(b"test")
    assert run_authority(p,cmd).outcome==Outcome.UNAVAILABLE
    fake=[sys.executable,"-c"]
    r=run_authority_mac(p,fake+["print('set\\n3\\n5')"]);assert r.accepted and r.values==(3,5)
    short=dataclasses.replace(MAC_EXPERIMENTAL,wall_seconds=.8)
    r=run_authority_mac(p,fake+["import os,time;os.close(1);os.close(2);time.sleep(10)"],short)
    assert r.outcome==Outcome.RESOURCE_LIMIT and "wall-clock" in r.reason
    small=dataclasses.replace(MAC_EXPERIMENTAL,max_tree_rss_kib=64*1024,wall_seconds=8)
    r=run_authority_mac(p,fake+["import time;a=bytearray(160*1024*1024);time.sleep(5);print('set')"],small)
    assert r.outcome==Outcome.RESOURCE_LIMIT and "Darwin" in r.reason
    r=run_authority_mac(p,fake+["print('set\\n3\\n3')"]);assert r.outcome==Outcome.UNAVAILABLE
    probes=4
def sieve(n):
    b=bytearray(b"\1")*(n+1);b[:2]=b"\0\0"
    for r in range(2,math.isqrt(n)+1):
        if b[r]:b[r*r::r]=b"\0"*((n-r*r)//r+1)
    return b
res=[]
for row in json.loads((root/"tests/prmc/fixtures/expected_python_observation.json").read_text()):
    path=root/"tests/prmc/fixtures"/row["file"];assert hashlib.sha256(path.read_bytes()).hexdigest()==row["sha256"]
    r=run_authority_mac(path,cmd);assert r.accepted,r
    N=row["N"];b=sieve(N or row["last"])
    xs=tuple(x for x in range(2,N//2) if b[x] and b[N-x]) if N else tuple(x for x in range(row["first"],row["last"]+1) if b[x])
    assert len(xs)==row["count"] and r.N==N and r.values==xs
    res.append(dict(file=row["file"],members=len(xs),wall_seconds=r.wall_seconds,sampled_group_rss_kib=r.peak_tree_rss_kib,exact=True))
    print(res[-1],flush=True)
    if N is not None:
        with tempfile.TemporaryDirectory() as d:
            bad=Path(d)/"bad.prmc";bad.write_bytes(path.read_bytes()[:-1])
            r=run_authority_mac(bad,cmd);assert r.outcome==Outcome.INVALID,r
(out/"mac_authority.json").write_text(json.dumps(dict(status="PASS",historical=res,probes=probes,invalid=1,hard_aggregate_memory=False),indent=2)+"\n")
