"""Misbehaving helper wrappers for bridge tests ONLY. usage: fake_helper.py KIND REAL_HELPER mode limit src dst
KIND: fail_nth:N | lie_sha | short_sha | sleep | signal | invalid_sha | profile_zstd | residual"""
import hashlib, os, signal, subprocess, sys, time
kind, real, args = sys.argv[1], sys.argv[2], sys.argv[3:]
mode, limit, src, dst = args
state = os.path.join(os.path.dirname(src), ".calls")
n = int(open(state).read()) if os.path.exists(state) else 0
open(state, "w").write(str(n + 1))
if kind.startswith("fail_nth:") and n == int(kind.split(":")[1]):
    sys.exit(2)
if kind == "lie_sha" and mode == "sha":
    open(dst, "wb").write(hashlib.sha256(b"not the input").digest()); sys.exit(0)
if kind == "lie_sha_inner" and mode == "sha" and n > 0:
    open(dst, "wb").write(hashlib.sha256(b"not the input").digest()); sys.exit(0)
if kind == "short_sha" and mode == "sha":
    open(dst, "wb").write(b"\0" * 31); sys.exit(0)
if kind == "long_zstd" and mode == "zstd":
    open(dst, "wb").write(b"\0" * (int(limit) + 1)); sys.exit(0)
if kind == "sleep":
    time.sleep(3600)
if kind == "signal":
    os.kill(os.getpid(), signal.SIGSEGV)
if kind == "invalid_sha" and mode == "sha":
    sys.exit(3)
if kind == "profile_zstd" and mode == "zstd":
    sys.exit(4)
if kind == "no_output":
    sys.exit(0)
os.execv(real, [real, *args])
