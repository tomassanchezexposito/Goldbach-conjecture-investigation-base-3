"""Fake authority for guard tests ONLY (never an authority). usage: fake_authority.py MODE FILE"""
import os, sys, time, signal
mode, path = sys.argv[1], sys.argv[2]
out = sys.stdout.buffer
if mode == "accept":
    out.write(b"set\n3\n5\n7\n")
elif mode == "accept_pair":
    out.write(b"pair 20\n3\n7\n")
elif mode == "empty":
    pass
elif mode == "truncated":
    out.write(b"set\n3\n5")
elif mode == "bad_mode":
    out.write(b"sett\n3\n")
elif mode == "nonincreasing":
    out.write(b"set\n5\n3\n")
elif mode == "leading_zero":
    out.write(b"set\n03\n")
elif mode == "pair_not_lower":
    out.write(b"pair 10\n5\n")
elif mode == "too_big":
    out.write(b"set\n" + str(2**256).encode() + b"\n")
elif mode == "flood_stdout":
    while True:
        out.write(b"1" * 65536)
elif mode == "flood_stderr":
    while True:
        sys.stderr.buffer.write(b"e" * 65536)
elif mode == "closed_pipes_sleep":
    out.write(b"set\n3\n5\n7\n"); out.flush()
    os.close(1); os.close(2); time.sleep(2); os._exit(0)
elif mode == "sleep":
    time.sleep(3600)
elif mode == "grandchild_sleep":
    if os.fork() == 0:
        time.sleep(3600)
        os._exit(0)
    time.sleep(3600)
elif mode == "orphan_grandchild":
    if os.fork() == 0:
        time.sleep(3600)
        os._exit(0)
    out.write(b"set\n3\n"); out.flush(); sys.exit(0)
elif mode == "cpu":
    while True:
        pass
elif mode == "rss":
    x = bytearray(400 << 20)
    for i in range(0, len(x), 4096):
        x[i] = 1
    time.sleep(3600)
elif mode == "memory":
    x = bytearray(1 << 34)
elif mode.startswith("exit"):
    sys.exit(int(mode[4:]))
elif mode == "segv":
    os.kill(os.getpid(), signal.SIGSEGV)
elif mode == "mismatch":
    out.write(b"set\n3\n5\n8\n")
elif mode == "write_big_file":
    with open("big.tmp", "wb") as f:
        f.write(b"\0" * (64 << 20))
    out.write(b"set\n")
out.flush()
