"""Real in-memory API replay, inside the validated Linux cgroup envelope.
Only the wrappers changed in Stage 06.5; this exercises their actual downstream authority.
"""
import hashlib,json,math,sys,time,dataclasses
from pathlib import Path
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/"src/prmc"))
from authority import decode_authorized,decode_checked,AuthorityError,Outcome,PRODUCTION
from prmc import encode
lean=json.loads(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
records=[]
def accepted(label,fn,blob,N,values):
    t=time.monotonic()
    got=fn(blob,lean)
    assert got==(N,tuple(values)),label
    records.append(dict(case=label,members=len(got[1]),archive_sha256=hashlib.sha256(blob).hexdigest(),wall_seconds=time.monotonic()-t,status="PASS"))
    print(json.dumps(records[-1]),flush=True)
xs=[0,3,7,2**128,2**256-1];b=encode(xs,1,16)
accepted("authorized_memoryview",decode_authorized,memoryview(b),None,xs)
accepted("checked_bytearray",decode_checked,bytearray(b),None,xs)
for row in json.loads((root/"tests/prmc/fixtures/expected_python_observation.json").read_text()):
    blob=(root/"tests/prmc/fixtures"/row["file"]).read_bytes()
    assert hashlib.sha256(blob).hexdigest()==row["sha256"]
    N=row["N"];limit=N or row["last"];bits=bytearray(b"\1")*(limit+1);bits[:2]=b"\0\0"
    for p in range(2,math.isqrt(limit)+1):
        if bits[p]:bits[p*p::p]=b"\0"*((limit-p*p)//p+1)
    values=tuple(x for x in range(2,N//2) if bits[x] and bits[N-x]) if N is not None else tuple(x for x in range(row["first"],limit+1) if bits[x])
    assert len(values)==row["count"]
    accepted(row["file"],decode_checked,blob,N,values)
    del values,bits
for fn in (decode_authorized,decode_checked):
    for label,blob,profile,want in [("truncated",b[:-1],PRODUCTION,Outcome.INVALID),("oversized",b,dataclasses.replace(PRODUCTION,max_file=len(b)-1),Outcome.RESOURCE_LIMIT)]:
        try:fn(blob,lean,profile)
        except AuthorityError as e:assert e.result.outcome==want and not e.result.values
        else:raise AssertionError(label)
        records.append(dict(case=fn.__name__+"_"+label,outcome=want,status="PASS"))
(out/"real_api.json").write_text(json.dumps(dict(status="PASS",records=records,scope="actual pinned Lean with cgroup; independent historical sieve"),indent=2)+"\n")
