"""Bounded, fail-closed launcher for the Lean PRMC authority (Linux/POSIX only).

This module never decides acceptance. It snapshots the input, launches the pinned Lean
authority with OS-enforced per-process limits, bounds every byte it reads back, kills the
whole process group on any budget violation, and parses the authority's output strictly.

Scope / honesty notes
* RLIMIT_AS / RLIMIT_CPU / RLIMIT_FSIZE / RLIMIT_NOFILE are PER PROCESS. Children (the
  helper) inherit the same limits individually; they are NOT an aggregate tree budget.
  The aggregate wall-clock budget is enforced here by killing the process group.
  An aggregate memory budget requires cgroups (optional `cgroup_memory_max`, best effort).
* The tree peak RSS reported is a sampled sum over /proc of the process group, plus
  ru_maxrss of reaped children (largest single child); it is a measurement, not a bound.
* Exit status contract of the Lean shell (PrimeAuthorityIO.lean):
    0 accepted, 2 invalid file, 3 resource/profile limit, 4 unavailable (environment).
"""
from __future__ import annotations

import dataclasses
import hashlib
import os
import re
import resource
import selectors
import signal
import stat
import sys
import subprocess
import tempfile
import time
from typing import Optional, Sequence, Tuple

MAX_INT = 2**256 - 1


@dataclasses.dataclass(frozen=True)
class Profile:
    name: str
    max_file: int            # bytes, checked before reading
    max_members: int
    address_space: int       # RLIMIT_AS per process (bytes)
    cpu_seconds: int         # RLIMIT_CPU per process
    wall_seconds: float      # aggregate, enforced by killing the process group
    max_temp_file: int       # RLIMIT_FSIZE per process (bytes)
    max_tree_rss_kib: int = 8 << 20  # aggregate ANONYMOUS RSS, sampled every 50 ms over the group
    max_open_files: int = 64
    max_stderr: int = 64 * 1024

    def max_stdout(self) -> int:
        # "pair N\n" + one canonical decimal (<= 78 digits) + LF per member
        return 96 + 79 * self.max_members


# Measured profiles: see 03_TESTS_AND_CI/PROFILE.md and 04_EVIDENCE (fixtures_lean.jsonl).
# With the full `import Mathlib` the Lean interpreter maps ~5-6 GiB of .olean files; those
# file-backed pages count in VmRSS but are shared/reclaimable, so the budget is on RssAnon.
# RLIMIT_AS is only a coarse per-process ceiling: the Lean runtime reserves several GiB of
# address space (memory-mapped .olean files, thread stacks) and fails below ~8 GiB.
# The effective memory budget is the sampled aggregate RSS of the process group.
PRODUCTION = Profile("production-linux-v1", max_file=16 << 20, max_members=4_000_000,
                     address_space=32 << 30, cpu_seconds=240, wall_seconds=300,
                     max_temp_file=160 << 20, max_tree_rss_kib=4 << 20)
DEVELOPMENT = dataclasses.replace(PRODUCTION, name="development-linux-v1", max_members=10_000_000,
                                  cpu_seconds=1200, wall_seconds=1800, max_tree_rss_kib=16 << 20)


class Outcome:
    ACCEPTED = "Accepted"
    INVALID = "Invalid"                  # PRMC format rejection by the authority
    RESOURCE_LIMIT = "ResourceLimit"     # profile/OS budget; says nothing about validity
    UNAVAILABLE = "Unavailable"          # environment/helper/authority failure


@dataclasses.dataclass(frozen=True)
class AuthorityResult:
    outcome: str
    N: Optional[int] = None
    values: Tuple[int, ...] = ()
    reason: str = ""
    input_sha256: str = ""
    output_sha256: str = ""          # SHA-256 of decimal ASCII + LF per value, no mode line
    stdout_sha256: str = ""          # SHA-256 of the exact authority stdout (mode line included)
    wall_seconds: float = 0.0
    peak_tree_rss_kib: int = 0       # sampled aggregate total RSS (includes mapped files)
    peak_tree_anon_kib: int = 0      # sampled aggregate anonymous RSS (the budgeted quantity)
    max_child_rss_kib: int = 0
    exit_status: Optional[int] = None

    @property
    def accepted(self) -> bool:
        return self.outcome == Outcome.ACCEPTED


