"""Real Lean + native exact cross-check, inside the Linux cgroup envelope.
Every positive result is compared to actual values, not just a digest."""
import hashlib,json,math,os,sys,subprocess,tempfile,time
from pathlib import Path
root=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(root/"src/prmc"))
import prmc
from authority_guard import AuthorityError,Outcome
from native_gate import decode_native_checked_file
def main():
    native=str(Path(sys.argv[1]).resolve());lean=json.loads(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(parents=True,exist_ok=True)
    records=[]
    with tempfile.TemporaryDirectory() as d:
        d=Path(d);p=d/"archive.prmc";t=d/"values.txt"
        def gate(name,xs,N,argv=None):
            start=time.monotonic()
            n,v=decode_native_checked_file(p,lean,[native] if argv is None else argv)
            assert n==N and v==tuple(xs),(name,n,len(v))
            records.append(dict(case=name,status="PASS",members=len(v),wall_s=round(time.monotonic()-start,3)))
        # Native-produced archives, varied wheels, fixed sum and large coordinates.
        for i,(xs,W,B,N) in enumerate([
            ([],1,1,None),([0,2,17,1001,prmc.MAX_INT],210,64,None),
            ([3,5,7,9],210,64,100),([1,3,7],1,16,None),
            (list(range(0,512,2)),1,512,None),
            ([2**64-1,2**64,2**64+1],1,64,None),
            ([2**250,2**250+5,2**250+30031],30030,7,None),
            ([0,1,2],6,1,20)
        ]):
            t.write_text("".join(f"{x}\n" for x in xs))
            r=subprocess.run([native,"encode",str(t),str(p),str(W),str(B),"-" if N is None else str(N), "3"],capture_output=True,timeout=60)
            assert r.returncode==0,(i,r.stderr)
            a=prmc.Archive(p.read_bytes());assert a.verify() and a.N==N and list(a.values())==xs
            gate(f"native_encoded_{i}",xs,N)
        # Explicit wire modes, even when the encoder would select a different one.
        for mode in range(4):
            xs=[1,3,7];B=16;raw=prmc.payloads(xs,B,3)[mode]
            head=prmc.MAGIC+b'\x00'+b''.join(map(prmc.uv,[1,B,len(xs),0,1,8]))+prmc.canonical_hash(xs)
            body=head+b'\x01\x03'+bytes([mode])+prmc.uv(len(raw))+raw
            p.write_bytes(body+hashlib.sha256(body).digest())
            gate(f"wire_mode_{mode}",xs,None)
        for row in json.loads((root/"tests/prmc/fixtures/expected_python_observation.json").read_text()):
            blob=(root/"tests/prmc/fixtures"/row["file"]).read_bytes()
            assert hashlib.sha256(blob).hexdigest()==row["sha256"]
            a=prmc.Archive(blob);assert a.verify()
            xs=list(a.values());assert len(xs)==row["count"]
            p.write_bytes(blob);gate(row["file"],xs,row["N"])
            # Independent sieve, not just Python and the same recorded digest.
            if row["N"] is None:
                limit=xs[-1];bits=bytearray(b'\1')*(limit+1);bits[:2]=b'\0\0'
                for k in range(2,math.isqrt(limit)+1):
                    if bits[k]:bits[k*k::k]=b'\0'*((limit-k*k)//k+1)
                assert [k for k in range(11,limit+1) if bits[k]]==xs
            else:
                N=row["N"];bits=bytearray(b'\1')*(N+1);bits[:2]=b'\0\0'
                for k in range(2,math.isqrt(N)+1):
                    if bits[k]:bits[k*k::k]=b'\0'*((N-k*k)//k+1)
                assert [k for k in range(2,N//2) if bits[k] and bits[N-k]]==xs
            records[-1]["independent_sieve"]="PASS"
        p.write_bytes(prmc.encode([3,5,7],1,32))
        # A successful but false native answer may not escape the gate.
        wrong=[sys.executable,"-c","print('set\\n3\\n5\\n9')"]
        try:decode_native_checked_file(p,lean,wrong)
        except AuthorityError as e:assert e.result.outcome==Outcome.UNAVAILABLE and not e.result.values
        else:raise AssertionError("native wrong answer authorized")
        records.append(dict(case="native_disagreement",status="PASS"))
        # When Lean rejects, native must not even be invoked.
        p.write_bytes(p.read_bytes()[:-1]);sentinel=d/"native_ran"
        fake=[sys.executable,"-c",f"from pathlib import Path; Path({str(sentinel)!r}).touch(); print('set')"]
        try:decode_native_checked_file(p,lean,fake)
        except AuthorityError as e:assert e.result.outcome==Outcome.INVALID
        else:raise AssertionError("Lean rejection bypassed")
        assert not sentinel.exists()
        records.append(dict(case="lean_rejection_prevents_native",status="PASS"))
    result=dict(status="PASS",cases=records,positive=sum("members" in r for r in records),negative=2)
    (out/"gate_results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,sort_keys=True),flush=True)
if __name__=="__main__":main()
