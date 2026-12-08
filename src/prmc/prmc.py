"""PRMC v1 reference codec. Sorted unique unsigned integers (<=256 bits).
Exact set membership and order statistics, not a primality test.
Requires Python >=3.10 and system libzstd (RFC 8878 frames).
"""
from bisect import bisect_left, bisect_right
from collections import Counter, OrderedDict
from dataclasses import dataclass
from functools import lru_cache
import ctypes as C
import ctypes.util
import hashlib
import math
import struct
import heapq
import operator

MAGIC = b'PRMC\x01'
MAX_INT = (1 << 256) - 1
MAX_W = 30030
MAX_BLOCK = 1 << 20
MAX_COUNT = 100_000_000
MAX_FILE = 1 << 30
MODES = ('bitmap/raw', 'bitmap/zstd', 'delta/raw', 'delta/zstd')

class FormatError(ValueError):
    pass

def require(ok, msg):
    if not ok:
        raise FormatError(msg)

def uv(n):
    if not isinstance(n, int) or not 0 <= n <= MAX_INT+1:
        raise ValueError('integer outside varint field bound')
    out = bytearray()
    while n >= 128:
        out.append((n & 127) | 128)
        n >>= 7
    out.append(n)
    return bytes(out)

class Cursor:
    def __init__(self, data):
        self.data, self.pos = data, 0
    def take(self, n):
        require(0 <= n <= len(self.data)-self.pos, 'truncated field')
        v = self.data[self.pos:self.pos+n]
        self.pos += n
        return v
    def var(self, limit=MAX_INT):
        n = 0
        for i in range(37):
            b = self.take(1)[0]
            n |= (b & 127) << (7*i)
            if b < 128:
                require(i == 0 or b != 0, 'nonminimal varint')
                require(n <= limit, 'varint exceeds bound')
                return n
        raise FormatError('unterminated varint')

_z = C.CDLL(ctypes.util.find_library('zstd') or 'libzstd.so.1')
for _n,_a,_r in [
    ('ZSTD_versionString',[],C.c_char_p),
    ('ZSTD_compressBound',[C.c_size_t],C.c_size_t),
    ('ZSTD_compress',[C.c_void_p,C.c_size_t,C.c_void_p,C.c_size_t,C.c_int],C.c_size_t),
    ('ZSTD_decompress',[C.c_void_p,C.c_size_t,C.c_void_p,C.c_size_t],C.c_size_t),
    ('ZSTD_getFrameContentSize',[C.c_void_p,C.c_size_t],C.c_ulonglong),
    ('ZSTD_findFrameCompressedSize',[C.c_void_p,C.c_size_t],C.c_size_t),
    ('ZSTD_isError',[C.c_size_t],C.c_uint)]:
    f=getattr(_z,_n);f.argtypes=_a;f.restype=_r

def zstd_version():
    return _z.ZSTD_versionString().decode()

def compress(data, level=3):
    out=C.create_string_buffer(_z.ZSTD_compressBound(len(data)))
    n=_z.ZSTD_compress(out,len(out),data,len(data),level)
    require(not _z.ZSTD_isError(n),'Zstd compression failed')
    return out.raw[:n]

def decompress(data, limit):
    require(data[:4] == b'\x28\xb5\x2f\xfd', 'invalid Zstd magic')
    n=_z.ZSTD_getFrameContentSize(data,len(data))
    require(n <= limit,'unknown or excessive frame size')
    frame=_z.ZSTD_findFrameCompressedSize(data,len(data))
    require(not _z.ZSTD_isError(frame) and frame == len(data),'not exactly one frame')
    out=C.create_string_buffer(max(1,n))
    ret=_z.ZSTD_decompress(out,n,data,len(data))
    require(not _z.ZSTD_isError(ret) and ret == n,'invalid Zstd frame')
    return out.raw[:n]

