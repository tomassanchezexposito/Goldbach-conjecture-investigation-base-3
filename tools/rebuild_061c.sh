#!/usr/bin/env bash
# PRMC 06.1c closure: clean rebuild, axiom audit, helper build, real-Lean fixture replay and
# all regression/security tests. Non-interactive. Linux only.
# usage: tools/rebuild_061c.sh PATH_TO_PINNED_MATHLIB OUTPUT_DIR [MUTATIONS]
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
mathlib="$(cd "${1:?usage: rebuild_061c.sh MATHLIB OUT [MUTATIONS]}" && pwd)"
out="${2:?usage}"; mkdir -p "$out"; out="$(cd "$out" && pwd)"
export MUTATIONS="${3:-128}"
test "$(git -C "$mathlib" rev-parse HEAD)" = fc4f59e577feb1a4956671bc04ac18aaaf8cd842
build="$(mktemp -d)"; trap 'rm -rf "$build"' EXIT
export ROOT="$root" OUT="$out" BUILD="$build"
cd "$mathlib"
lake env bash -euo pipefail <<'INNER'
src="$ROOT/formalization"
export LEAN_PATH="$BUILD:${LEAN_PATH:-}"
{ lean --version; uname -srm; python3 --version; cc --version | head -1; } | tee "$OUT/version.log"
grep -q 'version 4.36.0,' "$OUT/version.log"
(cd "$src" && sha256sum -c SHA256SUMS) > "$OUT/baseline_hashes.log"
sha256sum "$src"/Prime*.lean "$src"/prime_authority_helper.c "$ROOT"/src/prmc/*.py | tee "$OUT/source_hashes.log"
for m in PrimeCodecCore PrimeWireVar PrimeWireStructure PrimeWireSemantics PrimeArchiveRefinement \
         PrimeWireContracts PrimeAuthority PrimeIndependentGrammar PrimeHeaderGrammar PrimeFullGrammar \
         PrimeIORefinement; do
  start=$(date +%s)
  lean --root="$src" -DwarningAsError=true -o "$BUILD/$m.olean" "$src/$m.lean" > "$OUT/$m.log" 2>&1 \
    || { cat "$OUT/$m.log"; exit 1; }
  echo "$m compiled in $(( $(date +%s) - start ))s" | tee -a "$OUT/compile_times.log"
done
python3 "$ROOT/tools/audit_axioms_061c.py" "$src" "$OUT" | tee "$OUT/audit.log"
cc -O2 -Wall -Wextra -Werror "$src/prime_authority_helper.c" -lcrypto -lzstd -o "$BUILD/prmc-helper"
lean --root="$src" -DwarningAsError=true "$src/PrimeAuthorityIO.lean" > "$OUT/PrimeAuthorityIO.log" 2>&1 \
  || { cat "$OUT/PrimeAuthorityIO.log"; exit 1; }
dpkg-query -W libssl-dev libzstd-dev > "$OUT/libraries.log" 2>/dev/null || true
LEAN="$(command -v lean)"
AUTH="[\"$LEAN\",\"--run\",\"$src/PrimeAuthorityIO.lean\"]"
export PYTHONPATH="$ROOT/src/prmc:$ROOT/tests/prmc/historical"
cd "$ROOT/tests/prmc"
python3 test_prmc.py 2>&1 | tail -3 | tee "$OUT/test_prmc.log"
python3 release_checks.py | tee "$OUT/release_checks.log"
cd "$ROOT/tests/prmc/historical"
python3 check_wire.py | tee "$OUT/hist_check_wire.log"
python3 directed_checks.py | tee "$OUT/hist_directed_checks.log"
python3 check_contracts.py | tee "$OUT/hist_check_contracts.log"
python3 check_serialization.py | tee "$OUT/hist_check_serialization.log"
python3 check_boundary.py | tee "$OUT/hist_check_boundary.log"
python3 check_helper.py "$BUILD/prmc-helper" | tee "$OUT/hist_check_helper.log"
python3 checks.py | tee "$OUT/hist_guard_checks.log"
python3 stress_check.py | tee "$OUT/hist_stress_check.log"
cd "$ROOT/tests/prmc/stage061c"
python3 test_helper_contract.py "$BUILD/prmc-helper" | tee "$OUT/helper_contract.log"
python3 test_guard.py "$ROOT/src/prmc" > "$OUT/guard_tests.json" || { cat "$OUT/guard_tests.json"; exit 1; }
python3 -c 'import json,sys; d=json.load(open(sys.argv[1])); print("guard tests", d["status"], len(d["checks"]))' "$OUT/guard_tests.json"
# original 16 valid + 3 invalid + gate, on the real Lean entry point
python3 "$ROOT/tests/prmc/authority_replay.py" "$src/PrimeAuthorityIO.lean" "$BUILD/prmc-helper" | tee "$OUT/replay.log"
# both original fixtures, real Lean, production profile, then exact independent comparison
python3 run_fixtures.py "$ROOT/src/prmc" "$ROOT/tests/prmc/fixtures" "$OUT/lean_fixtures" PRODUCTION "$AUTH" "$BUILD/prmc-helper"
python3 "$ROOT/tools/check_historical.py" --lean-output-dir "$OUT/lean_fixtures" | tee "$OUT/fixtures_independent.log"
grep -c '"lean_output_exact": "PASS"' "$OUT/fixtures_independent.log" | grep -qx 2
summarize='import json,sys; d=json.load(open(sys.argv[1])); print(json.dumps({"status": d["status"], "seconds": d.get("seconds"), "failures": d["failures"], "cases": [(c["case"], c.get("outcome"), c.get("status")) for c in d["cases"]]}, indent=0))'
python3 test_bridge.py "$ROOT/src/prmc" "$AUTH" "$BUILD/prmc-helper" "$MUTATIONS" > "$OUT/bridge_directed.json" \
  || { python3 -c "$summarize" "$OUT/bridge_directed.json"; exit 1; }
python3 -c "$summarize" "$OUT/bridge_directed.json"
sha256sum "$OUT"/lean_fixtures/*.txt > "$OUT/lean_fixture_output_hashes.log"
echo "ALL STAGE 06.1c CHECKS PASSED" | tee "$OUT/summary.log"
INNER
