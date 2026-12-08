"""Fail-closed authority interface. Python optimization never decides acceptance.
The caller supplies the pinned Lean invocation (including its environment).
This is an experimental interface; subprocess resource bounds remain external."""
import subprocess
import tempfile
from pathlib import Path
import prmc

class AuthorityError(RuntimeError):
    pass

def decode_authorized(blob, command, timeout=120):
    """Return Lean's immutable decoded sequence and pair sum, not Python's."""
    blob=bytes(blob)
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/"input.prmc"
        path.write_bytes(blob)
        try:
            r=subprocess.run([*command,str(path)],capture_output=True,text=True,timeout=timeout)
        except (OSError,subprocess.TimeoutExpired) as e:
            raise AuthorityError("Lean unavailable") from e
    if r.returncode!=0:
        raise AuthorityError("Lean did not authorize archive")
    rows=r.stdout.splitlines()
    if not rows:
        raise AuthorityError("empty authority response")
    if rows[0]=="set":
        N=None
    elif rows[0].startswith("pair "):
        N=int(rows[0][5:])
    else:
        raise AuthorityError("invalid authority response")
    xs=tuple(map(int,rows[1:]))
    return N,xs

def decode_checked(blob, command, timeout=120):
    """Check optimized reconstruction against the exact authoritative output.
    No digest-only comparison. Never treat a mismatch as acceptance."""
    blob=bytes(blob)
    N,xs=decode_authorized(blob,command,timeout)
    try:
        a=prmc.Archive(blob)
        if not a.verify() or a.N!=N or tuple(a.values())!=xs:
            raise AuthorityError("Python disagrees with Lean")
    except prmc.FormatError as e:
        raise AuthorityError("Python rejected Lean-authorized file") from e
    return N,xs
