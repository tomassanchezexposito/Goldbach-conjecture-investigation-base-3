#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
out="$(realpath -m "$1")"; mkdir -p "$out"
run=(bash "$root/tools/run_cgroup_061c.sh")
# Both children individually fit under the 128 MiB limit, together do not.
export PRMC_CGROUP_MEMORY=134217728 PRMC_CGROUP_TASKS=64 PRMC_CGROUP_WALL=20
"${run[@]}" /usr/bin/python3 -c 'print("normal PASS")' > "$out/normal.out" 2> "$out/normal.err"
grep -qx 'normal PASS' "$out/normal.out"
grep -q 'PRMC_CGROUP_READY' "$out/normal.err"
set +e
"${run[@]}" /usr/bin/python3 -c '
import os,time
print("aggregate probe started",flush=True)
for _ in range(2):
    if os.fork()==0:
        a=bytearray(80*1024*1024)
        for i in range(0,len(a),4096): a[i]=1
        time.sleep(8)
        os._exit(0)
for _ in range(2): os.wait()
print("unexpected completion",flush=True)
' > "$out/oom.out" 2> "$out/oom.err"
rc=$?
set -e
echo "$rc" > "$out/oom.exit"
test "$rc" -ne 0
grep -q 'PRMC_CGROUP_READY' "$out/oom.err"
grep -qx 'aggregate probe started' "$out/oom.out"
! grep -q 'unexpected completion' "$out/oom.out"
# systemd --wait reports the actual service result, not a sampled estimate.
grep -Ei 'oom-kill|oom killed|out of memory' "$out/oom.err"
# Whole-service deadline including all child work.
export PRMC_CGROUP_WALL=2
set +e
"${run[@]}" /usr/bin/python3 -c 'import time; print("deadline probe started",flush=True); time.sleep(15); print("unexpected completion")' > "$out/time.out" 2> "$out/time.err"
rc=$?
set -e
echo "$rc" > "$out/time.exit"
test "$rc" -ne 0
grep -q PRMC_CGROUP_READY "$out/time.err"
grep -qx 'deadline probe started' "$out/time.out"
! grep -q 'unexpected completion' "$out/time.out"
grep -Ei 'timeout|time limit' "$out/time.err"
echo 'PASS: kernel cgroup controls, aggregate OOM and runtime limit' | tee "$out/summary.log"
