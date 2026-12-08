"""Deterministic test oracle: Python sorted lists, bisect, gcd and hashlib."""
import bisect, hashlib, random, math, sys, unittest
from prmc import *

class CodecTests(unittest.TestCase):
    def roundtrip(self,v,W,B,N=None):
        blob=encode(v,W,B,N);a=Archive(blob,cache_blocks=0)
        self.assertEqual(list(a.values()),v);self.assertTrue(a.verify())
        for k,x in enumerate(v):
            self.assertEqual(a.select(k),x);self.assertTrue(a.contains(x))
        for x in set([0,1,MAX_INT,MAX_INT+1]+[y+d for y in v[:20] for d in (-1,0,1)]):
            self.assertEqual(a.rank(x),bisect.bisect_left(v,x));self.assertEqual(a.contains(x),x in v)
        with self.assertRaises(IndexError):a.select(len(v))
        if N is not None:self.assertEqual(list(a.pairs()),[(x,N-x) for x in v])
        self.assertEqual(blob,encode(v,W,B,N))
        return a
    def test_boundaries(self):
        for W in (1,6,30,210,2310,30030):
            for B in (1,7,8,31,4096,65536):
                for v in ([],[0],[1],[2,3,5,7,11,13], [0,1,MAX_INT-1,MAX_INT],list(range(100))):
                    self.roundtrip(v,W,B)
        for N in (0,2,38,835396,MAX_INT-1,MAX_INT):
            v=sorted(set(x for x in (0,1,2,3,5,7,13,17,100,2**250) if 2*x<N))
            for W in (1,30,30030):
                if N%2 and W>1:continue
                self.roundtrip(v,W,13,N)
    def test_random(self):
        r=random.Random(20261208)
        for i in range(160):
            W=r.choice((1,6,30,210,2310,30030));B=r.choice((1,7,64,256,4096,65536))
            origin=r.choice((0,10**9,2**255));v=sorted({origin+r.randrange(10000) for _ in range(r.randrange(80))})
            self.roundtrip(v,W,B)
            if i%4==0:self.roundtrip(v,W,B,2*(origin+10001)) if origin<2**255 else None
    def test_four_modes(self):
        r=random.Random(42);seen=set()
        for v,B in [([1],65536),(list(range(64)),64),(list(range(65536)),65536),(sorted(r.sample(range(65536),5000)),65536),(list(range(0,65536,200)),65536)]:
            a=Archive(encode(v,1,B));seen.update(e.mode for e in a.entries);self.assertEqual(list(a.values()),v)
        self.assertEqual(seen,{0,1,2,3})
    def test_lazy(self):
        v=list(range(0,100000,7));a=Archive(encode(v,1,1024),0)
        self.assertEqual(a.block_reads,0)
        self.assertTrue(a.contains(70000));self.assertEqual(a.block_reads,1)
        self.assertEqual(a.rank(70000),10000);self.assertEqual(a.block_reads,2)
        self.assertEqual(a.select(10000),70000);self.assertEqual(a.block_reads,3)
    def test_auto_and_independent(self):
        from reference_decode import decode
        r=random.Random(222)
        for v,N in [(sorted(r.sample(range(10000),300)),None),([0,2,17,MAX_INT],None),([1,5,11,17],38)]:
            blobs=[encode(v,W,4096,N) for W in (1,210,30030)]
            b=encode_best(v,(1,210,30030),4096,N)
            self.assertEqual(len(b),min(map(len,blobs)))
            for candidate in blobs:self.assertEqual(decode(candidate),(v,N))
    def test_invalid_input(self):
        for v in ([1,1],[2,1],[-1],[MAX_INT+1],[1.5]):
            with self.assertRaises((ValueError,TypeError)):encode(v)
        for W,B,N,v in ((0,1,None,[]),(30031,1,None,[]),(1,0,None,[]),(2,1,3,[1]),(1,1,10,[5])):
            with self.assertRaises(FormatError):encode(v,W,B,N)
    def test_corruption(self):
        v=list(range(17,100,2));blob=encode(v,30,32)
        for i in range(len(blob)):
            b=bytearray(blob);b[i]^=1
            with self.assertRaises(FormatError):Archive(b).verify()
        for i in range(len(blob)):
            with self.assertRaises(FormatError):Archive(blob[:i]).verify()
        # Recomputed unkeyed outer checksum: exercise parser, not only hash.
        def sign(b):return bytes(b)+hashlib.sha256(b).digest()
        base=bytearray(blob[:-32]);p=Archive(blob).payload_start
        for i,new in [(0,0),(4,2),(5,2),(6,0),(7,0)]:
            b=base.copy();b[i]=new
            with self.assertRaises(FormatError):Archive(sign(b)).verify()
        # Change decoded checksum and payload separately, re-sign file.
        c=Cursor(base);c.take(6)
        for _ in range(6):c.var()
        b=base.copy();b[c.pos]^=1
        with self.assertRaises(FormatError):Archive(sign(b)).verify()
        b=base.copy();b[p]^=1
        with self.assertRaises(FormatError):Archive(sign(b)).verify()
        # Re-signed truncations and bounded mutations: either reject or exactly match canonical data.
        for i in range(len(base)):
            with self.assertRaises(FormatError):Archive(sign(base[:i])).verify()
        for i in range(len(base)):
            b=base.copy();b[i]^=0x80
            try:a=Archive(sign(b));a.verify()
            except FormatError:continue
            self.assertEqual(list(a.values()),v)
        for raw in (b'',b'abc',compress(b'x'*1000),compress(b'x')+compress(b'y')):
            with self.assertRaises(FormatError):decompress(raw,10)

if __name__=='__main__':unittest.main(verbosity=2)
