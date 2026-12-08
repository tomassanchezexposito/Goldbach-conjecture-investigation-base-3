"""Verify every real industrial event set with the actual authorized Lean entrypoint."""
import csv,decimal,io,json,sys,zipfile,hashlib,time
from pathlib import Path
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/"src/prmc"))
from native_gate import decode_native_checked_file
from authority_guard import PRODUCTION
native,cmd,folder=sys.argv[1:];cmd=json.loads(cmd);folder=Path(folder)
metadata=json.loads((folder/"telemetry.json").read_text())
with zipfile.ZipFile(folder/"source.zip") as z:
    raw=z.read(next(n for n in z.namelist() if n.endswith("Steel_industry_data.csv")))
assert hashlib.sha256(raw).hexdigest()==metadata["csv_sha256"]
rows=list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
assert len(rows)==35040
# Derive expected row indices directly, without trusting the codec or experiment metadata.
predicates={
    "Light_Load":lambda r:r["Load_Type"]=="Light_Load",
    "Medium_Load":lambda r:r["Load_Type"]=="Medium_Load",
    "Maximum_Load":lambda r:r["Load_Type"]=="Maximum_Load",
    "usage_ge_50":lambda r:decimal.Decimal(r["Usage_kWh"])>=50,
    "power_factor_lt_90":lambda r:decimal.Decimal(r["Lagging_Current_Power_Factor"])<90,
}
result=[]
for label,predicate in predicates.items():
    expected=tuple(i for i,r in enumerate(rows) if predicate(r))
    # Dataset labels may contain spaces instead of underscores; normalize explicitly.
    if label.endswith("_Load"):
        expected=tuple(i for i,r in enumerate(rows) if r["Load_Type"].replace(" ","_")==label)
    path=folder/(label+".prmc")
    start=time.monotonic()
    N,xs=decode_native_checked_file(path,cmd,[native],PRODUCTION)
    assert N is None and xs==expected
    result.append(dict(label=label,events=len(xs),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),wall_seconds=time.monotonic()-start))
    print(json.dumps(result[-1]),flush=True)
(folder/"authority.json").write_text(json.dumps(dict(status="PASS",results=result),indent=2)+"\n")
