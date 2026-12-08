"""Matched workload runner. Fresh process per build/access, same pinned CPU.
All raw rows retained. Dataset generation outside timings. Linux x86-64."""
import array,bisect,csv,hashlib,json,math,os,random,resource,statistics,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"src/prmc"))
import prmc

def rss(field='VmRSS'):
    for line in Path("/proc/self/status").read_text().splitlines():
        if line.startswith(field+":"):return int(line.split()[1])
    raise RuntimeError("RSS")
def hwm():return rss('VmHWM')
def pyworker():
    phase,method,W,N,inp,dst,cache,*oracle=sys.argv[2:]
    W=int(W);N=None if N=="-" else int(N)
    if phase=="build":
        raw=array.array("I");raw.frombytes(Path(inp).read_bytes());before=rss();t=time.perf_counter_ns()
        b=prmc.encode(raw,W,65536,N);ms=(time.perf_counter_ns()-t)/1e6
        Path(dst).write_bytes(b);print(len(b),ms,before,rss(),hwm(),sep=",")
    else:
        qs=[tuple(map(int,l.split())) for l in Path(dst).read_text().splitlines()]
        before=rss();t=time.perf_counter_ns();b=Path(inp).read_bytes();a=prmc.Archive(b,cache_blocks=int(cache));a.verify()
        ms=(time.perf_counter_ns()-t)/1e6;resident=rss()
        ns=[0]*4;counts=[0]*4
        for op,x,expect in qs:
            t=time.perf_counter_ns()
            v=a.contains(x) if op<2 else a.rank(x) if op==2 else a.select(x)
            ns[op]+=time.perf_counter_ns()-t;counts[op]+=1
            assert v==expect
        t=time.perf_counter_ns();checksum=n=0
        for x in a.values():checksum=(checksum*1099511628211+x)&((1<<64)-1);n+=1
        scan=(time.perf_counter_ns()-t)/1e6;assert n==a.count
        # Snapshot all timed memory metrics before the untimed exact comparison.
        print(len(b),ms,before,resident,rss(),hwm(),scan,checksum,*(ns[i]/counts[i] for i in range(4)),sep=",")
        original=array.array("I");original.frombytes(Path(oracle[0]).read_bytes())
        import itertools
        missing=object()
        assert all(x==y for x,y in itertools.zip_longest(a.values(),original,fillvalue=missing))
