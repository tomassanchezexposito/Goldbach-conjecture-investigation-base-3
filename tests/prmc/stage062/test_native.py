"""Deterministic cross-language replay. Native results alone are not authorization."""
import bisect, hashlib, json, os, random, subprocess, sys, tempfile, time
from pathlib import Path
root=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(root/"src/prmc"))
import prmc

def main():
    exe=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    g=random.Random(62026);valid=queries=mut=reject=accepted_same=byte_equal=lazy_replays=lazy_queries=0;historical=[]
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"in.prmc";q=Path(d)/"native.prmc";t=Path(d)/"values.txt"
        def run(*a,inp=None):
            return subprocess.run([str(exe),*map(str,a)],input=inp,capture_output=True,timeout=60)
        def expect(r):
            assert r.returncode==0,(r.args,r.returncode,r.stderr[:2000])
            return r.stdout
        def exact(blob,xs,N,do_queries=True):
            nonlocal valid,queries,lazy_replays,lazy_queries
            p.write_bytes(blob)
            expected=("set\n" if N is None else f"pair {N}\n")+"".join(f"{x}\n" for x in xs)
            assert expect(run("decode",p))==expected.encode()
            valid+=1
            for cache in (0,1,32):
                assert expect(run('decode-lazy',p,cache))==expected.encode()
                lazy_replays+=1
            if do_queries:
                requests=[];answers=[]
                for x in [-1,0,prmc.MAX_INT,prmc.MAX_INT+1]+[g.getrandbits(256) for _ in range(3)]+list(xs[:5]):
                    requests.extend([f"rank {x}",f"contains {x}"])
                    i=bisect.bisect_left(xs,x);answers.extend([str(i),str(int(i<len(xs) and xs[i]==x))])
                for i in {0,len(xs)//2,len(xs)-1} if xs else set():
                    requests.append(f"select {i}");answers.append(str(xs[i]))
                assert expect(run("query",p,inp=("\n".join(requests)+"\n").encode())).decode().splitlines()==answers
                queries+=len(answers)
                for cache in (0,1,32):
                    assert expect(run('query-lazy',p,cache,inp=('\n'.join(requests)+'\n').encode())).decode().splitlines()==answers
                    lazy_queries+=len(answers)
        corpus=[]
        cases=int(os.environ.get('PRMC_CASES','250')); mutations=int(os.environ.get('PRMC_MUTATIONS','1024'))
        for i in range(cases):
            W=g.choice([1,6,30,210,2310,30030]);B=g.choice([1,7,64,1024,65536,1<<20])
            base=g.choice([0,2**64-2048,2**128,2**250,prmc.MAX_INT-2048])
            xs=sorted({base+g.randrange(2049) for _ in range(g.randrange(41))})
            N=2*(base+2049) if i%4==0 and base<2**254 else None
            if N is not None and not any(__import__("math").gcd(r,W)==__import__("math").gcd(N-r,W)==1 for r in range(W)):W=1
            blob=prmc.encode(xs,W,B,N)
            exact(blob,xs,N)
            t.write_text("".join(f"{x}\n" for x in xs))
            expect(run("encode",t,q,W,B,"-" if N is None else N,3))
            nb=q.read_bytes();a=prmc.Archive(nb);assert a.verify() and list(a.values())==xs and a.N==N
            byte_equal+=nb==blob
            exact(nb,xs,N,False)
            if i<40:corpus.append((blob,xs,N))
        for mode in range(4):
            xs=[1,3,7];B=16;raw=prmc.payloads(xs,B,3)[mode]
            head=prmc.MAGIC+b'\x00'+b''.join(map(prmc.uv,[1,B,len(xs),0,1,8]))+prmc.canonical_hash(xs)
            body=head+b'\x01\x03'+bytes([mode])+prmc.uv(len(raw))+raw
            exact(body+hashlib.sha256(body).digest(),xs,None)
        for i in range(mutations):
            b,xs,N=corpus[i%len(corpus)]
            body=bytearray(b[:-32])
            if i%4==0: bad=b[:g.randrange(len(b))]
            else:
                body[g.randrange(len(body))]^=1<<g.randrange(8)
                bad=bytes(body)+hashlib.sha256(body).digest()
            p.write_bytes(bad);r=run("decode",p)
            try:
                a=prmc.Archive(bad);a.verify();py=(a.N,list(a.values()))
            except prmc.FormatError:py=None
            if r.returncode==0:
                assert py is not None,(i,"native accepted Python-invalid")
                N2,v=py;assert r.stdout.decode().splitlines()==["set" if N2 is None else f"pair {N2}"]+list(map(str,v))
                assert (N2,v)==(N,xs),(i,"mutation changed semantics");accepted_same+=1
            else:
                assert r.returncode in (2,3) and not r.stdout,(i,r.returncode,r.stderr[:1000])
                # Profile rejection is not a grammar verdict.
                if r.returncode==2:assert py is None,(i,"native rejected Python-valid")
                reject+=1
            mut+=1
        for row in ([] if os.environ.get('PRMC_SKIP_HISTORICAL') else json.loads((root/"tests/prmc/fixtures/expected_python_observation.json").read_text())):
            path=root/"tests/prmc/fixtures"/row["file"];blob=path.read_bytes();assert hashlib.sha256(blob).hexdigest()==row["sha256"]
            a=prmc.Archive(blob);assert a.verify()
            xs=list(a.values());assert len(xs)==row["count"]
            start=time.perf_counter();r=expect(run("decode",path));elapsed=time.perf_counter()-start
            head,sep,values=r.partition(b"\n")
            assert head==(b"set" if row["N"] is None else f"pair {row['N']}".encode())
            assert hashlib.sha256(values).hexdigest()==row["sequence_sha256_decimal_lf"]
            assert values=="".join(f"{v}\n" for v in xs).encode()
            (out/(row["file"]+".txt")).write_bytes(r)
            p.write_bytes(blob)
            request=[];answer=[]
            for _ in range(1000):
                k=g.randrange(len(xs));x=xs[k];y=x+1
                request.extend([f"select {k}",f"rank {y}",f"contains {x}"])
                answer.extend([str(x),str(bisect.bisect_left(xs,y)),"1"])
            assert expect(run("query",p,inp=("\n".join(request)+"\n").encode())).decode().splitlines()==answer
            queries+=len(answer)
            # Same historical workload; include no-cache and 1/32-block cache.
            for cache in (0,1,32):
                assert expect(run("query-lazy",p,cache,inp=("\n".join(request)+"\n").encode())).decode().splitlines()==answer
                lazy_queries+=len(answer)
            stats={}
            for cache in (None,0,1,32):
                argv=("stats",p) if cache is None else ("stats-lazy",p,cache)
                z=list(map(int,expect(run(*argv)).split()))
                assert z[0]==len(xs) and z[1]==len(blob)
                stats["eager" if cache is None else str(cache)]=dict(offset_capacity_bytes=z[2],block_reads=z[3])
            assert stats["0"]["offset_capacity_bytes"]<=4*a.B
            assert stats["1"]["offset_capacity_bytes"]<=4*a.B
            assert stats["32"]["offset_capacity_bytes"]<=32*4*a.B
            v=expect(run("verify",path)).decode().split();assert int(v[0])==len(xs)
            historical.append(dict(file=row["file"],members=len(xs),bytes=len(blob),decode_wall_s=elapsed,verify_ns=int(v[1]),index_stats=stats,exact=True))
    result=dict(status="PASS",valid_archives=valid,encoder_cross_replays=cases,byte_identical=byte_equal,queries=queries,lazy_replays=lazy_replays,lazy_queries=lazy_queries,mutations=mut,rejected=reject,accepted_same=accepted_same,historical=historical)
    (out/"native_results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,sort_keys=True),flush=True)
if __name__=="__main__":main()
