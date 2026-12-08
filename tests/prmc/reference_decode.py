"""Independent valid-file decoder for cross-checking PRMC v1 wire representation.
Not a hardened parser: use the main Archive.verify for validation.
Uses a different varint reader, integer bit enumeration and residue calculation.
"""
import ctypes as C, ctypes.util, hashlib, math

def decode(blob):
    assert blob[:5]==b'PRMC\x01' and hashlib.sha256(blob[:-32]).digest()==blob[-32:]
    data=iter(blob[5:-32]);flag=next(data)
    def read():
        value=shift=0
        while True:
            b=next(data);value+=(b%128)*128**shift;shift+=1
            if b<128:return value
    W,B,n,ne,nb,span=[read() for _ in range(6)];N=read() if flag else None
    digest=bytes(next(data) for _ in range(32));exc=[];x=0
    for _ in range(ne):x+=read();exc.append(x)
    directory=[];k=-1
    for _ in range(nb):
        k+=read();directory.append((k,read(),next(data),read()))
    R=[r for r in range(W) if math.gcd(W,r)==1 and (N is None or math.gcd(W,N-r)==1)]
    z=C.CDLL(ctypes.util.find_library('zstd'));z.ZSTD_getFrameContentSize.argtypes=[C.c_void_p,C.c_size_t];z.ZSTD_getFrameContentSize.restype=C.c_ulonglong;z.ZSTD_decompress.argtypes=[C.c_void_p,C.c_size_t,C.c_void_p,C.c_size_t];z.ZSTD_decompress.restype=C.c_size_t
    out=[]
    for key,count,mode,length in directory:
        raw=bytes(next(data) for _ in range(length))
        if mode&1:
            size=z.ZSTD_getFrameContentSize(raw,length);buf=C.create_string_buffer(size);assert z.ZSTD_decompress(buf,size,raw,length)==size;raw=buf.raw
        if mode<2:positions=[j for j in range(B) if raw[j//8] & (1<<(j%8))]
        else:
            positions=[];x=-1;val=shift=0
            for b in raw:
                val+=(b&127)<<shift;shift+=7
                if b<128:x+=val;positions.append(x);val=shift=0
        assert len(positions)==count
        for off in positions:
            u=key*B+off;q,j=divmod(u,len(R));out.append(W*q+R[j])
    assert next(data,None) is None
    out=sorted(out+exc);assert len(out)==n
    return out,N