def main():
    exe=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=True)
    data=out/"data";data.mkdir(exist_ok=True)
    cpu=min(os.sched_getaffinity(0));os.sched_setaffinity(0,{cpu})
    rng=random.Random(63026);datasets={}
    for row in json.loads((ROOT/"tests/prmc/fixtures/expected_python_observation.json").read_text()):
        b=(ROOT/"tests/prmc/fixtures"/row["file"]).read_bytes();assert hashlib.sha256(b).hexdigest()==row["sha256"]
        a=prmc.Archive(b);assert a.verify()
        xs=list(a.values());assert len(xs)==row["count"]
        assert hashlib.sha256("".join(f"{x}\n" for x in xs).encode()).hexdigest()==row["sequence_sha256_decimal_lf"]
        datasets["pairs" if row["N"] is not None else "primes2m"]=(xs,row["N"],[1,30030])
    datasets["uniform"]=(sorted(rng.sample(range(32452920),200000)),None,[1])
    datasets["clustered"]=(sorted({j*100000+v for j in range(200) for v in range(1000)}),None,[1])
    datasets["shifted"]=(sorted(rng.sample(range(1000000000,1010000000),200000)),None,[1])
    rows=[];meta=[];jobs=[]
    for name,(xs,N,wheels) in datasets.items():
        raw=data/(name+".u32");raw.write_bytes(array.array("I",xs).tobytes());q=data/(name+".queries");checksum=0
        for x in xs:checksum=(checksum*1099511628211+x)&((1<<64)-1)
        # 512 of each operation, same randomized order for every method.
        qs=[]
        for i in range(512):
            k=rng.randrange(len(xs));x=xs[k];y=x+1
            while bisect.bisect_left(xs,y)<len(xs) and xs[bisect.bisect_left(xs,y)]==y:
                y+=1
            qs.extend([(0,x,1),(1,y,0),(2,y,bisect.bisect_left(xs,y)),(3,k,x)])
        rng.shuffle(qs);q.write_text("".join(f"{op} {x} {a}\n" for op,x,a in qs))
        meta.append(dict(dataset=name,count=len(xs),N=N,first=xs[0],last=xs[-1],sha256=hashlib.sha256(raw.read_bytes()).hexdigest(),query_sha256=hashlib.sha256(q.read_bytes()).hexdigest(),scan_checksum=checksum))
        for W in wheels:
            for method,cache in [("prmc",-1),("prmc",1),("prmc",32),("python",1),("roaring",0),("ef",0)]:
                # Rebuild even the identical PRMC cache variants in fresh processes.
                for rep in range(3):jobs.append((name,W,N,method,cache,rep,raw,q,checksum))
    # Randomized across method/data/repetition, one child at a time.
    rng.shuffle(jobs)
    for name,W,N,method,cache,rep,raw,q,checksum in jobs:
        path=data/f"{name}-{W}-{method}-{cache}-{rep}.bin"
        cmd=[sys.executable,__file__,"worker"] if method=="python" else [str(exe)]
        args=[method,str(W),"-" if N is None else str(N)]
        def run(phase,a,b):
            r=subprocess.run(cmd+[phase]+args+[str(a),str(b),str(cache)]+([str(raw)] if phase=="access" else []),capture_output=True,text=True,timeout=180)
            if r.returncode:raise RuntimeError((r.args,r.returncode,r.stdout[-500:],r.stderr[-2000:]))
            return r.stdout.strip().split(",")
        b=run("build",raw,path);a=run("access",path,q)
        assert int(a[0])==int(b[0])==path.stat().st_size and int(a[7])==checksum
        row=dict(dataset=name,W=W,method=method,cache=cache,repeat=rep,bytes=int(b[0]),build_ms=float(b[1]),build_before_kib=int(b[2]),build_after_kib=int(b[3]),build_hwm_kib=int(b[4]),verified_open_ms=float(a[1]),before_kib=int(a[2]),open_rss_kib=int(a[3]),after_rss_kib=int(a[4]),access_hwm_kib=int(a[5]),scan_ms=float(a[6]),scan_checksum=int(a[7]),positive_ns=float(a[8]),negative_ns=float(a[9]),rank_ns=float(a[10]),select_ns=float(a[11]),queries=2048,exact_sequence=True,archive_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
        rows.append(row);print(json.dumps(row),flush=True);path.unlink()
        (out/"raw.json").write_text(json.dumps(rows,indent=2)+"\n")
    groups={}
    for r in rows:groups.setdefault((r["dataset"],r["W"],r["method"],r["cache"]),[]).append(r)
    metrics=["bytes","build_ms","build_hwm_kib","verified_open_ms","open_rss_kib","access_hwm_kib","scan_ms","positive_ns","negative_ns","rank_ns","select_ns"]
    summary=[]
    for key,rs in sorted(groups.items()):
        assert len(rs)==3 and len({r["bytes"] for r in rs})==1
        summary.append(dict(zip(("dataset","W","method","cache"),key))|{m:statistics.median(r[m] for r in rs) for m in metrics})
    for file,items in [("summary.csv",summary),("raw.csv",rows)]:
        with (out/file).open("w") as f:w=csv.DictWriter(f,fieldnames=items[0]);w.writeheader();w.writerows(items)
    (out/"datasets.json").write_text(json.dumps(meta,indent=2)+"\n")
    (out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("PASS",len(rows),"isolated build/access pairs",sum(r["queries"] for r in rows),"checked queries; pinned CPU",cpu,flush=True)
if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="worker":pyworker()
    else:main()
