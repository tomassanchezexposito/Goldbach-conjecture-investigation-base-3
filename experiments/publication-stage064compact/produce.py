"""Controlled CI backend: actual Lean/native gate, then compact signing."""
import hashlib,json,math,subprocess,sys,tempfile
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization
from signed_protocol import request,read_bounded,MAX_OUT
import compact_protocol as c
root=Path(__file__).resolve().parents[2]
out=Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=True)
lean,native=sys.argv[2:]
key=Ed25519PrivateKey.generate()
pub=key.public_key().public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw)
(out/'public.key').write_bytes(pub)
fixtures=root/'tests/prmc/fixtures';rows=[]
def issue(label,blob,expected):
    req=request(blob);p=out/(label+'.req');p.write_bytes(req)
    with tempfile.TemporaryDirectory() as d:
        o=Path(d)/'stdout';e=Path(d)/'stderr'
        with o.open('wb') as f,e.open('wb') as g:
            run=subprocess.run(['bash',str(root/'tools/run_cgroup_061c.sh'),'/usr/bin/python3',str(root/'experiments/publication-stage064signed/signed_worker.py'),str(p),lean,native],stdout=f,stderr=g,timeout=330)
        err=read_bounded(e,1<<20);(out/(label+'.stderr')).write_bytes(err)
        assert b'PRMC_CGROUP_READY' in err
        code=0 if run.returncode==0 else 4
        assert code==expected and o.stat().st_size<=MAX_OUT
        if code:assert o.stat().st_size==0;wire=c.issue(req,code,None,key)
        else:
            with o.open('rb') as f:wire=c.issue(req,code,f,key)
        assert len(wire)==174
        status,(mode,N,count,digest)=c.verify(req,wire,pub)
        (out/(label+'.crt')).write_bytes(wire)
        rows.append(dict(case=label,status=status,mode=mode,N=N,count=count,digest=digest.hex(),request_bytes=len(req),certificate_bytes=len(wire),request_sha256=hashlib.sha256(req).hexdigest(),certificate_sha256=hashlib.sha256(wire).hexdigest(),worker_exit=run.returncode))
        return mode,N,count,digest
for row in json.loads((fixtures/'expected_python_observation.json').read_text()):
    blob=(fixtures/row['file']).read_bytes()
    assert hashlib.sha256(blob).hexdigest()==row['sha256']
    mode,N,count,digest=issue(row['file'],blob,0)
    assert mode==int(row['N'] is not None) and N==(row['N'] or 0) and count==row['count']
    limit=N or row['last'];bits=bytearray(b'\1')*(limit+1);bits[:2]=b'\0\0'
    for p in range(2,math.isqrt(limit)+1):
        if bits[p]:bits[p*p::p]=b'\0'*((limit-p*p)//p+1)
    h=hashlib.sha256(f'pair {N}\n'.encode() if mode else b'set\n');n=0
    vals=(p for p in range(2,N//2) if bits[p] and bits[N-p]) if mode else (p for p in range(row['first'],limit+1) if bits[p])
    for v in vals:h.update(f'{v}\n'.encode());n+=1
    assert (n,h.digest())==(count,digest)
    if mode:assert issue('truncated',blob[:-1],4)==(0,0,0,bytes(32))
(out/'producer.json').write_text(json.dumps(dict(status='PASS',records=rows,scope='fresh real Linux gate, compact CI attestations only'),indent=2)+'\n')
