"""Measure live cgroup-v2 accounting BEFORE service exits, no systemd summary inference."""
import hashlib,json,os,resource,subprocess,sys,time
from pathlib import Path
from authority_guard import run_authority,PRODUCTION,parse_authority_output
from native_gate import decode_native_checked_file

def main():
    mode,fixture,native,cmd,out=sys.argv[1:]
    row=json.loads(fixture);path=Path(row["path"])
    cmd=json.loads(cmd);rel=next(l[3:] for l in Path("/proc/self/cgroup").read_text().splitlines() if l.startswith("0::"))
    assert rel!="/";cg=Path("/sys/fs/cgroup")/rel.lstrip("/")
    def read(name):return int((cg/name).read_text().strip())
    def stat():return {k:int(v) for k,v in (s.split() for s in (cg/"memory.stat").read_text().splitlines())}
    assert read("memory.max")==8589934592 and read("memory.swap.max")==0
    before=read("memory.current");peak0=read("memory.peak");start=time.monotonic()
    extra={}
    if mode=="native":
        p=subprocess.run([native,"decode",str(path)],capture_output=True,timeout=120)
        assert p.returncode==0
        N,xs=parse_authority_output(p.stdout)
    elif mode=="lean":
        r=run_authority(path,cmd,PRODUCTION);assert r.accepted,r.reason
        N,xs=r.N,r.values
        extra=dict(guard_wall_s=r.wall_seconds,guard_sampled_rss_kib=r.peak_tree_rss_kib,
                   guard_sampled_anon_kib=r.peak_tree_anon_kib,max_child_rss_kib=r.max_child_rss_kib)
    elif mode=="gate":
        N,xs=decode_native_checked_file(path,cmd,[native],PRODUCTION)
    else:raise ValueError(mode)
    wall=time.monotonic()-start
    # Capture peak while the service cgroup and all charged memory still exist.
    current=read("memory.current");peak=read("memory.peak");st=stat()
    assert peak>=peak0 and peak>=current
    assert len(xs)==row["count"] and N==row["N"]
    h=hashlib.sha256()
    for v in xs:h.update(f"{v}\n".encode())
    assert h.hexdigest()==row["sequence_sha256_decimal_lf"]
    result=dict(mode=mode,file=path.name,members=len(xs),wall_s=wall,memory_current_before=before,memory_peak_before=peak0,
        memory_current_after=current,memory_peak=peak,anon_after=st.get("anon"),file_after=st.get("file"),
        kernel_after=st.get("kernel"),cgroup=rel,self_hwm_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        child_hwm_kib=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,**extra)
    Path(out).write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result),flush=True)
if __name__=="__main__":main()
