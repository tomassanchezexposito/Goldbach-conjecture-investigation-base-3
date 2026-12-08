"""Experimental offline signed response protocol; no network service or key provisioning.
The pinned public key is an operator trust anchor, never supplied by the request.
The signature authenticates the backend's assertion, not a mathematical proof.
"""
import hashlib, secrets, struct
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from authority_guard import parse_authority_output, PRODUCTION, Outcome
REQ=b"PRMCREQ1"; RES=b"PRMCRES1"; DOMAIN=b"PRMC Linux authority response v1\0"
REQ_HEADER=8+32+4
RES_HEADER=8+32+1+4
MAX_REQ=REQ_HEADER+PRODUCTION.max_file
MAX_OUT=PRODUCTION.max_stdout()
MAX_RES=RES_HEADER+MAX_OUT+64
CODES={0:Outcome.ACCEPTED,2:Outcome.INVALID,3:Outcome.RESOURCE_LIMIT,4:Outcome.UNAVAILABLE}

def read_bounded(path,cap):
    # Trusted local file path; no claim to a cross-platform hostile filesystem sandbox.
    with Path(path).open("rb") as f:
        b=f.read(cap+1)
    if len(b)>cap:raise ValueError("file exceeds protocol bound")
    return b

def request(blob,nonce=None):
    if not isinstance(blob,bytes) or len(blob)>PRODUCTION.max_file:
        raise ValueError("archive size/type")
    nonce=secrets.token_bytes(32) if nonce is None else nonce
    if not isinstance(nonce,bytes) or len(nonce)!=32:raise ValueError("nonce")
    return REQ+nonce+struct.pack(">I",len(blob))+blob

def parse_request(data):
    if not REQ_HEADER<=len(data)<=MAX_REQ or data[:8]!=REQ:raise ValueError("request framing")
    size=struct.unpack(">I",data[40:44])[0]
    if size!=len(data)-REQ_HEADER:raise ValueError("request length")
    return data[44:]

def response_body(req,code,payload):
    parse_request(req)
    if code not in CODES or len(payload)>MAX_OUT or (code!=0 and payload):
        raise ValueError("response status/length")
    if code==0:
        n,vals=parse_authority_output(payload)
        if len(vals)>PRODUCTION.max_members:raise ValueError("member bound")
    return RES+hashlib.sha256(req).digest()+bytes([code])+struct.pack(">I",len(payload))+payload

def verify(req,wire,public_key):
    parse_request(req)
    if not RES_HEADER+64<=len(wire)<=MAX_RES or wire[:8]!=RES:raise ValueError("response framing")
    body,sig=wire[:-64],wire[-64:]
    if body[8:40]!=hashlib.sha256(req).digest():raise ValueError("request binding")
    code=body[40];size=struct.unpack(">I",body[41:45])[0];payload=body[45:]
    if size!=len(payload) or code not in CODES or (code and payload):raise ValueError("response fields")
    Ed25519PublicKey.from_public_bytes(public_key).verify(sig,DOMAIN+body)
    if code:
        return CODES[code],None,()
    n,vals=parse_authority_output(payload)
    if len(vals)>PRODUCTION.max_members:raise ValueError("member bound")
    return CODES[code],n,vals
