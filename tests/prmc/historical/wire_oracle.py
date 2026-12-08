"""Independent bounded PRMC v1 validation oracle; libzstd and SHA-256 trusted."""
import ctypes as C, ctypes.util, hashlib, math
from functools import lru_cache
MAX=(1<<256)-1
class Invalid(ValueError): pass

def need(ok,why):
    if not ok: raise Invalid(why)

def scalar(data,pos,limit,fuel=37):
    need(fuel>0 and pos<len(data),'scalar truncation/fuel')
    b=data[pos]
    if b<128: v,end=b,pos+1
    else:
        hi,end=scalar(data,pos+1,MAX+1,fuel-1)
        need(hi>0,'noncanonical scalar');v=b-128+128*hi
    need(v<=limit,'scalar bound');return v,end

def uv(n):
    q,r=divmod(n,128);return bytes([r+128])+uv(q) if q else bytes([r])

@lru_cache(maxsize=32)
def residues(W,nmod):
    return tuple(i for i in range(W) if math.gcd(i,W)==1 and (nmod is None or math.gcd(nmod-i,W)==1))

_z=C.CDLL(ctypes.util.find_library('zstd') or 'libzstd.so.1')
for name,types,result in [('ZSTD_getFrameContentSize',[C.c_void_p,C.c_size_t],C.c_ulonglong),('ZSTD_findFrameCompressedSize',[C.c_void_p,C.c_size_t],C.c_size_t),('ZSTD_decompress',[C.c_void_p,C.c_size_t,C.c_void_p,C.c_size_t],C.c_size_t),('ZSTD_isError',[C.c_size_t],C.c_uint)]:
    f=getattr(_z,name);f.argtypes=types;f.restype=result

def expand(b,limit):
    need(len(b)>=6 and b[:4]==b'\x28\xb5\x2f\xfd','frame magic')
    if not b[4]&32:
        w=b[5];base=1<<(10+(w>>3));need(base+base//8*(w&7)<=8*1024*1024,'window policy')
    size=_z.ZSTD_getFrameContentSize(b,len(b));need(size<=limit,'frame bound')
    sz=_z.ZSTD_findFrameCompressedSize(b,len(b));need(not _z.ZSTD_isError(sz) and sz==len(b),'frame framing')
    buf=C.create_string_buffer(max(1,size));actual=_z.ZSTD_decompress(buf,size,b,len(b))
    need(not _z.ZSTD_isError(actual) and actual==size,'frame decode');return buf.raw[:size]

def decode(blob):
    need(70<=len(blob)<=16*1024*1024,'file length policy');data=blob[:-32]
    need(hashlib.sha256(data).digest()==blob[-32:],'outer digest')
    need(data[:5]==b'PRMC\x01' and data[5] in (0,1),'header');flag=data[5];pos=6
    def read(lim=MAX):
        nonlocal pos
        v,pos=scalar(data,pos,lim);return v
    W=read(30030);B=read(1<<20);n=read(10_000_000);ne=read(n);nb=read(n-ne);span=read(MAX+1);N=read() if flag else None
    need(W>0 and B>0 and ne+nb<=100_000,'header bounds')
    R=residues(W,None if N is None else N%W);need(bool(R),'empty residues');Rset=set(R)
    need(pos+32<=len(data),'digest length');digest=data[pos:pos+32];pos+=32
    exceptions=[];v=0
    for i in range(ne):
        d=read();v+=d;need(v<=MAX and (i==0 or d>0),'exception ordering')
        need(v%W not in Rset and (N is None or 2*v<N),'exception semantics');exceptions.append(v)
    directory=[];k=-1;total=work=lengths=0
    for i in range(nb):
        d=read(MAX+1);need(d>0,'key delta');k+=d;need(k*B<span,'key span')
        c=read(B);need(c>0,'count');total+=c;need(total<=n-ne,'count sum')
        need(pos<len(data),'mode truncated');m=data[pos];pos+=1;need(m<=3,'mode')
        l=read(1<<30);need(l>0,'length');lengths+=l;work+=(B+7)//8 if m<2 else 3*c
        need(work<=128*1024*1024,'work budget');directory.append((k,c,m,l))
    need(total==n-ne and ((nb==0 and span==0) or (nb>0 and (span-1)//B==k)),'directory count/span')
    need(lengths==len(data)-pos,'payload length')
    values=[];end=-1
    for k,c,m,l in directory:
        raw=data[pos:pos+l];pos+=l;limit=(B+7)//8 if m<2 else 3*c
        if m&1:raw=expand(raw,limit)
        need(len(raw)<=limit,'raw bound')
        if m<2:
            need(len(raw)==limit,'bitmap length')
            offsets=[8*i+b for i,x in enumerate(raw) if x for b in range(8) if x & 2**b]
        else:
            offsets=[];p=0;last=-1
            for _ in range(c):
                d,p=scalar(raw,p,B);need(d>0,'delta positivity');last+=d;offsets.append(last)
            need(p==len(raw),'delta suffix')
        need(len(offsets)==c and 0<=offsets[-1]<B,'block cardinality/padding')
        for off in offsets:
            end=k*B+off;need(end<span,'coordinate span')
            q,j=divmod(end,len(R));x=W*q+R[j]
            need(x<=MAX and (N is None or 2*x<N),'domain');values.append(x)
    need((not directory and span==0) or end+1==span,'exact final span')
    out=sorted(values+exceptions)
    need(len(out)==n and all(a<b for a,b in zip(out,out[1:])),'set cardinality/order')
    h=hashlib.sha256(b'PRMC-data-v1\x00'+bytes([flag])+(b'' if N is None else uv(N)))
    for x in out:h.update(uv(x))
    need(h.digest()==digest,'semantic digest');return out,N
