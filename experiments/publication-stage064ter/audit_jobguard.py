"""Independent native VirtualAlloc and bounded pipe experiments. No authority decision."""
import ctypes, json, os, subprocess, sys, threading, time, tempfile
from pathlib import Path
assert sys.platform=="win32"
exe=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
py=str(Path(sys.executable).resolve())
records=[]
def bounded(code,args=(),mem=128,tasks=4,ms=5000,stdout_cap=4096,stderr_cap=4096):
    p=subprocess.Popen([str(exe),str(mem),str(tasks),str(ms),py,"-c",code,*map(str,args)],stdout=subprocess.PIPE,stderr=subprocess.PIPE,stdin=subprocess.DEVNULL)
    buffers=[bytearray(),bytearray()];viol=threading.Event();errors=[]
    def reader(pipe,buf,cap):
        try:
            while True:
                b=pipe.read1(65536)
                if not b:return
                if len(buf)+len(b)>cap:
                    viol.set();return
                buf.extend(b)
        except Exception as e:
            errors.append(str(e));viol.set()
    ts=[threading.Thread(target=reader,args=(pipe,buf,cap),daemon=True) for pipe,buf,cap in zip((p.stdout,p.stderr),buffers,(stdout_cap,stderr_cap))]
    for t in ts:t.start()
    deadline=time.monotonic()+ms/1000+3
    while p.poll() is None and not viol.is_set() and time.monotonic()<deadline:viol.wait(.01)
    if p.poll() is None:p.kill();viol.set()
    p.wait(timeout=5)
    for t in ts:t.join(timeout=3)
    if any(t.is_alive() for t in ts):raise RuntimeError("pipe remained open")
    p.stdout.close();p.stderr.close()
    if viol.is_set() or errors:return dict(outcome="Unavailable",stdout="",stderr="",exit=p.returncode,output_cap_triggered=True)
    return dict(outcome="Completed",stdout=buffers[0].decode(errors="replace"),stderr=buffers[1].decode(errors="replace"),exit=p.returncode,output_cap_triggered=False)
# Direct Windows virtual-memory API, independent of Python's allocator.
worker="""import ctypes as c,sys
k=c.WinDLL('kernel32',use_last_error=True)
k.VirtualAlloc.argtypes=[c.c_void_p,c.c_size_t,c.c_ulong,c.c_ulong];k.VirtualAlloc.restype=c.c_void_p
k.VirtualFree.argtypes=[c.c_void_p,c.c_size_t,c.c_ulong];k.VirtualFree.restype=c.c_int
n=int(sys.argv[1])*1048576
p=k.VirtualAlloc(None,n,0x3000,4)
if not p:
 print('VIRTUALALLOC_DENIED',c.get_last_error(),flush=True)
 raise SystemExit(3)
# Touch every page to ensure a successful mapping is usable.
for i in range(0,n,4096):c.c_ubyte.from_address(p+i).value=7
print('VIRTUALALLOC_OK',n,flush=True)
assert k.VirtualFree(p,0,0x8000)
"""
for size,expected in [(32,0),(512,3)]:
    r=bounded(worker,(size,),mem=128);assert r["exit"]==expected and r["outcome"]=="Completed",r
    assert ("VIRTUALALLOC_OK" if expected==0 else "VIRTUALALLOC_DENIED") in r["stdout"]
    if expected==3:assert int(r["stdout"].split()[-1]) in (8,14,1455,1816),r
    records.append(dict(case=f"virtualalloc_{size}MiB",**r))
# Both stdout and stderr independently bounded, no partial stdout returned.
for fd in (1,2):
    r=bounded("import os,sys\nwhile True:os.write(int(sys.argv[1]),b'x'*65536)",(fd,))
    assert r["outcome"]=="Unavailable" and r["output_cap_triggered"] and not r["stdout"] and not r["stderr"],r
    records.append(dict(case=f"flood_fd_{fd}",**r))
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/"late.txt"
    code="import subprocess,sys,os;subprocess.Popen([sys.executable,'-c','import time,sys;from pathlib import Path;time.sleep(2);Path(sys.argv[1]).touch()',sys.argv[1]],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)\nwhile True:os.write(1,b'x'*65536)"
    r=bounded(code,(p,));assert r["output_cap_triggered"] and not r["stdout"];time.sleep(3);assert not p.exists()
    records.append(dict(case="close_job_on_output_overflow",**r))
result=dict(status="PASS",cases=records,scope="direct allocation denial and capped pipe prototype; no proof of peak counter semantics or real authority")
(out/"jobguard_audit.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result))
