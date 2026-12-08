"""Independent exact calendar and chronological query audit of the corrected artifact.
Usage: python calendar_audit.py telemetry-artifact.zip /path/to/prmc-native output.json
Do not generalize the verified 2018 row permutation to other datasets."""
import bisect,csv,datetime,decimal,hashlib,io,json,random,subprocess,tempfile,zipfile,sys
from pathlib import Path
src,exe,out=map(Path,sys.argv[1:]);exe=exe.resolve()
with zipfile.ZipFile(src) as a:
    meta=json.loads(a.read("telemetry.json"))
    z=a.read("source.zip");assert hashlib.sha256(z).hexdigest()==meta["zip_sha256"]
    with zipfile.ZipFile(io.BytesIO(z)) as b: raw=b.read(next(n for n in b.namelist() if n.endswith("Steel_industry_data.csv")))
    assert hashlib.sha256(raw).hexdigest()==meta["csv_sha256"]
    rows=list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
    assert len(rows)==35040
    epoch=datetime.datetime(2018,1,1)
    def slot(i):return 96*(i//96)+(i%96+1)%96
    def row(j):return 96*(j//96)+(j%96-1)%96
    assert all(datetime.datetime.strptime(r["date"],"%d/%m/%Y %H:%M")==epoch+datetime.timedelta(minutes=15*slot(i)) and row(slot(i))==i for i,r in enumerate(rows))
    assert a.read("timestamps.txt")=="".join(r["date"]+"\n" for r in rows).encode()
    predicates={"Light_Load":lambda r:r["Load_Type"].replace(" ","_")=="Light_Load",
       "Medium_Load":lambda r:r["Load_Type"].replace(" ","_")=="Medium_Load",
       "Maximum_Load":lambda r:r["Load_Type"].replace(" ","_")=="Maximum_Load",
       "usage_ge_50":lambda r:decimal.Decimal(r["Usage_kWh"])>=50,
       "power_factor_lt_90":lambda r:decimal.Decimal(r["Lagging_Current_Power_Factor"])<90}
    details=[];rng=random.Random(6403)
    with tempfile.TemporaryDirectory() as d:
        f=Path(d)/"data.prmc";t=Path(d)/"input.txt"
        def run(*args,inp=None):
            return subprocess.run([str(exe),*map(str,args)],input=inp,check=True,capture_output=True,timeout=60).stdout
        for label,pred in predicates.items():
            v=[i for i,r in enumerate(rows) if pred(r)];chrono=sorted(slot(i) for i in v)
            f.write_bytes(a.read(label+".prmc"));assert run("decode",f).decode().splitlines()==["set"]+list(map(str,v))
            assert sorted(row(i) for i in chrono)==v
            t.write_text("".join(f"{x}\n" for x in chrono),encoding="ascii")
            run("encode",t,f,1,4096,"-",3)
            assert run("decode",f).decode().splitlines()==["set"]+list(map(str,chrono))
            req=[];ans=[]
            for _ in range(1000):
                lo=rng.randrange(35040);hi=rng.randrange(lo,35041)
                left=bisect.bisect_left(chrono,lo);right=bisect.bisect_left(chrono,hi)
                assert right-left==sum(lo<=slot(i)<hi for i in v)
                req.extend([f"rank {lo}",f"rank {hi}"]);ans.extend([left,right])
            assert list(map(int,run("query",f,inp=("\n".join(req)+"\n").encode()).split()))==ans
            details.append(dict(label=label,events=len(v),row_prmc_bytes=len(a.read(label+".prmc")),chronological_prmc_bytes=f.stat().st_size,chronological_interval_checks=1000))
result=dict(status="PASS",source_csv_sha256=meta["csv_sha256"],calendar=dict(epoch="2018-01-01 00:00:00",step_seconds=900,days=365,slots_per_day=96,daily_rotation=1,all_35040_timestamps_exact=True,metadata_not_included_in_index_sizes=True),chronological=details)
out.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result))
