"""Bounded verification profile for PRMC v1 (Linux/POSIX worker, not a sandbox)."""
import argparse
import os
import stat
import subprocess
import sys
from pathlib import Path

MAX_BYTES = 16 * 1024 * 1024
MAX_VALUES = 10_000_000
MAX_ENTRIES = 100_000
MAX_RAW_WORK = 128 * 1024 * 1024
MAX_WINDOW = 8 * 1024 * 1024
AS_BYTES = 512 * 1024 * 1024
CPU_SECONDS = 15
WALL_SECONDS = 20


def verify_bytes(data):
    import prmc
    from prmc import require
    require(len(data) <= MAX_BYTES, 'profile: file budget')
    c = prmc.Cursor(memoryview(data)[:-32])
    require(bytes(c.take(5)) == prmc.MAGIC, 'bad magic')
    flag = c.take(1)[0]
    require(flag in (0, 1), 'bad flag')
    W, B = c.var(prmc.MAX_W), c.var(prmc.MAX_BLOCK)
    require(W > 0 and B > 0, 'zero wheel/block')
    n = c.var(prmc.MAX_COUNT)
    require(n <= MAX_VALUES, 'profile: value budget')
    ne, nb = c.var(n), c.var(n)
    require(ne + nb <= MAX_ENTRIES, 'profile: directory/exception budget')
    a = prmc.Archive(data, 0)
    # Conservative bound on decompressed payload work, including raw blocks.
    raw_work = sum((a.B+7)//8 if e.mode < 2 else 3*e.count for e in a.entries)
    require(raw_work <= MAX_RAW_WORK, 'profile: cumulative raw payload budget')
    # RFC 8878 frame header: standard frames only, declared window <= policy.
    for e in a.entries:
        if e.mode % 2:
            start = a.payload_start + e.start
            frame = memoryview(data)[start:start+e.length]
            require(len(frame) >= 6 and bytes(frame[:4]) == b'\x28\xb5\x2f\xfd', 'invalid frame header')
            descriptor = frame[4]
            if descriptor & 0x20:  # single segment: window = frame content size
                # The original block decoder checks content size before allocation.
                continue
            wd = frame[5]
            base = 1 << (10 + (wd >> 3))
            window = base + (base//8)*(wd & 7)
            require(window <= MAX_WINDOW, 'profile: Zstd window budget')
    require(a.verify(), 'invalid decoded digest')
    return a.count


def worker(path):
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (AS_BYTES, AS_BYTES))
    resource.setrlimit(resource.RLIMIT_CPU, (CPU_SECONDS, CPU_SECONDS))
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK)
        with os.fdopen(fd, 'rb') as f:
            if not stat.S_ISREG(os.fstat(f.fileno()).st_mode):
                raise ValueError('regular files only')
            data = f.read(MAX_BYTES+1)
        print('PASS', verify_bytes(data), flush=True)
        return 0
    except (ValueError, OSError, MemoryError, OverflowError) as e:
        print('REJECT', type(e).__name__, str(e), file=sys.stderr, flush=True)
        return 2


def verify_file(path):
    if sys.platform != 'linux':
        raise RuntimeError('bounded worker currently requires Linux')
    try:
        return subprocess.run([sys.executable, str(Path(__file__).resolve()), '--worker', os.fspath(path)],
                              capture_output=True, text=True, timeout=WALL_SECONDS)
    except subprocess.TimeoutExpired as e:
        raise RuntimeError('verification wall-time budget exceeded') from e


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--worker', action='store_true'); p.add_argument('file')
    a = p.parse_args()
    if a.worker: sys.exit(worker(a.file))
    try:
        r = verify_file(a.file)
        print(r.stdout, end=''); print(r.stderr, end='', file=sys.stderr)
        sys.exit(0 if r.returncode == 0 else 2)
    except RuntimeError as e:
        print('REJECT', e, file=sys.stderr); sys.exit(2)
