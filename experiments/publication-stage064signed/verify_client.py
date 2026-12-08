"""Verify the actual Linux-produced artifact on each host OS."""
import hashlib,json,platform,sys
from pathlib import Path
from cryptography.exceptions import InvalidSignature
from signed_protocol import *
d=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
pub=read_bounded(d/"public.key",32);assert len(pub)==32
meta=json.loads(read_bounded(d/"producer.json",65536));assert meta["status"]=="PASS"
records=[];rejects=0
def reject(req,res,key):
    global rejects
    try:verify(req,res,key)
    except (ValueError,InvalidSignature):rejects+=1
    else:raise AssertionError("altered transcript accepted")
for row in meta["records"]:
    label=row["case"];req=read_bounded(d/(label+".req"),MAX_REQ);res=read_bounded(d/(label+".res"),MAX_RES)
    assert hashlib.sha256(req).hexdigest()==row["request_sha256"]
    assert hashlib.sha256(res).hexdigest()==row["response_sha256"]
    s,N,xs=verify(req,res,pub);assert (s,N,len(xs))==(row["status"],row["N"],row["members"])
    # Mutations of response, signature, request binding, key, and length.
    reject(req,res[:-1],pub);reject(req,res+b"x",pub)
    reject(req,res[:-1]+bytes([res[-1]^1]),pub)
    altered=bytearray(req);altered[8]^=1;reject(bytes(altered),res,pub)
    altered=bytearray(req)
    if len(altered)>44:altered[-1]^=1;reject(bytes(altered),res,pub)
    reject(req,res,bytes([pub[0]^1])+pub[1:])
    altered=bytearray(res);altered[40]=7;reject(req,bytes(altered),pub)
    if xs:
        # Valid native decoding must match the signed full sequence too.
        import subprocess,tempfile
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"input.prmc";p.write_bytes(parse_request(req))
            rr=subprocess.run([sys.argv[3],"decode",str(p)],capture_output=True,check=True,timeout=90)
            data=rr.stdout.replace(b"\r\n",b"\n")
            assert parse_authority_output(data)==(N,xs)
    records.append(dict(case=label,status=s,members=len(xs)))
(out/"client.json").write_text(json.dumps(dict(status="PASS",platform=platform.platform(),records=records,rejections=rejects,trust="CI-pinned public key artifact, not production key provisioning"),indent=2)+"\n")
