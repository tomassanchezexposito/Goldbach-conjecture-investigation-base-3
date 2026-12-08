#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
mathlib="$(realpath "$1")"; out="$(realpath -m "$2")"; mkdir -p "$out"
test "$(git -C "$mathlib" rev-parse HEAD)" = fc4f59e577feb1a4956671bc04ac18aaaf8cd842
build="$(mktemp -d)"; trap 'rm -rf "$build"' EXIT
export ROOT="$root" OUT="$out" BUILD="$build"
cd "$mathlib"
lake env bash -euo pipefail <<'INNER'
src="$ROOT/formalization"
export LEAN_PATH="$BUILD:${LEAN_PATH:-}"
lean --version | tee "$OUT/version.log"
grep -q 'version 4.36.0,' "$OUT/version.log"
for m in PrimeCodecCore PrimeWireVar PrimeWireStructure PrimeWireSemantics PrimeArchiveRefinement \
 PrimeWireContracts PrimeAuthority PrimeIndependentGrammar PrimeHeaderGrammar PrimeFullGrammar PrimeIORefinement; do
 lean --root="$src" -DwarningAsError=true -o "$BUILD/$m.olean" "$src/$m.lean" > "$OUT/$m.log" 2>&1 || { cat "$OUT/$m.log"; exit 1; }
done
python3 "$ROOT/tools/audit_axioms_061c.py" "$src" "$OUT" | tee "$OUT/audit.log"
cc -O2 -Wall -Wextra -Werror "$src/prime_authority_helper.c" -lcrypto -lzstd -o "$BUILD/prmc-helper"
lean --root="$src" -DwarningAsError=true "$src/PrimeAuthorityIO.lean" > "$OUT/PrimeAuthorityIO.log" 2>&1
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic -Werror "$ROOT/src/prmc/native/prmc.cpp" -lcrypto -lzstd -o "$BUILD/prmc-native"
export PRMC_CGROUP_MEMORY=8589934592 PRMC_CGROUP_WALL=300 PRMC_CGROUP_TASKS=256
export PYTHONPATH="$ROOT/src/prmc"
AUTH="[\"$(command -v lean)\",\"--run\",\"$src/PrimeAuthorityIO.lean\",\"$BUILD/prmc-helper\"]"
cd "$ROOT"
bash tools/run_cgroup_061c.sh /usr/bin/python3 tests/prmc/stage062/test_authority_gate.py \
 "$BUILD/prmc-native" "$AUTH" "$OUT" > "$OUT/gate.out" 2> "$OUT/gate.err" || { cat "$OUT/gate.out" "$OUT/gate.err"; exit 1; }
grep -q PRMC_CGROUP_READY "$OUT/gate.err"
cat "$OUT/gate.out"
sha256sum src/prmc/native/prmc.cpp src/prmc/native_gate.py tests/prmc/stage062/test_authority_gate.py > "$OUT/native_hashes.log"
cp src/prmc/native/prmc.cpp src/prmc/native_gate.py tests/prmc/stage062/test_authority_gate.py "$OUT/"
echo 'PASS: real Lean authority gate, all four wire modes, historical archives and denial paths' | tee "$OUT/summary.log"
INNER
