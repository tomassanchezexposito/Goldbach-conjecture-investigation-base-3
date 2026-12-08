"""Experimental Darwin authority profile. NOT a hard aggregate memory limit.

Use the same authority and exact parser as Linux. CPU, file size, open files and core
limits are inherited per process. Wall time and process-group termination are supervised.
The sampled total RSS budget includes shared pages; samples can miss transient peaks.
Trusted commands only, no sandbox or defense against deliberately escaping processes.
The legacy Linux profile remains the default and fails closed on other platforms."""
import dataclasses,resource,subprocess,sys
from authority_guard import PRODUCTION,Profile,PlatformOps,Outcome,AuthorityResult,run_authority

MAC_EXPERIMENTAL=dataclasses.replace(PRODUCTION,name="macos-experimental-sampled-v1",
    max_tree_rss_kib=8<<20,max_open_files=128)

def limits(profile):
    def apply():
        for key,n in [(resource.RLIMIT_CPU,profile.cpu_seconds),
                      (resource.RLIMIT_FSIZE,profile.max_temp_file),
                      (resource.RLIMIT_NOFILE,profile.max_open_files),(resource.RLIMIT_CORE,0)]:
            resource.setrlimit(key,(n,n))
    return apply

def sample(pgid):
    r=subprocess.run(["/bin/ps","-axo","pgid=,rss="],capture_output=True,check=True,text=True,timeout=2)
    total=0
    for line in r.stdout.splitlines():
        p,m=map(int,line.split())
        if p==pgid:total+=m
    # The first field is the budgeted quantity. Not anonymous RSS.
    return total,total

def child_peak_kib():
    return resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss//1024

OPS=PlatformOps(limits,sample,child_peak_kib,"aggregate total RSS (Darwin)")

def run_authority_mac(path,command,profile=MAC_EXPERIMENTAL,env=None):
    if sys.platform!="darwin":
        return AuthorityResult(Outcome.UNAVAILABLE,reason="Darwin profile required")
    # Keep the generic result's Linux-specific anonymous field at zero.
    r=run_authority(path,command,profile,env,platform_ops=OPS)
    return dataclasses.replace(r,peak_tree_anon_kib=0)
