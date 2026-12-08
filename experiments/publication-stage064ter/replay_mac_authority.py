"""Experimental real macOS authority replay on controlled fixtures only."""
import hashlib,json,math,os,re,shutil,subprocess,sys,tempfile,threading,time
from pathlib import Path
from mac_group_guard import bounded as group_bounded
assert sys.platform=="darwin"
root=Path(__file__).resolve().parents[2];out=Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=True)
build=Path(sys.argv[2]).resolve();helper=build/"prmc-helper";native=build/"prmc-native"
assert all(p.is_file() for p in (helper,native))
src=root/"formalization";compiled=out/"olean";compiled.mkdir(exist_ok=True)
# Run from lake env; prepend only the freshly compiled local imports.
env=os.environ.copy();env["LEAN_PATH"]=str(compiled)+os.pathsep+env.get("LEAN_PATH","")
version=subprocess.check_output(["lean","--version"],text=True,encoding="utf-8",env=env)
assert "version 4.36.0," in version; (out/"version.log").write_text(version,encoding="utf-8")
prefix=Path(subprocess.check_output(["lean","--print-prefix"],text=True,encoding="utf-8",env=env).strip())
lean=prefix/"bin/lean";assert lean.is_file()
mods="PrimeCodecCore PrimeWireVar PrimeWireStructure PrimeWireSemantics PrimeArchiveRefinement PrimeWireContracts PrimeAuthority PrimeIndependentGrammar PrimeHeaderGrammar PrimeFullGrammar PrimeIORefinement".split()
for m in mods:
    args=[str(lean),"--root="+str(src),"-DwarningAsError=true","-o",str(compiled/(m+".olean")),str(src/(m+".lean"))]
    r=subprocess.run(args,env=env,capture_output=True,timeout=240)
    (out/(m+".log")).write_bytes(r.stdout+r.stderr);assert r.returncode==0,(m,r.stdout[-2000:],r.stderr[-2000:])
    print("compiled",m,flush=True)
r=subprocess.run([sys.executable,str(root/"tools/audit_axioms_061c.py"),str(src),str(out)],capture_output=True,check=True,env=env)
(out/"audit.log").write_bytes(r.stdout);assert b"TOTAL: 129" in r.stdout
def bounded(cmd,cwd,cap,wall=180000,mem=None):
    return group_bounded(cmd,cwd,cap,wall,env=env)
def canonical(data):
    # Allow either platform newline convention, but never mixed or bare CR.
    if b"\r" in data:
        assert data.count(b"\r\n")==data.count(b"\n")==data.count(b"\r")
        data=data.replace(b"\r\n",b"\n")
    assert data.endswith(b"\n")
    return data
def parse(data):
    d=canonical(data);lines=d[:-1].split(b"\n");head=lines[0]
    dec=re.compile(rb"0|[1-9][0-9]{0,77}")
    if head==b"set":N=None
    else:
        assert head.startswith(b"pair ") and dec.fullmatch(head[5:]);N=int(head[5:]);assert N<2**256
    v=[];last=-1
    for line in lines[1:]:
        assert dec.fullmatch(line);x=int(line);assert last<x<2**256 and (N is None or 2*x<N);v.append(x);last=x
    assert len(v)<=4000000
    return N,v,d
def sieve(n):
    a=bytearray(b"\1")*(n+1);a[:2]=b"\0\0"
    for p in range(2,math.isqrt(n)+1):
        if a[p]:a[p*p::p]=b"\0"*((n-p*p)//p+1)
    return a
results=[]
with tempfile.TemporaryDirectory(prefix="prmc-mac-test-") as tmp:
    work=Path(tmp);p=work/"input.prmc";t=work/"vals.txt"
    # Direct helper contract probes, without assuming Windows output status equals Linux.
    s=work/"req.in";d=work/"req.out";s.write_bytes(b"abc")
    r=subprocess.run([str(helper),"sha","32",str(s),str(d)],check=True,timeout=10)
    assert d.read_bytes()==hashlib.sha256(b"abc").digest()
    assert subprocess.run([str(helper),"sha","32",str(s),str(d)],timeout=10).returncode==2
    d.unlink();assert subprocess.run([str(helper),"zstd","32",str(s),str(d)],timeout=10).returncode==3 and not d.exists()
    def gate(label,N,want):
        t0=time.monotonic()
        rc,raw,err=bounded([lean,"--root="+str(src),"--run",src/"PrimeAuthorityIO.lean",helper,p],work,96+80*len(want))
        (out/(label+".lean.stderr")).write_bytes(err)
        assert rc==0,(label,rc,err[-2000:])
        n,xs,canonical_out=parse(raw);assert n==N and xs==want
        rc,raw2,err2=bounded([native,"decode",p],work,96+80*len(want));assert rc==0,(label,rc,err2[-2000:])
        n2,xs2,canonical2=parse(raw2);assert n2==n and xs2==xs and canonical_out==canonical2
        results.append(dict(case=label,members=len(xs),N=N,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),output_sha256=hashlib.sha256(canonical_out).hexdigest(),wall_seconds=time.monotonic()-t0))
        print(json.dumps(results[-1]),flush=True)
    for i,(xs,W,B,N) in enumerate([([],1,1,None),([0,2,17,1001,2**256-1],210,64,None),([3,5,7,9],210,64,100),(list(range(0,512,2)),1,512,None)]):
        t.write_bytes("".join(f"{x}\n" for x in xs).encode())
        subprocess.run([str(native),"encode",str(t),str(p),str(W),str(B),"-" if N is None else str(N),"3"],check=True,capture_output=True,timeout=30)
        gate(f"native_{i}",N,xs)
    # Both original artifacts, independently enumerated.
    for row in json.loads((root/"tests/prmc/fixtures/expected_python_observation.json").read_text()):
        p.write_bytes((root/"tests/prmc/fixtures"/row["file"]).read_bytes())
        assert hashlib.sha256(p.read_bytes()).hexdigest()==row["sha256"]
        N=row["N"];bits=sieve(N or row["last"])
        xs=[x for x in range(2,N//2) if bits[x] and bits[N-x]] if N else [x for x in range(row["first"],row["last"]+1) if bits[x]]
        assert len(xs)==row["count"]
        gate(row["file"],N,xs)
    p.write_bytes(p.read_bytes()[:-1])
    rc,raw,err=bounded([lean,"--root="+str(src),"--run",src/"PrimeAuthorityIO.lean",helper,p],work,4096)
    assert rc==2 and not raw,(rc,raw[:200],err[-2000:])
    results.append(dict(case="truncated_archive",exit=rc))
    (out/"mac_authority.json").write_text(json.dumps(dict(status="PASS",cases=results,scope="controlled fixture replay under per-process limits and group wall timeout; no aggregate memory guarantee"),indent=2)+"\n")
