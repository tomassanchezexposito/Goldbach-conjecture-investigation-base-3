"""Classify observations; a rejected limit is not a successful memory control."""
import json,subprocess,sys,platform
from pathlib import Path
assert sys.platform=="darwin"
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
rows=[]
for lim,alloc in [(128,32),(128,512),(256,512),(8192,32)]:
    r=subprocess.run([sys.argv[1],str(lim),str(alloc)],capture_output=True,check=True,timeout=20)
    x=json.loads(r.stdout);assert x["limit_mib"]==lim and x["allocation_mib"]==alloc
    x["classification"]=("setting rejected" if x["set_rc"] else
        "allocation allowed" if x["mmap_ok"] else "allocation denied")
    rows.append(x)
assert any(x["mmap_ok"] for x in rows),"no positive mapping control"
result=dict(status="PASS",platform=platform.platform(),cases=rows,scope="per-process mapping probe only; no aggregate memory claim")
(out/"memory_probe.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result))
