"""Verify the live kernel controls before executing a trusted command.
An administrative configuration error is fail-closed, not a format verdict.
This is resource containment, not an isolation sandbox."""
import os
from pathlib import Path
import sys

def require(condition, msg):
    if not condition:
        raise RuntimeError(msg)

def check():
    require(os.getuid()!=0,"authority must not run as root")
    rows=Path("/proc/self/cgroup").read_text().splitlines()
    relative=[s[3:] for s in rows if s.startswith("0::")]
    require(len(relative)==1 and relative[0]!="/","no dedicated cgroup")
    root=Path("/sys/fs/cgroup")
    cg=root/relative[0].lstrip("/")
    # The kernel, not a sampled /proc RSS estimate, enforces these controls.
    for name,value in (("memory.max",os.environ["PRMC_CGROUP_MEMORY"]),
                       ("memory.swap.max","0"),("pids.max",os.environ["PRMC_CGROUP_TASKS"]),
                       ("memory.oom.group","1")):
        require((cg/name).read_text().strip()==value,f"unexpected {name}")
    require((cg/"cgroup.procs").is_file(),"missing cgroup.procs")
    print("PRMC_CGROUP_READY "+relative[0],file=sys.stderr,flush=True)

if __name__=="__main__":
    try:
        check()
        if len(sys.argv)<2: raise RuntimeError("no trusted command")
        os.execvpe(sys.argv[1],sys.argv[1:],os.environ)
    except (OSError,ValueError,RuntimeError,KeyError) as e:
        print("Unavailable: "+str(e),file=sys.stderr)
        sys.exit(4)
