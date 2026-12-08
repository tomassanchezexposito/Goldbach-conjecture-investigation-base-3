"""Real industrial event-index experiment, not full signal compression.
Data: V E, Shin, Cho, UCI 851 (CC BY 4.0), DOI 10.24432/C52G8C."""
import bisect,csv,datetime,decimal,hashlib,io,json,random,struct,subprocess,sys,urllib.request,zipfile
from pathlib import Path
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/"src/prmc"))
import prmc
URL="https://archive.ics.uci.edu/static/public/851/steel+industry+energy+consumption.zip"
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
exe=Path(sys.argv[1]).resolve()
if len(sys.argv)>3:
    blob=Path(sys.argv[3]).read_bytes()
else:
    with urllib.request.urlopen(URL,timeout=60) as r:
        blob=r.read(8*1024*1024+1)
assert len(blob)<=8*1024*1024
with zipfile.ZipFile(io.BytesIO(blob)) as z:
    names=[n for n in z.namelist() if n.endswith("Steel_industry_data.csv")]
    assert len(names)==1
    raw=z.read(names[0])
rows=list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
assert len(rows)==35040
timestamps=[datetime.datetime.strptime(r["date"],"%d/%m/%Y %H:%M") for r in rows]
from collections import Counter
# Preserve the original row order and literal timestamp column, not an assumed clock grid.
steps=Counter(int((b-a).total_seconds()) for a,b in zip(timestamps,timestamps[1:]))
stamp_bytes="".join(r["date"]+"\n" for r in rows).encode("utf-8")
(out/"timestamps.txt").write_bytes(stamp_bytes)
(out/"source.zip").write_bytes(blob)
assert len(stamp_bytes.splitlines())==len(rows)
irregular=dict(interval_counts_seconds=dict(sorted(steps.items())),distinct_timestamps=len(set(timestamps)),nonincreasing_steps=sum(n for k,n in steps.items() if k<=0),min_timestamp=str(min(timestamps)),max_timestamp=str(max(timestamps)),timestamp_sidecar_bytes=len(stamp_bytes),timestamp_sha256=hashlib.sha256(stamp_bytes).hexdigest())
print("TIMESTAMP_AUDIT",json.dumps(irregular),flush=True)
groups={x:[] for x in ("Light_Load","Medium_Load","Maximum_Load","usage_ge_50","power_factor_lt_90")}
labels=[]
for i,r in enumerate(rows):
    label=r["Load_Type"].replace(" ","_")
    assert label in ("Light_Load","Medium_Load","Maximum_Load")
    labels.append(label);groups[label].append(i)
    if decimal.Decimal(r["Usage_kWh"])>=50:groups["usage_ge_50"].append(i)
    if decimal.Decimal(r["Lagging_Current_Power_Factor"])<90:groups["power_factor_lt_90"].append(i)
rng=random.Random(6402);summary=[];decoded={}
for label,xs in groups.items():
    # W=1: arbitrary event IDs, no mathematical primality assumption.
    b=prmc.encode(xs,1,4096);p=out/(label+".prmc");p.write_bytes(b)
    a=prmc.Archive(b);assert a.verify() and list(a.values())==xs
    r=subprocess.run([str(exe),"decode",str(p)],capture_output=True,timeout=60)
    assert r.returncode==0 and r.stdout.decode().splitlines()==["set"]+list(map(str,xs))
    decoded[label]=list(a.values())
    mask=bytearray((len(rows)+7)//8)
    for x in xs:mask[x//8]|=1<<(x%8)
    u32=b"".join(struct.pack("<I",x) for x in xs)
    last=-1;deltas=bytearray()
    for x in xs:deltas+=prmc.uv(x-last);last=x
    # Compare complete independently decodable envelopes: fixed universe,
    # count, SHA256 of decoded IDs and SHA256 of body. Method is explicit.
    def wrap(mode,payload):
        body=b"E064"+bytes([mode])+struct.pack("<II",len(rows),len(xs))+hashlib.sha256(u32).digest()+payload
        return body+hashlib.sha256(body).digest()
    baselines={"u32":wrap(0,u32),"u32_zstd":wrap(1,prmc.compress(u32)),"bitmap":wrap(2,bytes(mask)),"bitmap_zstd":wrap(3,prmc.compress(bytes(mask))),"delta_zstd":wrap(4,prmc.compress(bytes(deltas)))}
    for name,w in baselines.items():
        assert hashlib.sha256(w[:-32]).digest()==w[-32:]
        mode=w[4];n,c=struct.unpack("<II",w[5:13]);p0=w[45:-32]
        assert n==len(rows) and c==len(xs)
        if mode in (1,3,4):p0=prmc.decompress(p0,max(4*c,(n+7)//8,5*c))
        if mode in (0,1):v=[k[0] for k in struct.iter_unpack("<I",p0)]
        elif mode in (2,3):v=[i for i in range(n) if p0[i//8]>>(i%8)&1]
        else:
            c0=prmc.Cursor(p0);v=[];j=-1
            while c0.pos<len(p0):j+=c0.var();v.append(j)
        assert v==xs and hashlib.sha256(b"".join(struct.pack("<I",x) for x in v)).digest()==w[13:45]
        (out/(label+"."+name+".bin")).write_bytes(w)
    q=0;requests=[];answers=[]
    for _ in range(1000):
        x=rng.randrange(len(rows));i=bisect.bisect_left(xs,x)
        assert a.rank(x)==i and a.contains(x)==(i<len(xs) and xs[i]==x);q+=2
        requests.extend([f"rank {x}",f"contains {x}"]);answers.extend([str(i),str(int(i<len(xs) and xs[i]==x))])
        if xs:
            k=rng.randrange(len(xs));assert a.select(k)==xs[k];q+=1
            requests.append(f"select {k}");answers.append(str(xs[k]))
        lo=rng.randrange(len(rows));hi=rng.randrange(lo,len(rows)+1)
        assert a.rank(hi)-a.rank(lo)==bisect.bisect_left(xs,hi)-bisect.bisect_left(xs,lo);q+=1
    for mode,extra in [("query",[]),("query-lazy",["1"])]:
        r=subprocess.run([str(exe),mode,str(p),*extra],input=("\n".join(requests)+"\n").encode(),capture_output=True,timeout=60)
        assert r.returncode==0 and r.stdout.decode().splitlines()==answers
    summary.append(dict(label=label,events=len(xs),native_query_checks=2*len(answers),prmc=len(b),**{k:len(v) for k,v in baselines.items()},queries=q))
restored=[None]*len(rows)
for label in ("Light_Load","Medium_Load","Maximum_Load"):
    for i in decoded[label]:
        assert restored[i] is None;restored[i]=label
assert restored==labels
result=dict(status="PASS",source=URL,doi="10.24432/C52G8C",license="CC BY 4.0",zip_sha256=hashlib.sha256(blob).hexdigest(),csv_sha256=hashlib.sha256(raw).hexdigest(),rows=len(rows),start=str(timestamps[0]),end=str(timestamps[-1]),timestamp_audit=irregular,category_partition_exact=True,summary=summary)
(out/"telemetry.json").write_text(json.dumps(result,indent=2)+"\n")
(out/"source.zip").write_bytes(blob)
print(json.dumps(result),flush=True)
