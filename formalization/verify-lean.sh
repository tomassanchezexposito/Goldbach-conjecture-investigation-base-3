#!/usr/bin/env bash
set -euo pipefail
src="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
out="$(dirname "$src")/lean-verification-results"
mkdir -p "$out"
build="$(mktemp -d)"
trap 'rm -rf "$build"' EXIT
export LEAN_PATH="$build${LEAN_PATH:+:$LEAN_PATH}"

{
  lean --version
  lake --version
  git rev-parse HEAD
  cat lean-toolchain
  test "$(git rev-parse HEAD)" = fc4f59e577feb1a4956671bc04ac18aaaf8cd842
  test "$(cat lean-toolchain)" = leanprover/lean4:v4.36.0
  lean --version | grep -F 'version 4.36.0'
  lean --version | grep -F '611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9'
  (cd "$src" && sha256sum -c SHA256SUMS)
} 2>&1 | tee "$out/environment.log"

for module in ThreeCaseCoverage ThreeCaseSieve ThreeCaseIntersections ThreeCaseExceptional AuditStage77 ThreeCaseObstruction PrimeCodecCore; do
  echo "Compiling $module from source"
  lean --root="$src" -DwarningAsError=true -o "$build/$module.olean" "$src/$module.lean" 2>&1 | tee "$out/$module.log"
done

python3 "$src/check-axioms.py" "$src" "$out" | tee "$out/axiom-summary.log"
(cd "$src" && sha256sum -c SHA256SUMS) | tee "$out/final-hashes.log"
sha256sum "$src/ThreeCaseObstruction.lean" | tee "$out/stage81-hash.log"
echo "PASS: clean compilation, 112 explicit axiom audits, source integrity verified."

# Rebuild the frozen historical source separately; never merge its research branches.
history="$(mktemp -d)"
trap 'rm -rf "$build" "$history"' EXIT
git -C "$history" init -q
git -C "$history" fetch --depth=1 https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3.git 6d62ba1e31bd73613ef67aa9c58fd45539bc1559
git -C "$history" checkout -q --detach FETCH_HEAD
test "$(git -C "$history" rev-parse HEAD)" = 6d62ba1e31bd73613ef67aa9c58fd45539bc1559
(cd "$history/formalization" && sha256sum -c SHA256SUMS.stage200) | tee "$out/history-source-hashes.log"
bash "$history/formalization/verify-lean.sh" 2>&1 | tee "$out/history-rebuild.log"
cp -r "$history/lean-verification-results" "$out/frozen-stage9000"