@lru_cache(maxsize=32)
def wheel(W, residue_N=None):
    require(1 <= W <= MAX_W, 'wheel out of range')
    R=tuple(r for r in range(W) if math.gcd(r,W)==1 and
            (residue_N is None or math.gcd(residue_N-r,W)==1))
    require(bool(R),'empty residue table; use W=1')
    rank={r:j for j,r in enumerate(R)}
    return R, rank

def table(W,N):
    return wheel(W,None if N is None else N%W)

def canonical_hash(values,N=None):
    h=hashlib.sha256(b'PRMC-data-v1\x00'+bytes([N is not None])+(b'' if N is None else uv(N)))
    for x in values: h.update(uv(x))
    return h.digest()

# Bit order: LSB first. A full fixed-span block has ceil(B/8) bytes.
BIT_POS=tuple(tuple(i for i in range(8) if b>>i&1) for b in range(256))

def payloads(offsets,B,level):
    bits=bytearray((B+7)//8)
    d=bytearray(); last=-1
    for x in offsets:
        bits[x//8] |= 1<<(x%8)
        d.extend(uv(x-last)); last=x
    b, d=bytes(bits),bytes(d)
    return (b,compress(b,level),d,compress(d,level))

@dataclass(frozen=True)
class Entry:
    key: int
    count: int
    mode: int
    length: int
    start: int
    prefix: int


def encode(values, W=30030, B=65536, N=None, level=3):
    """Encode a canonical sorted unique set, or lower members p<N-p of fixed-sum pairs.
    Raw exceptions may be arbitrary nonregular integers. Empty sets supported.
    """
    require(isinstance(W,int) and 1<=W<=MAX_W,'invalid W')
    require(isinstance(B,int) and 1<=B<=MAX_BLOCK,'invalid block size')
    require(N is None or isinstance(N,int) and 0<=N<=MAX_INT,'invalid pair sum')
    require(isinstance(level,int) and 1<=level<=19,'invalid compression level')
    R, ranks = table(W,N); t=len(R)
    exceptions=[]; directory=bytearray(); body=bytearray(); offsets=[]
    prev=-1; prevkey=-1; key=None; count=0; span=0; blocks=0
    h=hashlib.sha256(b'PRMC-data-v1\x00'+bytes([N is not None])+(b'' if N is None else uv(N)))
    def flush():
        nonlocal blocks,prevkey
        if not offsets:return
        p=payloads(offsets,B,level)
        # Same fixed mode byte for each option; compare actual serialized lengths.
        mode=min(range(4),key=lambda i:(len(p[i])+len(uv(len(p[i]))),i))
        data=p[mode]
        directory.extend(uv(key-prevkey));directory.extend(uv(len(offsets)))
        directory.append(mode);directory.extend(uv(len(data)));body.extend(data)
        prevkey=key;blocks+=1
    for v in values:
        x=operator.index(v)
        require(0<=x<=MAX_INT and x>prev,'input must be sorted unique unsigned integers')
        require(N is None or 2*x<N,'pair mode requires lower member p<q')
        count+=1;require(count<=MAX_COUNT,'too many values');prev=x;h.update(uv(x))
        q,r=divmod(x,W);j=ranks.get(r)
        if j is None:exceptions.append(x);continue
        u=q*t+j; k,o=divmod(u,B)
        if key!=k:
            flush();offsets=[];key=k
        offsets.append(o);span=u+1
    flush()
    head=MAGIC+bytes([N is not None])+uv(W)+uv(B)+uv(count)+uv(len(exceptions))+uv(blocks)+uv(span)
    if N is not None:head+=uv(N)
    # Delta-coded exceptions, first value absolute.
    exc=bytearray();last=0
    for i,x in enumerate(exceptions):exc.extend(uv(x-last));last=x
    blob=head+h.digest()+exc+directory+body
    require(len(blob)+32<=MAX_FILE,'file too large')
    return bytes(blob)+hashlib.sha256(blob).digest()

@dataclass(frozen=True)
class Block:
    # Bitmap queries operate on packed bits, not a materialized list of offsets.
    raw: bytes | None
    bits: int
    offsets: tuple
    count: int
    def rank(self,o):
        if self.raw is not None:return (self.bits & ((1<<o)-1)).bit_count()
        return bisect_left(self.offsets,o)
    def contains(self,o):
        if self.raw is not None:return bool((self.bits>>o)&1)
        j=bisect_left(self.offsets,o);return j<len(self.offsets) and self.offsets[j]==o
    def select(self,k):
        if self.raw is None:return self.offsets[k]
        # Binary search by prefix population; ordinal is zero based.
        lo,hi=0,self.bits.bit_length()-1
        while lo<hi:
            mid=(lo+hi)//2
            if self.rank(mid+1)>k:hi=mid
            else:lo=mid+1
        return lo
    def __iter__(self):
        if self.raw is None:return iter(self.offsets)
        return (8*j+b for j,v in enumerate(self.raw) for b in BIT_POS[v])


class Archive:
    """Parse header and directory; validate file hash on open. Decode blocks on demand.
    Call verify() for a full semantic validation before trusting an untrusted archive.
    """
    def __init__(self, data, cache_blocks=1):
        require(0<=cache_blocks<=32,'invalid cache size')
        require(len(data)<=MAX_FILE and len(data)>=70,'invalid file size')
        self.data=bytes(data);self.cache_limit=cache_blocks;self.cache=OrderedDict();self.block_reads=0
        body=memoryview(self.data)[:-32]
        require(hashlib.sha256(body).digest()==self.data[-32:],'file checksum mismatch')
        c=Cursor(body)
        require(bytes(c.take(5))==MAGIC,'bad magic/version')
        flag=c.take(1)[0];require(flag in (0,1),'unknown flags')
        self.W=c.var(MAX_W);self.B=c.var(MAX_BLOCK)
        require(self.W>0 and self.B>0,'zero wheel/block')
        self.count=c.var(MAX_COUNT);ne=c.var(self.count);nb=c.var(self.count-ne)
        self.span=c.var(MAX_INT+1);self.N=c.var() if flag else None
        self.digest=bytes(c.take(32));self.R,self.ranks=table(self.W,self.N);self.t=len(self.R)
        self.exceptions=[];last=0
        for i in range(ne):
            d=c.var();x=last+d
            require(x<=MAX_INT and (i==0 or d>0),'invalid exception order')
            require(x%self.W not in self.ranks,'noncanonical exception')
            require(self.N is None or 2*x<self.N,'invalid pair exception')
            self.exceptions.append(x);last=x
        entries=[];lastkey=-1;prefix=0;total_len=0
        for _ in range(nb):
            d=c.var(MAX_INT+1);require(d>0,'duplicate block key');key=lastkey+d
            require(key*self.B<self.span,'block beyond span')
            n=c.var(self.B);require(n>0 and prefix+n<=self.count-ne,'bad block cardinality')
            mode=c.take(1)[0];require(mode<4,'unknown block codec')
            length=c.var(MAX_FILE);require(length>0,'empty block payload')
            entries.append(Entry(key,n,mode,length,total_len,prefix));prefix+=n;total_len+=length;lastkey=key
        require(prefix==self.count-ne,'cardinality mismatch')
        require((nb==0 and self.span==0) or (nb>0 and (self.span-1)//self.B==lastkey),'invalid span')
        require(total_len==len(body)-c.pos,'payload length mismatch')
        self.payload_start=c.pos;self.entries=entries;self.keys=[e.key for e in entries];self.prefix=[e.prefix for e in entries]+[prefix];self.regular_count=prefix
    def _value(self,u):
        q,j=divmod(u,self.t);return q*self.W+self.R[j]
    def _block(self,i):
        if i in self.cache:
            self.cache.move_to_end(i);return self.cache[i]
        e=self.entries[i];s=self.payload_start+e.start;raw=self.data[s:s+e.length]
        bitmap=e.mode<2;max_raw=(self.B+7)//8 if bitmap else 3*e.count
        if e.mode%2:raw=decompress(raw,max_raw)
        require(len(raw)<=max_raw,'oversized block')
        if bitmap:
            require(len(raw)==max_raw,'wrong bitmap length')
            bits=int.from_bytes(raw,"little"); n=bits.bit_count(); last=bits.bit_length()-1
            block=Block(raw,bits,(),n)
        else:
            c=Cursor(raw);a=[];last=-1
            for _ in range(e.count):
                d=c.var(self.B);require(d>0,'duplicate delta');last+=d;a.append(last)
            require(c.pos==len(raw),'trailing delta bytes');n=len(a);block=Block(None,0,tuple(a),n)
        require(n==e.count and 0<=last<self.B,'invalid block cardinality/padding')
        end=e.key*self.B+last
        require(end<self.span and (i!=len(self.entries)-1 or end+1==self.span),'invalid final coordinate')
        x=self._value(end);require(x<=MAX_INT and (self.N is None or 2*x<self.N),'decoded value outside domain')
        self.block_reads+=1
        if self.cache_limit:
            self.cache[i]=block
            if len(self.cache)>self.cache_limit:self.cache.popitem(last=False)
        return block
    def _rank_regular(self,x):
        if x<=0:return 0
        q,r=divmod(x,self.W);u=q*self.t+bisect_left(self.R,r)
        k,o=divmod(u,self.B);i=bisect_left(self.keys,k)
        return self.prefix[i]+(self._block(i).rank(o) if i<len(self.keys) and self.keys[i]==k and o else 0)
    def rank(self,x):
        """Number of stored lower members / values strictly less than x."""
        return self._rank_regular(x)+bisect_left(self.exceptions,x)
    def contains(self,x):
        if not 0<=x<=MAX_INT:return False
        q,r=divmod(x,self.W);j=self.ranks.get(r)
        if j is None:
            i=bisect_left(self.exceptions,x);return i<len(self.exceptions) and self.exceptions[i]==x
        k,o=divmod(q*self.t+j,self.B);i=bisect_left(self.keys,k)
        if i==len(self.keys) or self.keys[i]!=k:return False
        return self._block(i).contains(o)
    def _select_regular(self,k):
        i=bisect_right(self.prefix,k)-1
        return self._value(self.keys[i]*self.B+self._block(i).select(k-self.prefix[i]))
    def select(self,k):
        """Zero-based ordinal, including raw exceptions, without full decompression."""
        if not 0<=k<self.count:raise IndexError(k)
        lo,hi=0,len(self.exceptions)
        while lo<hi:
            i=(lo+hi)//2;pos=self._rank_regular(self.exceptions[i])+i
            if pos==k:return self.exceptions[i]
            if pos<k:lo=i+1
            else:hi=i
        return self._select_regular(k-lo)
    def values(self):
        return heapq.merge(self.exceptions,(self._value(e.key*self.B+o) for i,e in enumerate(self.entries) for o in self._block(i)))
    def pairs(self):
        if self.N is None:raise ValueError('not pair mode')
        return ((x,self.N-x) for x in self.values())
    def verify(self):
        h=hashlib.sha256(b'PRMC-data-v1\x00'+bytes([self.N is not None])+(b'' if self.N is None else uv(self.N)))
        last=-1;n=0
        for x in self.values():
            require(x>last,'nonunique decoded sequence');last=x;n+=1;h.update(uv(x))
        require(n==self.count and h.digest()==self.digest,'decoded checksum mismatch')
        return True
    def mode_counts(self):return dict(Counter(MODES[e.mode] for e in self.entries))

def encode_best(values, wheels=(1,210,2310,30030), B=65536, N=None, level=3):
    """Optional exhaustive wheel choice by total serialized bytes, not a speed heuristic."""
    xs=tuple(values);best=None
    for W in wheels:
        if N is not None and not any(math.gcd(r,W)==math.gcd(N-r,W)==1 for r in range(W)):
            continue
        blob=encode(xs,W,B,N,level)
        if best is None or len(blob)<len(best):best=blob
    require(best is not None,'no eligible wheel');return best
