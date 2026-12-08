"""Empirical checks of per-process limits, not aggregate containment."""
import json,platform,sys,tempfile,time
from pathlib import Path
from mac_group_guard import bounded
assert sys.platform=="darwin"
out=Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=True)
py=sys.executable;rows=[]
with tempfile.TemporaryDirectory() as d:
    work=Path(d)
    def call(name,code,args=(),**kwargs):
        rc,o,e=bounded([py,"-c",code,*map(str,args)],work,4096,**kwargs)
        rows.append(dict(case=name,exit=rc,stdout=o.decode(errors="replace"),stderr=e.decode(errors="replace")))
        return rc,o,e
    assert call("normal","print('ok')")[:2]==(0,b"ok\n")
    assert call("wall","import time;time.sleep(30)",wall=400)[0]==125
    for fd in (1,2):
        r=call(f"output_{fd}","import os,sys\nwhile True:os.write(int(sys.argv[1]),b'x'*65536)",(fd,))
        assert r[0]==125 and not r[1]
    p=work/"too-big"
    r=call("file_size","import os,sys\nf=os.open(sys.argv[1],os.O_CREAT|os.O_WRONLY,0o600)\ntry:\n while True:os.write(f,b'x'*4096)\nexcept OSError:raise SystemExit(3)",(p,),file_cap=65536)
    assert r[0]!=0 and p.stat().st_size==65536
    r=call("cpu","while True:pass",wall=5000,cpu=1)
    assert r[0]<0
    p=work/"late"
    child="import time,sys;from pathlib import Path;time.sleep(2);Path(sys.argv[1]).touch()"
    code="import subprocess,sys;subprocess.Popen([sys.executable,'-c',sys.argv[1],sys.argv[2]],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)"
    r=call("descendant",code,(child,p))
    assert r[0]==125 and not r[1];time.sleep(3);assert not p.exists()
    # Counterexample: per-file limit is not a total disk quota.
    code="import pathlib,sys;[(pathlib.Path(sys.argv[1])/str(i)).write_bytes(b'x'*49152) for i in range(2)]"
    r=call("two_files_exceed_single_file_budget",code,(work,),file_cap=65536)
    assert r[0]==0 and sum((work/str(i)).stat().st_size for i in range(2))==98304
result=dict(status="PASS",platform=platform.platform(),cases=rows,scope="controlled commands; group wall, pipe, per-process CPU/FD and per-file size. No aggregate RAM, disk, CPU or adversarial process containment.")
(out/"mac_group.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result))
