"""Windows-only candidate authority worker. MUST run inside verified Job Object.
Trusted argv, private temporary directory; output is authoritative only on exit 0.
No Python or C++ codec decision; no fallback to another parser."""
import ctypes as C, ctypes.wintypes as W, msvcrt, os, re, hashlib, subprocess, sys, tempfile, threading, time, stat
from typing import Optional, Tuple, Sequence
from pathlib import Path
MAX_INT=2**256-1
MAX_FILE=16<<20
MAX_MEMBERS=4_000_000
MAX_OUT=96+79*MAX_MEMBERS
MAX_ERR=65536
_DEC = re.compile(rb"0|[1-9][0-9]{0,77}")


def values_sha256(values: Sequence[int]) -> str:
    h = hashlib.sha256()
    for v in values:
        h.update(str(v).encode() + b"\n")
    return h.hexdigest()


def parse_authority_output(out: bytes) -> Tuple[Optional[int], Tuple[int, ...]]:
    """Strict parser. Raises ValueError on anything that is not exactly well formed."""
    if not out.endswith(b"\n"):
        raise ValueError("truncated output (no final LF)")
    rows = out[:-1].split(b"\n")
    head = rows[0]
    if head == b"set":
        N = None
    elif head.startswith(b"pair ") and _DEC.fullmatch(head[5:]):
        N = int(head[5:])
        if N > MAX_INT:
            raise ValueError("pair sum out of range")
    else:
        raise ValueError("malformed mode line")
    vals = []
    prev = -1
    for r in rows[1:]:
        if not _DEC.fullmatch(r):
            raise ValueError("malformed value line")
        v = int(r)
        if v > MAX_INT or v <= prev:
            raise ValueError("values out of range or not strictly increasing")
        if N is not None and not 2 * v < N:
            raise ValueError("pair member not strictly lower")
        vals.append(v)
        prev = v
    if rows[1:] == [b""]:
        raise ValueError("empty value line")
    return N, tuple(vals)



def snapshot(path,dst):
    # Refuse final-component reparse points, require disk file, deny concurrent write/delete.
    k=C.WinDLL("kernel32",use_last_error=True)
    k.CreateFileW.argtypes=[W.LPCWSTR,W.DWORD,W.DWORD,W.LPVOID,W.DWORD,W.DWORD,W.HANDLE]
    k.CreateFileW.restype=W.HANDLE
    k.GetFileType.argtypes=[W.HANDLE];k.GetFileType.restype=W.DWORD
    k.GetFileInformationByHandleEx.argtypes=[W.HANDLE,C.c_int,W.LPVOID,W.DWORD]
    k.GetFileInformationByHandleEx.restype=W.BOOL
    k.CloseHandle.argtypes=[W.HANDLE];k.CloseHandle.restype=W.BOOL
    h=k.CreateFileW(str(path),0x80000000,1,None,3,0x00200000|0x08000000,None)
    if h==C.c_void_p(-1).value:raise OSError(C.get_last_error(),"open input")
    try:
        attrs=(W.DWORD*2)()
        if k.GetFileType(h)!=1 or not k.GetFileInformationByHandleEx(h,9,C.byref(attrs),C.sizeof(attrs)) or attrs[0]&0x410:
            raise OSError("input not ordinary non-reparse disk file")
        fd=msvcrt.open_osfhandle(h,os.O_RDONLY|os.O_BINARY)
        h=None
        with os.fdopen(fd,"rb") as f:
            n=os.fstat(f.fileno()).st_size
            if n>MAX_FILE:raise OverflowError("input profile")
            b=f.read(MAX_FILE+1)
            if len(b)>MAX_FILE:raise OverflowError("input profile")
            if len(b)!=n:raise OSError("input changed")
        with open(dst,"xb") as f:f.write(b)
    finally:
        if h is not None:k.CloseHandle(h)

def main():
    if len(sys.argv)<3:return 4
    path=sys.argv[1];cmd=sys.argv[2:]
    with tempfile.TemporaryDirectory(prefix="prmc-win-") as d:
        snap=Path(d)/"input.prmc"
        try:snapshot(path,snap)
        except OverflowError:return 3
        except (OSError,ValueError):return 4
        env=os.environ.copy();env.update(TMP=d,TEMP=d,TMPDIR=d)
        p=subprocess.Popen([*cmd,str(snap)],stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,cwd=d,env=env)
        buffers=[bytearray(),bytearray()];violations=[]
        def read(i,f,cap):
            try:
                while True:
                    b=f.read(65536)
                    if not b:return
                    if len(buffers[i])+len(b)>cap:violations.append(3);p.kill();return
                    buffers[i].extend(b)
            except (OSError,ValueError):violations.append(4)
        ts=[threading.Thread(target=read,args=(i,f,c),daemon=True) for i,(f,c) in enumerate(((p.stdout,MAX_OUT),(p.stderr,MAX_ERR)))]
        for t in ts:t.start()
        rc=p.wait()
        for t in ts:t.join(1)
        if violations:return max(violations)
        if any(t.is_alive() for t in ts):return 4
        if rc in (2,3,4):return rc
        if rc!=0:return 4
        # Accept Windows CRLF transport by canonicalizing before strict parsing.
        raw=bytes(buffers[0]).replace(b"\r\n",b"\n")
        try:N,xs=parse_authority_output(raw)
        except ValueError:return 4
        if len(xs)>MAX_MEMBERS:return 3
        sys.stdout.buffer.write(raw);sys.stdout.buffer.flush()
        return 0
if __name__=="__main__":
    try:sys.exit(main())
    except (OSError,ValueError,MemoryError,subprocess.SubprocessError):sys.exit(4)
