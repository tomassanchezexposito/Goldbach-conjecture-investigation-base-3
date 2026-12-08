"""CI-only producer, signs after successful checked worker completion.
No exposed endpoint; one request at a time; ephemeral private key never exported.
"""
import hashlib,json,math,os,subprocess,sys,tempfile
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization
from signed_protocol import *
root=Path(__file__).resolve().parents[2]
out=Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=True)
lean=sys.argv[2];native=sys.argv[3]
key=Ed25519PrivateKey.generate()
pub=key.public_key().public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw)
(out/"public.key").write_bytes(pub)
fixtures=root/"tests/prmc/fixtures"
records=[]
def issue(label,blob,expected):
    req=request(blob);(out/(label+".req")).write_bytes(req)
    # stdout is captured to a private regular file, never streamed as acceptance.
    with tempfile.TemporaryDirectory() as d:
        o=Path(d)/"out";e=Path(d)/"err"
        with o.open("wb") as f,e.open("wb") as g:
            run=subprocess.run(["bash",str(root/"tools/run_cgroup_061c.sh"),"/usr/bin/python3",str(root/"experiments/publication-stage064signed/signed_worker.py"),str(out/(label+".req")),lean,native],stdout=f,stderr=g,timeout=330)
        raw=read_bounded(o,MAX_OUT);err=read_bounded(e,1<<20)
        (out/(label+".stderr")).write_bytes(err)
        assert err.count(b"PRMC_CGROUP_READY")>=1,(label,err[-2000:])
        # An abnormal wrapper exit must never be treated as a format verdict.
        # For this controlled experiment only, expected worker statuses are asserted.
        # Nonzero status below is signed as Unavailable, not Invalid.
        code=0 if run.returncode==0 else 4
        if code:assert not raw;raw=b""
        assert code==expected,(label,run.returncode,err[-2000:])
        body=response_body(req,code,raw);wire=body+key.sign(DOMAIN+body)
        (out/(label+".res")).write_bytes(wire)
        status,N,xs=verify(req,wire,pub)
        records.append(dict(case=label,status=status,N=N,members=len(xs),request_sha256=hashlib.sha256(req).hexdigest(),response_sha256=hashlib.sha256(wire).hexdigest(),worker_exit=run.returncode))
        return N,xs
for row in json.loads((fixtures/"expected_python_observation.json").read_text()):
    blob=(fixtures/row["file"]).read_bytes()
    assert hashlib.sha256(blob).hexdigest()==row["sha256"]
    N,xs=issue(row["file"],blob,0)
    assert N==row["N"] and len(xs)==row["count"]
    assert hashlib.sha256(b"".join(f"{x}\n".encode() for x in xs)).hexdigest()==row["sequence_sha256_decimal_lf"]
    # Independent exact sieve, not just digest equality.
    limit=N or row["last"];bits=bytearray(b"\1")*(limit+1);bits[:2]=b"\0\0"
    for p in range(2,math.isqrt(limit)+1):
        if bits[p]:bits[p*p::p]=b"\0"*((limit-p*p)//p+1)
    want=tuple(p for p in range(2,N//2) if bits[p] and bits[N-p]) if N else tuple(p for p in range(row["first"],limit+1) if bits[p])
    assert xs==want
    if N is not None:assert issue("truncated",blob[:-1],4)==(None,())
(out/"producer.json").write_text(json.dumps(dict(status="PASS",records=records,scope="offline CI experiment; ephemeral key; no remote deployment"),indent=2)+"\n")
