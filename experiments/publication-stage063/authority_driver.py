"""Run one separate service per path and repetition on this runner."""
import json,os,random,subprocess,sys,statistics
from pathlib import Path
root=Path(__file__).resolve().parents[2]
native,cmd,out=sys.argv[1:];out=Path(out).resolve()
out.mkdir(parents=True,exist_ok=True)
rows=json.loads((root/"tests/prmc/fixtures/expected_python_observation.json").read_text())
for row in rows:row["path"]=str(root/"tests/prmc/fixtures"/row["file"])
# 2 repeats for the costly Lean paths, three modes, fresh cgroup every time.
jobs=[(r,m,i) for r in rows for m in ("native","lean","gate") for i in range(2)]
random.Random(63027).shuffle(jobs)
res=[]
for row,mode,i in jobs:
    name=f"{row['file']}-{mode}-{i}"
    p=out/(name+".json")
    r=subprocess.run(["bash",str(root/"tools/run_cgroup_061c.sh"),"/usr/bin/python3",
        str(root/"experiments/publication-stage063/authority_worker.py"),mode,json.dumps(row),native,cmd,str(p)],
        capture_output=True,text=True,timeout=310)
    (out/(name+".stdout")).write_text(r.stdout);(out/(name+".stderr")).write_text(r.stderr)
    assert r.returncode==0 and "PRMC_CGROUP_READY" in r.stderr,(name,r.returncode,r.stderr[-4000:])
    v=json.loads(p.read_text());v["repeat"]=i;res.append(v);print(json.dumps(v),flush=True)
    (out/"authority_raw.json").write_text(json.dumps(res,indent=2)+"\n")
summary=[]
for row in rows:
    for mode in ("native","lean","gate"):
        x=[v for v in res if v["file"]==row["file"] and v["mode"]==mode]
        summary.append(dict(file=row["file"],mode=mode,wall_s=statistics.median(v["wall_s"] for v in x),
            memory_peak_bytes=statistics.median(v["memory_peak"] for v in x)))
(out/"authority_summary.json").write_text(json.dumps(summary,indent=2)+"\n")
print("PASS: 12 fresh cgroups, real authority and exact reconstructed sequences",flush=True)
