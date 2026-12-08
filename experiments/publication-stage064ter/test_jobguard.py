"""Windows-only Job Object experiment. Trusted synthetic workers, not actual Lean."""
import json,os,subprocess,sys,tempfile,time,platform
from pathlib import Path
assert sys.platform=="win32"
exe=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
py=str(Path(sys.executable).resolve())
records=[]
def call(label,code,expected,mem=128,tasks=4,ms=5000,args=()):
    r=subprocess.run([str(exe),str(mem),str(tasks),str(ms),py,"-c",code,*map(str,args)],capture_output=True,timeout=20)
    assert r.returncode==expected,(label,r.returncode,r.stdout,r.stderr)
    records.append(dict(case=label,exit=r.returncode,stdout=r.stdout.decode(errors="replace"),stderr=r.stderr.decode(errors="replace")))
    return r
call("normal","print('set\\n3\\n5')",0)
call("invalid_status","raise SystemExit(2)",2)
call("wall_timeout","import time;time.sleep(30)",125,ms=500)
call("memory_denial","try:\n a=bytearray(512*1024*1024)\nexcept MemoryError:\n raise SystemExit(3)\nraise SystemExit(1)",3)
call("process_count_denial","import subprocess,sys\ntry:\n p=subprocess.Popen([sys.executable,'-c','pass'])\nexcept OSError:\n raise SystemExit(3)\np.wait();raise SystemExit(1)",3,tasks=1)
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/"late.txt"
    code="import subprocess,sys;subprocess.Popen([sys.executable,'-c','import time,sys;from pathlib import Path;time.sleep(2);Path(sys.argv[1]).touch()',sys.argv[1]],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)"
    call("outliving_descendant",code,126,args=(p,))
    time.sleep(3);assert not p.exists()
    # Both processes individually fit; the sum of their committed allocations cannot.
    child="import sys\ntry:\n x=bytearray(80*1024*1024)\nexcept MemoryError:\n raise SystemExit(3)\nraise SystemExit(1)"
    code="import sys,subprocess;a=bytearray(80*1024*1024);r=subprocess.run([sys.executable,'-c',sys.argv[1]]);raise SystemExit(r.returncode)"
    call("aggregate_commit_denial",code,3,mem=144,args=(child,))
result=dict(status="PASS",platform=platform.platform(),cases=records,scope="synthetic job launcher only; no actual Lean, output cap, temp disk quota or security sandbox")
(out/"jobguard.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result))