class AuthorityError(RuntimeError):
    """Raised by the strict APIs whenever data is NOT authorized."""

    def __init__(self, result: AuthorityResult):
        super().__init__(f"{result.outcome}: {result.reason}")
        self.result = result


INHERITED_ENV = ("PATH", "HOME", "LEAN_PATH", "LEAN_SYSROOT", "LEAN_SRC_PATH", "ELAN_HOME",
                 "ELAN_TOOLCHAIN", "LD_LIBRARY_PATH")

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


def snapshot_file(path: str, profile: Profile, workdir: str) -> Tuple[str, bytes]:
    """Bounded read of a regular file (no symlink follow), copied to a private snapshot."""
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC)
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode):
            raise ValueError("not a regular file")
        if st.st_size > profile.max_file:
            raise OverflowError("file exceeds profile before reading")
        chunks, left = [], profile.max_file + 1
        while left > 0:
            b = os.read(fd, min(left, 1 << 20))
            if not b:
                break
            chunks.append(b)
            left -= len(b)
        data = b"".join(chunks)
        if len(data) > profile.max_file:
            raise OverflowError("file grew beyond profile while reading")
        st2 = os.fstat(fd)
        if (st2.st_size, st2.st_mtime_ns) != (st.st_size, st.st_mtime_ns) or len(data) != st.st_size:
            raise ValueError("file changed while reading")
    finally:
        os.close(fd)
    snap = os.path.join(workdir, "input.prmc")
    wfd = os.open(snap, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC, 0o400)
    with os.fdopen(wfd, "wb") as f:
        f.write(data)
    return snap, data


def _limits(profile: Profile):
    def apply():
        resource.setrlimit(resource.RLIMIT_AS, (profile.address_space, profile.address_space))
        resource.setrlimit(resource.RLIMIT_CPU, (profile.cpu_seconds, profile.cpu_seconds))
        resource.setrlimit(resource.RLIMIT_FSIZE, (profile.max_temp_file, profile.max_temp_file))
        resource.setrlimit(resource.RLIMIT_NOFILE, (profile.max_open_files, profile.max_open_files))
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    return apply


def _group_rss_kib(pgid: int) -> Tuple[int, int]:
    """(anonymous RSS, total RSS) summed over the process group, in KiB. File-backed pages
    (e.g. memory-mapped Mathlib .olean files, shared and reclaimable) are reported in the
    total but are not charged to the budget."""
    anon = total = 0
    for pid in os.listdir("/proc"):
        if not pid.isdigit():
            continue
        try:
            with open(f"/proc/{pid}/stat", "rb") as f:
                fields = f.read().rsplit(b")", 1)[1].split()
            if int(fields[2]) != pgid:     # field 5 (pgrp) after the comm
                continue
            with open(f"/proc/{pid}/status", "rb") as f:
                for line in f:
                    if line.startswith(b"VmRSS:"):
                        total += int(line.split()[1])
                    elif line.startswith(b"RssAnon:"):
                        anon += int(line.split()[1])
        except (OSError, IndexError, ValueError):
            continue
    return anon, total


def _group_alive(pgid: int) -> bool:
    try:
        os.killpg(pgid, 0)
        return True
    except ProcessLookupError:
        return False


@dataclasses.dataclass(frozen=True)
class PlatformOps:
    limits: object
    sample_group: object
    child_peak_kib: object
    sample_label: str

