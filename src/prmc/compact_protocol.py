"""Experimental compact attestation v2; not a proof or a production transport."""
import hashlib,re,struct
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from signed_protocol import parse_request,CODES,PRODUCTION
MAGIC=b'PRMCCRT2'; DOMAIN=b'PRMC compact Linux authority v2\0'
BODY=struct.Struct('>8s32sBB32sI32s')
SIZE=BODY.size+64
ZERO=bytes(32)
DEC=re.compile(rb'0|[1-9][0-9]{0,77}')

def sequence(stream,allow_crlf=False):
    """Strict streaming summary of canonical decimal LF output; no value list."""
    first=stream.readline(85)
    if first.endswith(b'\r\n') and allow_crlf: nl=b'\r\n'
    else: nl=b'\n'
    def line(raw):
        if not raw.endswith(nl):raise ValueError('missing or mixed newline')
        s=raw[:-len(nl)]
        if b'\r' in s or b'\n' in s:raise ValueError('malformed line')
        return s
    def integer(s):
        if not DEC.fullmatch(s):raise ValueError('noncanonical integer')
        v=int(s)
        if v>=2**256:raise ValueError('uint256 overflow')
        return v
    head=line(first)
    if head==b'set':mode,N=0,0
    elif head.startswith(b'pair '):mode,N=1,integer(head[5:])
    else:raise ValueError('mode')
    h=hashlib.sha256(head+b'\n');n=0;last=-1;total=len(head)+1
    while True:
        raw=stream.readline(81)
        if not raw:break
        s=line(raw);v=integer(s)
        if v<=last or (mode and 2*v>=N):raise ValueError('order/pair bound')
        last=v;n+=1;total+=len(s)+1
        if n>PRODUCTION.max_members or total>PRODUCTION.max_stdout():raise ValueError('profile')
        h.update(s+b'\n')
    return mode,N,n,h.digest()

def issue(req,code,stream,key):
    parse_request(req)
    if code not in CODES:raise ValueError('status')
    if code==0:
        if stream is None:raise ValueError('missing sequence')
        mode,N,count,digest=sequence(stream)
    else:
        if stream is not None:raise ValueError('unexpected sequence')
        mode,N,count,digest=0,0,0,ZERO
    body=BODY.pack(MAGIC,hashlib.sha256(req).digest(),code,mode,N.to_bytes(32,'big'),count,digest)
    return body+key.sign(DOMAIN+body)

def verify(req,wire,pub):
    parse_request(req)
    if len(wire)!=SIZE:raise ValueError('certificate length')
    body=wire[:-64]
    Ed25519PublicKey.from_public_bytes(pub).verify(wire[-64:],DOMAIN+body)
    magic,binding,code,mode,nbytes,count,digest=BODY.unpack(body)
    N=int.from_bytes(nbytes,'big')
    if magic!=MAGIC or binding!=hashlib.sha256(req).digest() or code not in CODES:raise ValueError('certificate fields')
    if mode not in (0,1) or (mode==0 and N) or count>PRODUCTION.max_members:raise ValueError('metadata')
    if code and (mode or N or count or digest!=ZERO):raise ValueError('nonaccepting payload')
    return CODES[code],(mode,N,count,digest)

def check_sequence(req,wire,pub,stream,allow_crlf=False):
    status,want=verify(req,wire,pub)
    if status!='Accepted':raise ValueError('not authorized')
    got=sequence(stream,allow_crlf=allow_crlf)
    if got!=want:raise ValueError('sequence mismatch')
    return got
