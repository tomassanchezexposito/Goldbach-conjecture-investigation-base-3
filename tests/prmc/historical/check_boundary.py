"""Demonstrate why block/output semantics alone is not the whole wire grammar."""
import hashlib
import prmc
# Two records independently decode to 0 and 1 in the SAME key. Both satisfy
# local count/padding, and their sorted decoded stream has the expected hash.
# But a zero second key delta is illegal in the real PRMC directory.
W,B,count,ne,nb,span=1,8,2,0,2,2
head=prmc.MAGIC+b'\x00'+b''.join(map(prmc.uv,(W,B,count,ne,nb,span)))
digest=prmc.canonical_hash([0,1])
record1=bytes([1,1,2,1]);record2=bytes([0,1,2,1]);payload=bytes([1,2])
body=head+digest+record1+record2+payload
blob=body+hashlib.sha256(body).digest()
try:
    prmc.Archive(blob)
except prmc.FormatError as e:
    assert str(e)=='duplicate block key';print('DEPLOYED REJECTION:',e)
else:raise AssertionError('duplicate key accepted')
# Local raw-delta semantics: predecessor -1, positive deltas 1 and 2, B=8.
local=[-1+d for d in payload]
assert local==[0,1] and all(0<=x<B for x in local)
assert prmc.canonical_hash(local)==digest
print('LOCAL SEMANTICS: offsets',local,'count',len(local),'decoded digest matches')
print('Conclusion: a directory invariant is necessary; this is NOT a counterexample to the full wire specification.')
