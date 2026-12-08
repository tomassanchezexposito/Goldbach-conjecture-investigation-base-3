"""One trusted Linux worker. It receives exact request bytes, not command strings.
Run only through the existing checked cgroup wrapper. No private signing key here.
"""
import json,os,sys,tempfile
from pathlib import Path
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/"src/prmc"))
sys.path.insert(0,str(root/"tools"))
from cgroup_061c_entry import check
from native_gate import decode_native_checked_file
from authority_guard import AuthorityError,Outcome
from signed_protocol import parse_request,read_bounded,MAX_REQ,MAX_OUT
check()
req=read_bounded(sys.argv[1],MAX_REQ)
blob=parse_request(req)
lean=json.loads(sys.argv[2]);native=json.loads(sys.argv[3])
with tempfile.TemporaryDirectory(prefix="prmc-signed-") as tmp:
    path=Path(tmp)/"input.prmc";path.write_bytes(blob);os.chmod(path,0o400)
    try:
        N,xs=decode_native_checked_file(path,lean,native)
    except AuthorityError as e:
        sys.exit({Outcome.INVALID:2,Outcome.RESOURCE_LIMIT:3,Outcome.UNAVAILABLE:4}.get(e.result.outcome,4))
    # Emit canonical output only after the actual Lean/native gate succeeded.
    out=sys.stdout.buffer
    out.write(b"set\n" if N is None else f"pair {N}\n".encode("ascii"))
    for x in xs:out.write(f"{x}\n".encode("ascii"))
