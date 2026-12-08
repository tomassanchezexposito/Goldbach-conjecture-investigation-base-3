"""Verify certificates from the fresh Linux CI backend on controlled fixtures."""
import hashlib,io,json,platform,subprocess,sys,tempfile
from pathlib import Path
from cryptography.exceptions import InvalidSignature
from signed_protocol import parse_request,read_bounded,MAX_REQ,MAX_OUT
import compact_protocol as c
d=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
pub=read_bounded(d/'public.key',32)
meta=json.loads(read_bounded(d/'producer.json',65536));assert meta['status']=='PASS'
rows=[];rejects=0
def reject(fn):
    global rejects
    try:fn()
    except (ValueError,InvalidSignature):rejects+=1
    else:raise AssertionError('bad input accepted')
for row in meta['records']:
    label=row['case'];req=read_bounded(d/(label+'.req'),MAX_REQ);wire=read_bounded(d/(label+'.crt'),174)
    assert hashlib.sha256(req).hexdigest()==row['request_sha256']
    assert hashlib.sha256(wire).hexdigest()==row['certificate_sha256']
    status,summary=c.verify(req,wire,pub);assert status==row['status'] and summary==(row['mode'],row['N'],row['count'],bytes.fromhex(row['digest']))
    reject(lambda:c.verify(req,wire[:-1],pub));reject(lambda:c.verify(req,wire+b'x',pub))
    reject(lambda:c.verify(req,wire[:-1]+bytes([wire[-1]^1]),pub))
    reject(lambda:c.verify(req[:8]+bytes([req[8]^1])+req[9:],wire,pub))
    reject(lambda:c.verify(req[:-1]+bytes([req[-1]^1]),wire,pub))
    reject(lambda:c.verify(req,wire,bytes([pub[0]^1])+pub[1:]))
    if status=='Accepted':
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'input.prmc';p.write_bytes(parse_request(req));f=Path(tmp)/'native.out'
            # Controlled fixture only: timeout, then file size check; not a hard disk quota.
            with f.open('wb') as stdout:subprocess.run([sys.argv[3],'decode',str(p)],stdout=stdout,stderr=subprocess.PIPE,timeout=90,check=True)
            assert f.stat().st_size<=MAX_OUT+summary[2]+1
            with f.open('rb') as stream:assert c.check_sequence(req,wire,pub,stream,True)==summary
        reject(lambda:c.check_sequence(req,wire,pub,io.BytesIO(b'set\n')))
    else:reject(lambda:c.check_sequence(req,wire,pub,io.BytesIO(b'set\n')))
    rows.append(dict(case=label,status=status,count=summary[2],certificate_bytes=len(wire)))
(out/'client.json').write_text(json.dumps(dict(status='PASS',platform=platform.platform(),records=rows,rejections=rejects,scope='controlled fixture replay, no hard client disk/RAM quota'),indent=2)+'\n')
