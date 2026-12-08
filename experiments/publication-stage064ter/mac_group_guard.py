"""Experimental POSIX group launcher for controlled Darwin fixtures.
No aggregate RAM, total disk quota or hostile-code sandbox. Not a production path.
"""
import os,resource,selectors,signal,subprocess,time

def bounded(cmd,cwd,cap,wall=180000,env=None,file_cap=160<<20,cpu=240,open_files=128,stderr_cap=65536):
    if not 0<cap<=320000096 or not 0<wall<=300000:
        raise ValueError("invalid test limits")
    def limits():
        for k,v in ((resource.RLIMIT_FSIZE,file_cap),(resource.RLIMIT_CPU,cpu),(resource.RLIMIT_NOFILE,open_files),(resource.RLIMIT_CORE,0)):
            resource.setrlimit(k,(v,v))
    def kill(pg):
        try:os.killpg(pg,signal.SIGKILL)
        except ProcessLookupError:pass
    def alive(pg):
        try:os.killpg(pg,0);return True
        except ProcessLookupError:return False
    e=dict(os.environ if env is None else env);e.update(TMPDIR=str(cwd),TMP=str(cwd),TEMP=str(cwd))
    start=time.monotonic()
    p=subprocess.Popen([str(x) for x in cmd],cwd=cwd,env=e,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True,preexec_fn=limits)
    out,err=bytearray(),bytearray();reason=None;exited=None
    with selectors.DefaultSelector() as sel:
        for pipe,buf,lim in ((p.stdout,out,cap),(p.stderr,err,stderr_cap)):
            sel.register(pipe,selectors.EVENT_READ,(buf,lim))
        try:
            while sel.get_map() or p.poll() is None:
                now=time.monotonic()
                if now-start>=wall/1000:reason="wall";break
                if p.poll() is not None:
                    if exited is None:exited=now
                    if now-exited>1:reason="descendant pipes";break
                if not sel.get_map():
                    time.sleep(.02);continue
                for key,_ in sel.select(.02):
                    b=os.read(key.fd,65536)
                    if not b:sel.unregister(key.fileobj);continue
                    buf,lim=key.data
                    if len(buf)+len(b)>lim:reason="output";break
                    buf.extend(b)
                if reason:break
            if reason is None:
                p.wait(timeout=2)
                if alive(p.pid):reason="descendant"
            if reason:return 125,b"",reason.encode()
            return p.returncode,bytes(out),bytes(err)
        finally:
            kill(p.pid)
            p.wait(timeout=5)
            p.stdout.close();p.stderr.close()
