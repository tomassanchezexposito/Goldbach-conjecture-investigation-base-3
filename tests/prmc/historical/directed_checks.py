"""Independent, deliberately malformed PRMC wire fixtures with fresh outer digest."""
import hashlib
import prmc,wire_oracle as o
from check_wire import sign,both

def fixture(*,W=1,B=32,vs=(0,2,31),n=3,ne=0,nb=1,span=32,N=None,ex=b'',key=1,count=3,mode=2,payload=b'\x01\x02\x1d',length=None,digest=None,extra=b'',badW=None):
    uv=o.uv;f=bytes([N is not None]);h=hashlib.sha256(b'PRMC-data-v1\x00'+f+(b'' if N is None else uv(N))+b''.join(map(uv,vs))).digest() if digest is None else digest
    hd=b'PRMC\x01'+f+(uv(W) if badW is None else badW)+b''.join(map(uv,(B,n,ne,nb,span)))+(b'' if N is None else uv(N))+h
    directory=uv(key)+uv(count)+bytes([mode])+uv(len(payload) if length is None else length) if nb else b''
    return sign(hd+ex+directory+payload+extra)

def main():
    assert both(fixture())==([0,2,31],None)
    frames=prmc.compress(b'\x01\x02\x1d')
    cases={
      'unknown_mode':fixture(mode=4),'count_mismatch':fixture(count=4),'zero_key_delta':fixture(key=0),'zero_payload_length':fixture(length=0),
      'invalid_span':fixture(span=31),'trailing_delta_byte':fixture(payload=b'\x01\x02\x1d\x01'),'nonminimal_W':fixture(badW=b'\x81\x00'),
      'bitmap_padding':fixture(B=31,mode=0,payload=b'\x05\x00\x00\x80'),'zero_delta':fixture(payload=b'\x01\x00\x1f'),
      'regular_exception':fixture(ne=1,ex=b'\x00',n=4),'invalid_pair':fixture(N=5),'incorrect_inner_digest':fixture(digest=bytes(32)),
      'concatenated_frames':fixture(mode=3,payload=frames+frames),'zero_W':fixture(W=0),'zero_B':fixture(B=0),'extra_payload':fixture(extra=b'\x00')}
    for name,b in cases.items():
        assert both(b) is None,name
        print(name,'REJECTED by both')
    print('PASS:',len(cases),'directed invalid fixtures; 1 positive control')
if __name__=='__main__':main()
