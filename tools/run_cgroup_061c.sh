#!/usr/bin/env bash
# Linux cgroup-v2 deployment envelope for a TRUSTED authority command.
# Usage: bash tools/run_cgroup_061c.sh /absolute/path/to/command [args...]
# The caller must wait for exit 0 before treating output as authorized.
# Run from a non-root service account with operator-configured systemd privileges.
set -euo pipefail
test "$#" -gt 0
test "$(id -u)" -ne 0
test "$(stat -fc %T /sys/fs/cgroup)" = cgroup2fs
mem="${PRMC_CGROUP_MEMORY:-8589934592}"
wall="${PRMC_CGROUP_WALL:-300}"
tasks="${PRMC_CGROUP_TASKS:-256}"
[[ "$mem" =~ ^[1-9][0-9]{0,10}$ && "$wall" =~ ^[1-9][0-9]{0,3}$ && "$tasks" =~ ^[1-9][0-9]{0,3}$ ]]
root="$(cd "$(dirname "$0")/.." && pwd)"
envargs=()
for k in PATH HOME LEAN_PATH LEAN_SYSROOT LEAN_SRC_PATH ELAN_HOME ELAN_TOOLCHAIN LD_LIBRARY_PATH PYTHONPATH; do
  if [[ -v "$k" ]]; then envargs+=("--setenv=$k=${!k}"); fi
done
exec sudo -n systemd-run --wait --pipe --collect \
  --unit="prmc-061c-$$-$RANDOM" \
  --uid="$(id -u)" --gid="$(id -g)" --working-directory="$PWD" \
  --property=Type=exec --property=MemoryAccounting=yes \
  --property="MemoryMax=$mem" --property=MemorySwapMax=0 \
  --property="TasksMax=$tasks" --property="RuntimeMaxSec=$wall" \
  --property=TimeoutStopSec=5 --property=KillMode=control-group \
  --property=OOMPolicy=kill --property=NoNewPrivileges=yes \
  --property=ProtectControlGroups=yes \
  "--setenv=PRMC_CGROUP_MEMORY=$mem" "--setenv=PRMC_CGROUP_TASKS=$tasks" \
  "--setenv=PYTHONDONTWRITEBYTECODE=1" "${envargs[@]}" \
  /usr/bin/python3 "$root/tools/cgroup_061c_entry.py" "$@"
