"""Independent boundary regression for public in-memory authority wrappers.
No fake command is accepted as evidence of actual Lean execution.
"""
import dataclasses, importlib.util, json, os, platform, subprocess, sys, tempfile
from pathlib import Path
from unittest.mock import patch
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/"src/prmc"))
import authority as a
import authority_guard as g
BASE="090f1db867ad5c4af25d1c3b5c4a9196444f7519"
old_src=subprocess.check_output(["git","show",BASE+":src/prmc/authority.py"],cwd=root)
import types
old=types.ModuleType("old_authority")
exec(compile(old_src,"old_authority.py","exec"),old.__dict__)
rows=[]
def record(case): rows.append(case)
def fail(fn,blob,profile,outcome):
    try:fn(blob,["must-not-launch"],profile)
    except g.AuthorityError as e:assert e.result.outcome==outcome and not e.result.values
    else:raise AssertionError("unexpected acceptance")
def forbid(*args,**kw):raise AssertionError("unexpected scratch creation")
profile=dataclasses.replace(g.PRODUCTION,max_file=8)
for name in ("decode_authorized","decode_checked"):
    fn=getattr(a,name);oldfn=getattr(old,name)
    with patch.object(g,"local_platform_supported",return_value=False),patch.object(tempfile,"TemporaryDirectory",side_effect=forbid):
        try:oldfn(b"abc",["unused"],profile)
        except AssertionError as e:assert str(e)=="unexpected scratch creation"
        else:raise AssertionError("old bug not reproduced")
        fail(fn,b"abc",profile,g.Outcome.UNAVAILABLE);record(name+": platform denial before scratch; historical counterexample")
    with patch.object(g,"local_platform_supported",return_value=True),patch.object(tempfile,"TemporaryDirectory",side_effect=forbid):
        for blob in (b"x"*9,bytearray(9),memoryview(bytearray(9))):
            fail(fn,blob,profile,g.Outcome.RESOURCE_LIMIT);record(name+": oversized buffer")
        for blob in (100,object(),[1,2]):
            fail(fn,blob,profile,g.Outcome.UNAVAILABLE);record(name+": invalid input type")
        v=memoryview(b"abc");v.release()
        fail(fn,v,profile,g.Outcome.UNAVAILABLE);record(name+": released buffer")
    if sys.platform=="linux":
        def fake(path,command,pr):
            assert Path(path).read_bytes()==b"abc" and pr==profile
            assert os.stat(path).st_mode&0o777==0o400
            return None,(3,5)
        target="decode_authorized_file" if name=="decode_authorized" else "decode_checked_file"
        with patch.object(a,target,side_effect=fake):
            for blob in (b"abc",bytearray(b"abc"),memoryview(b"a-b-c")[::2]):
                assert fn(blob,["unused"],profile)==(None,(3,5));record(name+": exact snapshot passed to stub")
        with patch.object(tempfile,"TemporaryDirectory",side_effect=OSError("test I/O failure")):
            fail(fn,b"abc",profile,g.Outcome.UNAVAILABLE);record(name+": classified scratch failure")
    else:
        assert not g.local_platform_supported()
        with patch.object(tempfile,"TemporaryDirectory",side_effect=forbid):
            fail(fn,b"abc",profile,g.Outcome.UNAVAILABLE);record(name+": actual unsupported OS")
result=dict(status="PASS",platform=platform.platform(),cases=rows,count=len(rows),scope="boundary regression using stub only for snapshot handoff; no Lean execution")
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
(out/"api_boundary.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result))
