"""Production platform policy is fail closed before input IO or launch."""
import sys,json,platform,unittest.mock
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"src/prmc"))
import authority_guard as g
import native_gate as n
def reject():
    # Forbidden paths and commands must not be used, even if they would return success.
    with unittest.mock.patch("authority_guard.snapshot_file",side_effect=AssertionError("read attempted")), \
         unittest.mock.patch("subprocess.Popen",side_effect=AssertionError("launch attempted")), \
         unittest.mock.patch("tempfile.TemporaryDirectory",side_effect=AssertionError("scratch attempted")):
        r=g.run_authority("not-readable",["forbidden"])
        assert r.outcome==g.Outcome.UNAVAILABLE and not r.values and r.reason==g.PLATFORM_DENIAL
        for f,args in [(g.decode_authorized_file,["not-readable",["forbidden"]]),(g.decode_checked_file,["not-readable",["forbidden"]]),(n.decode_native_checked_file,["not-readable",["forbidden"],["forbidden"]])]:
            try:f(*args)
            except g.AuthorityError as e:assert e.result.outcome==g.Outcome.UNAVAILABLE and not e.result.values
            else:raise AssertionError("unsupported authorization returned")
if sys.platform=="linux":
    assert g.local_platform_supported()
    for name in ("win32","darwin"):
        with unittest.mock.patch.object(g.sys,"platform",name):reject()
    # Existing Linux strict parser unchanged; authorization not performed by this test.
    assert g.parse_authority_output(b"set\n3\n5\n")==(None,(3,5))
    scope="Linux import and simulated non-Linux denials"
else:
    assert not g.local_platform_supported();reject()
    scope="actual unsupported OS refusal"
print(json.dumps(dict(status="PASS",platform=platform.platform(),scope=scope,entrypoints=4)))
