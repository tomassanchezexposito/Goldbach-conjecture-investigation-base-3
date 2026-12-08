"""Actual Windows Job Object tests. Trusted probes, not PRMC grammar tests."""
import json,subprocess,sys,time
from pathlib import Path
exe=str(Path(sys.argv[1]).resolve());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
py=sys.executable
def run(name,code,expected,mem=128<<20,wall=5000,tasks=16):
    t=time.monotonic()
    p=subprocess.run([exe,str(mem),str(wall),str(tasks),py,"-c",code],stdin=subprocess.DEVNULL,
                     capture_output=True,text=True,timeout=wall/1000+15)
    assert p.returncode==expected,(name,p.returncode,p.stdout,p.stderr)
    assert "PRMC_JOB_READY" in p.stderr,(name,p.stderr)
    row=dict(case=name,exit=p.returncode,wall_s=time.monotonic()-t,stdout=p.stdout,stderr=p.stderr)
    print(json.dumps(row),flush=True);return row
rows=[]
rows.append(run("normal","print('ok')",0))
rows.append(run("explicit_invalid","raise SystemExit(2)",2))
rows.append(run("closed_pipes_timeout","import os,time; os.close(1); os.close(2); time.sleep(20)",3,wall=700))
# Both individual allocations are below job cap; together they exceed it.
# Synchronize a first child's committed allocation before attempting the second.
memory_probe=r"""
import subprocess,sys,time
code="import sys,time;\\ntry:\\n a=bytearray(80*1024*1024)\\nexcept MemoryError:\\n print('denied',flush=True);raise SystemExit(3)\\nprint('allocated',flush=True);time.sleep(20)"
# Use literal newlines after the nested string is evaluated.
a=subprocess.Popen([sys.executable,'-c',code],stdout=subprocess.PIPE,text=True)
try:
 assert a.stdout.readline().strip()=='allocated'
 b=subprocess.run([sys.executable,'-c',code],capture_output=True,text=True,timeout=5)
 assert b.returncode==3 and 'denied' in b.stdout,(b.returncode,b.stdout,b.stderr)
 print('aggregate allocation denied',flush=True)
finally:
 a.kill();a.wait()
"""
# The nested code has Python newline escapes in its source.
memory_probe=memory_probe.replace(r"\\n",r"\n")
rows.append(run("aggregate_commit",memory_probe,0,wall=12000))
assert "aggregate allocation denied" in rows[-1]["stdout"]
rows.append(run("descendant_outlives_root","import subprocess,sys; subprocess.Popen([sys.executable,'-c','import time;time.sleep(20)']); print('root exit')",4))
assert "descendants outlived" in rows[-1]["stderr"]
rows.append(run("task_limit","import subprocess,sys; blocked=False\ntry:\n subprocess.Popen([sys.executable,'-c','pass'])\nexcept OSError:\n blocked=True\nassert blocked; print('task denied')",0,tasks=1))
assert "task denied" in rows[-1]["stdout"]
(out/"windows_job.json").write_text(json.dumps(dict(status="PASS",cases=rows),indent=2)+"\n")