def run_authority(path: str, command: Sequence[str], profile: Profile = PRODUCTION,
                  env: Optional[dict] = None, *, platform_ops: Optional[PlatformOps] = None) -> AuthorityResult:
    """Run the pinned authority on a file. `command` is the fixed argv prefix
    (e.g. [authority_binary, helper_binary]); the snapshot path is appended.
    Never raises for file-dependent conditions; returns a classified result."""
    if platform_ops is None:
        if sys.platform != "linux":
            return AuthorityResult(Outcome.UNAVAILABLE, reason="Linux authority profile required")
        platform_ops = PlatformOps(_limits, _group_rss_kib,
            lambda: resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
            "aggregate anonymous RSS")
    t0 = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="prmc-auth-") as work:
        os.chmod(work, 0o700)
        try:
            snap, data = snapshot_file(path, profile, work)
        except OverflowError as e:
            return AuthorityResult(Outcome.RESOURCE_LIMIT, reason=str(e))
        except (OSError, ValueError) as e:
            return AuthorityResult(Outcome.UNAVAILABLE, reason=f"input not readable as regular file: {e}")
        digest_in = hashlib.sha256(data).hexdigest()
        del data
        # Operator-controlled toolchain variables only; nothing is derived from the file.
        child_env = {k: os.environ[k] for k in INHERITED_ENV if k in os.environ}
        child_env.setdefault("PATH", "/usr/bin:/bin")
        child_env.update({"LC_ALL": "C", "TMPDIR": work})
        if env:
            child_env.update(env)
        try:
            proc = subprocess.Popen([*command, snap], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                    stderr=subprocess.PIPE, cwd=work, env=child_env, close_fds=True,
                                    start_new_session=True, preexec_fn=platform_ops.limits(profile))
        except (OSError, subprocess.SubprocessError) as e:
            return AuthorityResult(Outcome.UNAVAILABLE, reason=f"authority not launchable: {e}",
                                   input_sha256=digest_in)
        pgid = proc.pid
        sel = selectors.DefaultSelector()
        sel.register(proc.stdout, selectors.EVENT_READ, "out")
        sel.register(proc.stderr, selectors.EVENT_READ, "err")
        out, err = bytearray(), bytearray()
        caps = {"out": profile.max_stdout(), "err": profile.max_stderr}
        bufs = {"out": out, "err": err}
        violation = None
        peak = peak_anon = 0
        deadline = t0 + profile.wall_seconds
        last_sample = 0.0
        exited_at = None
        violation_kind = Outcome.RESOURCE_LIMIT
        while sel.get_map() or proc.poll() is None:
            now = time.monotonic()
            if now >= deadline:
                violation = "wall-clock budget exceeded"
                break
            if exited_at is None and proc.poll() is not None:
                exited_at = now
            if exited_at is not None and now - exited_at > 1.0:
                # a descendant still holds the output pipes after the authority exited
                violation = "descendant process outlived the authority"
                violation_kind = Outcome.UNAVAILABLE
                break
            if now - last_sample > 0.05:
                try:
                    a, t = platform_ops.sample_group(pgid)
                except (OSError, ValueError, subprocess.SubprocessError) as e:
                    violation = f"resource sampling unavailable: {e}"
                    violation_kind = Outcome.UNAVAILABLE
                    break
                peak, peak_anon = max(peak, t), max(peak_anon, a)
                last_sample = now
                if peak_anon > profile.max_tree_rss_kib:
                    violation = platform_ops.sample_label + " budget exceeded (sampled)"
                    break
            delay = min(0.05, max(0.0, deadline - now))
            if not sel.get_map():
                time.sleep(delay)
                continue
            for key, _ in sel.select(timeout=delay):
                chunk = os.read(key.fileobj.fileno(), 1 << 16)
                if not chunk:
                    sel.unregister(key.fileobj)
                    continue
                buf = bufs[key.data]
                if len(buf) + len(chunk) > caps[key.data]:
                    violation = f"{key.data} budget exceeded"
                    break
                buf += chunk
            if violation:
                break
        if violation:
            try:
                os.killpg(pgid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        status = None
        while status is None:
            try:
                status = proc.wait(timeout=max(0.1, deadline + 5 - time.monotonic()))
            except subprocess.TimeoutExpired:
                os.killpg(pgid, signal.SIGKILL)
        # make sure no descendant survives (helper started by the authority)
        try:
            os.killpg(pgid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        for _ in range(100):
            if not _group_alive(pgid):
                break
            time.sleep(0.01)
        proc.stdout.close()
        proc.stderr.close()
        sel.close()
        wall = time.monotonic() - t0
        child_rss = platform_ops.child_peak_kib()
        common = dict(input_sha256=digest_in, wall_seconds=round(wall, 3), peak_tree_rss_kib=peak,
                      peak_tree_anon_kib=peak_anon,
                      max_child_rss_kib=child_rss, exit_status=status)
        if violation:
            return AuthorityResult(violation_kind, reason=violation, **common)
        if status < 0:
            sig = -status
            kind = Outcome.RESOURCE_LIMIT if sig in (signal.SIGXCPU, signal.SIGXFSZ, signal.SIGKILL) \
                else Outcome.UNAVAILABLE
            return AuthorityResult(kind, reason=f"authority killed by signal {sig}", **common)
        if status == 2:
            return AuthorityResult(Outcome.INVALID, reason=err.decode(errors="replace")[:500], **common)
        if status == 3:
            return AuthorityResult(Outcome.RESOURCE_LIMIT, reason=err.decode(errors="replace")[:500], **common)
        if status != 0:
            return AuthorityResult(Outcome.UNAVAILABLE, reason=f"exit status {status}: "
                                   + err.decode(errors="replace")[:500], **common)
        try:
            N, values = parse_authority_output(bytes(out))
            if len(values) > profile.max_members:
                return AuthorityResult(Outcome.RESOURCE_LIMIT, reason="member budget exceeded", **common)
        except ValueError as e:
            return AuthorityResult(Outcome.UNAVAILABLE, reason=f"malformed authority output: {e}", **common)
        return AuthorityResult(Outcome.ACCEPTED, N=N, values=values, output_sha256=values_sha256(values),
                               stdout_sha256=hashlib.sha256(bytes(out)).hexdigest(), **common)


def decode_authorized_file(path, command, profile=PRODUCTION):
    """Strict API: returns (N, values) only for Lean-accepted files, else raises."""
    r = run_authority(path, command, profile)
    if not r.accepted:
        raise AuthorityError(r)
    return r.N, r.values


def decode_checked_file(path, command, profile=PRODUCTION):
    """Lean result cross-checked against the optimized Python decoder on the SAME snapshot
    bytes: N and the complete value sequence must agree. A disagreement is never accepted."""
    import prmc
    # Use one private, read-only snapshot for both consumers. Never reopen the
    # caller's path after authorization or equate byte strings by digest alone.
    with tempfile.TemporaryDirectory(prefix="prmc-crosscheck-") as work:
        os.chmod(work, 0o700)
        try:
            snap, blob = snapshot_file(path, profile, work)
        except OverflowError as e:
            raise AuthorityError(AuthorityResult(Outcome.RESOURCE_LIMIT, reason=str(e))) from e
        except (OSError, ValueError) as e:
            raise AuthorityError(AuthorityResult(Outcome.UNAVAILABLE, reason=str(e))) from e
        r = run_authority(snap, command, profile)
        if not r.accepted:
            raise AuthorityError(r)
    try:
        a = prmc.Archive(blob)
        ok = a.verify() and a.N == r.N and tuple(a.values()) == r.values
    except prmc.FormatError:
        ok = False
    if not ok:
        raise AuthorityError(dataclasses.replace(r, outcome=Outcome.UNAVAILABLE,
                                                 reason="Python disagrees with Lean"))
    return r.N, r.values
