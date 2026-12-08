"""Same-runner PRMC v1 reference, using the exact Stage 03 source hash."""
import array, bisect, hashlib, json, math, random, resource, sys, time
from pathlib import Path
import prmc
def timed(fn,*args):
    t=time.perf_counter_ns(); v=fn(*args);return v,(time.perf_counter_ns()-t)/1000
def stats(v):
    v=sorted(v);return [v[len(v)//2],v[int(len(v)*.99)]]
def main(d,W):
    raw=Path(d+'.u32').read_bytes(); a=array.array('I');a.frombytes(raw)
    assert sys.byteorder=='little' and a.itemsize==4
    t=time.perf_counter();blob=prmc.encode(a,W,65536);enc=time.perf_counter()-t
    t=time.perf_counter();ar=prmc.Archive(blob,0);out=array.array('I',ar.values());assert out==a and ar.verify();dec=time.perf_counter()-t
    print(json.dumps(dict(dataset=d,codec='prmc',W=W,n=len(a),bytes=len(blob),encode_s=enc,decode_verify_s=dec,rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,sha256=hashlib.sha256(raw).hexdigest(),archive_sha256=hashlib.sha256(blob).hexdigest(),zstd=prmc.zstd_version(),status='PASS')),flush=True)
    if d not in ('2m','shift') or W!=30030:return
    g=random.Random(31); q=[]
    for _ in range(1000):
        k=g.randrange(len(a));p=a[k];y=p+1
        while math.gcd(y,W)!=1 or (bisect.bisect_left(a,y)<len(a) and a[bisect.bisect_left(a,y)]==y):y+=1
        q.append((p,y,bisect.bisect_left(a,y),k))
    Path(d+'.queries').write_text(''.join(f'{p} {y} {r} {k}\n' for p,y,r,k in q))
    for cache in (0,8):
        ar=prmc.Archive(blob,cache)
        for rep in range(2 if cache else 1):
            times=[[],[],[],[]];before=ar.block_reads
            for p,y,r,k in q:
                for i,(fn,x,expected) in enumerate(((ar.contains,p,True),(ar.contains,y,False),(ar.rank,y,r),(ar.select,k,p))):
                    v,t=timed(fn,x);assert v==expected;times[i].append(t)
            print(json.dumps(dict(dataset=d,codec='prmc',W=W,cache=cache,repeat=rep,query_us=[stats(v) for v in times],blocks_read=ar.block_reads-before,status='PASS')),flush=True)
if __name__=='__main__':main(sys.argv[1],int(sys.argv[2]))
